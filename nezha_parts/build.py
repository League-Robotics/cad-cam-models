#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy", "trimesh"]
# ///
"""Build the Nezha parts collection: one folder of models to lay out robots with.

    uv run nezha_parts/build.py [SLUG ...]

For each part in PARTS (or the slugs given):
  stl/<slug>/<component>.stl   binary STLs in mm, Z up, in the part's own coordinates
  img/<slug>.png               an isometric picture (OpenSCAD's preview, coloured)
  view/<slug>.html             the 3D viewer (tools/viewer3d/pack.py), one file
and then index.html, the contact sheet with every part on it.

Each part's source is where it is modelled; this script only exports, renders and packs.
"""
import json
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import trimesh

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SCAD = ROOT / "scad"
MODELS = SCAD / "models"
OPENSCAD = "/Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD"
PACK = ROOT / "tools" / "viewer3d" / "pack.py"

# Each component: (name, colour, label, note). Source kinds:
#   scad:  OpenSCAD file, one `part=` per component
#   glb:   coloured GLB (Y up, metres) whose meshes are the components
#   stl:   one STL; "split" takes its separate bodies in the order given, else the whole file
PARTS = [
    {
        "slug": "nezha_brick", "name": "Nezha brick",
        "what": "ELECFREAKS Nezha Breakout Board V2 with its micro:bit",
        "source": "tools/nezha_breakout.py → scad/models/nezha_breakout_v2.glb",
        "kind": "glb", "file": MODELS / "nezha_breakout_v2.glb",
        "status": "Envelope caliper-measured, holes and sockets from a scan",
        "axes": [["x", "along; +x the motor end (M1–M4), −x the micro:bit end"],
                 ["y", "across; +y the J1–J4 side, −y the IIC side"], ["z", "up; 0 the brick's bottom"]],
        "ends": ["micro:bit end", "Motor end"],
        "groups": [
            ("Case", [("grey", "#3a3b40", "Base", "Lower case with the LEGO holes"),
                      ("white", "#d7d5cb", "Top", "Upper case, ridge, button housing")]),
            ("Sockets", [("jack", "#7e8289", "4P4C sockets", "J1–J4, IIC, M1–M4"),
                         ("jack_dark", "#0b0b0d", "Socket backs", ""),
                         ("gold", "#975d0a", "Contacts", ""),
                         ("iic", "#0629ad", "IIC mark", ""), ("j", "#c03202", "J mark", ""), ("m", "#ad0a06", "M mark", "")]),
            ("micro:bit", [("pcb", "#202024", "Board", "51.6 × 42 × 1.6"), ("led", "#bcad8f", "LEDs", ""),
                           ("switch", "#202020", "Buttons", ""), ("dot", "#404045", "Button caps", ""),
                           ("usb", "#7c828c", "USB", ""), ("button", "#c40605", "Power button", "")]),
        ],
    },
    {
        "slug": "nezha_motor", "name": "Nezha motor",
        "what": "ELECFREAKS Nezha smart motor",
        "source": "scad/nezha_motor.scad (photos: ref/nezha_parts/Motor-*)",
        "kind": "scad", "file": SCAD / "nezha_motor.scad",
        "status": "Box and holes from the old mesh; output, boss and socket from photos (2026-12-11)",
        "axes": [["x", "along the box; the socket end at +x"], ["y", "the output axis; the red disc toward −y"],
                 ["z", "up, through the pin holes; 0 on the output axis"]],
        "ends": ["Output end", "Socket end"],
        "groups": [("Motor", [("body", "#f2f2ee", "Box", "71.6 × 23.6 × 23.6, long edges rounded"),
                              ("output", "#e0201b", "Output", "Ø 22 × 8, cross axle and four pin holes"),
                              ("socket", "#a5a8ac", "4P4C socket", "In the far end")])],
    },
    {
        "slug": "wheel_hub_80mm", "name": "80 mm wheel hub",
        "what": "Wheel hub for the Nezha motor (downloaded model)",
        "source": "scad/models/wheel_hub_80mm.stl (from ~/Downloads/80mm Wheel Hub.stl)",
        "kind": "stl", "file": MODELS / "wheel_hub_80mm.stl", "split": True,
        "status": "As downloaded, moved to its axis",
        "axes": [["x", "across the face"], ["y", "across the face"], ["z", "the axle; 0 the rim's outer face"]],
        "ends": ["−x", "+x"],
        "groups": [("Hub", [("hub", "#e0a030", "Centre boss", "Ø 39.6, 15.2 deep, two mounting holes"),
                            ("rim", "#e8c547", "Rim and spokes", "Ø 88.2, 5 thick, six spokes")])],
    },
    {
        "slug": "reflectance_sensor", "name": "Reflectance sensor",
        "what": "4-channel line sensor with its three LEGO brackets",
        "source": "scad/reflectance_sensor.scad",
        "kind": "scad", "file": SCAD / "reflectance_sensor.scad",
        "status": "From a scan; PCB thickness and sensor bodies guessed",
        "axes": [["x", "along the board"], ["y", "across; the sensors at −y"],
                 ["z", "0 the PCB's back face; the sensors face −z"]],
        "ends": ["−x end", "+x end"],
        "groups": [("Sensor", [("pcb", "#00bfff", "PCB", ""), ("brackets", "#f2f2ee", "Brackets", "Six pin holes"),
                               ("back_parts", "#4169e1", "Socket block, button", ""),
                               ("sensors", "#222222", "Sensors", "Four TCRT5000")])],
    },
    {
        "slug": "colour_sensor", "name": "Colour sensor",
        "what": "ELECFREAKS PlanetX colour sensor (Colour V2.0)",
        "source": "scad/colour_sensor.scad (photos: ref/nezha_parts/)",
        "kind": "scad", "file": SCAD / "colour_sensor.scad",
        "status": "FIRST DRAFT from photos, 2026-12-11",
        "camera": "0,0,0,235,0,-35,0",            # from below: the lens face
        "axes": [["x", "along; the socket end at −x"], ["y", "across"],
                 ["z", "0 the PCB's back face; the sensor faces −z"]],
        "ends": ["Socket end", "Other end"],
        "groups": [("Sensor", [("pcb", "#2fb5e0", "PCB", "44 × 22.8 × 1.6"),
                               ("brackets", "#f2f2ee", "Brackets", "Four pin holes, 48 × 16"),
                               ("lens", "#151517", "Lens block", "16.7 × 22.6"),
                               ("windows", "#6b6d70", "Windows", "Four LEDs round the colour chip"),
                               ("parts", "#5a4a3a", "Small parts", "")]),
                   ("Socket", [("socket", "#9a9da1", "4P4C socket", "Plug opening at the end"),
                               ("contacts", "#c9a13b", "Contacts", ""), ("label", "#5cc3ea", "Label", "")])],
    },
]


def components(p):
    return [c for _, cs in p["groups"] for c in cs]


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"failed: {' '.join(map(str, cmd))}\n{r.stderr}")
    return r


def export(p, out):
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.stl"):
        old.unlink()
    names = [c[0] for c in components(p)]
    if p["kind"] == "scad":
        for n in names:
            run([OPENSCAD, "-o", out / f"{n}.stl", "--export-format", "binstl", "-D", f'part="{n}"', p["file"]])
    elif p["kind"] == "glb":
        scene = trimesh.load(p["file"])
        meshes = {}
        for n in names:
            m = scene.geometry[n].copy()
            m.apply_scale(1000)
            v = m.vertices.copy()
            m.vertices = np.c_[v[:, 0], -v[:, 2], v[:, 1]]     # glTF Y up -> Z up, +y the J side
            meshes[n] = m
        z0 = min(m.bounds[0][2] for m in meshes.values())
        for n, m in meshes.items():
            m.apply_translation([0, 0, -z0])
            m.export(out / f"{n}.stl")
    else:
        mesh = trimesh.load(p["file"])
        lo, hi = mesh.bounds
        shift = [-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2]]
        bodies = sorted(mesh.split(only_watertight=False), key=lambda b: -b.bounds[1][2]) if p.get("split") else [mesh]
        if len(bodies) != len(names):
            sys.exit(f"{p['slug']}: {len(bodies)} bodies for {len(names)} components")
        for n, b in zip(names, bodies):
            b = b.copy()
            b.apply_translation(shift)
            b.export(out / f"{n}.stl")


def bounds(stl_dir, names):
    lo, hi = np.full(3, np.inf), np.full(3, -np.inf)
    for n in names:
        b = trimesh.load(stl_dir / f"{n}.stl").bounds
        lo, hi = np.minimum(lo, b[0]), np.maximum(hi, b[1])
    return lo, hi


def render(p, stl_dir, png):
    png.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".scad", delete=False) as f:
        for n, colour, _, _ in components(p):
            f.write(f'color("{colour}") import("{stl_dir / (n + ".stl")}");\n')
    run([OPENSCAD, "-o", png, f"--camera={p.get('camera', '0,0,0,55,0,-35,0')}", "--viewall", "--autocenter", "--projection=o",
         "--imgsize=1200,900", "--colorscheme=Tomorrow", f.name])
    Path(f.name).unlink()


def viewer(p, stl_dir, html, size):
    html.parent.mkdir(parents=True, exist_ok=True)
    cfg = {
        "title": f"{p['name']}: {p['what']}",
        "sub": f"{p['status']}. Source: {p['source']}.",
        "stl_dir": str(stl_dir), "size_of": [c[0] for c in components(p)], "q": p.get("q", 0.004),
        "size_note": "outside (x × y × z)", "axes": p["axes"], "ends": p["ends"],
        "groups": [{"name": g, "items": [{"id": n, "label": label, "note": note, "meshes": [[n, colour]]}
                                         for n, colour, label, note in cs]} for g, cs in p["groups"]],
    }
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(cfg, f)
    run(["uv", "run", "--with", "numpy", "python", PACK, f.name, html])
    Path(f.name).unlink()


SHEET = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Nezha parts</title>
<style>
:root {{ color-scheme: light dark; --bg: #f6f5f2; --card: #fff; --ink: #1d1d1f; --mute: #6b6b70; --line: #e2e0da; --accent: #c0392b; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #17171a; --card: #222226; --ink: #ececee; --mute: #9a9aa2; --line: #333338; }} }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; padding: 32px clamp(16px, 4vw, 48px) 48px; background: var(--bg); color: var(--ink);
       font: 15px/1.45 -apple-system, system-ui, sans-serif; }}
header {{ max-width: 1240px; margin: 0 auto 28px; }}
h1 {{ font-size: 28px; margin: 0 0 6px; letter-spacing: -0.01em; }}
header p {{ margin: 0; color: var(--mute); max-width: 70ch; }}
.grid {{ max-width: 1240px; margin: 0 auto; display: grid; gap: 20px; grid-template-columns: repeat(auto-fill, minmax(340px, 1fr)); }}
.card {{ background: var(--card); border: 1px solid var(--line); border-radius: 14px; overflow: hidden; display: flex; flex-direction: column; }}
.card img {{ width: 100%; aspect-ratio: 4 / 3; object-fit: cover; background: #f7f7f7; display: block; }}
.body {{ padding: 14px 16px 16px; display: flex; flex-direction: column; gap: 6px; flex: 1; }}
h2 {{ font-size: 18px; margin: 0; }}
.what {{ color: var(--mute); margin: 0; }}
.size {{ font: 13px ui-monospace, SFMono-Regular, Menlo, monospace; }}
.status {{ font-size: 13px; color: var(--mute); }}
.status.draft {{ color: var(--accent); }}
.src {{ font: 12px ui-monospace, SFMono-Regular, Menlo, monospace; color: var(--mute); word-break: break-word; }}
.links {{ margin-top: auto; padding-top: 8px; display: flex; gap: 14px; }}
.links a {{ color: var(--ink); font-weight: 600; text-decoration: none; border-bottom: 2px solid var(--accent); }}
</style></head><body>
<header><h1>Nezha parts</h1>
<p>The parts we build robots from, each modelled to size with its LEGO holes on the 8 mm grid. Click a picture for the 3D viewer.
{count} parts · built {date}.</p></header>
<main class="grid">
{cards}
</main></body></html>
"""

CARD = """<article class="card">
<a href="view/{slug}.html"><img src="img/{slug}.png" alt="{name}, isometric view"></a>
<div class="body"><h2>{name}</h2><p class="what">{what}</p>
<div class="size">{size}</div>
<div class="status{draft}">{status}</div>
<div class="src">{source}</div>
<div class="links"><a href="view/{slug}.html">3D viewer</a><a href="stl/{slug}/">STLs</a></div></div>
</article>"""


def main():
    want = set(sys.argv[1:])
    cards = []
    for p in PARTS:
        stl_dir = HERE / "stl" / p["slug"]
        if not want or p["slug"] in want:
            export(p, stl_dir)
            render(p, stl_dir, HERE / "img" / f"{p['slug']}.png")
            viewer(p, stl_dir, HERE / "view" / f"{p['slug']}.html", None)
        lo, hi = bounds(stl_dir, [c[0] for c in components(p)])
        size = " × ".join(f"{d:.1f}" for d in hi - lo) + " mm"
        print(f"{p['slug']}: {size}")
        cards.append(CARD.format(size=size, draft=" draft" if "DRAFT" in p["status"] else "", **p))
    import datetime
    (HERE / "index.html").write_text(SHEET.format(cards="\n".join(cards), count=len(PARTS),
                                                  date=datetime.date.today().isoformat()))
    print(f"wrote {HERE / 'index.html'}")


if __name__ == "__main__":
    main()
