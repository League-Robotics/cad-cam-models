# The gripper

One geared two-jaw gripper for LEGO robots, as a family of parts that combine:
a **frame** for the motor, a **mount** for the robot, a **caster post** for the
height, and **jaws** for what it picks up. Two printed gear arms (24T, module 1,
24 mm apart) turn the jaws: the driven arm on the motor's output, the idler arm
on a LEGO axle. Started 2026-12-10 from the earlier gripper projects, which are
in [archive/grippers/](../archive/grippers/).

![The family, every piece at the same scale](views/family.png)

## The pieces

| Piece | Versions | File | Print (`stl/`) |
|---|---|---|---|
| **Frame**, one per motor | Nezha motor | [nezha.scad](nezha.scad) | `frames/nezha_frame` |
| | 9 g servo: the main frame, one print for the two-plate robot and the Cutebot Pro | [two_plate.scad](two_plate.scad), [cutebot.scad](cutebot.scad) | `frames/9g_frame` |
| | standard servo | [standard.scad](standard.scad) | `frames/standard_frame` |
| **Gear arms** | driven: Nezha (cross hub), 9 g spline, standard spline; idler: one for every frame | [lib/jaws.scad](lib/jaws.scad), [lib/servo_frame.scad](lib/servo_frame.scad) | `arms/` |
| **Mount**, one per robot | two-plate robot block (between the plates) | two_plate.scad | `mounts/two_plate_block` |
| | Cutebot Pro tab (on the nose's two bosses) | cutebot.scad | `mounts/cutebot_tab` |
| **Caster post**, one per height | level, low, front (two-plate robot); Cutebot (also the Nezha frame's) | [lib/caster_post.scad](lib/caster_post.scad) | `posts/` |
| **Jaws**, left and right | ball, cube, low cube, short cube, can | lib/jaws.scad | `jaws/` |

Every pair of jaws fits every frame's gear arms. The two-plate robot and the
Cutebot Pro use the same frame and differ only in the mount and post.

The 9 g frame's floor can also pin flush onto the front edge of a 19 × 11
plate (2026-12-11). Its back edge alternates like a plate's edge. There are
horizontal blind holes in the floor's back face at mid-thickness: one in the
jaws' column, which sits on the plate's centre line, and one 16 to each side.
These meet the plate's edge holes at 0 and ±16. The floor's back row has no
vertical holes in those three columns (`back_edge_z` in `lib/servo_frame.scad`).

## What to print, by robot

| Robot | Prints | Also needed |
|---|---|---|
| Two-plate robot (two 11 × 19 plates, 3 units apart) | 9g_frame, two_plate_block, one post (level, low or front: cube jaws 16.4, 8.4 or 0.4 mm off the ground; not front for the can jaws), 9g_spline_arm, idler_arm, a pair of jaws | 9 g servo and its two tab screws, a 3L LEGO axle, an EV3 ball caster, 2L friction pins, glue |
| Cutebot Pro | 9g_frame, cutebot_tab, post_cutebot, 9g_spline_arm, idler_arm, a pair of jaws | 9 g servo and its two tab screws, a 3L axle, 2 M3 socket-head screws, an EV3 ball caster, 2L pins (7 to join the prints, 2 for the caster, 4 for the jaws), glue |
| Nezha motor | nezha_frame, post_cutebot, nezha_drive_arm, idler_arm, a pair of jaws | Nezha motor, two 2L axles, an EV3 ball caster, 2L pins |
| Standard servo | standard_frame, standard_spline_arm, idler_arm, a pair of jaws | standard servo and four M3 self-tapping screws, a 2L axle, 2L pins |

`bash gripper/make.sh [frames arms mounts posts jaws]` exports them all into
`stl/` (also run by `tools/make_parts.sh gripper`).

`uv run gripper/plate.py` lays out the Cutebot Pro set (frame, tab, post, both gear
arms, paddle (`cube`) and can jaws) in `stl/plates/`: `cutebot_set` on one bed, or
`cutebot_set_body` and `cutebot_set_arms` for two printers.

## The Nezha frame

`nezha.scad` is the Nezha frame (the user's Part Designer frame,
`scad/models/nezha_frame.stl`) with its front redone so the Cutebot post pins
on (2026-12-10). With its arm layer placed where the 9 g gripper's is on the
Cutebot, the same post and caster fit, and the jaws are 4.0 mm off the ground:

- a land 2.1 mm proud and 4 units wide, centred on the jaws, so the post's
  back face sits at the gear teeth's reach plus 1, as on the 9 g frame;
- two blind pin holes, 8 deep and 16 apart, centred on the jaws (the frame's
  hole columns are half a unit off the jaws' centre, so its old front-edge
  holes were 4.1 mm off);
- the old front-edge holes and the two cross holes under the land filled;
- one cross hole re-drilled clean: Part Designer had left a ledge in it.

Pictures: [views/](views/) (`nezha_caster_iso`, `nezha_caster_side`,
`nezha_frame_front`, `nezha_frame_top`). Checks in `nezha.scad`: `part =
"clash"` (the cube and ball jaws clear from closed to 60°; the low cube jaws
hit the motor past about 29°, as before), `"hole_wall"`, `"pin_fit"`,
`"caster_fit"`.

## Open

- **A mount for the Nezha frame.** Its back-plate holes are half a hole
  spacing (4 mm) to the side of the 9 g frame's and 1.1 mm lower, so neither
  the block nor the tab pins on. It needs its own mount; which robot it goes
  on decides which. Picture: [views/mount_holes.png](views/mount_holes.png).
- **A caster post for the standard servo frame**: the posts don't fit it yet
  (the user, 2026-12-10: may be redone later).

## Files

- `two_plate.scad`, `cutebot.scad`: the 9 g frame on each robot, with the
  mount, post, caster and robot (each file's header has its parts, checks and
  coordinates). Unchanged from `block_gripper.scad` and `cutebot_gripper.scad`.
- `nezha.scad`: the Nezha frame and its post, in the Cutebot's robot
  coordinates. `standard.scad`: the standard servo set.
- `lib/gears.scad` (gear sector, the Nezha frame from the mesh),
  `lib/jaws.scad` (gear arms and the swappable jaws), `lib/servo_frame.scad`
  (the servo frames and spline arms), `lib/caster_post.scad`: the shared code,
  moved here unchanged from `scad/gripper.scad`, `swap_gripper.scad`,
  `servo_gripper.scad` and `caster_post.scad`. `tilt9g/` and
  `scad/cutebot_cage.scad` use them too.
- Viewers (served by `tools/serve_views.sh` on http://127.0.0.1:8768/):
  `view/gripper_nezha.html`, `view/block_gripper_{level,low,front}.html`,
  `view/cutebot_gripper.html` (`tools/make_views.sh nezha robot_level
  robot_low robot_front cutebot`).
- Pictures: `tools/gripper_pics.py` draws `views/`.

Every print was compared with the old project's export of the same part
when the project was set up (same volume and triangles).

## Design notes

The notes these files had in the repo README, carried over as they were (they
use the old file names in places):

| File | What |
|---|---|
| `lib/gears.scad` (was `scad/gripper.scad`) | Gear sector, original ring arm, Nezha 1U frame (library) |
| `lib/jaws.scad` (was `scad/swap_gripper.scad`) | Gear arms (`nub` in the code) and the can / cube / ball extension arms. The can ring's rear ends (where it completes the circle inboard of the beam) are cut flat `ring_trim` (3.1) up from their lowest point so the closed arms clear the Cutebot gripper's caster beam (2026-10-29; 0 for the full ring), the cut meeting the base's inner face with a `ring_trim_r` (2) fillet. The ring is turned `can_ring_rot` (15) on the arm and then `can_ring_open` (5) about the axle relative to the stub (2026-10-29: the halves concentric with the arms 5 open), so gripper.scad's unchanged tips (10 mm thinned on opposite faces) meet on the centre line at theta 6.8, the halves are concentric at 5 and the tips lap fully at 4.3, the closing limit (past it the thick parts jam; the lap grows 3.9 mm per degree); `view/cutebot_can_ring.png` shows the ring closing |
| `nezha.scad` (replaces `scad/nezha_gripper.scad`, now in `archive/grippers/scad/`) | Nezha set: assembly, parts, `clash` check |
| `lib/servo_frame.scad` (was `scad/servo_gripper.scad`) | Servo sets (`servo = "standard"` or `"9g"`): assembly, parts, `clash` check; `jaw = "ring"` gives the old one-piece arms. `centred = true` (9 g, 2026-10-28, used by the block and Cutebot grippers): the hole grid centred on the gear mesh (`grid_z`, 6 columns about `mesh_z`; the axles sit 1.5 units off it, so the axle row keeps only the holes 12 from an axle), the wall behind the arm layer a full unit (`wall_t`) with a 4th row of holes (`lego_y`), the top plate's rows 3.9 in from the back face (`top_rows_x`: the axles 1.9 ahead of the first) and its front face one row further out at the gear teeth's reach, with blind holes (`front_hole_depth`, `front_skip`) in it for a caster or a part pinned on ahead. The default keeps the original frames unchanged |
| `lib/caster_post.scad` (was `scad/caster_post.scad`) | The caster post (2026-10-28): a separate flat print for the grippers that stand on the EV3 ball caster ahead of the jaws (since 2026-10-29 every stance of the block gripper and the Cutebot gripper has one, its name etched in its top). Its back face is the centred frame's front face (the gear teeth's reach); two blind pin holes mate with the floor's front-face holes at x = +-8, two more in its front take the caster's pins; the post is a box from the floor's bed face or the beam's bottom up to the beam's top or the floor's top, with a pocket in its front for the caster's housing, which widens behind the beam face below the beam (`housing_prof`, from the caster model; the user measured its widest, 8.3), and `post_depth_for(floor_z, caster_top_z, min_depth)` makes it as shallow as the mating holes allow: `pin_wall` (0.8) between their bottoms and the pocket, or 8 + wall + 8 when they share a height band with the caster's pin holes (16.8), and at least `min_depth`: `post_min_depth(arm_z, caster_top_z)` gives `ring_post_depth` (17) when the beam is in the arm layer, which the closed can arms' trimmed ring ends need (so 17.0 on the Cutebot and the low stance, 17.55 on front, where the housing wants more). Also the caster model, `caster_on_post`, a 2L pin model and the mating pins. `caster_post(y_face, floor_z, pin_x, caster_top_z, min_depth, label)` in place, `caster_post_print` on its back face (every hole vertical) |
| `two_plate.scad` (was `scad/block_gripper.scad`) | The 9 g gripper on the front of the two-plate robot (plates 3 units apart on the Nezha motors), since 2026-10-29 built from the Cutebot gripper's pieces: three flat prints pinned with 2L pins and glued. The frame is the centred 9 g frame turned over (the same print as the Cutebot's, unlabelled: floor of pin holes ahead of the robot, jaws centred on the plate with the axles at x = +-12, a full-unit back wall with 4 rows x 6 columns of holes facing the robot). The block (5 wide x 3 deep x 2 high; 3 with `sensor_mount = "under"`) sits between the plates on the front 3 rows, 10 pin holes down through its back two rows into the top plate (and the bottom plate when 3 high), and its front row given over to two rows of 5 blind holes in its front face that pin into two of the frame's wall rows. The frame's height is which wall rows meet the block's (`stance`: rows 8 apart, so the old 0 / 4.15 / 15.4 drops became 1 / 9 / 17): `"level"` the 2nd and 3rd rows (wall top 43, the floor 0.9 below flush, the top row pins into the top plate's edge holes at x = 0, +-16; cube paddles 16.4 off the ground), `"low"` the top two rows (wall top 35; the bottom row into the bottom plate's edge holes; paddles 8.4), `"front"` the top row on the block's lower row (wall top 27; the 3rd row into the bottom plate's edge holes; paddles 0.4). The caster post (`caster_post.scad`, one per stance with its name etched) pins into the floor's front-face holes at x = +-8 with the caster's beam top 28 over the ground: 16.8 / 17.0 / 17.55 deep. The can arms close clear of the caster in level and low (checked at theta 5 and 4.3); not in front, where the arm layer is under the beam and the ring's rear ends hit the housing's flare however the post is placed, so front is for the cube paddles. `sensor_mount = "top"` (the cans plate, the default; the block clears the sensor's parts) or `"under"` (the 3x4 plate). `part = "frame"` / `"block"` / `"post"` in place, `"print_*"` on the bed, `"clash"` / `"arm_clash"` / `"fit"` / `"caster_fit"` / `"block_fit"` check the arms / the arms against each other / the sensor / the caster / the block (`"clash_view"`, `"ring_view"` as the Cutebot's); `show` exports each component in place; `tools/robot_pics.py` makes `view/block_gripper_stances.png` (the three stances, labelled) and `view/block_gripper_pieces.png` (the prints); viewers `view/block_gripper_{level,low,front}.html` (the can arms unticked; Jaws slider) |
| `cutebot.scad` (was `scad/cutebot_gripper.scad`) | The 9 g gripper on the front of the Elecfreaks Cutebot Pro, with its own caster (2026-10-28, replacing the user's hacked servo-kit gripper). Three prints, each flat, pinned together with 2L friction pins and glued: the frame (the centred 9 g frame turned over: floor of pin holes ahead of the nose, servo up, the full-unit back wall's 4 × 6 holes facing the nose; prints on its back wall; since 2026-10-29 the same print as the block gripper's, unlabelled), the tab (a 5-hole beam-shaped plate on the nose over its two bosses: counterbored M3 holes at x = +-8, pin holes at 0, +-16, and 5 pin holes in its front edge into one wall row, `tab_row`; prints flat) and the caster post (`caster_post.scad`, pinned into the floor's front-face holes at x = +-8, the EV3 caster on its front, "Cutebot" in its top; prints on its back face). Robot coordinates: X across, Y back from the nose's tip, Z up from the ground. `front_h` = 18.6 (the chassis PCB's underside at the front, measured, for level), `nose_t` = 1.5 (the PCB; the tab lies on it) and `boss_h` = 1.5 (the bosses stand proud, inside the tab's holes) set the tab's height, and with `tab_row` (the top row) the frame's height in steps of a wall row (`paddle_z0` echoed: 4.0); `boss_back` (13.5, a guess) the screw holes' row. `part = "frame"` / `"tab"` / `"post"` in place, `"print_*"` on the bed, `"clash"` / `"arm_clash"` / `"caster_fit"` check the arms against the pieces / each other / the caster (`"clash_view"` shows what the arms hit in red on the see-through assembly, `"ring_view"` colours the two swappable arms apart); `show` exports each component in place; `tools/cutebot_pics.py` makes `view/cutebot_gripper.png` (section, iso, the three prints) and `view/cutebot_can_arms.png` (the can arms closed: with `ext = "can"` they close clear of the caster, its post 17.0 deep and the ring ends trimmed, 2026-10-29); viewer `view/cutebot_gripper.html` (the can arms are in it unticked; its Jaws slider turns the arms about the axles). Prints in `grippers/block_gripper/` (frame, cutebot_tab, post_cutebot) |
