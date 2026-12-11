#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""Measure the Cutebot Pro's parts on both Carvera scans, in the robot frame.

    uv run cutebots/pro_measure.py

Scans: "duo" = 2026-11-05 (scan/cutebot_pro_relief.npz, from scan_extract.py) and
"1104" = 2026-11-04 (robot-projects/carvera/data/2026-11-04/robot1/merged-grid.npz,
moved into the same frame with that scan's features.json). Both are top-down
height maps at 0.5 mm. Writes scan/pro_measurements.json and prints a table.

Each measurement is a box (|x| or x range, y range) and a height window; it
reports the extent in x and y of the cells in the window and the surface's
height. Widths are mirrored: the robot is symmetric, so for a part on one side
the box is given for +x and the -x copy is measured too.
"""
import json
from pathlib import Path

import numpy as np
from scipy import ndimage

HERE = Path(__file__).resolve().parent
CARVERA = Path("/Volumes/Proj/proj/robot-projects/carvera")
CELL = 0.5


def load_duo():
    d = np.load(HERE / "scan" / "cutebot_pro_relief.npz")
    return d["x"], d["y"], d["height"].astype(float)


def load_1104():
    m = np.load(CARVERA / "data/2026-11-04/robot1/merged-grid.npz")
    f = json.load(open(CARVERA / "projects/cutebot-pro/results/features.json"))
    h, o, c = m["height"], m["origin"], float(m["cell"])
    h = np.where(m["count"] > 0, h, np.nan)
    O = np.array(f["machine_origin"])
    a = np.radians(f["rotation_deg"])
    left = np.array([np.cos(a), np.sin(a)])
    right = -left
    fwd = np.array([left[1], -left[0]])
    rx = np.arange(-70 + CELL / 2, 70, CELL)
    ry = np.arange(-50 + CELL / 2, 110, CELL)
    RX, RY = np.meshgrid(rx, ry)
    mx = O[0] + RX * right[0] + RY * fwd[0]
    my = O[1] + RX * right[1] + RY * fwd[1]
    col, row = (mx - o[0]) / c - .5, (my - o[1]) / c - .5
    ok = np.isfinite(h)
    hz = ndimage.map_coordinates(np.where(ok, h, 0), [row, col], order=1, cval=0)
    w = ndimage.map_coordinates(ok.astype(float), [row, col], order=1, cval=0)
    return rx, ry, np.where(w > .5, hz / np.maximum(w, 1e-9), np.nan)


def region(x, y, h, xr, yr, zr):
    X, Y = np.meshgrid(x, y)
    box = (X >= xr[0]) & (X <= xr[1]) & (Y >= yr[0]) & (Y <= yr[1])
    m = box & np.isfinite(h) & (h >= zr[0]) & (h <= zr[1])
    m = ndimage.binary_opening(m)
    lab, n = ndimage.label(m)
    if n == 0:
        return None
    big = 1 + np.argmax(ndimage.sum(m, lab, range(1, n + 1)))
    m = lab == big
    xs, ys, zs = X[m], Y[m], h[m]
    return {"x": [round(float(np.percentile(xs, 1)), 2), round(float(np.percentile(xs, 99)), 2)],
            "y": [round(float(np.percentile(ys, 1)), 2), round(float(np.percentile(ys, 99)), 2)],
            "top": round(float(np.percentile(zs, 95)), 2), "median": round(float(np.median(zs)), 2),
            "cells": int(m.sum())}


# name: (x range on the +x side or centred, y range, z window, mirrored?)
PARTS = {
    "lower_deck_surface": ((-20, 20), (70, 90), (18, 22), False),
    "upper_deck_surface": ((12, 22), (-30, 30), (33, 38), True),
    "battery_box_top": ((-14, 14), (-40, 52), (52, 62), False),
    "battery_box_mid": ((-14, 14), (-40, 52), (44, 62), False),
    "motor_housing": ((24, 37.5), (-15, 15), (24, 34), True),
    "headlight": ((25, 38), (72, 88), (21.6, 32), True),
    "sonar_socket": ((-7, 7), (60, 72), (22, 32), False),
    "edge_connector": ((-34, 34), (49.5, 60), (22, 34), False),
    "microbit": ((-30, 30), (46, 56), (60, 72), False),
    "mb_buttons": ((12, 28), (53, 58), (44, 52), True),
    "wheel": ((34, 58), (-27, 27), (30, 53), True),
}


def measure(scan, x, y, h):
    out = {}
    for name, (xr, yr, zr, mir) in PARTS.items():
        r = region(x, y, h, xr, yr, zr)
        if mir:
            l = region(x, y, h, (-xr[1], -xr[0]), yr, zr)
            out[name] = {"right": r, "left": l}
        else:
            out[name] = r
    return out


def main():
    res = {"duo": measure("duo", *load_duo()), "1104": measure("1104", *load_1104())}
    json.dump(res, open(HERE / "scan" / "pro_measurements.json", "w"), indent=1)
    for name in PARTS:
        for scan in res:
            r = res[scan][name]
            for side, v in (r.items() if r and "right" in r else [("", r)]):
                if v is None:
                    print(f"{name:20s} {scan:5s} {side:5s} -")
                    continue
                print(f"{name:20s} {scan:5s} {side:5s} x {v['x'][0]:7.2f} {v['x'][1]:7.2f}  y {v['y'][0]:7.2f} {v['y'][1]:7.2f}"
                      f"  top {v['top']:6.2f} med {v['median']:6.2f}  n {v['cells']}")


if __name__ == "__main__":
    main()
