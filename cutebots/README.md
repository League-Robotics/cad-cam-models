# Cutebots

Models of the two Elecfreaks micro:bit robots, the **Cutebot Pro** and the round
**Cutebot**, for laying out robots and designing parts that fit them (started
2026-12-11). **First draft.** No CAD from Elecfreaks or anyone else turned up
(GrabCAD, Thingiverse, Printables, Onshape, the Elecfreaks wiki: 2026-12-11), so
these are built from our own scan.

Open `view/pro.html` or `view/cutebot.html` (3D viewer; tick **Scan surface**
to see the raw scan over the model). Pictures: `img/`.

## Where the numbers come from

The Carvera line-laser scan of both robots side by side, 2026-11-05
(`/Volumes/Proj/proj/robot-projects/carvera/projects/cutebot-duo`): a 0.5 mm
height map, and hole centres and diameters measured with the laser cross
(about 0.1 mm rms on the Pro's grid). The Pro's earlier scan (2026-11-04,
`projects/cutebot-pro`) agrees with it to within 0.5 mm.

| | Measured from the scan | Not known yet |
|---|---|---|
| Both | Deck outlines and heights, sockets, the battery box, holes and bosses, wheel size and position, the micro:bit's position | Everything under the lower deck (caster, line sensors); the inside of the body under the upper deck (modelled as solid); colours |
| Cutebot Pro | Holes on an 8 mm LEGO grid: 6 pin holes, 4 threaded bosses, 4 screw heads on the upper deck, 4 inserts on the lower deck | Screw size (M3?) |
| Cutebot | Round deck 85.5 across (Elecfreaks: 85.68), 2 pin holes, 1 threaded hole (its mirror twin is assumed), 4 corner screws, 2 lower-deck inserts | Several small holes in the top deck's front row |

The scan sees only from above. So every layer is an **envelope**: a solid from the
deck below it up to its measured top. That is right for clearances, but the real
robot has gaps and overhangs the model fills in.

## Frame

+x the robot's right, +y forward (the micro:bit end), +z up, mm. The origin is
on the ground, on the centreline, under the wheel axle. For the Pro this is the
frame of `projects/cutebot-pro/README.md` in the Carvera project (its 8 mm grid).

## Files

| File | What |
|---|---|
| `cutebots.scad` | The model: `-D 'robot="pro"'` or `"cutebot"`, `part=` one component or `all`. Key dimensions are the tables at the top |
| `scan_extract.py` | Scan → robot frame → layer outlines (mirrored about the centreline to cancel noise, smoothed, traced). Writes `scan/` |
| `scan/<robot>_outlines.scad` | Generated outlines and holes, included by `cutebots.scad` |
| `scan/<robot>.json`, `_relief.npz`, `_check.png` | Outlines, holes and frame; the height map in the robot frame; outlines drawn over the scan |
| `build.py` | STLs (`stl/<robot>/`), the picture (`img/`) and the viewer (`view/`) |

Rebuild:

    uv run cutebots/scan_extract.py     # only if the scan or the extraction changed
    uv run cutebots/build.py [pro] [cutebot]

## To finish it

- Photos of each robot from the side, front, back and underneath (with a ruler)
  give the caster, the underside and the body's real sides.
- Caliper checks: the lower deck's thickness, the wheel width, the screw size.
