#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["trimesh", "numpy", "matplotlib", "scipy", "networkx", "shapely", "rtree"]
# ///
"""Pictures of the Technic plate (scad/technic_plate.scad) into grippers/technic_plate/:
views.png (the standard four-view) and detail.png (a plan cut at mid-height, so the
horizontal edge holes show, and a cross-section through column 2).

    uv run tools/technic_plate_pics.py
"""
import subprocess
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import trimesh

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "grippers/technic_plate"
STL = OUT / "technic_plate_19x3.stl"
subprocess.run([sys.executable, str(ROOT / "tools/four_view.py"), str(OUT / "views.png"),
                "Technic plate 19 x 3 (draft 2026-12-13)", str(ROOT / "scad/technic_plate.scad"),
                "--note", "8 mm grid, one unit thick, Part Designer printed holes (lego.scad). "
                "Vertical holes through every cell; edge cells alternate to horizontal holes."], check=True)

m = trimesh.load(STL)
fig, (a, b) = plt.subplots(2, 1, figsize=(13, 9), gridspec_kw={"height_ratios": [1, 1]})


def draw(ax, sec, flip=False):
    for p in sec.polygons_full:
        xs, ys = p.exterior.xy
        ax.fill(xs, ys, color="#4a78b0", alpha=0.55)
        ax.plot(xs, ys, color="k", lw=0.8)
        for h in p.interiors:
            ax.fill(*h.xy, color="white")
            ax.plot(*h.xy, color="k", lw=0.6)


def dim(ax, p, q, text, off=(0, 0)):
    ax.annotate("", p, q, arrowprops=dict(arrowstyle="<->", lw=0.8))
    ax.text((p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1], text, ha="center", va="center",
            fontsize=9, bbox=dict(fc="white", ec="none", pad=1))


# Plan cut at mid-height (z = 3.8): vertical holes show as their bore, horizontal ones as slots in from the edge.
s, _ = m.section(plane_origin=[0, 0, 3.8], plane_normal=[0, 0, 1]).to_2D(to_2D=np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, -3.8], [0, 0, 0, 1]], float))
draw(a, s)
a.set_xlim(-6, 82); a.set_ylim(-9, 30); a.set_aspect("equal")
a.set_title("Plan, cut at mid-height: the -x end, columns 1-10 (horizontal holes are the slots in from the edges)")
for c in range(1, 11):
    a.text((c - 0.5) * 8, -4, str(c), ha="center", fontsize=8, color="grey")
for r in range(1, 4):
    a.text(-3.5, (r - 0.5) * 8, str(r), va="center", fontsize=8, color="grey")
dim(a, (4, 26.5), (12, 26.5), "8 pitch", (0, 1.8))

# Cross-section through column 2 (x = 12): the horizontal holes in rows 1 and 3, the vertical one in row 2.
s2, _ = m.section(plane_origin=[12, 0, 0], plane_normal=[1, 0, 0]).to_2D(
    to_2D=np.array([[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, -12], [0, 0, 0, 1]], float))
draw(b, s2)
b.set_xlim(-6, 30); b.set_ylim(-3, 11); b.set_aspect("equal")
b.set_title("Section through column 2 (looking along +x): rows 1 and 3 horizontal, row 2 vertical")
dim(b, (26, 0), (26, 7.6), "7.6", (2, 0))
dim(b, (0.2, 9.3), (23.8, 9.3), "23.6", (0, 1))
fig.suptitle("Technic plate 19 x 3: holes (draft 2026-12-13)")
fig.tight_layout()
fig.savefig(OUT / "detail.png", dpi=110)
print(OUT / "detail.png")
