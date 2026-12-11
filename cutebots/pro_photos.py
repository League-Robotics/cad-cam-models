#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy", "opencv-python-headless", "shapely"]
# ///
"""Cutebot Pro: map the photos onto the robot frame and make the deck outlines.

    uv run cutebots/pro_photos.py

Photos: ref/cutebot_pro/ (photos.home project "nezhaparts", prefix Cutebotpro,
2026-12-11; Pixel 2, 4032 x 3024). Reference points were picked by hand at full
resolution (PICKS below, in 1400-px-high image coordinates) on features whose
robot-frame position is known: the lower deck's threaded inserts (8 mm grid,
Carvera scan), the four brass standoffs at (+-16, +-24) and the upper deck's
holes (8 mm grid).

  top:   121319, the robot from above with the upper deck off. A full camera
         model (pose + focal length) fitted to inserts at the deck surface and
         standoff tops; rms about 5 px (0.3 mm).
  under: 121505, the underside. A homography of the deck's bottom plane.
  upper: 121717, the upper deck from below. A homography of its plane.

Writes, in cutebots/scan/:
  pro_ortho_top.png, pro_ortho_under.png, pro_ortho_upper.png   0.1 mm/px, 8 mm grid drawn
  pro_ortho_top_clean.png   the top orthophoto without the grid (for measuring, pro_render.py)
  pro_decks.json   the deck outlines from the photos and the scan; pro_render.py smooths the upper one
                   and takes the lower one from Elecfreaks' render instead

Deck outlines:
  lower: the scan's outline (scan_extract.py) grown 0.5 mm (the scan reads the
         edge 0.5 mm inside the photo's at the front and sides), the wheel slots
         cut straight at |x| = 35.0 where the photo shows a straight edge.
  upper: the photo's outline where it is good, limited to 0.6 mm outside the
         scan's (removes a glare spike), front edge from the photo (y 45.9; the
         scan spills forward into the micro:bit's shadow).
"""
import json
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage
from scipy.optimize import least_squares
from shapely.geometry import Polygon, box

HERE = Path(__file__).resolve().parent
REF = HERE.parent / "ref" / "cutebot_pro"
OUT = HERE / "scan"
S = 4032 / 1400        # picks are in the 1400-px-high copies

LOWER_TOP = 20.1       # lower deck surface (both scans)
UPPER_BOTTOM = 34.7    # upper deck underside: 20.1 + 16.2 - 1.6 (Eric, 2026-12-11)
DECK_BOTTOM = LOWER_TOP - 1.6

PICKS = {
    "top": {"photo": "Cutebotpro-20261211-121319.jpg", "points": [
        ((-8, 80, LOWER_TOP), (389.7, 487.0)), ((8, 80, LOWER_TOP), (489.5, 488.2)),
        ((-32, 64, LOWER_TOP), (235.0, 588.8)), ((32, 64, LOWER_TOP), (642.8, 586.5)),
        ((-16, 24, UPPER_BOTTOM), (328.8, 855.0)), ((16, 24, UPPER_BOTTOM), (544.6, 856.9)),
        ((-16, -24, UPPER_BOTTOM), (326.5, 1180.4)), ((16, -24, UPPER_BOTTOM), (546.2, 1181.6))]},
    "under": {"photo": "Cutebotpro-20261211-121505.jpg", "points": [
        ((-16, -24), (394.2, 283.8)), ((16, -24), (661.2, 281.5)), ((-16, 24), (394.9, 683.0)),
        ((16, 24), (674.7, 681.8)), ((-32, 64), (246.9, 1036.5)), ((32, 64), (830.1, 1031.2))]},
    # seen from below: image right is the robot's -x
    "upper": {"photo": "Cutebotpro-20261211-121717.jpg", "points": [
        ((16, 24), (258.1, 495.5)), ((-16, 24), (646.9, 482.6)), ((16, 0), (264.2, 780.8)),
        ((-16, 0), (649.2, 768.9)), ((16, -24), (269.7, 1075.0)), ((-16, -24), (651.5, 1053.5))]},
}
RES = 0.1


def grid(o, x0, y1, xr, yr):
    px = lambda x, y: (int(round((x - x0) / RES)), int(round((y1 - y) / RES)))
    for g in range(-56, 97, 8):
        if xr[0] < g < xr[1]:
            cv2.line(o, px(g, yr[0]), px(g, yr[1]), (0, 255, 0) if g else (0, 0, 255), 1)
            cv2.putText(o, f"{g}", px(g + 0.4, yr[1] - 3), cv2.FONT_HERSHEY_SIMPLEX, .9, (0, 255, 255), 2)
        if yr[0] < g < yr[1]:
            cv2.line(o, px(xr[0], g), px(xr[1], g), (0, 255, 0) if g else (0, 0, 255), 1)
            cv2.putText(o, f"{g}", px(xr[0] + 0.5, g + 0.6), cv2.FONT_HERSHEY_SIMPLEX, .9, (0, 255, 255), 2)


def top_ortho():
    pk = PICKS["top"]
    img = cv2.imread(str(REF / pk["photo"]))
    H, W = img.shape[:2]
    P3 = np.array([p for p, _ in pk["points"]], float)
    p2 = np.array([q for _, q in pk["points"]]) * S

    def proj(q, P):
        K = np.array([[q[6], 0, W / 2], [0, q[6], H / 2], [0, 0, 1]])
        return cv2.projectPoints(P, q[:3], q[3:6], K, None)[0].reshape(-1, 2)

    K0 = np.array([[3170, 0, W / 2], [0, 3170, H / 2], [0, 0, 1]])
    _, rv, tv = cv2.solvePnP(P3, p2, K0, None)
    q = least_squares(lambda q: (proj(q, P3) - p2).ravel(), np.r_[rv.ravel(), tv.ravel(), 3170]).x
    err = np.hypot(*(proj(q, P3) - p2).T)
    x0, x1, y0, y1 = -62, 62, -44, 98
    X, Y = np.meshgrid(np.arange(x0, x1, RES), np.arange(y1, y0, -RES))
    pr = proj(q, np.c_[X.ravel(), Y.ravel(), np.full(X.size, LOWER_TOP)]).reshape(X.shape + (2,)).astype(np.float32)
    o = cv2.remap(img, pr[..., 0], pr[..., 1], cv2.INTER_LINEAR)
    cv2.imwrite(str(OUT / "pro_ortho_top_clean.png"), o)      # for measuring and pro_render.py
    grid(o, x0, y1, (x0, x1), (y0, y1))
    cv2.imwrite(str(OUT / "pro_ortho_top.png"), o)
    return {"rms_px": round(float(np.sqrt((err ** 2).mean())), 2), "focal_px": round(float(q[6]))}


def plane_ortho(key, xr, yr):
    pk = PICKS[key]
    img = cv2.imread(str(REF / pk["photo"]))
    src = np.array([q for _, q in pk["points"]]) * S
    dst = np.array([p for p, _ in pk["points"]], float)
    D = np.c_[(dst[:, 0] - xr[0]) / RES, (yr[1] - dst[:, 1]) / RES]
    Hm, _ = cv2.findHomography(src, D, 0)
    err = np.hypot(*(cv2.perspectiveTransform(src.reshape(-1, 1, 2), Hm).reshape(-1, 2) - D).T) * RES
    o = cv2.warpPerspective(img, Hm, (int((xr[1] - xr[0]) / RES), int((yr[1] - yr[0]) / RES)))
    return o, {"max_mm": round(float(err.max()), 2)}


def trace(o, xr, yr):
    """The PCB (blue or white) against wood, mirrored about x = 0, as a polygon in mm."""
    hsv = cv2.cvtColor(o, cv2.COLOR_BGR2HSV)
    h, s, v = [hsv[..., i].astype(int) for i in range(3)]
    m = ((h > 95) & (h < 130) & (s > 60)) | ((s < 50) & (v > 140))
    m = ndimage.binary_opening(ndimage.binary_closing(m, iterations=4), iterations=8)
    lab, n = ndimage.label(m)
    m = ndimage.binary_fill_holes(lab == 1 + np.argmax(ndimage.sum(m, lab, range(1, n + 1))))
    c0 = int(round(-xr[0] / RES))
    w = min(c0, m.shape[1] - c0 - 1)
    mm = m[:, c0 - w:c0 + w + 1].astype(float)
    sm = ndimage.gaussian_filter((mm + mm[:, ::-1]) / 2, 3) >= 0.5
    cs, _ = cv2.findContours(sm.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cs, key=cv2.contourArea)[:, 0, :].astype(float)
    return Polygon(np.c_[(c[:, 0] + c0 - w) * RES + xr[0], yr[1] - c[:, 1] * RES]).buffer(0)


def mirror_clean(p):
    """Symmetric about x = 0: intersect with its mirror image, simplify, start at the front."""
    from shapely.affinity import scale
    p = p.intersection(scale(p, xfact=-1, origin=(0, 0))).buffer(0)
    if p.geom_type != "Polygon":
        p = max(p.geoms, key=lambda g: g.area)
    return p.simplify(0.12)


def ring(p):
    xy = np.asarray(p.exterior.coords)[:-1]
    if not p.exterior.is_ccw:
        xy = xy[::-1]
    return [[round(float(a), 2), round(float(b), 2)] for a, b in xy]


def main():
    info = {"top": top_ortho()}
    xr, yr = (-62, 62), (-44, 98)
    o, info["under"] = plane_ortho("under", xr, yr)
    grid(o, xr[0], yr[1], xr, yr)
    cv2.imwrite(str(OUT / "pro_ortho_under.png"), o)
    uxr, uyr = (-32, 32), (-50, 60)
    o, info["upper"] = plane_ortho("upper", uxr, uyr)
    up_photo = trace(o, uxr, uyr)
    grid(o, uxr[0], uyr[1], uxr, uyr)
    cv2.imwrite(str(OUT / "pro_ortho_upper.png"), o)

    scan = json.load(open(OUT / "cutebot_pro.json"))["layers"]
    lo_scan = Polygon(scan["lower"]["polygons"][0]).buffer(0)
    up_scan = Polygon(scan["upper"]["polygons"][0]).buffer(0)

    # lower deck: the scan grown 0.5, the wheel slots straight at |x| = 35 for y -12.5 ... 25
    lower = lo_scan.buffer(0.5, join_style=1)
    for sgn in (-1, 1):
        lower = lower.difference(box(35.0, -12.5, 70, 25.0) if sgn > 0 else box(-70, -12.5, -35.0, 25.0))
    lower = mirror_clean(lower)
    # upper deck: the photo, kept within 0.6 of the scan (glare), its own front edge
    upper = mirror_clean(up_photo.intersection(up_scan.buffer(0.6)).buffer(0))

    for k, p in (("lower", lower), ("upper", upper)):
        b = p.bounds
        info[k] = {"bounds": [round(v, 2) for v in b], "area": round(p.area, 1), "points": len(p.exterior.coords) - 1}
    json.dump({"photos": info, "lower": ring(lower), "upper": ring(upper)}, open(OUT / "pro_decks.json", "w"), indent=1)
    print(json.dumps(info, indent=1))


if __name__ == "__main__":
    main()
