#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["trimesh", "numpy", "scipy", "networkx", "cairosvg"]
# ///
"""A dimensioned line-drawing blueprint of a part, as SVG (and PNG).

The layout and look follow the blueprints of the Forma CAD engine
(github.com/wrong-nebula/forma, `forma draw`), which Eric liked (2026-12-05);
the code is our own. Four panels on one 1200 x 900 sheet:

    FRONT (X-Z)  | RIGHT (Y-Z)        third-angle: the right view sits right of
    -------------+-----------------   the front and shares its heights, the top
    TOP (X-Y)    | ISO + title block  view sits under it and shares its widths

The three flat views are at one scale with the overall sizes dimensioned;
edges behind the part are drawn dashed and light (hidden lines), so holes on
faces you can't see still show. The iso view draws visible edges only. The
title block gives the size, volume, genus (through-holes), the mesh's counts
and whether it is watertight.

    uv run tools/blueprint.py OUT.svg PART.stl [--title NAME] [--png]
    uv run tools/blueprint.py OUT.svg PART.scad [-D 'part="print"' ...] [--png]

How it works: per view, the mesh is rasterized into a depth buffer; the
edges worth drawing (feature edges, dihedral > --crease degrees, plus the
view's silhouette edges) are sampled along their length and each sample is
visible if nothing in the depth buffer is in front of it.
"""
import argparse
import math
import os
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

import numpy as np
import trimesh
from scipy.ndimage import minimum_filter

W, H = 1200, 900
FONT = "Menlo, Consolas, 'DejaVu Sans Mono', monospace"
INK, HIDDEN, DIM, FRAME, GRID, LABEL, BG = "#0f172a", "#94a3b8", "#2563eb", "#1e293b", "#cbd5e1", "#475569", "#f8fafc"

# name, eye direction (toward the viewer), screen-up hint, label
VIEWS = {
    "front": ((0, -1, 0), (0, 0, 1), "FRONT (X-Z)"),
    "right": ((1, 0, 0), (0, 0, 1), "RIGHT (Y-Z)"),
    "top": ((0, 0, 1), (0, 1, 0), "TOP (X-Y)"),
}


def basis(eye, up):
    """Screen right, screen up and toward-viewer unit vectors for a view from `eye`."""
    e = np.asarray(eye, float)
    e /= np.linalg.norm(e)
    r = np.cross(np.asarray(up, float), e)
    r /= np.linalg.norm(r)
    return r, np.cross(e, r), e


def project(mesh, eye, up):
    """Vertices in view coordinates: (u right, v up, d toward the viewer), mm."""
    r, u, e = basis(eye, up)
    return mesh.vertices @ np.stack([r, u, e], axis=1)


def depth_buffer(uv, d, faces, px, lo, shape, budget=4_000_000):
    """Rasterize triangles into an (h, w) buffer of the nearest depth (larger is nearer).

    uv in mm, px mm per pixel, lo the (u, v) of pixel (0, 0)'s corner. Triangles
    are batched by bounding-box size so each batch is one numpy pass.
    """
    h, w = shape
    zb = np.full(h * w, -np.inf)
    p = (uv - lo) / px                                     # pixel coords, x right, y up
    t, td = p[faces], d[faces]
    a = (t[:, 1, 0] - t[:, 0, 0]) * (t[:, 2, 1] - t[:, 0, 1]) - (t[:, 2, 0] - t[:, 0, 0]) * (t[:, 1, 1] - t[:, 0, 1])
    keep = np.abs(a) > 1e-9                                # edge-on triangles cover nothing
    t, td, a = t[keep], td[keep], a[keep]
    x0 = np.clip(np.floor(t[:, :, 0].min(1) - 0.5).astype(int), 0, w - 1)
    x1 = np.clip(np.ceil(t[:, :, 0].max(1) - 0.5).astype(int), 0, w - 1)
    y0 = np.clip(np.floor(t[:, :, 1].min(1) - 0.5).astype(int), 0, h - 1)
    y1 = np.clip(np.ceil(t[:, :, 1].max(1) - 0.5).astype(int), 0, h - 1)
    bw, bh = x1 - x0 + 1, y1 - y0 + 1
    key = np.ceil(np.log2(bw)).astype(int) * 64 + np.ceil(np.log2(bh)).astype(int)
    for k in np.unique(key):
        idx = np.nonzero(key == k)[0]
        mw, mh = bw[idx].max(), bh[idx].max()
        step = max(1, budget // (mw * mh))
        for s in range(0, len(idx), step):
            i = idx[s:s + step]
            gx = x0[i, None, None] + np.arange(mw)[None, None, :] + 0.5
            gy = y0[i, None, None] + np.arange(mh)[None, :, None] + 0.5
            T = t[i]
            def ef(j, k_):                               # edge function of edge j->k_ at the grid
                return ((T[:, k_, 0] - T[:, j, 0])[:, None, None] * (gy - T[:, j, 1][:, None, None])
                        - (T[:, k_, 1] - T[:, j, 1])[:, None, None] * (gx - T[:, j, 0][:, None, None]))
            A = a[i][:, None, None]
            w0, w1, w2 = ef(1, 2) / A, ef(2, 0) / A, ef(0, 1) / A
            inside = (w0 >= -1e-9) & (w1 >= -1e-9) & (w2 >= -1e-9)
            inside &= (gx < w) & (gy < h)
            D = td[i]
            z = w0 * D[:, 0, None, None] + w1 * D[:, 1, None, None] + w2 * D[:, 2, None, None]
            cell = (np.broadcast_to(gy, inside.shape).astype(int) * w + np.broadcast_to(gx, inside.shape).astype(int))
            np.maximum.at(zb, cell[inside], z[inside])
    return zb.reshape(h, w)


def drawn_edges(mesh, eye, crease):
    """Vertex pairs to draw: creases sharper than `crease` degrees, the view's silhouette, open edges."""
    adj, ang = mesh.face_adjacency, mesh.face_adjacency_angles
    e = np.asarray(eye, float) / np.linalg.norm(eye)
    nd = mesh.face_normals @ e
    a, b = nd[adj[:, 0]], nd[adj[:, 1]]
    sil = ((a > 1e-6) & (b <= 1e-6)) | ((b > 1e-6) & (a <= 1e-6))
    pick = (ang > math.radians(crease)) | sil
    edges = [mesh.face_adjacency_edges[pick]]
    counts = np.bincount(mesh.edges_unique_inverse, minlength=len(mesh.edges_unique))
    edges.append(mesh.edges_unique[counts == 1])           # boundary of a non-watertight mesh
    return np.unique(np.sort(np.concatenate(edges), axis=1), axis=0)


def view_lines(mesh, eye, up, crease, res=1600, hidden=True):
    """Visible and hidden segments [(u0, v0, u1, v1)] in mm, plus the view's (u, v) bounds."""
    P = project(mesh, eye, up)
    uv, d = P[:, :2], P[:, 2]
    lo, hi = uv.min(0), uv.max(0)
    px = max(hi - lo) / res
    lo = lo - 3 * px
    shape = (int(math.ceil((hi[1] - lo[1]) / px)) + 4, int(math.ceil((hi[0] - lo[0]) / px)) + 4)
    zb = depth_buffer(uv, d, mesh.faces, px, lo, shape)
    near = minimum_filter(zb, size=3, mode="constant", cval=-np.inf)
    eps = 2.5 * px + 1e-4 * float(np.ptp(d))

    E = drawn_edges(mesh, eye, crease)
    a, b = uv[E[:, 0]], uv[E[:, 1]]
    n = np.clip(np.ceil(np.linalg.norm(b - a, axis=1) / px / 1.5).astype(int) + 1, 2, 2000)
    keep = np.linalg.norm(b - a, axis=1) > 0.25 * px      # edges seen end-on are points
    vis_out, hid_out = [], []
    E, a, b, n = E[keep], a[keep], b[keep], n[keep]
    da, db = d[E[:, 0]], d[E[:, 1]]
    owner = np.repeat(np.arange(len(E)), n)
    start = np.repeat(np.cumsum(n) - n, n)
    tt = (np.arange(n.sum()) - start) / (np.repeat(n, n) - 1)
    pts = a[owner] + (b - a)[owner] * tt[:, None]
    dep = da[owner] + (db - da)[owner] * tt
    ij = np.floor((pts - lo) / px).astype(int)
    ij[:, 0] = np.clip(ij[:, 0], 0, shape[1] - 1)
    ij[:, 1] = np.clip(ij[:, 1], 0, shape[0] - 1)
    seen = dep >= near[ij[:, 1], ij[:, 0]] - eps
    bounds = np.r_[0, np.cumsum(n)]
    for k in range(len(E)):
        s = seen[bounds[k]:bounds[k + 1]]
        t = tt[bounds[k]:bounds[k + 1]]
        cut = np.nonzero(np.diff(s.astype(int)))[0]
        runs = np.split(np.arange(len(s)), cut + 1)
        for r in runs:
            t0 = 0.0 if r[0] == 0 else (t[r[0]] + t[r[0] - 1]) / 2
            t1 = 1.0 if r[-1] == len(s) - 1 else (t[r[-1]] + t[r[-1] + 1]) / 2
            seg = (*(a[k] + (b[k] - a[k]) * t0), *(a[k] + (b[k] - a[k]) * t1))
            (vis_out if s[r[0]] else hid_out).append(seg)
    return vis_out, (hid_out if hidden else []), (uv.min(0), uv.max(0))


def chain(segs, tf):
    """SVG path data for segments, joining ones that meet end to end."""
    if not segs:
        return ""
    pts = [((round(x0, 2), round(y0, 2)), (round(x1, 2), round(y1, 2))) for x0, y0, x1, y1 in
           (tf(s[0], s[1]) + tf(s[2], s[3]) for s in segs)]
    ends = defaultdict(list)
    for i, (p, q) in enumerate(pts):
        ends[p].append(i)
        ends[q].append(i)
    used = [False] * len(pts)
    out = []
    for i in range(len(pts)):
        if used[i]:
            continue
        used[i] = True
        line = list(pts[i])
        for grow_end in (True, False):                     # extend forward, then backward
            while True:
                tip = line[-1] if grow_end else line[0]
                nxt = next((j for j in ends[tip] if not used[j]), None)
                if nxt is None:
                    break
                used[nxt] = True
                p, q = pts[nxt]
                other = q if p == tip else p
                line.append(other) if grow_end else line.insert(0, other)
        out.append("M" + "L".join(f"{x:g} {y:g}" for x, y in line))
    return "".join(out)


def dim_h(x0, x1, y, text):
    return (f'<line x1="{x0:.1f}" y1="{y:.1f}" x2="{x1:.1f}" y2="{y:.1f}" stroke="{DIM}" marker-start="url(#arr)" marker-end="url(#arr)"/>'
            f'<line x1="{x0:.1f}" y1="{y - 8:.1f}" x2="{x0:.1f}" y2="{y + 4:.1f}" stroke="{DIM}" stroke-width="0.6"/>'
            f'<line x1="{x1:.1f}" y1="{y - 8:.1f}" x2="{x1:.1f}" y2="{y + 4:.1f}" stroke="{DIM}" stroke-width="0.6"/>'
            f'<text x="{(x0 + x1) / 2:.1f}" y="{y + 16:.1f}" text-anchor="middle" font-size="12" fill="{DIM}">{text}</text>')


def dim_v(x, y0, y1, text):
    return (f'<line x1="{x:.1f}" y1="{y0:.1f}" x2="{x:.1f}" y2="{y1:.1f}" stroke="{DIM}" marker-start="url(#arr)" marker-end="url(#arr)"/>'
            f'<line x1="{x - 8:.1f}" y1="{y0:.1f}" x2="{x + 4:.1f}" y2="{y0:.1f}" stroke="{DIM}" stroke-width="0.6"/>'
            f'<line x1="{x - 8:.1f}" y1="{y1:.1f}" x2="{x + 4:.1f}" y2="{y1:.1f}" stroke="{DIM}" stroke-width="0.6"/>'
            f'<text x="{x + 8:.1f}" y="{(y0 + y1) / 2 + 4:.1f}" font-size="12" fill="{DIM}">{text}</text>')


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def blueprint(mesh, title, iso_eye=(-1, -1.3, 0.9), crease=30.0, res=1600):
    # panels: (x, y, w, h); the drawing area leaves room for the label and the dimensions
    panel = {"front": (20, 20, 580, 430), "right": (600, 20, 580, 430), "top": (20, 450, 580, 430)}
    lines = {k: view_lines(mesh, eye, up, crease, res) for k, (eye, up, _) in VIEWS.items()}
    aw, ah = 580 - 2 * 40 - 50, 430 - 50 - 45              # side margins, label + bottom dimension
    s = min(min(aw / max(np.ptp([lo[0], hi[0]]), 1e-9), ah / max(np.ptp([lo[1], hi[1]]), 1e-9))
            for _, _, (lo, hi) in lines.values())

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}">',
           f'<rect width="{W}" height="{H}" fill="{BG}"/>',
           '<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
           f'orient="auto-start-reverse"><path d="M0 1L10 5L0 9z" fill="{DIM}"/></marker></defs>',
           f'<rect x="20" y="20" width="{W - 40}" height="{H - 40}" fill="none" stroke="{FRAME}" stroke-width="2"/>',
           f'<line x1="600" y1="20" x2="600" y2="{H - 20}" stroke="{GRID}" stroke-dasharray="6,4"/>',
           f'<line x1="20" y1="450" x2="{W - 20}" y2="450" stroke="{GRID}" stroke-dasharray="6,4"/>']

    def draw(vis, hid, tf, width=1.3):
        if hid:
            out.append(f'<path d="{chain(hid, tf)}" fill="none" stroke="{HIDDEN}" stroke-width="0.8" stroke-dasharray="4,3" stroke-linecap="round"/>')
        out.append(f'<path d="{chain(vis, tf)}" fill="none" stroke="{INK}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')

    for k, (vis, hid, (lo, hi)) in lines.items():
        x, y, pw, ph = panel[k]
        out.append(f'<text x="{x + 16}" y="{y + 26}" font-size="13" font-weight="700" fill="{LABEL}">{VIEWS[k][2]}</text>')
        cx, cy = x + 40 + aw / 2, y + 50 + ah / 2           # view centre on the sheet
        mu, mv = (lo + hi) / 2
        tf = lambda u, v, cx=cx, cy=cy, mu=mu, mv=mv: (cx + s * (u - mu), cy - s * (v - mv))
        draw(vis, hid, tf)
        (x0, y1), (x1, y0) = tf(lo[0], lo[1]), tf(hi[0], hi[1])
        out.append(dim_h(x0, x1, y1 + 22, f"{hi[0] - lo[0]:.2f}"))
        out.append(dim_v(x1 + 22, y0, y1, f"{hi[1] - lo[1]:.2f}"))

    # iso view: visible edges only, fitted into the panel above the title block
    out.append(f'<text x="616" y="476" font-size="13" font-weight="700" fill="{LABEL}">ISO</text>')
    vis, _, (lo, hi) = view_lines(mesh, iso_eye, (0, 0, 1), crease, res, hidden=False)
    si = min(520 / max(hi[0] - lo[0], 1e-9), 300 / max(hi[1] - lo[1], 1e-9))
    mu, mv = (lo + hi) / 2
    draw(vis, [], lambda u, v: (890 + si * (u - mu), 640 - si * (v - mv)), width=1.0)

    # title block
    b = mesh.bounds
    size = b[1] - b[0]
    bodies = mesh.body_count
    genus = (2 * bodies - mesh.euler_number) // 2 if mesh.is_watertight else None
    ok = mesh.is_watertight and mesh.is_winding_consistent
    out += [f'<rect x="615" y="795" width="555" height="75" fill="#ffffff" stroke="{FRAME}" stroke-width="1.5"/>',
            f'<line x1="615" y1="825" x2="1170" y2="825" stroke="{FRAME}"/>',
            f'<line x1="900" y1="825" x2="900" y2="870" stroke="{FRAME}"/>',
            f'<text x="628" y="815" font-size="14" font-weight="700" fill="{INK}">{esc(title)}</text>',
            f'<text x="1158" y="815" text-anchor="end" font-size="11" fill="{LABEL}">mm</text>',
            f'<text x="628" y="844" font-size="11" fill="#334155">SIZE: {size[0]:.2f} x {size[1]:.2f} x {size[2]:.2f}</text>',
            f'<text x="628" y="861" font-size="11" fill="#334155">VOL: {mesh.volume:.1f} mm³   GENUS: {genus if genus is not None else "?"}'
            f'{"" if bodies == 1 else f"   BODIES: {bodies}"}</text>',
            f'<text x="912" y="844" font-size="11" fill="#334155">MESH: V={len(mesh.vertices)} F={len(mesh.faces)}</text>',
            f'<text x="912" y="861" font-size="11" font-weight="700" fill="{"#059669" if ok else "#dc2626"}">'
            f'{"WATERTIGHT" if ok else "NOT WATERTIGHT"}</text>',
            '</svg>']
    return "\n".join(out)


def load(path, defines):
    path = Path(path)
    if path.suffix.lower() == ".scad":
        tmp = Path(tempfile.mkdtemp()) / (path.stem + ".stl")
        osc = "openscad"
        for c in ("openscad", "/Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD"):
            if subprocess.run(["which", c], capture_output=True).returncode == 0 or Path(c).exists():
                osc = c
                break
        r = subprocess.run([osc, "--backend=manifold", "--export-format=binstl", "-o", str(tmp), *defines, str(path)],
                           capture_output=True, text=True)
        if r.returncode:
            sys.exit(r.stderr)
        path = tmp
    return trimesh.load(path, force="mesh")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out", help="output .svg (a .png is written beside it with --png)")
    ap.add_argument("model", help=".stl (or other mesh) or .scad")
    ap.add_argument("-D", dest="defines", action="append", default=[], help="OpenSCAD -D for a .scad model")
    ap.add_argument("--title", help="title block name (default: the model's file name and -D values)")
    ap.add_argument("--iso-eye", default="-1,-1.3,0.9", help="iso view direction toward the viewer")
    ap.add_argument("--crease", type=float, default=30.0, help="draw edges whose faces meet sharper than this (deg)")
    ap.add_argument("--res", type=int, default=1600, help="depth-buffer pixels across a view")
    ap.add_argument("--png", action="store_true", help="also write OUT.png at 2x")
    a = ap.parse_args()
    # cairosvg dlopens libcairo by name; uv's Python doesn't search Homebrew's lib, so re-run with it
    brew = "/opt/homebrew/lib"
    if a.png and sys.platform == "darwin" and Path(brew).is_dir() and brew not in os.environ.get("DYLD_FALLBACK_LIBRARY_PATH", ""):
        os.environ["DYLD_FALLBACK_LIBRARY_PATH"] = ":".join(filter(None, [brew, os.environ.get("DYLD_FALLBACK_LIBRARY_PATH")]))
        os.execv(sys.executable, [sys.executable, *sys.argv])
    defines = [x for d in a.defines for x in ("-D", d)]
    mesh = load(a.model, defines)
    title = a.title or (Path(a.model).stem + "".join(f"  {d}" for d in a.defines)).upper()
    svg = blueprint(mesh, title, tuple(float(v) for v in a.iso_eye.split(",")), a.crease, a.res)
    out = Path(a.out)
    out.write_text(svg)
    print(f"wrote {out}")
    if a.png:
        import cairosvg
        cairosvg.svg2png(bytestring=svg.encode(), write_to=str(out.with_suffix(".png")), output_width=2 * W)
        print(f"wrote {out.with_suffix('.png')}")


if __name__ == "__main__":
    main()
