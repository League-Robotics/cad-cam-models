#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["trimesh", "numpy", "matplotlib", "scipy", "networkx", "shapely", "manifold3d", "rtree"]
# ///
"""Pictures of the Pi camera mount (scad/pi_camera_mount.scad) into grippers/pi_camera_mount/, copied to view/:
views.png (the standard four-view) and drawing.png (labelled plan, underside and sections).
Also checks the mesh, and that the print and the camera don't overlap.

    bash tools/make_parts.sh pi_camera_mount && uv run tools/pi_camera_mount_pics.py
"""
import shutil, subprocess, sys, tempfile
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import trimesh

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from drawing import dim, draw_geom, label, section_geom  # noqa: E402

SCAD = ROOT / "scad/pi_camera_mount.scad"
OUT = ROOT / "grippers/pi_camera_mount"
OUT.mkdir(exist_ok=True)
EXE = shutil.which("openscad") or "/Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD"
COL = {"mount": "#d9b52f", "board": "#27456e", "lens": "#3a3d42", "socket": "#8d949b", "ribbon": "#b7702a", "melted": "#c8553d"}

with tempfile.TemporaryDirectory() as tmp:
    M = {}
    for c in COL:
        f = Path(tmp) / f"{c}.stl"
        subprocess.run([EXE, "--backend=manifold", "--export-format=binstl", "-o", f, "-D", 'part="assembly"', "-D", f'show="{c}"', SCAD],
                       check=True, capture_output=True)
        M[c] = trimesh.load(f)
m = M["mount"]
print("print:", m.extents.round(2), "watertight", m.is_watertight, "bodies", m.body_count, f"{m.volume * 1.24e-3:.1f} g solid PLA")
assert m.is_watertight and m.body_count == 1
for c in ("board", "socket", "ribbon"):
    v = trimesh.boolean.intersection([m, M[c]]).volume
    print("overlap with", c, round(v, 4)); assert v < 0.01

fig, ((a, b), (s1, s2)) = plt.subplots(2, 2, figsize=(17, 16))


def cut(ax, names, origin, normal, axes, alpha=0.65):
    for c in names:
        draw_geom(ax, section_geom(M[c], origin, normal, axes), COL[c], alpha, 0.8)
    ax.set_aspect("equal"); ax.grid(True, lw=0.3, alpha=0.4)


cut(a, ["mount"], (0, 0, 9), (0, 0, 1), (0, 1), 0.25)
cut(a, ["mount"], (0, 0, 12), (0, 0, 1), (0, 1), 0.6)
cut(a, ["mount"], (0, 0, 17), (0, 0, 1), (0, 1), 1)
cut(a, ["board"], (0, 0, 16), (0, 0, 1), (0, 1), 0.12)
cut(a, ["lens"], (0, 0, 18), (0, 0, 1), (0, 1), 0.2)
a.add_patch(plt.Rectangle((-11.8, -11.8), 23.6, 23.6, fill=False, ls="--", lw=0.9, color="#444"))
a.plot(0, 0, "r+", ms=16)
a.set_title("FROM ABOVE: the covered base, standoffs and pins, the board in pale blue")
dim(a, (-10.45, 17.5), (10.45, 17.5), "posts 20.9"); dim(a, (-13, -15), (13, -15), "base 26"); dim(a, (-12.5, 20.5), (12.5, 20.5), "board 25")
dim(a, (16, -0.094), (16, 12.456), "12.55"); dim(a, (-16, -9.46), (-16, 14.4), "board\n23.9"); dim(a, (-20, -11.8), (-20, 15), "base\n26.8")
label(a, (0, 0), "lens, over the\nmiddle LEGO hole", (0, 9)); label(a, (-4, -11.8), "dashed: the 3 × 3 cells", (0, -7.5))
label(a, (10.5, 0), "standoff Ø4,\npin Ø2", (19, -8))
a.text(0, -19, "ribbon leaves this way ↓", ha="center", color=COL["ribbon"])
a.set_xlim(-24, 26); a.set_ylim(-21, 23)

cut(b, ["mount"], (0, 0, 3.8), (0, 0, 1), (0, 1))
b.set_title("LEGO HOLES: the base cut 3.8 up, seen from above. All nine go up from below")
dim(b, (-8, 18), (0, 18), "8"); dim(b, (0, 18), (8, 18), "8")
dim(b, (16, 11.8), (16, 15), "3.2")
b.add_patch(plt.Rectangle((-11.8, -11.8), 23.6, 23.6, fill=False, ls="--", lw=0.9, color="#444"))
label(b, (12.5, 4), "margin, no holes:\n1.2 each side", (20, 4))
b.set_xlim(-24, 26); b.set_ylim(-21, 23)

cut(s1, list(COL)[:5], (0, 0, 0), (1, 0, 0), (1, 2))
s1.set_title("SECTION through the middle hole and the lens, ribbon to the left")
dim(s1, (17, 0), (17, 9.6), "9.6"); dim(s1, (17, 9.6), (17, 15.6), "6"); dim(s1, (21, 0), (21, 23.72), "23.7")
dim(s1, (-6.5, 9.6), (-6.5, 12.85), "3.2"); dim(s1, (6, 8), (6, 9.6), "1.6")
label(s1, (11, 8.8), "cover", (11, 12)); label(s1, (0, 5), "2L pin goes in 8", (0, -3)); label(s1, (-17.5, 6), "ribbon", (-23, 2))
s1.set_xlim(-28, 24); s1.set_ylim(-6, 28)

cut(s2, ["mount", "board"], (0, 12.4, 0), (0, 1, 0), (0, 2))
draw_geom(s2, section_geom(M["melted"], (0, 12.4, 0), (0, 1, 0), (0, 2)), COL["melted"], 0.3, 0.8)
s2.set_title("SECTION through the back two weld posts (red: about what the iron leaves)")
dim(s2, (-16, 9.6), (-16, 15.6), "6"); dim(s2, (-16, 15.6), (-16, 18.6), "pin 3"); dim(s2, (-10.45, 22), (10.45, 22), "20.9")
label(s2, (9.8, 17.5), "pin Ø2 in the\nboard's 2.2 hole", (2, 19)); label(s2, (9.5, 12.5), "standoff", (2, 12.5))
s2.set_xlim(-24, 24); s2.set_ylim(-6, 28)
fig.suptitle("Pi camera mount, v3 2026-12-15 (mm). Posts and pins are the old Tinkercad mount's; the board is Raspberry Pi's drawing", fontsize=15)
fig.tight_layout(rect=(0, 0, 1, 0.975))
fig.savefig(OUT / "drawing.png", dpi=85)

subprocess.run([sys.executable, str(ROOT / "tools/four_view.py"), str(OUT / "views.png"), "Pi camera mount (v3, 2026-12-15)", str(SCAD),
                "-D", 'part="print"', "--note", "One print, underside down, no supports. 3 x 3 LEGO holes from below, covered on top."], check=True)
for n in ("drawing", "views"):
    shutil.copy(OUT / f"{n}.png", ROOT / f"view/pi_camera_mount_{n}.png")
