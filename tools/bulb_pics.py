# /// script
# dependencies = ["trimesh", "numpy", "shapely", "networkx", "scipy", "rtree", "matplotlib", "pillow"]
# ///
"""Drawings of the display lamp model (scad/bulb.scad).

    uv run tools/bulb_pics.py

Writes view/bulb_views.png (and a copy in grippers/bulb_holder/bulb_views.png):
the four-view (iso, front, side, top) and two cuts, A-A up the axis through the
tab and B-B through the flange, with the critical sizes. Measured sizes are
black (M), sizes read off the photos are red and numbered (G1, G2, ...) as in
the scad file, so a caliper reading can be given back by its number.
"""
import os
import re
import shutil
import subprocess
import tempfile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import trimesh
from matplotlib.patches import PathPatch
from matplotlib.path import Path
from PIL import Image
from shapely.geometry import LineString, Point
from shapely.ops import polygonize, unary_union

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCAD = os.path.join(ROOT, "scad", "bulb.scad")
OPENSCAD = shutil.which("openscad") or "/Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD"
MEAS, GUESS, NOTE = "#111111", "#c62828", "#1558b0"
PARTS = [("base", "#b08d3c", "#5c4716", 1.0), ("flange", "#e0b64a", "#6b5a12", 1.0), ("inside", "#8a8f96", "#555", 1.0),
         ("glass", "#cfe8f0", "#3b7f96", 0.45), ("coating", "#1c1c1e", "#000", 0.9)]


def scad(out, *defs, extra=()):
    cmd = [OPENSCAD, "--backend=manifold", "-o", out]
    for d in defs:
        cmd += ["-D", d]
    r = subprocess.run(cmd + list(extra) + [SCAD], capture_output=True, text=True)
    return r.stderr + r.stdout


def numbers(log):
    v = {}
    for m in re.finditer(r"^(\w+)\s*=\s*(-?[\d.]+)\s*;", open(SCAD).read(), re.M):
        v[m.group(1)] = float(m.group(2))
    for m in re.finditer(r"(\w+) = (-?[\d.]+)", log):
        v[m.group(1)] = float(m.group(2))
    return v


def patch(ax, geom, fc, ec, alpha=1.0, lw=0.8, hatch=None):
    """Draw a shapely (multi)polygon with its holes."""
    for g in getattr(geom, "geoms", [geom]):
        if g.is_empty or g.geom_type != "Polygon":
            continue
        verts, codes = [], []
        for ring in [g.exterior] + list(g.interiors):
            c = np.array(ring.coords)
            verts += list(c)
            codes += [Path.MOVETO] + [Path.LINETO] * (len(c) - 2) + [Path.CLOSEPOLY]
        ax.add_patch(PathPatch(Path(verts, codes), fc=fc, ec=ec, alpha=alpha, lw=lw, hatch=hatch))


def shadow(mesh, axes):
    """The mesh's outline seen along the axis not in `axes` (a shapely polygon in those two axes)."""
    tri = mesh.vertices[mesh.faces][:, :, axes]
    e1, e2 = tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]
    area = np.abs(e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0])
    from shapely.geometry import Polygon
    return unary_union([Polygon(t).buffer(1e-4) for t in tri[area > 1e-9]]).buffer(-1e-4)


def cut(mesh, axis, at, axes):
    """The solid cut by the plane axis = at, as a shapely polygon in `axes`."""
    n = np.zeros(3); n[axis] = 1
    o = np.zeros(3); o[axis] = at
    segs = trimesh.intersections.mesh_plane(mesh, plane_normal=n, plane_origin=o)
    if len(segs) == 0:
        return Point(0, 0).buffer(0)
    lines = unary_union([LineString(np.round(s[:, axes], 4)) for s in segs])
    keep = []
    for poly in polygonize(lines):
        p = poly.representative_point()
        q = np.zeros(3); q[axes[0]], q[axes[1]], q[axis] = p.x, p.y, at
        if mesh.contains([q])[0]:
            keep.append(poly)
    return unary_union(keep) if keep else Point(0, 0).buffer(0)


def dim(ax, p0, p1, text, colour, off=(0, 0), rot=0, ext=None):
    ax.annotate("", p0, p1, arrowprops=dict(arrowstyle="<->", color=colour, lw=0.9, shrinkA=0, shrinkB=0))
    for a, b in ext or []:
        ax.plot([a[0], b[0]], [a[1], b[1]], color=colour, lw=0.5)
    mid = ((p0[0] + p1[0]) / 2 + off[0], (p0[1] + p1[1]) / 2 + off[1])
    ax.text(*mid, text, color=colour, fontsize=7.5, ha="center", va="center", rotation=rot,
            bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.9))


def vdim(ax, x, z0, z1, text, colour, frm=None):
    """Vertical dimension at x between heights z0 and z1, extension lines from x = frm."""
    ext = [((frm, z0), (x, z0)), ((frm, z1), (x, z1))] if frm is not None else None
    dim(ax, (x, z0), (x, z1), text, colour, rot=90, ext=ext)


def note(ax, text, xy, xt, colour, ha="left"):
    ax.annotate(text, xy, xt, color=colour, fontsize=7.5, ha=ha, va="center",
                arrowprops=dict(arrowstyle="-", color=colour, lw=0.7))


def main():
    t = tempfile.mkdtemp()
    log = ""
    for name, *_ in PARTS:
        log = scad(os.path.join(t, name + ".stl"), f'show="{name}"', extra=["--export-format=binstl"])
    scad(os.path.join(t, "iso.png"), extra=["--imgsize=900,1300", "--projection=p", "--colorscheme=Tomorrow",
                                            "--viewall", "--autocenter", "--camera=0,0,50,62,0,205,0"])
    v = numbers(log)
    mesh = {n: trimesh.load(os.path.join(t, n + ".stl")) for n, *_ in PARTS}
    top, drop, gr = v["glass_top"], v["flange_drop"], v["glass_d"] / 2
    tipy, wr = v["tip_y"], v["wide_r"]

    fig = plt.figure(figsize=(18, 12.5), dpi=130)
    gs = fig.add_gridspec(2, 4, width_ratios=[0.8, 1, 1, 1], left=0.01, right=0.99, top=0.93, bottom=0.02, wspace=0.03, hspace=0.1)
    fig.suptitle("Display lamp model, 2026-11-30  (mm)     black M = Eric's caliper measurement     "
                 "red G = read off the photos, to be checked     blue = notes", fontsize=12, x=0.01, ha="left")

    def frame(ax, title, xl, yl):
        ax.set_title(title, fontsize=9.5); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.axis("off")

    def elevation(ax, axes):
        for n, fc, ec, al in PARTS:
            if n != "inside":
                patch(ax, shadow(mesh[n], axes), fc, ec, al)
        ax.plot([0, 0], [-drop - 6, top + 6], color="#888", lw=0.6, ls=(0, (8, 3, 2, 3)))

    # ---- iso ----
    ax = fig.add_subplot(gs[0, 0])
    ax.imshow(Image.open(os.path.join(t, "iso.png"))); ax.set_title("Iso (the flange's narrow end and tab towards the back right)", fontsize=9.5); ax.axis("off")

    # ---- front: looking along +Y, from the wide fin's side ----
    ax = fig.add_subplot(gs[0, 1])
    elevation(ax, [0, 2])
    dim(ax, (-gr, 60), (gr, 60), f"M  glass Ø{v['glass_d']:g}", MEAS)
    dim(ax, (-v["base_d"] / 2, -10), (v["base_d"] / 2, -10), f"M  Ø{v['base_d']:g}", MEAS)
    vdim(ax, -34, -drop, top, f"M  overall {v['total_len']:g}", MEAS, frm=0)
    dim(ax, (-v["collar_d"] / 2, 9), (v["collar_d"] / 2, 9), f"M  collar Ø{v['collar_d']:g}", MEAS,
        ext=[((-v["collar_d"] / 2, 5), (-v["collar_d"] / 2, 9)), ((v["collar_d"] / 2, 5), (v["collar_d"] / 2, 9))])
    vdim(ax, 31, top - v["coat_len"], top, f"G12  coating {v['coat_len']:g}", GUESS, frm=gr)
    dim(ax, (-v["contact_d"] / 2, -drop - 4), (v["contact_d"] / 2, -drop - 4), f"M  Ø{v['contact_d']:g}", MEAS, off=(0, -4))
    frame(ax, "Front (from the flange's wide end)", (-44, 44), (-drop - 14, top + 8))

    # ---- side: looking along -X; +Y (the tab) to the right ----
    ax = fig.add_subplot(gs[0, 2])
    elevation(ax, [1, 2])
    vdim(ax, 31, 0, v["tab_h"], f"M  tab {v['tab_h']:g}", MEAS, frm=tipy)
    dim(ax, (0, -5), (tipy, -5), f"G4  {tipy:g}", GUESS, ext=[((tipy, 0), (tipy, -5))])
    dim(ax, (-wr, -5), (0, -5), f"G3  {wr:g}", GUESS, ext=[((-wr, 0), (-wr, -5))])
    note(ax, "narrow end of the flange,\ntab bent up", (tipy - 0.5, 8), (24, 30), NOTE)
    note(ax, "wide end of the flange", (-wr + 3, 0.5), (-42, 12), NOTE)
    note(ax, "Z = 0: the flange's\nunderside", (-16, 0), (-43, -14), NOTE)
    frame(ax, "Side (tab to the right)", (-44, 44), (-drop - 14, top + 8))

    # ---- top ----
    ax = fig.add_subplot(gs[0, 3])
    for n, fc, ec, al in PARTS:
        if n in ("flange", "glass", "coating"):
            patch(ax, shadow(mesh[n], [0, 1]), fc, ec, 0.9 if n == "flange" else 0.55)
    ax.plot([-30, 30], [0, 0], color="#888", lw=0.5, ls=(0, (8, 3, 2, 3))); ax.plot([0, 0], [-30, 30], color="#888", lw=0.5, ls=(0, (8, 3, 2, 3)))
    dim(ax, (-gr, 27), (gr, 27), f"M  glass Ø{v['glass_d']:g}", MEAS, ext=[((-gr, 0), (-gr, 27)), ((gr, 0), (gr, 27))])
    note(ax, "the flange shows past the glass\nonly at its two ends", (8, -21), (14, -32), NOTE)
    ax.text(-30, 33, "A", fontsize=11, weight="bold"); ax.text(-30, -37, "A", fontsize=11, weight="bold")
    ax.plot([-27, -27], [-34, 34], color="#000", lw=1.2, ls=(0, (10, 3, 2, 3)))
    ax.annotate("", (-22, 34), (-27, 34), arrowprops=dict(arrowstyle="-|>", color="#000")); ax.annotate("", (-22, -34), (-27, -34), arrowprops=dict(arrowstyle="-|>", color="#000"))
    ax.text(-26.5, 0, "cut A-A is on the centre line (x = 0)", fontsize=7, rotation=90, va="center", ha="right", color="#333")
    frame(ax, "Top (tab towards the top of the page)", (-44, 44), (-42, 42))

    # ---- A-A: cut on x = 0, up the axis and through the tab ----
    ax = fig.add_subplot(gs[1, 0:2])
    for n, fc, ec, al in PARTS:
        patch(ax, cut(mesh[n], 0, 0.0, [1, 2]), fc, ec, 1.0 if n != "glass" else 0.8, hatch="////" if n in ("base", "flange") else None)
    ax.plot([0, 0], [-drop - 6, 60], color="#888", lw=0.6, ls=(0, (8, 3, 2, 3)))
    zmax = 48
    vdim(ax, -34, -drop, 0, f"M  {drop:g}", MEAS, frm=0)
    note(ax, f"M  flange sheet {v['flange_t']:g} thick", (-wr + 1, v["flange_t"] / 2), (-70, -8), MEAS)
    vdim(ax, 27, 0, v["tab_h"], f"M  {v['tab_h']:g}", MEAS, frm=tipy)
    vdim(ax, -27, 0, v["collar_h"], f"G8  {v['collar_h']:g}", GUESS, frm=-v["collar_d"] / 2)
    vdim(ax, -40, v["collar_h"], v["collar_h"] + v["neck_h"], f"G11  {v['neck_h']:g}", GUESS, frm=-gr)
    dim(ax, (-v["collar_d"] / 2, 2.6), (v["collar_d"] / 2, 2.6), f"M  Ø{v['collar_d']:g}", MEAS)
    dim(ax, (-v["base_d"] / 2, -9), (v["base_d"] / 2, -9), f"M  Ø{v['base_d']:g}", MEAS)
    dim(ax, (-gr, 36), (gr, 36), f"M  Ø{v['glass_d']:g}", MEAS)
    dim(ax, (0, -3.5), (tipy, -3.5), f"G4  {tipy:g}", GUESS, ext=[((tipy, 0), (tipy, -3.5))])
    dim(ax, (-wr, -3.5), (0, -3.5), f"G3  {wr:g}", GUESS, ext=[((-wr, 0), (-wr, -3.5))])
    dim(ax, (-v["contact_d"] / 2, -drop - 3), (v["contact_d"] / 2, -drop - 3), f"M  Ø{v['contact_d']:g}", MEAS, off=(0, -3))
    vdim(ax, 16, -drop, -drop + v["contact_h"], f"G14  {v['contact_h']:g}", GUESS, frm=0)
    note(ax, "wide end of the flange", (-wr + 2, 1), (-58, 8), NOTE)
    note(ax, "18 is taken from the flange's UNDERSIDE\nto the tip of the terminal: right?", (-34, -12), (-76, -20), NOTE)
    note(ax, "tab", (tipy - 0.5, 9), (40, 14), NOTE)
    note(ax, "glass wall, stem and wires are for looks,\nnot dimensions", (gr - 0.5, 28), (40, 30), NOTE)
    note(ax, "is the collar a plain cylinder up to the glass?\nis the base a plain cylinder below the flange?", (v["collar_d"] / 2, 4), (40, -10), NOTE)
    frame(ax, "Cut A-A: up the axis, through both ends of the flange and the tab (the bottom 65 mm, enlarged)", (-78, 96), (-drop - 10, zmax))

    # ---- B-B: cut through the flange sheet, seen from above ----
    ax = fig.add_subplot(gs[1, 2:4])
    patch(ax, cut(mesh["flange"], 2, v["flange_t"] / 2, [0, 1]), "#e0b64a", "#6b5a12", hatch="////")
    patch(ax, cut(mesh["base"], 2, v["flange_t"] / 2, [0, 1]), "#b08d3c", "#5c4716")
    ax.add_patch(plt.Circle((0, 0), gr, fc="none", ec="#3b7f96", lw=0.9, ls="--"))
    ax.add_patch(plt.Circle((0, 0), v["collar_d"] / 2, fc="none", ec=GUESS, lw=0.9, ls=":"))
    ax.plot([-34, 34], [0, 0], color="#888", lw=0.5, ls=(0, (8, 3, 2, 3))); ax.plot([0, 0], [-30, 30], color="#888", lw=0.5, ls=(0, (8, 3, 2, 3)))
    hw = v["tip_w"] / 2
    dim(ax, (-hw, tipy + 4), (hw, tipy + 4), f"M  {v['tip_w']:g}", MEAS, ext=[((-hw, tipy), (-hw, tipy + 4)), ((hw, tipy), (hw, tipy + 4))])
    dim(ax, (-v["mid_w"] / 2, 0), (v["mid_w"] / 2, 0), f"{v['mid_w']:.1f} across here (follows)", NOTE, off=(0, -2.2))
    vdim(ax, 27, 0, tipy, f"G4  {tipy:g}", GUESS, frm=0)
    vdim(ax, 27, -wr, 0, f"G3  {wr:g}", GUESS, frm=0)
    dim(ax, (-v["tab_w"] / 2, tipy - 4.5), (v["tab_w"] / 2, tipy - 4.5), f"M  {v['tab_w']:g}", MEAS, off=(0, -2.2))
    xc, yc = v["corner_w"] / 2, v["corner_y"]
    dim(ax, (-xc, -wr - 4), (xc, -wr - 4), f"M  {v['corner_w']:g} across the corners", MEAS,
        ext=[((-xc, yc), (-xc, -wr - 4)), ((xc, yc), (xc, -wr - 4))])
    vdim(ax, 36, -wr, tipy, f"M  flange end to end {v['flange_len']:g}", MEAS, frm=0)
    note(ax, "G3 and G4: only their sum (44.9) is measured.\nThe split puts the wide end's arc on the lamp's axis", (27, -6), (44, -8), GUESS)
    note(ax, f"M  collar Ø{v['collar_d']:g} (dotted), above the flange", (v["collar_d"] / 2 * 0.7, v["collar_d"] / 2 * 0.72), (40, 14), MEAS)
    note(ax, "glass Ø38.1 (dashed)", (-gr * 0.72, -gr * 0.7), (-68, -22), MEAS)
    note(ax, "tab: bent up from the\nflange's narrow end", (-1.5, tipy - 0.5), (-68, 24), NOTE)
    note(ax, "narrow end", (-4, 15), (-68, 12), NOTE)
    note(ax, "wide end, three holes", (-9, -17), (-68, -10), NOTE)
    note(ax, f"M  holes Ø{v['hole_big_d']:g} (their places are guessed)", (-10.5, -14.5), (-76, -30), MEAS)
    note(ax, f"M  holes Ø{v['hole_small_d']:g}", (-4.5, tipy - 4.2), (-76, 4), MEAS)
    frame(ax, "Cut B-B: through the flange sheet, from above (tab at the top), enlarged", (-84, 96), (-39, 33))

    out = os.path.join(ROOT, "view", "bulb_views.png")
    fig.savefig(out)
    os.makedirs(os.path.join(ROOT, "grippers", "bulb_holder"), exist_ok=True)
    shutil.copy(out, os.path.join(ROOT, "grippers", "bulb_holder", "bulb_views.png"))
    print("wrote view/bulb_views.png and grippers/bulb_holder/bulb_views.png")


if __name__ == "__main__":
    main()
