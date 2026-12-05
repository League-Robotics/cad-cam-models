# /// script
# dependencies = ["trimesh", "numpy", "shapely", "networkx", "scipy", "rtree", "matplotlib", "pillow"]
# ///
"""Drawings of the display bulb holder (scad/bulb_holder.scad).

    uv run tools/bulb_holder_pics.py

Writes grippers/bulb_holder/views.png and the same picture as
view/bulb_holder.png: a cut up the axis, the cap on the flange from above, the
assembly and the three prints. Sizes are read from the scad files (their
top-level numbers and echo() lines); the cuts are taken from the meshes.
The lamp's measured sizes are black, our picks blue, guesses red.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import trimesh
from matplotlib.patches import Circle
from PIL import Image
from shapely.geometry import Point

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bulb_pics import cut, dim, note, patch, vdim    # the same drawing helpers as the lamp's sheet

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCAD = os.path.join(ROOT, "scad", "bulb_holder.scad")
OPENSCAD = shutil.which("openscad") or "/Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD"
MEAS, GUESS, PICK, GREEN = "#111111", "#c62828", "#1558b0", "#2e7d32"
# name: (scad -D settings, fill, edge, alpha)
SOLIDS = {
    "body": ('part="body"', "#e8c547", "#6b5a12", 1.0),
    "inner": ('part="inner"', "#f29a00", "#7a4d00", 1.0),
    "cap": ('part="cap"', "#4a7fd0", "#0d3c7a", 1.0),
    "lamp_base": ('show="lamp_base"', "#b08d3c", "#5c4716", 1.0),
    "lamp_flange": ('show="lamp_flange"', "#e0b64a", "#6b5a12", 1.0),
    "lamp_inside": ('show="lamp_inside"', "#8a8f96", "#555555", 1.0),
    "lamp_glass": ('show="lamp_glass"', "#cfe8f0", "#3b7f96", 0.8),
    "lamp_coating": ('show="lamp_coating"', "#1c1c1e", "#000000", 1.0),
}


def scad(out, *defs, extra=()):
    cmd = [OPENSCAD, "--backend=manifold", "-o", out]
    for d in defs:
        cmd += ["-D", d]
    r = subprocess.run(cmd + list(extra) + [SCAD], capture_output=True, text=True)
    return r.stderr + r.stdout


def numbers(log):
    v = {}
    for f in ("bulb.scad", "bulb_holder.scad"):
        for m in re.finditer(r"^(\w+)\s*=\s*(-?[\d.]+)\s*;", open(os.path.join(ROOT, "scad", f)).read(), re.M):
            v[m.group(1)] = float(m.group(2))
    for m in re.finditer(r"(\w+) = (-?[\d.]+)", log):
        v[m.group(1)] = float(m.group(2))
    return v


def main():
    t = tempfile.mkdtemp()
    log = ""
    for name, (d, *_ ) in SOLIDS.items():
        log = scad(os.path.join(t, name + ".stl"), *(d.split(";")), extra=["--export-format=binstl"])
    cam = ["--imgsize=1100,1300", "--projection=p", "--colorscheme=Tomorrow", "--viewall", "--autocenter"]
    scad(os.path.join(t, "iso.png"), 'part="assembly"', extra=cam + ["--camera=0,0,70,68,0,25,0"])
    scad(os.path.join(t, "print.png"), 'part="print"', extra=cam + ["--camera=30,0,60,55,0,25,0"])
    v = numbers(log)
    mesh = {n: trimesh.load(os.path.join(t, n + ".stl")) for n in SOLIDS}
    R, seat, top, ltop = v["disc_d"] / 2, v["seat_z"], v["top_z"], v["lamp_top"]
    gr, wr, tipy = v["glass_d"] / 2, v["wide_r"], v["tip_y"]

    fig = plt.figure(figsize=(18, 12), dpi=130)
    gs = fig.add_gridspec(2, 3, width_ratios=[1.35, 1.1, 0.9], left=0.01, right=0.99, top=0.93, bottom=0.02, wspace=0.03, hspace=0.08)
    fig.suptitle("Display bulb holder, fourth draft 2026-11-30  (mm)     black = the lamp as Eric measured it     "
                 "blue = our pick     red = still a guess", fontsize=12, x=0.01, ha="left")

    # ---- cut up the axis, through the flange's two ends and the tab (the plane x = 0) ----
    ax = fig.add_subplot(gs[:, 0])
    for n, (_, fc, ec, al) in SOLIDS.items():
        patch(ax, cut(mesh[n], 0, 0.0, [1, 2]), fc, ec, al)
    ax.plot([0, 0], [-4, top + 6], color="#888", lw=0.6, ls=(0, (8, 3, 2, 3)))
    ax.axhline(0, color="#444", lw=1)
    ax.plot([R, v["bar_ro"]], [0, v["knee_z"]], color=GREEN, lw=0.9, ls="--")
    ax.text(49, 96, "a flat floor touches\nonly disc and cage", color=GREEN, fontsize=7.5, ha="left")
    dim(ax, (-R, -11), (R, -11), f"disc Ø{v['disc_d']:g}", PICK)
    dim(ax, (-v["plug_r"], -5), (v["plug_r"], -5), f"hole Ø{2 * (v['plug_r'] + v['fit']):g}", PICK)
    dim(ax, (-gr, 84), (gr, 84), f"glass Ø{v['glass_d']:g}", MEAS)
    dim(ax, (gr, 100), (v["bar_ri"], 100), f"{v['side_gap']:g}", PICK, off=(9, 5))
    vdim(ax, -R - 8, seat - v["flange_drop"], ltop, f"lamp {v['total_len']:g}", MEAS)
    vdim(ax, R + 40, 0, top, f"overall {top:.1f}", PICK)
    vdim(ax, R - 8, 0, v["boss_top"], f"boss {v['boss_top']:g}", PICK)
    vdim(ax, -R + 6, 0, seat, f"flange seat {seat:g}", PICK)
    for txt, xy, xt, c in (
            (f"flange cap (blue), {v['cap_t']:g} thick: slips over the glass,\nbolts down on the flange's rim", (-22, v["cap_z0"] + 1.5), (-72, 60), PICK),
            (f"inner base (orange): bore Ø{v['bore_d']:g} for the Ø{v['base_d']:g} base,\nflange recess {v['flange_t'] - v['squeeze']:.1f} deep ({v['squeeze']:g} less than the flange)", (-24, 12), (-72, -19), PICK),
            ("45° cone: the cap's chamfer\nseats on it; prints unsupported", (v["plug_r"] - 3, v["cap_top"] + 2.5), (40, 62), PICK),
            (f"tab, {v['tab_h']:g} long, up through the\ncap's slot and the opening", (tipy - 0.5, seat + 12), (40, 74), MEAS),
            (f"{v['top_gap']:g} clear over the dome:\nthe cage touches nothing", (14.5, ltop - 4), (36, ltop + 5), PICK),
            (f"bars lean in at {v['lean']:g}° from level\n({90 - v['lean']:g}° overhang; 45° printed rough),\njoined by pointed arches {v['arch_h']:g} high:\nno layer starts in mid-air (steepest\noverhang {v['arch_overhang']:.0f}°). Open ring Ø{2 * v['top_in_r']:.0f}\nat the top, not a point",
             (v["bar_ro"] - 6, v["knee_z"] + 12), (36, 112), PICK),
            ("disc, boss and cage: one print", (v["boss_r"] - 1, 30), (40, 30), PICK),
            (f"3 x M3 x {v['screw_len']:g} from underneath, through inner base\nand cap into inserts in the boss (not in this cut)", (v["screw_r"] - 6, 3), (-2, -19), PICK),
            (f"bar {v['bar_w']:g} x {v['bar_t']:g}, {v['bar_n']:g} of them", (v["bar_ri"] + 2.5, 90), (40, 88), PICK)):
        note(ax, txt, xy, xt, c)
    ax.set_title("Cut up the axis, through two bars, both ends of the flange and the tab", fontsize=9.5)
    ax.set_xlim(-R - 20, R + 50); ax.set_ylim(-26, top + 14); ax.set_aspect("equal"); ax.axis("off")

    # ---- the cap on the flange, from above ----
    ax = fig.add_subplot(gs[0, 1])
    zc = v["cap_z0"] + v["cap_t"] / 3
    ax.add_patch(Circle((0, 0), v["plug_r"], fc="#f29a00", ec="#7a4d00"))                       # inner base
    ax.add_patch(Circle((0, 0), v["rec_r"], fc="#ffd9a0", ec="#7a4d00", lw=0.8))                 # its recess
    flange = cut(mesh["lamp_flange"], 2, seat + v["flange_t"] / 2, [0, 1])
    patch(ax, flange, "#e0b64a", "#6b5a12")
    patch(ax, cut(mesh["lamp_base"], 2, seat + v["flange_t"] + 1, [0, 1]), "#b08d3c", "#5c4716")
    capcut = cut(mesh["cap"], 2, zc, [0, 1])
    patch(ax, capcut, "#4a7fd0", "#0d3c7a", 0.55)
    held = flange.intersection(capcut)
    patch(ax, held, "#c62828", "#7a0000", 0.85)
    ax.add_patch(Circle((0, 0), gr, fc="none", ec="#3b7f96", lw=1, ls="--"))
    dim(ax, (-v["cap_hole_d"] / 2, -29), (v["cap_hole_d"] / 2, -29), f"cap hole Ø{v['cap_hole_d']:g}", PICK,
        ext=[((-v["cap_hole_d"] / 2, 0), (-v["cap_hole_d"] / 2, -29)), ((v["cap_hole_d"] / 2, 0), (v["cap_hole_d"] / 2, -29))])
    sw = v["tab_w"] + 2 * v["slot_clear"]
    dim(ax, (-sw / 2, 27), (sw / 2, 27), f"slot {sw:.1f}", PICK, ext=[((-sw / 2, 22), (-sw / 2, 27)), ((sw / 2, 22), (sw / 2, 27))])
    note(ax, f"red: flange held under the cap,\n{held.area:.0f} mm² in three places", (-9, -21.5), (-58, -24), GUESS)
    note(ax, f"glass Ø{v['glass_d']:g} (dashed): the cap\nhas to pass over it", (gr * 0.72, gr * 0.7), (36, 20), MEAS)
    note(ax, f"tab {v['tab_w']:g} wide\nin the slot", (0, tipy - 0.5), (-58, 30), MEAS)
    note(ax, f"flange recess Ø{2 * v['rec_r']:g}\nin the inner base", (v["rec_r"] * 0.9, -v["rec_r"] * 0.42), (36, -14), PICK)
    note(ax, f"M3 on R{v['screw_r']:g}", (v["screw_r"], 0), (36, 6), PICK)
    ax.set_title("The cap (blue, see-through) on the flange, from above; tab at the top", fontsize=9.5)
    ax.set_xlim(-62, 70); ax.set_ylim(-40, 40); ax.set_aspect("equal"); ax.axis("off")

    for cell, f, title in ((gs[:, 2], "iso.png", "Assembled"), (gs[1, 1], "print.png", "The three prints, as they lie on the bed")):
        ax = fig.add_subplot(cell)
        ax.imshow(Image.open(os.path.join(t, f))); ax.set_title(title, fontsize=9.5); ax.axis("off")

    out = os.path.join(ROOT, "grippers", "bulb_holder")
    os.makedirs(out, exist_ok=True)
    fig.savefig(os.path.join(out, "views.png"))
    os.makedirs(os.path.join(ROOT, "view"), exist_ok=True)
    shutil.copy(os.path.join(out, "views.png"), os.path.join(ROOT, "view", "bulb_holder.png"))
    print(f"held area {held.area:.0f} mm2; wrote grippers/bulb_holder/views.png and view/bulb_holder.png")


if __name__ == "__main__":
    main()
