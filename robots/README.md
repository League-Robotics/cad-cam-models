# Nezha robots

Whole robots assembled from the Nezha parts collection ([../nezha_parts/](../nezha_parts/README.md))
and LEGO pieces, so that variants can be asked for and generated (started 2026-12-11).
Open [index.html](index.html) for a picture of each robot and its 3D viewer.

| Robot | File | What |
|---|---|---|
| Classic | `classic.scad` | The standard two-plate robot: motors between two 11 x 19 plates, socket ends forward, axle at row 9; the top plate a "3x3" cut plate turned end for end (hole at rows 12-14); the brick over the wheels, its back end just over the hole; reflectance sensor back up on the bottom plate's front edge, its cans just ahead of the plate; EV3 ball caster on the caster drop plate (`scad/caster_drop_plate.scad`) standing 14 ahead of the plate on long pins; corner spacers at the back |
| Gripper | `gripper.scad` | The same chassis with the 9 g servo gripper (ring jaws) from `gripper/two_plate.scad` on the front, the motors' outputs forward (axle at row 7), the brick across the back |
| Portal | `portal.scad` | A student design: a purple 9 x 12 panel under and a blue 11 x 12 deck over the motors (outputs forward, axle at row 5, faces on the deck's edge), the brick behind the axle (its centre between the wheels and the caster), two printed U supports over it (legs on the deck's outer columns, L-feet pinned into the deck), the cube-paddle gripper on the front, the caster on a bar at the back |

All are FIRST DRAFTS from the photos in `ref/nezha_parts/` (the un-prefixed ones).

## How it fits together

- `lib.scad` places every part in robot coordinates (as `scad/robot_plate.scad`: X across, Y
  back from the plates' front edge, Z up from the bottom plate's cell; the ground at -24.6, on
  the wheels): the plates, the motors (`at_motor(side, axle_y, socket_fwd)`), the wheels (the red disc inside the hub's cup), the brick (`at_brick([x, y], turn)`, its bottom holes on plate holes), the
  sensors, the caster, spacers and pins. The Nezha parts are imported from
  `nezha_parts/stl/`, so build the collection first.
- A robot file sets its layout (rows, turns, which plate cuts) and draws each component under
  `show`, so each can be exported on its own for the viewer.
- `build.py` exports each robot's components to `stl/<slug>/`, renders `img/<slug>.png`, packs
  `view/<slug>.html` and writes `index.html`. Pieces from another design
  (`gripper/two_plate.scad`) are exported into `src/` first with that design's settings.

    uv run nezha_parts/build.py     # the parts (once, or after a part changes)
    uv run robots/build.py [classic gripper]

To make a variant, copy a robot file, change its layout, and add an entry to `ROBOTS` in
`build.py` with its components' colours.
