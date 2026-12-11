#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""Build the Cutebot models: STLs, pictures and 3D viewer pages.

    uv run cutebots/build.py [pro] [cutebot]

From cutebots.scad (outlines from scan_extract.py, run that first if the scan changed):
  stl/<robot>/<part>.stl      binary STLs, mm, robot frame (see cutebots.scad)
  stl/<robot>/scan.stl        the scan's top surface, for checking the model against
  img/<robot>.png             isometric picture
  view/<robot>.html           the 3D viewer (tools/viewer3d/pack.py), one file; "Scan" toggles the scan
"""
import json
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
    "pro": {"name": "Cutebot Pro", "scan": "cutebot_pro", "deck": "#e8e4da"},
    "cutebot": {"name": "Cutebot", "scan": "cutebot", "deck": "#f2c230"},
}
PARTS = [  # part, label, colour (None: the robot's deck colour), group
    ("pcb", "Lower deck", "#1f6f4a", "Chassis"),
    ("inserts", "Inserts", "#c8a04a", "Chassis"),
    ("body", "Sockets and posts", "#2b2b2e", "Chassis"),
    ("deck", "Upper deck", None, "Chassis"),
    ("screws", "Screw heads", "#9aa0a8", "Chassis"),
    ("battery", "Battery box", "#3a3b40", "Chassis"),
    ("microbit", "micro:bit", "#202024", "micro:bit"),
    ("tyres", "Tyres", "#151515", "Wheels"),
    ("hubs", "Hubs", None, "Wheels"),
]


def run(cmd):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"failed: {' '.join(map(str, cmd))}\n{r.stderr[-2000:]}")
    return r


def scan_stl(key, out):
    """The scan's top surface as a triangle mesh: two triangles per 0.5 mm cell, bed (< 1 mm) and gaps left out."""
    d = np.load(HERE / "scan" / f"{key}_relief.npz")
    h, x, y = d["height"], d["x"], d["y"]
    X, Y = np.meshgrid(x, y)
    ok = np.isfinite(h) & (h > 1.0)
    tris = []
    for a, b, c in [((0, 0), (0, 1), (1, 1)), ((0, 0), (1, 1), (1, 0))]:
        m = ok[a[0]:h.shape[0] - 1 + a[0], a[1]:h.shape[1] - 1 + a[1]]
        for p in (b, c):
            m = m & ok[p[0]:h.shape[0] - 1 + p[0], p[1]:h.shape[1] - 1 + p[1]]
        # skip steep cells (walls the scan never saw): corners more than 3 mm apart
        zs = [h[p[0]:h.shape[0] - 1 + p[0], p[1]:h.shape[1] - 1 + p[1]] for p in (a, b, c)]
        with np.errstate(invalid="ignore"):
            m &= np.nan_to_num(np.ptp(np.array(zs), 0), nan=99) < 3.0
        idx = np.argwhere(m)
        tri = np.stack([np.stack([X[idx[:, 0] + p[0], idx[:, 1] + p[1]], Y[idx[:, 0] + p[0], idx[:, 1] + p[1]],
                                  h[idx[:, 0] + p[0], idx[:, 1] + p[1]]], 1) for p in (a, b, c)], 1)
        tris.append(tri)
    t = np.concatenate(tris).astype(np.float32)
    with open(out, "wb") as f:
        f.write(b"scan surface".ljust(80, b"\0") + struct.pack("<I", len(t)))
        rec = np.zeros(len(t), dtype=[("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
        rec["v"] = t
        f.write(rec.tobytes())


def build(robot):
    R = ROBOTS[robot]
    stl_dir = HERE / "stl" / robot
    stl_dir.mkdir(parents=True, exist_ok=True)
    for part, *_ in PARTS:
        run([OPENSCAD, "-o", stl_dir / f"{part}.stl", "--export-format", "binstl",
             "-D", f'robot="{robot}"', "-D", f'part="{part}"', "-D", "$fn=64", HERE / "cutebots.scad"])
    scan_stl(R["scan"], stl_dir / "scan.stl")
    (HERE / "img").mkdir(exist_ok=True)
    run([OPENSCAD, "-o", HERE / "img" / f"{robot}.png", "-D", f'robot="{robot}"', "--imgsize=1200,900",
         "--camera=0,20,30,60,0,215,0", "--viewall", "--autocenter", "--colorscheme=Tomorrow", HERE / "cutebots.scad"])

    groups = {}
    for part, label, col, grp in PARTS:
        groups.setdefault(grp, []).append({"id": part, "label": label, "note": "",
                                           "meshes": [[part, col or R["deck"]]]})
    cfg = {
        "title": f"{R['name']} (first draft)",
        "sub": "From the Carvera scan of 2026-11-05: everything seen from above is measured; "
               "the layers are solid envelopes; nothing under the lower deck yet.",
        "stl_dir": str(stl_dir),
        "size_of": [p for p, *_ in PARTS],
        "size_note": "Overall, wheels and micro:bit included",
        "axes": [["x", "across; +x the robot's right"], ["y", "along; +y forward, the micro:bit end"],
                 ["z", "up; 0 the ground, the origin under the axle"]],
        "ends": ["Left", "Right"],
        "groups": [{"name": g, "items": items} for g, items in groups.items()]
                  + [{"name": "Check", "items": [{"id": "scan", "label": "Scan surface", "mode": "off",
                                                  "note": "The raw height map, top surface only",
                                                  "meshes": [["scan", "#ff7a00"]]}]}],
    }
    (HERE / "view").mkdir(exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(cfg, f)
    run(["uv", "run", "--with", "numpy", "python", PACK, f.name, HERE / "view" / f"{robot}.html"])
    print(robot, "->", HERE / "view" / f"{robot}.html")


if __name__ == "__main__":
    for r in sys.argv[1:] or list(ROBOTS):
        build(r)
