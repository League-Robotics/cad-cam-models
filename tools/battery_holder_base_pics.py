#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["trimesh", "numpy", "matplotlib", "scipy", "networkx", "shapely", "manifold3d", "rtree"]
# ///
"""Pictures of the 4 x 18650 holder's LEGO base (scad/battery_holder_base.scad) into grippers/battery_holder_base/,
copied to view/: views.png (the standard four-view) and drawing.png (labelled plans and sections).
Also checks the mesh, and that nothing on the base overlaps the holder, its tabs or the wires.

    bash tools/make_parts.sh battery_holder_base && uv run tools/battery_holder_base_pics.py
"""
import shutil, subprocess, sys, tempfile
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import trimesh

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from drawing import dim, draw_geom, label, section_geom, silhouette  # noqa: E402

SCAD = ROOT / "scad/battery_holder_base.scad"
OUT = ROOT / "grippers/battery_holder_base"
OUT.mkdir(exist_ok=True)
EXE = shutil.which("openscad") or "/Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD"
COL = {"base": "#d9b52f", "holder": "#3a3d42", "tabs": "#7d858d", "cells": "#3c9d6b", "links": "#3f7fd0",
       "lead_plus": "#d0352b", "lead_minus": "#111111", "tie": "#9b6bc4", "rivets": "#c8553d"}

with tempfile.TemporaryDirectory() as tmp:
    M = {}
    for c in COL:
        f = Path(tmp) / f"{c}.stl"
        subprocess.run([EXE, "--backend=manifold", "--export-format=binstl", "-o", f, "-D", 'part="assembly"', "-D", f'show="{c}"', SCAD],
                       check=True, capture_output=True)
        M[c] = trimesh.load(f)
    f = Path(tmp) / "print.stl"
    subprocess.run([EXE, "--backend=manifold", "--export-format=binstl", "-o", f, "-D", 'part="print"', SCAD], check=True, capture_output=True)
    M["print"] = trimesh.load(f)
COL["print"] = COL["base"]
m = M["print"]
print("print:", m.extents.round(2), "watertight", m.is_watertight, "bodies", m.body_count, f"{m.volume * 1.24e-3:.1f} g solid PLA")
assert m.is_watertight and m.body_count == 1
wires = ("links", "lead_plus", "lead_minus")
for a, b in [("print", "holder"), ("rivets", "cells")] + [("base", x) for x in ("holder", "tabs", "tie", *wires)] + [("holder", w) for w in wires] + [("links", "lead_plus"), ("links", "lead_minus"), ("lead_plus", "lead_minus")]:
    v = trimesh.boolean.intersection([M[a], M[b]]).volume
    print(f"overlap {a} / {b}: {v:.4f}"); assert v < 0.01, (a, b)

fig, ax = plt.subplot_mosaic([["a"] * 3 + ["b"] * 3, ["s1"] * 3 + ["s2"] * 3, ["r1"] * 3 + ["r2"] * 3], figsize=(21, 27), height_ratios=[1.55, 0.9, 0.9])
a, b, s1, s2, r1, r2 = (ax[k] for k in ("a", "b", "s1", "s2", "r1", "r2"))


def cut(ax, names, origin, normal, axes, alpha=0.65):
    for c in names:
        draw_geom(ax, section_geom(M[c], origin, normal, axes), COL[c], alpha, 0.8)
    ax.set_aspect("equal"); ax.grid(True, lw=0.3, alpha=0.4)


def holder_box(ax):
    ax.add_patch(plt.Rectangle((-39.15, -38.4), 78.3, 76.8, fill=False, ls="--", lw=1.3, color=COL["holder"]))


X = [-28.5, -9.5, 9.5, 28.5]
cut(a, ["base"], (0, 0, 7.3), (0, 0, 1), (0, 1), 0.18)
cut(a, ["base"], (0, 0, 9), (0, 0, 1), (0, 1), 0.95)
for c in (*wires, "tie"):
    draw_geom(a, silhouette(M[c], (0, 1)), COL[c], 0.75, 0.6)
cut(a, ["tabs"], (0, 0, 9), (0, 0, 1), (0, 1), 1)
holder_box(a)
a.set_title("FROM ABOVE, holder lifted off (dashed): the wires, all in the 4 mm under it", fontsize=13)
for i, x in enumerate(X):
    a.text(x, 41.5, f"+{i + 1}", ha="center", fontsize=13, weight="bold"); a.text(x + 4.2, -33, f"−{i + 1}", ha="center", fontsize=13, weight="bold")
dim(a, (-28.5, 48), (-9.5, 48), "19"); dim(a, (-9.5, 48), (9.5, 48), "19"); dim(a, (9.5, 48), (28.5, 48), "19")
dim(a, (-46, -27.44), (-46, 27.44), "holes\n54.88"); dim(a, (-54, -36.45), (-54, 36.45), "tabs\n72.9")
dim(a, (46, -38.4), (46, 38.4), "holder\n76.8"); dim(a, (46, -47.8), (46, -38.4), "9.4"); dim(a, (55, -47.8), (55, 39.8), "base\n87.6")
dim(a, (-39.15, 54), (39.15, 54), "holder 78.3"); dim(a, (-39.8, 59), (39.8, 59), "base 79.6 (10 cells)")
label(a, (-9.5, 27.44), "rivet post Ø6,\npin Ø3, all eight", (-52, 50))
label(a, (4, -8), "link +2 to −3,\nin its own lane", (-4, 8))
label(a, (5.5, -44.6), "zip tie holds both leads", (28, -56))
a.text(0, -66, "pack − (black) and pack + (red) leave here", ha="center", fontsize=11)
a.set_xlim(-62, 64); a.set_ylim(-69, 63)

cut(b, ["base"], (0, 0, 3.8), (0, 0, 1), (0, 1))
holder_box(b)
for x in X:
    for s in (-1, 1):
        b.plot(x, s * 36.45, "x", color=COL["lead_plus"], ms=9, mew=2)
b.set_title("LEGO HOLES: the base cut through the middle, 3.8 up. Red ×: the tabs", fontsize=13)
dim(b, (-36, 44), (-28, 44), "8")
label(b, (28, -36), "no holes under these tabs", (36, -56)); label(b, (36, 28), "edge cells alternate:\nup, then in from the side", (46, 50))
label(b, (28.5, 27.44), "solid under the rivets", (2, 50)); label(b, (0, -44.6), "zip tie tunnel", (-12, -56)); label(b, (-20, -44), "the extra row", (-46, -56))
b.set_xlim(-62, 64); b.set_ylim(-69, 63)

cut(s1, ["base", "holder", "cells", "rivets"], (28.5, 0, 0), (1, 0, 0), (1, 2))
cut(s1, ["tabs"], (28.6, 0, 0), (1, 0, 0), (1, 2))
s1.set_title("SECTION along battery 4, through its two rivets and tabs (strain relief end at the left)", fontsize=13)
dim(s1, (44, 0), (44, 7.6), "7.6"); dim(s1, (44, 7.6), (44, 11.6), "4"); dim(s1, (44, 11.6), (44, 32.48), "20.88"); dim(s1, (51, 0), (51, 32.48), "32.5")
dim(s1, (-27.44, -5), (27.44, -5), "54.88"); dim(s1, (-36.45, -10), (36.45, -10), "72.9")
label(s1, (-27.44, 12.9), "melted rivet", (-14, 9.6)); label(s1, (-36.45, 9), "tab", (-46, 14))
s1.set_xlim(-54, 57); s1.set_ylim(-14, 38)

cut(s2, ["base", "lead_plus", "lead_minus", "tie"], (0, -44.6, 0), (0, 1, 0), (0, 2))
s2.set_title("SECTION across the extra row, through the strain relief (bigger scale)", fontsize=13)
dim(s2, (-14, 0), (-14, 7.6), "7.6"); dim(s2, (0, 4.4), (0, 7.6), "3.2"); dim(s2, (0, 0), (0, 1.8), "1.8")
label(s2, (-7.2, 7), "curved tunnel: the tie feeds in one side and out of the other", (0, 15.5)); label(s2, (1.3, 9), "leads", (10, 11))
s2.set_xlim(-19, 19); s2.set_ylim(-2, 17)
for r, names, title in ((r1, ["print", "holder"], "RIVET, as printed: the pin up through the holder's hole"),
                        (r2, ["base", "holder", "cells", "rivets"], "RIVET, melted into the recess: the battery clears it")):
    cut(r, names, (28.5, 0, 0), (1, 0, 0), (1, 2))
    r.set_title(title, fontsize=13); r.set_xlim(16, 39); r.set_ylim(5, 18.5)
dim(r1, (24, 7.6), (24, 11.6), "post 4"); dim(r1, (22.6, 11.6), (22.6, 13.1), "floor 1.5"); dim(r1, (30.9, 13.1), (30.9, 14.6), "1.5, to melt"); dim(r1, (24.79, 17.6), (30.09, 17.6), "recess Ø5.3, 1 deep")
dim(r1, (25.94, 15.2), (28.94, 15.2), "pin Ø3 in a 3.28 hole", off=(0, 0.8)); dim(r1, (24.44, 9.4), (30.44, 9.4), "Ø6")
label(r2, (27.44, 13), "head fills\nthe recess", (32.5, 9.5)); label(r2, (20, 15.5), "battery", (20, 17))
fig.suptitle("LEGO base for the 4 × 18650 holder, mockup v2 2026-12-15 (mm), plastic rivets. Holder sizes are Eric's calipers; tab width is a guess off the photos", fontsize=15)
fig.tight_layout(rect=(0, 0, 1, 0.975))
fig.savefig(OUT / "drawing.png", dpi=75)

subprocess.run([sys.executable, str(ROOT / "tools/four_view.py"), str(OUT / "views.png"), "LEGO base for the 4 x 18650 holder (mockup v2, 2026-12-15)", str(SCAD),
                "-D", 'part="print"', "--note", "One print, underside down, no supports. 10 x 11 cells; the front row is the strain relief."], check=True)
for n in ("drawing", "views"):
    shutil.copy(OUT / f"{n}.png", ROOT / f"view/battery_holder_base_{n}.png")
