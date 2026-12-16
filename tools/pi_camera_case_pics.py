#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["trimesh", "numpy", "matplotlib", "scipy", "networkx", "shapely", "manifold3d"]
# ///
"""Labelled sheet of the Pi camera case's prints and a section through it (scad/pi_camera_case.scad).

    uv run tools/pi_camera_case_pics.py     # grippers/pi_camera_case/parts.png, and a copy in view/
"""
import shutil, subprocess, sys, tempfile
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import shapely
import trimesh

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from drawing import dim, draw_geom, label, section_geom  # noqa: E402

SCAD = ROOT / "scad/pi_camera_case.scad"
EXE = shutil.which("openscad") or "/Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD"
COL = {"case": "#4a7fb5", "lid_large": "#d9b52f", "lid_small": "#e88b47", "mount": "#c8553d", "key": "#57a773",
       "keys": "#57a773", "pi_board": "#1f7a3a", "pi_parts": "#8d949b", "heat_sink": "#333a40", "camera_large": "#27456e",
       "lens_large": "#59636e", "ribbon_large": "#b79a5a", "insert_14": "#a27c22"}


def mesh(tmp, *defs):
    out = Path(tmp) / "m.stl"
    subprocess.run([EXE, "--backend=manifold", "--export-format=binstl", "-o", out, *[x for d in defs for x in ("-D", d)], SCAD],
                   check=True, capture_output=True)
    return trimesh.load(out)


with tempfile.TemporaryDirectory() as tmp:
    prints = {p: mesh(tmp, f'part="{p}"') for p in ("case", "lid_large", "lid_small", "mount", "key")}
    asm = {c: mesh(tmp, 'part="assembly"', f'show="{c}"') for c in
           ("case", "lid_large", "mount", "keys", "insert_14", "pi_board", "pi_parts", "heat_sink", "camera_large", "lens_large", "ribbon_large")}

fig = plt.figure(figsize=(19, 29))
gs = fig.add_gridspec(4, 2, height_ratios=(1, 1, 1, 1))
a_case, a_sec, a_big, a_small, a_mount, a_key, a_lens, a_riv = (fig.add_subplot(gs[i // 2, i % 2]) for i in range(8))


def plan(ax, m, z, name, floor=None):
    if floor is not None:
        draw_geom(ax, section_geom(m, (0, 0, floor), (0, 0, 1), (0, 1)), COL[name], 0.18, 0.7)
    draw_geom(ax, section_geom(m, (0, 0, z), (0, 0, 1), (0, 1)), COL[name], 0.65)
    ax.set_aspect("equal"); ax.grid(True, lw=0.3, alpha=0.4)


plan(a_case, prints["case"], 9.5, "case", 1.5)
a_case.set_title("CASE, from the open side. Dark: cut 9.5 up, through the rivet pins. Light: the back wall")
dim(a_case, (-5.2, 70), (88, 70), "93.2"); dim(a_case, (100, -4), (100, 60), "64\n(72.2 over\nthe ears)")
label(a_case, (31.5, 20), "alignment slots, right through\nthe back, 4.3 × 10.3", (42, 36))
label(a_case, (53.5, 20), "alignment slots, right through\nthe back, 4.3 × 10.3", (42, 36))
label(a_case, (84, -4.1), "M3 insert, Ø4.4 × 12 deep,\nat all four ears", (78, -19))
label(a_case, (3.5, 3.5), "Pi's rivets, 58 × 49", (14, 10))
label(a_case, (32, -3), "USB-C, HDMI, audio windows", (30, -14))
label(a_case, (87, 30), "open for USB\nand Ethernet", (74, 30))
label(a_case, (-3, 28), "open at the\nSD card", (12, 28))
a_case.set_xlim(-16, 112); a_case.set_ylim(-26, 76)

for c, m in asm.items():
    draw_geom(a_sec, section_geom(m, (0, 32.5 if c == "heat_sink" else 20.1, 0), (0, 1, 0), (0, 2)), COL[c], 0.6, 0.8)
a_sec.set_aspect("equal"); a_sec.grid(True, lw=0.3, alpha=0.4)
a_sec.set_title("SECTION along the lens and the 1/4-20 (heat sink drawn in from behind)")
a_sec.axvline(42.5, color="#c22", lw=0.8, ls="-.")
label(a_sec, (42.5, -10), "1/4-20 insert, Ø7.4 hole\nthrough the 12 mount", (78, -16))
label(a_sec, (31.5, -2), "key", (14, -9))
label(a_sec, (24, 14), "heat sink, 8 tall", (-16, 1))
label(a_sec, (10, 22), "ribbon: up from the Pi,\nover the sink, loops here", (-16, 44))
label(a_sec, (58, 26), "camera board\nunder the lid", (72, 47))
label(a_sec, (62, 7.7), "Pi, underside\nto the back", (103, 8))
dim(a_sec, (95, 0), (95, 34.9), "34.9"); dim(a_sec, (95, -12), (95, 0), "12"); dim(a_sec, (19.5, 18.8), (19.5, 22.4), "3.6")
a_sec.set_xlim(-38, 116); a_sec.set_ylim(-24, 56)

for ax, n, t, zp in ((a_big, "lid_large", "LARGE LID: 38 × 38 boards (IMX296)", 5), (a_small, "lid_small", "SMALL LID: 25 × 24 Pi camera modules", 4)):
    plan(ax, prints[n], zp, n, 1.5)
    ax.set_title(t + ", inside face, as it prints. Dark: rivets, tab")
    ax.set_xlim(-16, 112); ax.set_ylim(-26, 76)
    ax.plot(42.5, 36, "r+", ms=12)
    label(ax, (84, -4.1), "M3 clearance, Ø3.4", (72, -17)); label(ax, (86.5, 14), "tab above\nthe USB sockets", (71, 8))
dim(a_big, (25.5, 57), (59.5, 57), "34")
label(a_big, (36, 31), "lens holder, Ø15", (10, 36))
dim(a_small, (42.46, 52), (54.9, 52), "12.4"); dim(a_small, (62, 25.5), (62, 46.5), "21")
label(a_small, (38, 34), "camera body,\n12 square", (14, 36))

plan(a_mount, prints["mount"], 11, "mount"); a_mount.set_title("MOUNT, the glue face (prints this side up)")
dim(a_mount, (-17, -19), (17, -19), "34"); dim(a_mount, (21, -15), (21, 15), "30")
label(a_mount, (0, 0), "Ø7.4 for the 1/4-20\ninsert, right through", (0, 20)); label(a_mount, (-11, 0), "pockets for the keys,\nflat bottom, 3.2 deep", (-24, -10))
a_mount.set_xlim(-34, 34); a_mount.set_ylim(-23, 25)
plan(a_key, prints["key"], 2, "key"); a_key.set_title("KEY, as it prints (make two): from above, and from the side")
side = prints["key"].copy().apply_translation((14, 0, -2.9))
draw_geom(a_key, section_geom(side, (14, 0, 0), (0, 1, 0), (0, 2)), COL["key"], 0.65)
dim(a_key, (-2, 6.5), (2, 6.5), "4"); dim(a_key, (-4, -5), (-4, 5), "10"); dim(a_key, (18, -2.9), (18, 2.9), "5.8")
label(a_key, (14, 1.6), "2.8 in the case's slot", (14, 6.5)); label(a_key, (14, -1.5), "3 in the mount", (14, -6.5))
a_key.set_xlim(-14, 28); a_key.set_ylim(-10, 10)

# the lens holder in the large lid, close up; heights from the camera board's front face
Z = asm["camera_large"].bounds[0][2] + 2.5 + 1.6
for c in ("lid_large", "camera_large", "lens_large"):
    draw_geom(a_lens, section_geom(asm[c].copy().apply_translation((-42.5, 0, -Z)), (0, 20.1, 0), (0, 1, 0), (0, 2)), COL[c], 0.6)
a_lens.set_aspect("equal"); a_lens.grid(True, lw=0.3, alpha=0.4)
a_lens.set_title("LENS HOLDER IN THE LARGE LID, heights above the circuit board. Bold: Eric's numbers")
dim(a_lens, (-12, 0), (-12, 4.9), "4.9"); dim(a_lens, (-21, 0), (-21, 8.9), "8.9"); dim(a_lens, (-7.015, 11), (7.015, 11), "Ø14.03")
for x0, x1, y in ((-12.5, -8.5, 4.9), (-21.5, -7.0, 8.9)):
    a_lens.plot([x0, x1], [y, y], color="#222", lw=0.7)
dim(a_lens, (16, 5.4), (16, 8.4), "lid 3"); dim(a_lens, (12, 0), (12, 5.4), "5.4")
label(a_lens, (7.3, 7), "hole Ø15,\n0.5 a side", (23, 11.5)); label(a_lens, (7, 8.7), "holder 0.5 past\nthe lid's face", (14, 13.5))
label(a_lens, (-8, 5.15), "square part 0.5\nunder the lid", (-28, 2)); label(a_lens, (2, 15), "lens (a stand-in) screws\nin from outside", (20, 18))
a_lens.set_xlim(-36, 34); a_lens.set_ylim(-6, 24)
for tx in a_lens.texts:
    if tx.get_text() in ("4.9", "8.9", "Ø14.03"): tx.set_fontweight("bold"); tx.set_fontsize(13)

# the Pi's rivet, cut through the hole at (3.5, 3.5); the camera's beside it, turned the way it prints
for c in ("case", "pi_board"):
    g = section_geom(asm[c].copy().apply_translation((-3.5, 0, -3)), (0, 3.5, 0), (0, 1, 0), (0, 2))
    draw_geom(a_riv, g.intersection(shapely.box(-6.5, -3, 8, 12)), COL[c], 0.6)
cam = prints["lid_large"].copy().apply_translation((-25.5 + 24, 0, -3))
draw_geom(a_riv, section_geom(cam, (0, 19, 0), (0, 1, 0), (0, 2)).intersection(shapely.box(16, -3, 31, 12)), COL["lid_large"], 0.6)
brd = shapely.box(20, 5.4, 31, 7.0).difference(shapely.box(24 - 0.975, 5, 24 + 0.975, 8))
draw_geom(a_riv, brd, COL["camera_large"], 0.6)
for x, z in ((0, 5.4), (24, 7.0)):
    th = np.linspace(0, np.pi, 40)
    a_riv.plot(x + 2.4 * np.cos(th), z + 1.2 * np.sin(th), color="#c22", lw=1.4, ls="--")
dim(a_riv, (-4.8, 0), (-4.8, 4), "4"); dim(a_riv, (5, 4), (5, 8), "4"); dim(a_riv, (19, 0), (19, 5.4), "5.4"); dim(a_riv, (28.5, 5.4), (28.5, 9.4), "4")
label(a_riv, (0.6, 7.2), "pin Ø2.4 in the\nPi's 2.7 hole", (1, 11.2)); label(a_riv, (1.5, 2), "support Ø6", (9.5, 1.5))
label(a_riv, (24.6, 8.6), "pin Ø1.85 in the\ncamera's 1.95 hole", (25, 12.2)); label(a_riv, (22.6, 2), "post Ø5", (13, -2)); label(a_riv, (-2.2, 6), "melted, about", (-7.5, 9))
a_riv.set_title("RIVETS before melting: the Pi's in the case (left), the camera's in the large lid (right)")
a_riv.set_aspect("equal"); a_riv.grid(True, lw=0.3, alpha=0.4); a_riv.set_xlim(-12, 33); a_riv.set_ylim(-5, 14.5)
fig.suptitle("Pi camera case, v6, 2026-12-13 (mm)", fontsize=17)
fig.tight_layout(rect=(0, 0, 1, 0.975))
out = ROOT / "grippers/pi_camera_case/parts.png"
out.parent.mkdir(exist_ok=True)
fig.savefig(out, dpi=85)
shutil.copy(out, ROOT / "view/pi_camera_case_parts.png")
print(out)
