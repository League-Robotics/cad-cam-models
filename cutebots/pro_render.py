#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy", "opencv-python-headless", "shapely"]
# ///
"""Cutebot Pro: deck outlines and print colours from Elecfreaks' top-view render.

    uv run cutebots/pro_render.py

Source: ref/cutebot_pro/elecfreaks_top_render.png (Eric, 2026-12-11): an orthographic
render of the robot from above, 800 x 912. It is registered to the robot frame on the
4 lower-deck inserts and the 10 upper-deck holes (8 mm grid): an affine fit, 0.03 mm rms
(6.86 px/mm), so it is the CAD's own top view.

  lower deck outline: the render's silhouette (everything not white), the wheels cut away,
      mirrored about x = 0, then smoothed with a periodic spline (scipy splprep).
  upper deck outline: the photo trace from pro_photos.py (pro_decks.json), smoothed the same way
      (the render can't separate the upper deck from the lower one).
  print: the blue and the cream regions of each deck, as polygons, smoothed. Where the
      render's lower deck is hidden (under the upper deck, the battery, the housings) the
      blue comes from the deck-off photo (pro_ortho_top.png's clean copy).

Writes scan/pro_decks.scad (included by cutebot_pro.scad; generated: don't edit),
scan/pro_render_ortho.png (the render in the robot frame, 0.1 mm/px) and scan/pro_print_check.png.
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage
from scipy.interpolate import splev, splprep
from shapely.geometry import Polygon, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
REF = HERE.parent / "ref" / "cutebot_pro"
OUT = HERE / "scan"
RENDER = REF / "elecfreaks_top_render.png"
RES = 0.1
X0, X1, Y0, Y1 = -62, 62, -46, 98

# render pixel guesses for features at known robot positions (refined to the dark centroid)
PICKS = {(-8, 80): (345, 92), (8, 80): (455, 92), (-32, 64): (180, 201), (32, 64): (620, 201)}
for _x in (-16, 16):
    for _y in (16, 8, 0, -8, -16):
        PICKS[(_x, _y)] = (400 + _x * 6.87, 640 - _y * 6.87)

# parts that sit on the lower deck and hide its print: (x0, x1, y0, y1)
COVERS = [(-30.5, 30.5, 48.5, 57.5),       # edge connector
          (-37, -10.5, -7.5, 8.5), (10.5, 37, -7.5, 8.5)]   # motor housings


def register(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(float)
    Y, X = np.mgrid[0:g.shape[0], 0:g.shape[1]]
    P, Q = [], []
    for rob, (u, v) in PICKS.items():
        r = 6 if rob[1] in (8, -8) else 9
        for _ in range(6):
            w = (g < 120) & (np.hypot(X - u, Y - v) < r)
            u, v = (w * X).sum() / w.sum(), (w * Y).sum() / w.sum()
        P.append(rob), Q.append((u, v))
    P, Q = np.array(P, float), np.array(Q)
    M = np.c_[Q, np.ones(len(Q))]
    A = np.linalg.lstsq(M, P, rcond=None)[0]
    err = np.hypot(*(M @ A - P).T)
    return A, float(np.sqrt((err ** 2).mean()))


def to_robot(img, A, border=(255, 255, 255)):
    Xr, Yr = np.meshgrid(np.arange(X0, X1, RES), np.arange(Y1, Y0, -RES))
    Ai = np.linalg.inv(np.r_[A.T, [[0, 0, 1]]])
    uv = np.einsum("ij,jkl->ikl", Ai[:2], np.stack([Xr, Yr, np.ones_like(Xr)]))
    return cv2.remap(img, uv[0].astype(np.float32), uv[1].astype(np.float32), cv2.INTER_LINEAR, borderValue=border), Xr, Yr


def mirror(m, Xr):
    c0 = int(round(-X0 / RES))
    w = min(c0, m.shape[1] - c0 - 1)
    out = np.zeros_like(m, dtype=bool)
    mm = m[:, c0 - w:c0 + w + 1].astype(float)
    out[:, c0 - w:c0 + w + 1] = ndimage.gaussian_filter((mm + mm[:, ::-1]) / 2, 1.5) >= 0.5
    return out


def contours(m, min_area=4.0):
    cs, hier = cv2.findContours(m.astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    polys = []
    for i, c in enumerate(cs):
        if hier[0][i][3] != -1:
            continue                      # holes are handled by their parent below
        outer = c[:, 0, :].astype(float)
        holes = [cs[j][:, 0, :].astype(float) for j in range(len(cs)) if hier[0][j][3] == i]
        mm = lambda a: np.c_[a[:, 0] * RES + X0, Y1 - a[:, 1] * RES]
        p = Polygon(mm(outer), [mm(h) for h in holes if len(h) > 8]).buffer(0)
        if p.area >= min_area:
            polys.append(p)
    return polys


def spline_ring(xy, sigma=0.08, step=0.35):
    """A closed ring through noisy points: periodic smoothing spline, resampled every `step` mm."""
    xy = np.asarray(xy, float)
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(np.r_[xy, xy[:1]], axis=0).T))]
    L = d[-1]
    n = max(int(L / 0.2), 40)
    t = np.linspace(0, L, n, endpoint=False)
    pts = np.c_[np.interp(t, d, np.r_[xy[:, 0], xy[0, 0]]), np.interp(t, d, np.r_[xy[:, 1], xy[0, 1]])]
    tck, _ = splprep([pts[:, 0], pts[:, 1]], s=n * sigma ** 2, per=1)
    u = np.linspace(0, 1, max(int(L / step), 24), endpoint=False)
    return np.column_stack(splev(u, tck))


def smooth(p, sigma=0.08, step=0.35):
    if p.geom_type == "MultiPolygon":
        return unary_union([smooth(q, sigma, step) for q in p.geoms])
    outer = spline_ring(np.asarray(p.exterior.coords)[:-1], sigma, step)
    holes = [spline_ring(np.asarray(h.coords)[:-1], sigma, step) for h in p.interiors if Polygon(h).area > 4]
    return Polygon(outer, holes).buffer(0).simplify(0.02)


def rings(p):
    """[outer, hole, hole...] point lists for OpenSCAD's polygon(points, paths)."""
    geoms = p.geoms if p.geom_type == "MultiPolygon" else [p]
    out = []
    for g in geoms:
        if g.area < 1:
            continue
        ext = np.asarray(g.exterior.coords)[:-1]
        if not g.exterior.is_ccw:
            ext = ext[::-1]
        rs = [ext] + [np.asarray(h.coords)[:-1] for h in g.interiors]
        out.append([[[round(float(a), 2), round(float(b), 2)] for a, b in r] for r in rs])
    return out


def scad_polys(name, plist):
    """OpenSCAD: name = [[points, paths], ...], one entry per polygon with its holes."""
    items = []
    for rs in plist:
        pts, paths, k = [], [], 0
        for r in rs:
            pts += r
            paths.append(list(range(k, k + len(r))))
            k += len(r)
        items.append([pts, paths])
    return f"{name} = {json.dumps(items, separators=(',', ':'))};\n"


def main():
    img = cv2.imread(str(RENDER))
    A, rms = register(img)
    o, Xr, Yr = to_robot(img, A)
    cv2.imwrite(str(OUT / "pro_render_ortho.png"), o)

    # ---- lower deck outline: the silhouette without the wheels
    sil = ndimage.binary_fill_holes(ndimage.binary_closing(o.min(axis=2) < 246, iterations=3))
    strip = (np.abs(Xr) > 33) & (np.abs(Xr) < 42)
    opened = ndimage.binary_opening(sil, structure=np.ones((41, 1)))      # cuts the thin axles across the gap
    sil = np.where(strip, opened & sil, sil)
    lab, n = ndimage.label(sil)
    deck = lab == 1 + np.argmax(ndimage.sum(sil, lab, range(1, n + 1)))
    deck = mirror(ndimage.binary_fill_holes(deck), Xr)
    lower = smooth(max(contours(deck), key=lambda p: p.area), sigma=0.06)

    # ---- upper deck outline: the photo's (pro_photos.py), smoothed
    up = Polygon(json.load(open(OUT / "pro_decks.json"))["upper"])
    upper = smooth(up, sigma=0.15)

    # ---- print colours, render
    b, g, r = [o[..., i].astype(int) for i in range(3)]
    blue = (b - r > 60) & (b > 90)
    cream = (r > 235) & (g > 235) & (r - b > 18)                  # (250, 250, 220)
    up_mask = cv2.fillPoly(np.zeros(deck.shape, np.uint8),
                           [np.c_[(np.asarray(upper.exterior.coords)[:, 0] - X0) / RES,
                                  (Y1 - np.asarray(upper.exterior.coords)[:, 1]) / RES].astype(np.int32)], 1).astype(bool)
    cover = np.zeros_like(deck)
    for x0, x1, y0, y1 in COVERS:
        cover |= (Xr >= x0) & (Xr <= x1) & (Yr >= y0) & (Yr <= y1)
    under_upper = ndimage.binary_dilation(up_mask, iterations=8)

    # Label each cell of the lower deck: 1 blue PCB, 0 white PCB, -1 something on top of it.
    # The render where it sees the deck; under the upper deck, the deck-off photo (grid-free copy).
    lab = np.full(deck.shape, -1, np.int8)
    white = (o.min(axis=2) > 190) & (o.max(axis=2).astype(int) - o.min(axis=2) < 40)   # cream counts as white
    lab[white] = 0
    lab[blue] = 1
    photo_path = OUT / "pro_ortho_top_clean.png"
    if photo_path.exists():
        ph = cv2.imread(str(photo_path))           # same grid from y = 98 down, but it stops at y = -44
        pad = np.zeros((deck.shape[0], deck.shape[1], 3), np.uint8)
        pad[:min(ph.shape[0], deck.shape[0]), :min(ph.shape[1], deck.shape[1])] = ph[:deck.shape[0], :deck.shape[1]]
        hsv = cv2.cvtColor(pad, cv2.COLOR_BGR2HSV).astype(int)
        h_, s_, v_ = hsv[..., 0], hsv[..., 1], hsv[..., 2]
        plab = np.full(deck.shape, -1, np.int8)
        plab[(s_ < 80) & (v_ > 100)] = 0                          # pale PCB, often in shadow
        plab[(h_ > 100) & (h_ < 125) & (s_ > 110) & (v_ < 175)] = 1
        lab = np.where(under_upper, plab, lab)
    lab[cover | ~deck] = -1
    # every unknown cell takes the label of the nearest known one
    idx = ndimage.distance_transform_edt(lab < 0, return_distances=False, return_indices=True)
    filled = lab[idx[0], idx[1]] == 1
    lower_blue_m = filled & ndimage.binary_erosion(deck, iterations=2)
    lower_blue_m = mirror(ndimage.binary_opening(ndimage.binary_closing(lower_blue_m, iterations=5), iterations=5), Xr)
    lower_cream_m = mirror(ndimage.binary_opening(ndimage.binary_closing(cream & deck & ~under_upper, iterations=3), iterations=2), Xr)
    blue_shaded = (b - r > 35) & (b > 55) & (b >= g)                 # the upper deck is shaded darker
    up_lab = np.full(deck.shape, -1, np.int8)
    up_lab[(o.min(axis=2) > 140) & (o.max(axis=2).astype(int) - o.min(axis=2) < 30)] = 0
    up_lab[blue_shaded] = 1
    bx = (np.abs(Xr) < 11.5) & (Yr > -33.5) & (Yr < 47)                 # the battery box hides it
    up_lab[bx | ~up_mask] = -1
    ui = ndimage.distance_transform_edt(up_lab < 0, return_distances=False, return_indices=True)
    upper_blue_m = (up_lab[ui[0], ui[1]] == 1) & up_mask
    upper_blue_m = mirror(ndimage.binary_opening(ndimage.binary_closing(upper_blue_m, iterations=5), iterations=5), Xr)

    lower_poly = Polygon(lower.exterior)
    upper_poly = Polygon(upper.exterior)
    lower_blue = unary_union([smooth(q, 0.12, 0.4) for q in contours(lower_blue_m, 6)]).intersection(lower_poly.buffer(-0.05))
    lower_cream = unary_union([smooth(q, 0.12, 0.4) for q in contours(lower_cream_m, 6)]).intersection(lower_poly.buffer(-0.05))
    upper_blue = unary_union([smooth(q, 0.12, 0.4) for q in contours(upper_blue_m, 6)]).intersection(upper_poly.buffer(-0.05))

    with open(OUT / "pro_decks.scad", "w") as f:
        f.write("// Cutebot Pro decks (cutebots/pro_render.py): robot frame, mm. Generated: don't edit.\n")
        f.write("// Outlines: closed point lists. Print: [[points, paths], ...] for polygon(points, paths).\n")
        f.write(f"pro_lower_outline = {json.dumps(rings(lower)[0][0])};\n")
        f.write(f"pro_upper_outline = {json.dumps(rings(upper)[0][0])};\n")
        f.write(scad_polys("pro_lower_blue", rings(lower_blue)))
        f.write(scad_polys("pro_lower_cream", rings(lower_cream)))
        f.write(scad_polys("pro_upper_blue", rings(upper_blue)))

    # check picture: outlines and print over the render
    vis = o.copy()
    pxl = lambda a: np.c_[(a[:, 0] - X0) / RES, (Y1 - a[:, 1]) / RES].astype(np.int32)
    for poly, col, w in [(lower, (0, 0, 255), 2), (upper, (255, 0, 255), 2)]:
        cv2.polylines(vis, [pxl(np.asarray(poly.exterior.coords))], True, col, w)
    for P, col in [(lower_blue, (0, 200, 0)), (lower_cream, (0, 200, 255)), (upper_blue, (255, 255, 0))]:
        for gg in (P.geoms if P.geom_type == "MultiPolygon" else [P]):
            if gg.is_empty:
                continue
            cv2.polylines(vis, [pxl(np.asarray(gg.exterior.coords))], True, col, 1)
    cv2.imwrite(str(OUT / "pro_print_check.png"), vis)
    print(f"render registered: {rms:.3f} mm rms; lower {np.round(lower.bounds, 2)} ({len(lower.exterior.coords)} pts),"
          f" upper {np.round(upper.bounds, 2)}; blue {lower_blue.area:.0f} mm², cream {lower_cream.area:.0f}, upper blue {upper_blue.area:.0f}")


if __name__ == "__main__":
    main()
