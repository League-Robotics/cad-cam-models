#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy", "scikit-image", "shapely", "matplotlib"]
# ///
"""Turn the Carvera scan of the two Cutebots into clean outlines for the models.

    uv run cutebots/scan_extract.py [--grid PATH] [--holes PATH]

Source: the 2026-11-05 "Cutebot duo" line-laser scan in the Carvera project
(robot-projects/carvera/projects/cutebot-duo): one 0.5 mm height map with both
robots on the bed, and the hole centres measured with the laser cross.

For each robot it writes, in the robot's own frame (below):
  scan/<robot>_relief.npz     the height map resampled into the robot frame (raw, NaN = no data)
  scan/<robot>.json           layer outlines, hole positions, wheel fit
  scan/<robot>_outlines.scad  the outlines as OpenSCAD polygons (generated: don't edit)
  scan/<robot>_check.png      outlines and holes drawn over the shaded scan

Robot frame: +x the robot's right, +y forward (the micro:bit end), +z up, mm.
Origin on the ground, on the centreline, under the wheel axle.
  - Cutebot Pro: the frame of projects/cutebot-pro/README.md (its 8 mm LEGO grid,
    from the hole fit in holes.json; the axle is within 1 mm of y = 0).
  - Cutebot: the centreline from the hole pairs and the round deck, the axle from
    the wheel profiles.

Each layer outline is the region at or above a height (wheels cut away), closed,
mirrored about the centreline and averaged with itself (the robots are
symmetric; this halves the scan noise and fills one-sided shadows), then traced
and simplified to 0.35 mm.
"""
import argparse
import json
from pathlib import Path

import matplotlib
import numpy as np
from matplotlib.colors import LightSource
from scipy import ndimage, optimize
from shapely.geometry import Polygon
from skimage import measure

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
CARVERA = Path("/Volumes/Proj/proj/robot-projects/carvera/projects/cutebot-duo")
CELL = 0.5  # mm, the output grid

ROBOTS = {
    "cutebot_pro": {
        "name": "Cutebot Pro",
        "xr": (-70, 70), "yr": (-50, 110),
        # wheels: cut from every layer (|x| beyond, |y| within)
        "wheel_cut": (36.0, 27.5),
        # layer name: height threshold (mm above the bed)
        "layers": {"lower": 15.0, "mid": 26.0, "upper": 33.0, "battery": 52.0},
    },
    "cutebot": {
        "name": "Cutebot",
        "xr": (-55, 55), "yr": (-35, 70),
        "wheel_cut": (29.0, 19.0),
        "layers": {"lower": 9.0, "parts": 16.0, "upper": 30.0, "battery": 45.0},
    },
}


def load(grid_path):
    d = np.load(grid_path)
    g, o, c = d["grid"], d["origin"], float(d["cell"])
    return g, o, c


def frame_pro(holes):
    """Map -> robot transform for the Pro from its 8 mm grid fit."""
    fit = holes["cutebot_pro_grid"]
    th = np.radians(fit["angle_deg"])
    u = np.array([np.cos(th), np.sin(th)])       # grid i axis in the map
    v = np.array([-np.sin(th), np.cos(th)])      # grid j axis
    centre = np.array(fit["origin"]) + 2 * 8 * u - 3 * 8 * v   # grid (2, -3)
    # robot +x = map -i, robot +y = map -j (the robot faces map -y)
    return centre, -u, -v


def frame_cutebot(g, o, c, holes):
    """Map -> robot transform for the round Cutebot: centreline from the screw pairs, axle from the wheels."""
    H = {h["id"]: np.array(h["xy"]) for h in holes["holes"]}
    pairs = [("H18", "H19"), ("H23", "H24"), ("H26", "H27")]
    angs = [np.arctan2(*(H[a] - H[b])[::-1]) for a, b in pairs]   # a is on map +x
    th = float(np.mean(angs))
    mids = np.array([(H[a] + H[b]) / 2 for a, b in pairs])
    u = np.array([np.cos(th), np.sin(th)])
    v = np.array([-np.sin(th), np.cos(th)])
    x_c = float(np.mean(mids @ u))
    # axle: circle fits to the wheel profiles (height vs y), averaged
    ys = o[1] + (np.arange(g.shape[0]) + .5) * c
    xs = o[0] + (np.arange(g.shape[1]) + .5) * c
    X, Y = np.meshgrid(xs, ys)
    axles = []
    for x0, x1 in [(-30, -18), (-118, -105)]:
        sel = (X > x0) & (X < x1) & (Y > -80) & (Y < -15)
        yy, hh = [], []
        for y in np.unique(Y[sel]):
            val = g[sel & (Y == y)]
            val = val[np.isfinite(val)]
            if len(val) > 3:
                yy.append(y), hh.append(np.percentile(val, 80))
        yy, hh = np.array(yy), np.array(hh)
        k = hh > 20
        q = optimize.least_squares(lambda q: np.hypot(yy[k] - q[0], hh[k] - q[1]) - q[2], [-45, 18, 20]).x
        axles.append(q)
    ax_y = np.mean([q[0] for q in axles])
    # the point on the centreline (x_c*u + t*v) at the axle's map y
    t = (ax_y - x_c * u[1]) / v[1]
    centre = x_c * u + t * v
    wheel = {"radius": round(float(np.mean([q[2] for q in axles])), 2),
             "axle_z": round(float(np.mean([q[1] for q in axles])), 2)}
    return centre, -u, -v, wheel


def resample(g, o, c, centre, ex, ey, xr, yr):
    """Height map in the robot frame: robot (x, y) -> map centre + x*ex + y*ey."""
    rx = np.arange(xr[0] + CELL / 2, xr[1], CELL)
    ry = np.arange(yr[0] + CELL / 2, yr[1], CELL)
    RX, RY = np.meshgrid(rx, ry)
    mx = centre[0] + RX * ex[0] + RY * ey[0]
    my = centre[1] + RX * ex[1] + RY * ey[1]
    col = (mx - o[0]) / c - .5
    row = (my - o[1]) / c - .5
    valid = np.isfinite(g)
    gz = np.where(valid, g, 0.0)
    h = ndimage.map_coordinates(gz, [row, col], order=1, cval=0.0)
    w = ndimage.map_coordinates(valid.astype(float), [row, col], order=1, cval=0.0)
    h = np.where(w > 0.5, h / np.maximum(w, 1e-9), np.nan)
    return rx, ry, h


def to_robot(p, centre, ex, ey):
    d = np.asarray(p) - centre
    return np.array([d @ ex, d @ ey])   # ex, ey are unit and orthogonal


def layer_mask(h, rx, ry, thr, wheel_cut):
    RX, RY = np.meshgrid(rx, ry)
    f = ndimage.median_filter(np.nan_to_num(h, nan=-5.0), size=3)
    m = f >= thr
    m &= ~((np.abs(RX) > wheel_cut[0]) & (np.abs(RY) < wheel_cut[1]))
    m = ndimage.binary_closing(m, iterations=2)
    m = ndimage.binary_opening(m, iterations=1)
    m = ndimage.binary_fill_holes(m)
    # mirror about x = 0: the grid is symmetric about 0 by construction
    s = ndimage.gaussian_filter((m.astype(float) + m[:, ::-1]) / 2, 1.5) >= 0.5
    lab, n = ndimage.label(s)
    if n == 0:
        return s, []
    sizes = ndimage.sum(s, lab, range(1, n + 1))
    keep = [i + 1 for i, sz in enumerate(sizes) if sz * CELL * CELL >= 6.0]   # drop specks under 6 mm²
    return np.isin(lab, keep), keep


def trace(m, rx, ry):
    """Outer polygons of a mask, in robot mm, simplified."""
    pad = np.pad(m, 1).astype(float)
    polys = []
    for cnt in measure.find_contours(pad, 0.5):
        r, cidx = cnt[:, 0] - 1, cnt[:, 1] - 1
        x = rx[0] + cidx * CELL
        y = ry[0] + r * CELL
        p = Polygon(np.c_[x, y])
        if not p.is_valid:
            p = p.buffer(0)
        if p.area < 6.0:
            continue
        p = p.simplify(0.35, preserve_topology=True)
        polys.append(p)
    # keep outer rings only (fill_holes already removed inner ones)
    polys.sort(key=lambda p: -p.area)
    out = []
    for p in polys:
        if not any(q.contains(p) for q in out):
            out.append(p)
    return out


def ring(p):
    xy = np.asarray(p.exterior.coords)[:-1]
    if Polygon(xy).exterior.is_ccw is False:
        xy = xy[::-1]
    return [[round(float(a), 2), round(float(b), 2)] for a, b in xy]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--grid", default=str(CARVERA / "out/scan/grid.npz"))
    ap.add_argument("--holes", default=str(CARVERA / "results/holes.json"))
    a = ap.parse_args()
    g, o, c = load(a.grid)
    holes = json.load(open(a.holes))
    out = HERE / "scan"
    out.mkdir(exist_ok=True)

    for key, R in ROBOTS.items():
        extra = {}
        if key == "cutebot_pro":
            centre, ex, ey = frame_pro(holes)
        else:
            centre, ex, ey, extra["wheel_fit"] = frame_cutebot(g, o, c, holes)
        rx, ry, h = resample(g, o, c, centre, ex, ey, R["xr"], R["yr"])
        np.savez_compressed(out / f"{key}_relief.npz", height=h.astype(np.float32), x=rx, y=ry, cell=CELL)

        hl = []
        for hh in holes["holes"]:
            if hh["robot"] != key.replace("_", "-"):
                continue
            xy = to_robot(hh["xy"], centre, ex, ey)
            hl.append({"id": hh["id"], "xy": [round(float(xy[0]), 2), round(float(xy[1]), 2)],
                       "z_rim": hh["z_rim"], "d": hh["diameter"], "type": hh["type"]})

        layers = {}
        names = list(R["layers"])
        RX, RY = np.meshgrid(rx, ry)
        for li, (name, thr) in enumerate(R["layers"].items()):
            m, _ = layer_mask(h, rx, ry, thr, R["wheel_cut"])
            nxt = R["layers"][names[li + 1]] if li + 1 < len(names) else 1e9
            polys = trace(m, rx, ry)
            tops = []
            for p in polys:
                inside = measure.points_in_poly(np.c_[RX.ravel(), RY.ravel()], np.asarray(p.exterior.coords)).reshape(h.shape)
                v = h[inside & np.isfinite(h) & (h >= thr) & (h < nxt)]
                # the layer's own surface: the median of its cells below the next layer up
                tops.append(round(float(np.median(v)), 2) if v.size else thr)
            layers[name] = {"threshold": thr, "polygons": [ring(p) for p in polys], "tops": tops, "n": len(polys)}

        # the micro:bit: the thin strip in the top layer, across the robot (the battery is the long box)
        top_name = names[-1]
        strips = [(p, t) for p, t in zip(layers[top_name]["polygons"], layers[top_name]["tops"])
                  if np.ptp(np.array(p)[:, 1]) < 12]
        if strips:
            p = np.array(strips[0][0])
            sel = (RX >= p[:, 0].min()) & (RX <= p[:, 0].max()) & (RY >= p[:, 1].min()) & (RY <= p[:, 1].max())
            v = h[sel & np.isfinite(h)]
            extra["microbit"] = {"x": [round(float(p[:, 0].min()), 2), round(float(p[:, 0].max()), 2)],
                                 "y": [round(float(p[:, 1].min()), 2), round(float(p[:, 1].max()), 2)],
                                 "top": round(float(np.percentile(v, 98)), 2)}

        info = {"robot": R["name"], "source": {"grid": a.grid, "holes": a.holes},
                "frame": "+x right, +y forward (micro:bit end), +z up, mm; origin on the ground, centreline, under the axle",
                "map_centre": [round(float(v), 3) for v in centre],
                "map_ex": [round(float(v), 5) for v in ex], "map_ey": [round(float(v), 5) for v in ey],
                "holes": hl, "layers": layers, **extra}
        json.dump(info, open(out / f"{key}.json", "w"), indent=1)

        with open(out / f"{key}_outlines.scad", "w") as f:
            f.write(f"// {R['name']}: layer outlines from the Carvera scan (cutebots/scan_extract.py). Generated: don't edit.\n")
            f.write("// Robot frame: +x right, +y forward, mm; origin under the axle on the centreline.\n")
            for name, L in layers.items():
                f.write(f"// {name}: everything at or above {L['threshold']} mm, wheels cut away\n")
                f.write(f"{key}_{name} = {json.dumps(L['polygons'])};\n")
                f.write(f"{key}_{name}_tops = {json.dumps(L['tops'])};  // each polygon's surface height\n")
            f.write(f"{key}_holes = {json.dumps([[h['id'], h['xy'][0], h['xy'][1], h['z_rim'], h['d'], h['type']] for h in hl])};\n")

        # check picture
        fig, axp = plt.subplots(figsize=(9, 9 * (R["yr"][1] - R["yr"][0]) / (R["xr"][1] - R["xr"][0])))
        f_ = np.nan_to_num(h, nan=-3)
        rgb = LightSource(315, 45).shade(f_, cmap=plt.cm.turbo, vmin=-3, vmax=70, vert_exag=2, blend_mode="soft")
        axp.imshow(rgb, origin="lower", extent=[rx[0] - CELL / 2, rx[-1] + CELL / 2, ry[0] - CELL / 2, ry[-1] + CELL / 2])
        cols = ["white", "black", "magenta", "yellow", "cyan"]
        for (name, L), col in zip(layers.items(), cols):
            for i, poly in enumerate(L["polygons"]):
                pp = np.array(poly + poly[:1])
                axp.plot(pp[:, 0], pp[:, 1], color=col, lw=1, label=name if i == 0 else None)
        for hh in hl:
            axp.add_patch(plt.Circle(hh["xy"], hh["d"] / 2, fill=False, color="red" if hh["type"] == "screw" else "blue"))
        axp.axhline(0, color="w", lw=.5, ls=":"), axp.axvline(0, color="w", lw=.5, ls=":")
        axp.set_title(f"{R['name']}: scan in the robot frame, layer outlines")
        axp.legend(loc="lower right", fontsize=8)
        fig.savefig(out / f"{key}_check.png", dpi=110, bbox_inches="tight")
        plt.close(fig)
        print(key, "centre", centre.round(2), {n: L["n"] for n, L in layers.items()}, "holes", len(hl), extra)


if __name__ == "__main__":
    main()
