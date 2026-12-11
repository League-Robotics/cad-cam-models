#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""Build the Cutebot models: STLs, pictures and 3D viewer pages.

    uv run cutebots/build.py [pro] [cutebot]

  stl/<robot>/<part>.stl      binary STLs, mm, robot frame (see the .scad)
  stl/<robot>/scan.stl        the Carvera scan's top surface, to check the model against
  img/<robot>.png             isometric picture
  view/<robot>.html           the 3D viewer (tools/viewer3d/pack.py), one file; "Scan surface" toggles the scan

The parts and their colours are read from the .scad's show("part") color("#...") lines;
GROUPS below only labels and groups them for the viewer.
"""
import json
import re
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OPENSCAD = "/Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD"
PACK = ROOT / "tools" / "viewer3d" / "pack.py"

ROBOTS = {
    "pro": {
        "name": "Cutebot Pro", "scad": "cutebot_pro.scad", "scan": "cutebot_pro", "defines": [],
        "status": "Second draft: Elecfreaks' render, two scans and the photos; caster, switch and IR receiver approximate",
        # group: [(part or [parts], label, note, move)]  move 1: lifts with Explode
        "groups": {
            "Upper deck": [(["upper_deck", "upper_print"], "Deck", "1.6 FR4, top 16.2 above the lower deck", 1),
                           (["plating", "press_nuts", "upper_screws"], "Hardware", "Pin-hole plating, press nuts, screws", 1),
                           ("battery", "Battery box", "20.5 x 79, top 58.6", 1)],
            "micro:bit": [("microbit", "Board", "Kitronik's V1.5 model", 0),
                          (["microbit_parts", "microbit_pads"], "Parts", "", 0),
                          (["edge_connector", "edge_pins"], "Edge connector", "56.8 long, 10.7 tall", 0)],
            "Lower deck": [(["lower_deck", "lower_blue", "lower_cream"], "Deck", "1.6 FR4, top 20.1 over the ground; print from the render", 0),
                           (["standoffs", "screws", "inserts"], "Hardware", "Standoffs 14.6, inserts, screws", 0),
                           ("sonar_socket", "Sonar socket", "2 x 4, KiCad model", 0),
                           (["headlights", "headlight_leads"], "Headlights", "8 mm RGB LEDs, lying", 0),
                           (["headers_signal_l", "headers_signal_r", "headers_v", "headers_g"], "Headers", "Two 3 x 4, the I2C 1 x 4", 0),
                           (["jsts", "caps", "lqfp", "buzzer", "chips", "rear_parts", "dark_rear"], "Components",
                            "Connectors, capacitors, chips, buzzer, switch, IR receiver", 0)],
            "Drive": [(["housings", "rivets"], "Motor housings", "", 0),
                      (["motors", "bushings", "encoders"], "Motors", "N20, modelled", 0),
                      ("tyres", "Tyres", "51 across, 18.6 wide", 0), ("hubs", "Hubs", "", 0)],
            "Underneath": [(["caster", "caster_ball", "caster_hardware"], "Caster", "Fixed roller: 13 x 22 barrel in a U-bracket (photos)", 0),
                           (["under_parts", "under_dark"], "Parts", "USB, sockets, line sensors, LEDs", 0)],
        },
    },
    "cutebot": {
        "name": "Cutebot", "scad": "cutebot.scad", "scan": "cutebot", "defines": ['robot="cutebot"'],
        "status": "First draft: envelopes from the scan; nothing under the deck",
        "groups": {
            "Chassis": [("pcb", "Lower deck", "", 0), ("inserts", "Inserts", "", 0),
                        ("body", "Sockets", "", 0), ("deck", "Upper deck", "Envelope", 0),
                        ("screws", "Screw heads", "", 0), ("battery", "Battery box", "Envelope", 0)],
            "micro:bit": [("microbit", "micro:bit", "", 0)],
            "Wheels": [("tyres", "Tyres", "", 0), ("hubs", "Hubs", "", 0)],
        },
    },
}


def run(cmd):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"failed: {' '.join(map(str, cmd))}\n{r.stderr[-2000:]}")
    return r


def colours(scad, default="#f2c230"):
    """Each show("part")'s colour; a computed colour gets the default."""
    text = (HERE / scad).read_text()
    hexes = dict(re.findall(r'show\("([a-z_]+)"\)\s*color\("(#[0-9a-fA-F]{6})"', text))
    return {p: hexes.get(p, default) for p in re.findall(r'^show\("([a-z_]+)"\)', text, re.M)}


def scan_stl(key, out):
    """The scan's top surface: two triangles per 0.5 mm cell; the bed (< 1 mm), gaps and steep cells left out."""
    d = np.load(HERE / "scan" / f"{key}_relief.npz")
    h, x, y = d["height"].astype(float), d["x"], d["y"]
    X, Y = np.meshgrid(x, y)
    ok = np.isfinite(h) & (h > 1.0)
    n0, n1 = h.shape[0] - 1, h.shape[1] - 1
    sl = lambda p: (slice(p[0], p[0] + n0), slice(p[1], p[1] + n1))
    tris = []
    for tri in [((0, 0), (0, 1), (1, 1)), ((0, 0), (1, 1), (1, 0))]:
        m = ok[sl(tri[0])] & ok[sl(tri[1])] & ok[sl(tri[2])]
        with np.errstate(invalid="ignore"):
            m &= np.nan_to_num(np.ptp(np.array([h[sl(p)] for p in tri]), 0), nan=99) < 3.0
        idx = np.argwhere(m)
        tris.append(np.stack([np.stack([X[idx[:, 0] + p[0], idx[:, 1] + p[1]], Y[idx[:, 0] + p[0], idx[:, 1] + p[1]],
                                        h[idx[:, 0] + p[0], idx[:, 1] + p[1]]], 1) for p in tri], 1))
    t = np.concatenate(tris).astype(np.float32)
    rec = np.zeros(len(t), dtype=[("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
    rec["v"] = t
    with open(out, "wb") as f:
        f.write(b"scan surface".ljust(80, b"\0") + struct.pack("<I", len(t)) + rec.tobytes())


def build(robot):
    R = ROBOTS[robot]
    cols = colours(R["scad"])
    stl_dir = HERE / "stl" / robot
    stl_dir.mkdir(parents=True, exist_ok=True)
    defs = [a for d in R["defines"] for a in ("-D", d)]
    for part in cols:
        run([OPENSCAD, "-o", stl_dir / f"{part}.stl", "--export-format", "binstl", "--backend", "Manifold",
             *defs, "-D", f'part="{part}"', "-D", "$fn=48", HERE / R["scad"]])
    scan_stl(R["scan"], stl_dir / "scan.stl")
    (HERE / "img").mkdir(exist_ok=True)
    run([OPENSCAD, "-o", HERE / "img" / f"{robot}.png", *defs, "--imgsize=1200,900",
         "--camera=0,25,30,58,0,200,0", "--viewall", "--autocenter", "--colorscheme=Tomorrow", HERE / R["scad"]])

    groups = []
    for g, items in R["groups"].items():
        its = []
        for parts, label, note, move in items:
            parts = [parts] if isinstance(parts, str) else parts
            it = {"id": parts[0], "label": label, "note": note, "meshes": [[p, cols[p]] for p in parts]}
            if move:
                it["move"] = move
            its.append(it)
        groups.append({"name": g, "items": its})
    groups.append({"name": "Check", "items": [{"id": "scan", "label": "Scan surface", "mode": "off",
                                               "note": "The Carvera scan of 2026-11-05, top surface only",
                                               "meshes": [["scan", "#ff7a00"]]}]})
    cfg = {"title": R["name"], "sub": R["status"], "stl_dir": str(stl_dir),
           "size_of": list(cols), "size_note": "Overall, wheels and micro:bit included",
           "axes": [["x", "across; +x the robot's right"], ["y", "along; +y forward, the micro:bit end"],
                    ["z", "up; 0 the ground, the origin under the axle"]],
           "ends": ["Left", "Right"], "groups": groups}
    (HERE / "view").mkdir(exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(cfg, f)
    run(["uv", "run", "--with", "numpy", "python", PACK, f.name, HERE / "view" / f"{robot}.html"])
    print(robot, "->", HERE / "view" / f"{robot}.html")


if __name__ == "__main__":
    for r in sys.argv[1:] or list(ROBOTS):
        build(r)
