# Geared grippers

Two-jaw LEGO-compatible grippers driven by a pair of meshing 24T gears. The
gears are molded into short **gear arms** that stay in the frame. The jaws are
swappable **extension arms** that pin onto each gear arm's stub with two 2L
LEGO friction pins, 16 mm (2 studs) apart. The pins point at the other jaw, so
gripping pushes the arm further onto them.

## The gripper: `gripper/`

Since 2026-12-10 the grippers are one project, [gripper/](gripper/README.md):
three frames (Nezha motor, 9 g servo, standard servo), a mount per robot
(two-plate robot block, Cutebot Pro tab), a caster post per height, and the
jaws, with its own sources, prints (`gripper/stl/`, `bash gripper/make.sh`)
and pictures. The earlier gripper projects are in `archive/grippers/`.

## Nezha parts collection: `nezha_parts/`

Models of the parts Nezha robots are built from (brick, motor, 80 mm wheel hub,
reflectance and colour sensors), for laying out whole robots. See
[nezha_parts/README.md](nezha_parts/README.md); `nezha_parts/index.html` is the
contact sheet, rebuilt with `uv run nezha_parts/build.py`.

## Nezha robots: `robots/`

Whole robots assembled from the parts collection and LEGO pieces (the classic
two-plate robot, and the same with the servo gripper), to generate variants
from. See [robots/README.md](robots/README.md); `robots/index.html` shows them,
rebuilt with `uv run robots/build.py`.

## Cutebots: `cutebots/`

Models of the Elecfreaks Cutebot Pro (part by part, second draft, from
Elecfreaks' render, two Carvera scans and photos) and the round Cutebot
(first draft, envelopes from the scan), 2026-12-11. See
[cutebots/README.md](cutebots/README.md); `cutebots/view/` has the 3D viewers,
rebuilt with `uv run cutebots/build.py`.

## Tag hats: `tag_hats/`

Plates for the printed tag labels (2026-12-17): the pinned tag hat (two 7-hole beams and a 7 x 7
flat, pinned down to the robot; draft, not printed) and Eric's two lift-off Tinkercad hats (the
nameplate on four pegs, the can hat). See [tag_hats/README.md](tag_hats/README.md);
`bash tag_hats/make.sh`.

## Other printable parts: `grippers/`

| Folder | What | Parts |
|---|---|---|
| `brick_frame/` | The cage round the Nezha brick (`scad/brick_frame.scad`, 2026-11-02): four flat prints, each on its outer face, put together with 11 2L pins | `plate` (all four on one bed, 122 x 114), or one at a time: `side_j`, `side_iic`, `end_bar` (print two) |
| `pi_frame/` | The open frame round a Raspberry Pi (`scad/pi_frame.scad`, 2026-11-03): five flat prints, 8 2L pins; weld the Pi onto the base's posts | `plate` (all five on one bed, 114 x 164), or `base`, `window` (print two), `top_bar` (print two) |
| `hwline_case/` | HWLine: the snap-in LEGO tray for the HiWonder 8-channel line follower (`scad/hwline_case.scad`, first draft 2026-12-08): one print, underside down, no supports; `views.png` is its four-view | `hwline_case` |
| `technic_plate/` | A flat Technic plate, 19 x 3 cells, one unit thick (`scad/technic_plate.scad`, first draft 2026-12-13; two printed the same day, PLA, 0.20 mm, A1, no supports, both came out well): used like a VEX IQ plate, but on the LEGO grid. A pin hole through every cell; round the edge every other cell has a horizontal hole instead, as on the bought 11 x 19 plate. Prints flat, no supports, ~22 g; `views.png` and `detail.png` (`uv run tools/technic_plate_pics.py`). `-D cols=.. -D rows=..` for other sizes | `technic_plate_19x3` |
| `pi_camera_case/` | (`scad/pi_camera_case.scad`, printed and assembled 2026-12-13, except `lid_small` and the enlarged insert holes, which are not printed yet): a thin side-vented case for a Raspberry Pi 4 or 5 with the camera inside, its lens through the lid, and a 1/4-20 heat-set insert on its back, for a camera positioning rig. Pi and camera go on melt-down plastic rivets; the lid has four M3 screws. The Pi's Ø6 supports have a blind Ø0.8 pilot hole up the middle so they slice solid (2026-12-18, not yet printed). All prints flat, no supports; `parts.png` is the labelled sheet (`uv run tools/pi_camera_case_pics.py`), `view/pi_camera_case.html` the viewer (`make_views.sh picamera`) | `case`; `lid_large` (38 mm boards with an M12 lens, holes 34 apart, 1.95 across) or `lid_small` (25 x 24 Pi camera modules); `mount`; `keys` (both) |
| `pi_camera_mount/` | (`scad/pi_camera_mount.scad`, draft v3 2026-12-15; printed 2026-12-17 on catmull, PLA, 0.20 mm, no supports, 25 min, 5 g; not yet tried on the camera): a base with 3 x 3 LEGO holes from below and a small margin, 26 x 26.8, covered on top, holding a 25 x 24 Camera Module 3 (Arducam 12 MP, IMX708) facing straight up, its lens over the middle hole, on four weld posts: 6 mm standoffs so the ribbon comes out underneath, Ø2 pins to melt down over the board, spaced as on Eric's old Tinkercad mount (20.9 x 12.55). The board's outline is from Raspberry Pi's drawing. One print, flat, no supports; `drawing.png` and `views.png` (`uv run tools/pi_camera_mount_pics.py`), viewer `view/pi_camera_mount.html` (`make_views.sh picameramount`) | `pi_camera_mount` |
| `battery_holder_base/` | (`scad/battery_holder_base.scad`, mockup 2026-12-15, not printed): a one-unit LEGO base, 10 x 11 cells, 79.6 x 87.6, under a 4 x 18650 holder with solder tabs (78.3 x 76.8 x 20.88, Eric's calipers; photos in `ref/battholder/`). Eight posts hold it 4 up, the length of its tabs, and the series wires run in that gap in lanes between ribs; a Ø3 pin on each post goes through the holder's hole and is melted down into its recess, a plastic rivet (solder the wires first). Each post has a blind Ø0.8 pilot hole up the middle so it slices solid (2026-12-18). The extra row has a curved tunnel for a zip tie round the two leads. No hole opens straight under a tab. One print, flat, no supports; `drawing.png` and `views.png` (`uv run tools/battery_holder_base_pics.py`), viewer `view/battery_holder_base.html` (`make_views.sh batteryholder`) | `battery_holder_base` |
| `huskylens_case/` | The LEGO tray for the DFRobot HuskyLens (`scad/huskylens_case.scad`, first draft 2026-11-14): one print, back face down, no supports; `views.png` is its four-view | `huskylens_case` |

Every STL is already in print orientation. The driven arm differs by motor
only in its hub: a LEGO cross-axle hole (`gripper/stl/arms/nezha_drive_arm`) or a
press-fit spline socket (`9g_spline_arm`, `standard_spline_arm`; the 9 g one is a
plain 4.65 mm hole). The idler arm is the same `idler_arm` everywhere.

- **Left / right:** the left extension arm goes on the driven gear arm (motor
  or spline), the right one on the idler arm.
- **Ball arms** stand on the cup and need supports under their base.
- **Cube arms** print on their outer face with the texture up.
- **Can arms** print flat.

| Arm | Holds | Closed at 0° |
|---|---|---|
| can | 66 mm can | 65 mm ring |
| cube | 26 mm foam cube | parallel paddles, 26 mm apart |
| cube_low | 26 mm foam cube, near the floor | as cube, but an open "racket" paddle (rim + diagonal ribs) 50 long × 62 tall: 16 mm further down and 8 up; swap left and right to put the 8 mm end down. On the Nezha frame it clears to ~29° open |
| cube_short | 26 mm foam cube, low mounts | as cube, paddle 32 tall (3 mm off each end), for mounts where the full paddle would reach the floor |
| ball | 40 mm ball | cylindrical cups, R 20.5 |

Clear opening, checked against frame and motor/servo for all three arms:

- Servo frames (standard and 9 g): 66°
- Nezha frame: 60°

## Viewing assemblies in the browser

`bash tools/make_views.sh [nezha|robot_level|cutebot|...] --open` builds self-contained
3D viewer pages in `view/` (three.js, STLs embedded, works from file://), one
checkbox and colour per component, and opens them in Chrome. Each assembly's
`show` parameter exports one component in place; `tools/mockup_html.py` (a part named with a leading `-` starts unticked, e.g. the can arms; a `pivot=x,y,sign` option makes it turn about that vertical axis with the Jaws slider) puts
them on one page. `bash tools/serve_views.sh` serves `view/` on http://127.0.0.1:8768/ so a page opens in VS Code's Simple Browser (file:// pages open as text there). `tools/bottom_view.py PART.stl OUT.svg` draws a part from
below on the 8 mm cell grid, for marking up changes.

## Sources

Carvera parts are moving to `/Volumes/Proj/proj/robot-projects/carvera/design/`
(read its `AGENTS.md`). The camera bracket (was `carvera_angle.scad`) and the
two-camera laser mount (was `laser_cam_mount.scad`) the dust-bay plate
(was `carvera_pi_bin.scad`) and the USB hub rack (was `usb_hub_rack.scad`) moved
there on 2026-11-06.

`scad/` holds the OpenSCAD sources:

| File | What |
|---|---|
| `lego.scad` | Include this for any LEGO Technic feature: pulls in `lib/Technic.scad` ([cfinke/Technic.scad](https://github.com/cfinke/Technic.scad): beams, pins, axles, connectors, gears) and adds `technic_pin_hole()` (exact LEGO hole, for models of real parts) and `pd_pin_hole()` / `pd_axle_hole()` (print-tuned holes from the League's Part Designer, lego3d.jointheleague.org; use these on anything we print) |
| `nezha_motor.scad` | The ELECFREAKS Nezha smart motor (2026-12-11), replacing the old mesh: the box (71.6 x 23.6 x 23.6, long edges rounded, ends square) and its holes from the old mesh, the red round output (22 x 8, cross axle, four pin holes on a 16 circle), the back boss and the 4P4C socket from the photos `ref/nezha_parts/Motor-*`. Origin on the output axis at the front face; `legacy = true` writes `models/nezha_motor.stl` in the old place (`-D legacy=true`, binary STL), which the gripper files import |
| `colour_sensor.scad` | FIRST DRAFT (2026-12-11): the ELECFREAKS PlanetX colour sensor (Colour V2.0), from the photos in `ref/nezha_parts/` scaled off the LEGO panel: 56 x 24, two two-piece brackets with four pin holes (x = +-24, y = +-8), the black lens block with four LED windows round the colour chip on the front (-Z), the 4P4C socket on the back of the -X bracket, its plug opening at the end; `pin_holes()` and `cs_holes` for parts that mount to it |
| `reflectance_sensor.scad` | The robots' 4-channel reflectance sensor with its LEGO brackets, from a scan (`models/reflectance_sensor_top_scan.stl` is a later scan of the board's top face, registered to the same coordinates on the bracket holes) (`part = "overlay"` shows `models/reflectance_sensor_scan.stl` over it); `pin_holes()` and `rs_holes` for parts that mount to it; the four cans' positions are from the top scan's solder-pad columns (2026-10-29), their TCRT5000 size from a photo |
| `robot_plate.scad` | The bought 11 x 19 Technic panel plate (LEGO 39369's shape: pin holes through every cell, a horizontal hole in from the face at every even cell round the edge) with the cut for the reflectance sensor, exactly on the cell edges: `hole = "3x4"` (columns 5-7, rows 5-8; the sensor under the plate, pinned at row 4 with its jack up through the hole and its PCB edge at the plate's front edge), `"3x3_9"` (the default and the one cut since 2026-10-30: 3x3 at rows 9-11, the sensor pinned at row 8; the user walked the hole back from 5-8 over four plates), `"cans"` (the sensor standing on top of the plate on its brackets, pinned at row 5 from below, with a pocket through the plate for its cans, one row behind the front so row 1's holes stay free, the middle two cans sharing one pocket since the 4.2 web between them did not survive the first cut, and the pockets' front edge 1.5 further forward (`can_front_ext`) since the cans did not clear it, the back edge 0.5 further back (`can_back_ext`) (2026-10-30); the cans at x = +-6 and +-30, 20.45 ahead of the bracket row, on the solder-pad columns of the top scan (2026-10-29), the body size still a guess, so `can_clear` is 1.0) or `"3x3"` (rows 6-8, the plate cut so far; its job ran 1.65 past the front cell edge, which is dropped). Cells count from the front-left corner, the plate held with its 19 side up and down. `part = "assembly"` puts the sensor in place; `"cam"` is the plate in the Carvera job's coordinates. Drawing: `view/robot_plates_drawing.png` (`tools/plate_drawing.py`), viewer `view/robot_plates.html` |
| `brick_frame.scad` | FIRST DRAFT (2026-11-01/02): a cage round the Nezha brick (`models/nezha_breakout_v2.stl`), the edges of a box, for more attachment points and to turn it any way up, e.g. stood on its motor end at the front of a robot, display and switch forward, the micro:bit's USB end up. 11 x 11 units in plan, 6 high: a ring at the brick's bottom (pinned to it), a copy at its top (4.1 over the ridge) and a post up each corner. Across, the brick's 60 is centred in 88; each side is only its outer unit, leaving 6.2 between it and the brick all round for cables, bridged only by a pad at each of the brick's side pins (2026-11-02); along, its 80 plus one unit at the motor end. The micro:bit end has posts but no bars. Holes alternate along every edge, turned 90 degrees cell to cell: rails out / up from out at each corner, posts across / out, end bars along / up from along at the middle (the posts' tops have out twice, where two alternations meet). Each of the brick's four side holes has an arch in front that is a LEGO beam's rounded end, so the bottom rail's pad at each has a beam end (`tongue_r`, `tongue_clear`) in each arch with the pin's hole through it. Four flat prints pinned with 2L pins: the J and IIC sides (windows: bottom rail, top rail, two posts; mirror images) and the end bar (x2, 9 units, out to the sides; the bottom one pins into three of the brick's five end holes). The brick's own coordinates (x along, -40 the micro:bit end; +y the J side; bottom at z = 0); `stand = true` stands it up. `part` = `"assembly"`, `"side"`, `"end_bar"`, `"print"` (each on its outer face); drawings from `tools/brick_frame_pics.py` (`view/brick_side_holes.png`, `view/brick_frame_cage.png`, `view/brick_frame_plan.png`, `view/brick_frame_stand.png`); viewers `view/brick_frame.html` and `view/brick_frame_stand.html` |
| `tilt_table.scad` | (2026-11-01) A hand-set friction tilt table for small cameras (Pi / Arduino camera boards). Two 5 x 5 plates, the same print twice, the second turned over; each has triangles standing up on its two hinge edges, apex at the axis: a fork (+x: two 2.5 tines, a 3.5 slot, a divot in each tine's inner face) and a tongue (-x, where the slot would be: 2 * `squeeze` (0.1) thicker than the slot, a 45 deg cone bump, r 2.5, 0.4 high, on each face). Turned over, each plate's tongue snaps into the other's fork: the tines clamp it, the bumps in the divots are the pivot, the squeeze is the friction. (The first draft, one ear in and one out per plate, did not clamp: the plates slid apart sideways.) Third version (2026-11-03, after the second print popped apart: the 0.4 bumps never seated, the tongue 0.2 over the slot bowed the tines out, the 0.2 teeth printed as a texture): a hole through each tine on the axis (r 2.75) instead of a divot, buttons 1.2 high (r 2.6, sides 50 deg off the face), `squeeze` 0, and teeth with 35 deg flanks from r 4.5 to r 9 (0.4 to 0.8 high), the grooves `click_clear` 0.1 deeper; between clicks each tine spreads up to 0.74 and the buttons stay 0.46 in. Fourth version (2026-11-03, the third snapped well but locked: barely movable, and not back from the limit without pliers): the teeth half as high, `click_flank` atan(tan 35 / 2) = 19.3 deg (0.2 to 0.4 high); between clicks each tine spreads up to 0.37, the buttons stay 0.83 in. The first print worked as wanted (2026-11-01). Clicks (2026-11-01): `clicks` (24) radial teeth round the axis, 15 deg apart (flat is one), `click_h` (0.2) high, from r 3 to r 7, raised on the tongue's faces and sunk as grooves in the tines'; at a click each ridge sits in a groove (just the squeeze), between clicks they spread each tine another 0.2; `clicks = 0` is the smooth table. Triangle outline (2026-11-01, fit and finish): the room the other plate leaves as it tilts, less `roll_gap` (0.4): an arc r 11.8 round the axis over the top (the other plate's underside rolls round it) and straight sides the other plate lies parallel to at the +-63 limits, landing 19.35 out (the first print had an r 6 apex and sides from the corners). Prints 31.6 tall. Knobs: `click_flank` (click strength), `clicks` (must be even), `squeeze`, `bump_h`, `tine_t`. Plates `pitch` (4) units apart when flat (a 5 x 5 x 5 block), tilt +-63 (the plates meet). Pin holes have Part Designer's taper on the bed (mounting) face; the two columns under the triangles are blind, 8 deep from that face. `part` = `"plate"` (the print), `"print"` (two on the bed), `"assembly"` (at `theta`), `"clash"`, `"bottom"` / `"top"`; prints `grippers/tilt_table/` (`make_parts.sh tilt_table`: plate, plate_x2, plate_smooth); drawing `view/tilt_table.png` (`tools/tilt_table_pics.py`); viewer `view/tilt_table.html` (Tilt slider) |
| `pi_frame.scad` | FIRST DRAFT (2026-11-03): an open frame round a Raspberry Pi, the Nezha cage's 11 x 11 footprint, 5 high, the edges of a box with holes on every face. The Pi lies flat, centred, 13.8 up on four weld posts copied from the user's Yahboom encoder mount (verified to fit: a 6 mm support 6 tall and a 2.4 mm pin 3 tall, melted down over the board; 57.7 x 48.5 apart, a little under the Pi's published 58 x 49), standing on two deck bars across the bottom at y = +-24, each post with a blind Ø0.8 pilot hole up the middle so it slices solid (2026-12-18, not yet printed); its USB and Ethernet face out of the +x end window (0.8 past the face, 1.0 under the top bar), power and HDMI out of a side window. Holes alternate cell to cell as on the cage (5 high lets the posts alternate cleanly). Five flat prints, three designs, pinned with 8 2L pins: the base (end bars, deck bars, weld posts), the window (x2, one print) and the top bar (x2). `part` = `"assembly"`, `"print"`, `"print_base"` / `"print_window"` / `"print_top_bar"`; drawings `tools/pi_frame_pics.py` (`view/pi_frame_views.png`, `view/pi_frame_plate.png`), viewer `view/pi_frame.html` |
| `cutebot_cage.scad` | DRAFT (2026-11-04, v3): a LEGO cage round the Cutebot Pro, from the laser scan (`cutebot_outline.scad`). 18 flat prints (11 designs, `_l` / `_r` mirror pairs) on one 8 mm 3D grid of cells, pinned with 85 2L pins; the nose, lobes and rails screw to the robot's M3 bosses (8 screws). A ring of walls (rear bulkhead, skirts, front sides, full-width front wall), decks over the wheels and in front of the micro:bit, the battery open. The EV3 caster and the 9 g gripper frame pin into the front wall's bottom row. `part` = `"all"`, a piece (`pieces`), `"robot"`, `"caster"`, `"pins"`, `"screws"`, `"clash"`, `"print_<piece>"`; viewer `view/cutebot_cage.html`; on the website as `cutebot-pro-cage` |
| `cute_cage.scad` | DRAFT (2026-12-11): the Cute Cage, the second, lighter cage round the Cutebot Pro, modelled from the photos of the printed one (photos.home project `cute-cage`) on the same grid, using `cutebot_cage.scad`'s plate maker, nose, robot and caster. 13 prints, 8 designs: nose and cross bar screwed to the lower deck's four bosses, a side frame ahead of each wheel (its front column the corner post, on the cross bar's end), a front bar before the micro:bit, and on top each side a rail, a 3 x 9 plate and a beam, the beam on a riser screwed to the upper deck at the robot's own screws (+-16, +-24); battery and micro:bit open; 32 2L pins, 8 M3 screws. The riser's posts and screw places are guesses (not visible in the photos). `part` as `cutebot_cage.scad`; on the website as `cute-cage` |
| `hwline_case.scad` | FIRST DRAFT (2026-12-08): HWLine, a snap-in LEGO tray for the HiWonder LineFollower_8CH v1.0, one print, 111.6 x 41.4 x 7.6 (one unit high). The board (modelled from the user's measurements; slot, hole, LED and button places scaled off the photos in `ref/hwline/`) drops in LEDs up: the tab's rear corners go under two fixed lips, then the front edge presses past two clips on the front wall, which stand where the front edge has no LED. The sensors look out 1.7 below the tray. Behind the tab a 7 x 1 bar, holes alternating, the centre one horizontal. Open below and behind the sockets, and under the 14 solder holes |
| `huskylens_case.scad` | FIRST DRAFT (2026-11-14): a LEGO tray for the DFRobot HuskyLens (SEN0305), one print, 71.6 x 55.6 x 15.6 (two units deep). The board drops in screen up between two columns (5 cells each at x = +-32, the holes alternating at the user's word: front to back in cells 1, 3, 5, two blind holes in from the side in cells 2, 4; 4 cells in the first draft) and lies camera down on two ledges and the neck behind its tab, where two M3 screws go through the tab's holes into 4 mm holes (heat-set inserts, or bolts and nuts). Under the tab, between the USB and UART cables, a 3 x 2 foot: all six holes come up from underneath, to stand the camera upright on a plate (the back row blind). The floor is a 1.6 plate behind the board with a notch for the camera (2.6 inside the back face); the floor stops at y = 14.8, below the function dial and the learn button; the columns run to y = 24, beside them. All board numbers are from the GrabCAD STEP model (`models/huskylens/`, not checked against the real board). Open: the right column covers the microSD slot. `part` = `case`, `print`, `assembly` (with `show` = `case`, `board`, `parts`, `screws`), `clash`. Viewer `view/huskylens_case.html` (`make_views.sh huskylens`), drawing `view/huskylens_case_drawing.html` (`tools/huskylens_pics.py`) |
| `raspberry_pi.scad` | An approximate Raspberry Pi 4 (board, holes, blocks for the connectors that set clearances) from the published mechanical drawing, for laying out frames: `raspberry_pi4()` |
| `tt_motor_red.scad` | FIRST DRAFT (2026-11-08): the Red TT motor with its encoder cover, the checked gearbox (`models/tt_motor/tt_gearbox.stl`) plus a modelled motor end (three sections, each a circle cut by two flats, and the connector block); the Blue TT is the same without the cover. `show` = `"gearbox"` or `"motor"`. Dimension sheet: `view/tt_motor_dims.html` (`tools/tt_motor_dims.py`). `part` splits it into four glued prints, front and back on Y = 0 and gearbox from motor at Z -25.21: `gearbox_front`, `gearbox_back`, `motor_front`, `motor_back`, each cut face down as `print_*` (`tt_motor/red_print/`), located by loose square pins and a tongue on the motor end in a slot in the gearbox; viewer `view/tt_red_print.html` |
| `tt_motor_case.scad` | MOCKUP (2026-11-08): LEGO cases for the Red TT motor, `cells` = 3 or 5 units high, 11 long. The motor lies along an 11 x 19 plate, shaft out of the robot, connector inwards; a back row of pin holes one unit deep stands on the plate and the motor hangs off its edge. 3 units: 0.75 side walls, notched round the 25 mm bulge; the cap holds by friction pegs (`retain = "pegs"`) or M3 self-tappers (`"screws"`) into the blocks past each end of the motor. 5 units: 8.6 rails above and below with pin holes on their faces; the cap has four hook arms inside the rails that click into windows. `part` = `body`, `cap`, `motor`, `plates`, `print_body`, `print_cap`, `clash_body`, `clash_cap`. Viewers `view/tt_case.html` (`make_views.sh ttcase`) |
| `models/huskylens/` | The DFRobot HuskyLens (2026-11-14): `HuskyLens.step` from GrabCAD (grabcad.com/library/df-robot_ai-huskylens-gravity-sen0305-1, a user's model), and two meshes made from it with FreeCAD, `huskylens_board.stl` (board, screen, camera) and `huskylens_parts.stl` (buttons, sockets, chips), in the STEP's frame: board centre line on x = 0, board z = 0 ... 1, camera towards +z, screen towards -z |
| `models/tt_motor/` | TT gearmotors (2026-11-08). `tt_gearbox.stl` is the gearbox and shaft the user checked against real motors (2026-11-08), one solid, Z -25.21 to +16.5, in the frame below; `tt_gearbox_original.stl` is the same mesh where it was exported. `tt_case_ref_1` and `_2` are the "TT Motors & Wheels" models a printed case proved against real motors (1 a plain TT with its clip, 2 a closed barrel with a connector block), with `_aligned` copies in the shared frame: origin on the shaft at mid-thickness, X across, Y along the shaft (nub on -Y), motor at -Z. `adafruit_3777_*` and `adafruit_3802_*` are Adafruit's plastic- and metal-gear models (MIT, Adafruit_CAD_Parts);  `uv run tools/tt_motor_dims.py` draws the numbered dimension sheets, `view/tt_motor_dims.html`; caliper corrections go in its `CORRECTIONS` |
| `models/` | Reference models the sources import: Nezha frame and motor, standard servo. `servo_9g.stl` is kept for reference only: its heights are wrong, so the 9 g servo is modelled from caliper measurements (`servo_9g_dims.png`). `nezha_breakout_v2.stl` is the ELECFREAKS Nezha Breakout Board V2 (the "brick") with its micro:bit, one low-poly solid for laying out robots (2026-11-01): the envelope caliper-measured, 80 front to back x 60 x 43.7 high, the micro:bit shelf 31.5 and the button's surface 40 up (`nezha_breakout_v2_dims.svg`), its Technic holes (8 mm pitch, 4.0 above the bottom; on each long side two normal holes, each behind an arch open to the bottom edge (all four alike, 2026-11-02), 1.86 deep, the user's measurement, exactly a LEGO beam's rounded end: Technic.scad's beam width, 7.36) and 4P4C sockets (12.8 pitch) measured on a 3D scan; `nezha_breakout_v2.glb` is the same in colour for viewers. Both are made by `tools/nezha_breakout.py` (manifold3d; every dimension is a named constant at its top; the button is modelled off, `BUTTON_ON` for on) |

`cam/` holds the Carvera G-code for the plates' cuts, from `tools/plate_gcode.py`
(the job of `CAM/RobotPlate/robot_plate.nc`: 2 mm corn cutter, T1 since
2026-10-30 (T3 in the first job), 12000 rpm, 500 / 300 mm/min, 0.3 mm passes
through the 7.7 mm plate, contours with 2 mm tabs (the first plate's 1 mm tabs let every slug but the 3x4's pop out); Z probe at X40 Y24 from the
work origin, a cell corner below and ahead of the hole): three one-plate jobs, `plate_hole.nc` (the 3x3 sensor hole at rows 9-11),
`plate_pockets.nc` (the can pockets, the middle two run together) and `plate_hole_and_pockets.nc`
(both). Origin at the plate's front-left corner, front edge on X = 0. The
script can also lay plates out two by two (`--nx 2 --ny 2`, 302.4 x 176 mm)
or stack two (`--layers 2`, unverified: the tabs hold only the bottom piece
and the cutter needs the reach).

`tilt9g/` is the 9 g frame as a tilt table. `tilt9g.scad` includes
`gripper/lib/servo_frame.scad` and adds three LEGO units under the servo: a plate, an
arm layer for a flipped idler arm (`arms/right_arm`) on the spline axis, and a second plate. With
the gripper's idler arm left out, the spline arm folds flat, and a plate
pinned across both stubs tilts about the spline axis (θ −110 to +50, flat at
−90). Since 2026-10-31 the frame holds the bottom 3L axle still in cross holes
(P1, P2) and the bottom arm turns on it, as in the 9 g gripper; the table is a
printable 3 × 7 plate of pin holes. `pan9g.scad` is the camera pan head that
pins to the table's middle 3 × 3 (tilt first, then pan): the 9 g servo upside
down in the pan frame, an L (2026-10-31): a top over the servo's bottom end
with 4 × 5 pin holes for the camera and one side, a unit thick, down the
servo's length with 4 × 5 (the shared corner row alternates top, side, top,
side, top); just a tab-wide leg under each tab for its screw, solid down to
the top, the wire turning out the open side in a groove in the wire-end
leg (`view/tilt_pan9g_wire.png`); prints on the pin side's face. Its spline pressed into a 3 × 3 spline
plate (round 4.65 socket 3.5 deep, a 1.2 shelf, the horn screw from the
table side with its head in a 4.6 counterbore; no tube and recess). The pan
axis is 5.4 off the camera grid's middle column. `bash tilt9g/export.sh`
writes the prints (`frame.stl`, `table.stl`, `pan_frame.stl`,
`spline_plate.stl`, all in print orientation) and the `view/` meshes;
`make_views.sh tiltpan` builds `view/tilt_pan9g.html` (table flat, Pan
slider) and `view/tilt_pan9g.png` is the labelled section. The
`tilt9g-viewer` launch entry (or `python3 -m http.server 8767 --directory
tilt9g`) serves `index.html`, an animated three.js view, at
<http://localhost:8767/>.

`solidcraft/` holds the SolidCraft designs: `gripper_9g.solidcraft` is the 9 g
gripper as a jointed assembly (servo, frame, both gear arms, axle) with a `Grip`
motion study, and `gripper_9g.gif` its animation. The MCP server in
`.mcp.json` may save into this folder.

`tools/` holds the scripts:

| File | What |
|---|---|
| `make_parts.sh` | Exports every STL: the gripper family into `gripper/stl/` (its `gripper` set runs `gripper/make.sh`), the other parts into `grippers/<set>/` |
| `plate_gcode.py` | Carvera G-code for the robot plates' cuts (`cam/`): `--hole 3x3|3x4|3x3_9|cans|<hole>_cans --nx --ny --layers --gap --tool --tool-number --step --feed --plunge` (defaults: the 2 mm corn cutter job); `3x3_9_cans` is both cuts in one plate |
| `plate_job_pic.py` | A plate job's toolpath drawn on the cell grid (`view/robot_plate_3x4_cans_job.png`) |
| `plate_drawing.py` | `view/robot_plates_drawing.svg/.png`: both plates cell by cell with the sensor, and the Carvera lay-up |
| `robot_pics.py` | Labelled pictures of the block gripper (`uv run --with pillow tools/robot_pics.py [stances] [pieces]`): `view/block_gripper_stances.png` (side section and front view of each stance, which wall rows take the pins, the level assembly from the front-left) and `view/block_gripper_pieces.png` (the prints on the bed) |
| `gripper_pics.py` | Labelled, to-scale pictures of the gripper family (`uv run tools/gripper_pics.py`): `gripper/views/` (family sheet, the Nezha frame and its caster post, the mount holes), drawn in `tools/gripper_pics.html` |
| `cutebot_pics.py` | Labelled side section, iso and the three prints of the Cutebot gripper (`uv run --with pillow tools/cutebot_pics.py`): `view/cutebot_gripper[_side|_iso|_parts].png`, and the closed can arms over the caster, `view/cutebot_can_arms[_top|_side].png`; reads the scad's `echo()` values for the dimensions |
| `brick_frame_pics.py` | Labelled drawings of the Nezha brick's side holes and the cage round it, cut from the meshes (`uv run tools/brick_frame_pics.py`): `view/brick_side_holes.png`, `view/brick_frame_cage.png`, `view/brick_frame_plan.png`, `view/brick_frame_stand.png` |
| `cutebot_cage_pics.py` | Drawings of the Cutebot Pro cage (`uv run tools/cutebot_cage_pics.py`): `view/cutebot_cage.png`, front and rear views, the plan with the robot's keep-outs, a cross-section |
| `pi_frame_pics.py` | Labelled drawings of the Pi frame (`uv run tools/pi_frame_pics.py`): `view/pi_frame_views.png` (above, side, USB end) and `view/pi_frame_plate.png` |
| `viewer3d/` | The Robot Garage 3D viewer (wiki: cad-design-projects/3d-viewer; On / Ghost / Off per part, Explode, Section, Measure), for new assemblies: `template.html` is the USB Power Switch viewer's page with its part list and sizes taken from the page's data, `pack.py CONFIG.json OUT.html` packs the STLs in; one `<name>.json` per page (`huskylens_case.json`, `tt_case_3.json`, `tt_case_5.json`), built by `make_views.sh` |
| `blueprint.py` | A dimensioned line-drawing blueprint of any STL or scad (`uv run tools/blueprint.py OUT.svg PART.stl\|PART.scad [-D ...] [--title NAME] [--png]`): front, right and top at one scale with hidden edges dashed, a visible-edge iso view, and a title block (size, volume, genus, watertight). Style after the Forma engine's `forma draw` (2026-12-05), our own code |
| `hwline_pics.py` | Dimensioned blueprints of HWLine in `blueprint.py`'s style (`uv run tools/hwline_pics.py`): `view/hwline_board`, `view/hwline_case` (.svg, .png), both on `view/hwline_blueprint.html`, and `grippers/hwline_case/views.png` |
| `huskylens_pics.py` | Drawings of the HuskyLens tray (`uv run tools/huskylens_pics.py`): `grippers/huskylens_case/views.png` and the labelled `view/huskylens_case.png` |
| `scad_view.py` | Live browser viewer: re-exports the parts in `view/targets.txt` whenever a `.scad` file is saved |

Both scripts work from any directory. To rebuild everything, or just some
sets, run:

```bash
bash tools/make_parts.sh
```

```bash
bash tools/make_parts.sh servo_9g extensions
```

### Live viewer

`tools/scad_view.py` serves `view/` with the Buzzkill viewer
(`tools/buzzkill/serve.py`) at <http://localhost:8766/> and watches `scad/`.
On every save it exports each target in `view/targets.txt` to
`view/<name>.stl`, and the page reloads the newest one. The `scad-viewer`
entry in `.claude/launch.json` starts it in the Claude app's browser sidebar.
To run it from a terminal instead:

```bash
python3 tools/scad_view.py
```

`view/targets.txt` takes one `name: file.scad var=value ...` line per part.
Each `var=value` becomes an OpenSCAD `-D` override, and the file is re-read
on every change:

```
left_arm: gripper/lib/gears.scad part="left"
nezha_frame: gripper/nezha.scad part="frame"
```

A failed export prints the OpenSCAD errors and leaves the last good STL in
place.

## Website: `website/`

The public site of printable parts, https://3d.busboom.org (not live yet, 2026-12-08). `bash website/run.sh`
builds it and runs it at <http://127.0.0.1:8782/>. See [website/README.md](website/README.md).

## Circuit boards: `pcb/`

The Carvera-milled PCBs, brought in on 2026-11-03 from the standalone
`/Volumes/Proj/proj/CAM/nezha-qwiic` repo (its history stays there). See
[pcb/README.md](pcb/README.md): the Nezha 4P4C-to-Qwiic adapter (top level),
`wire-hub/`, and `plug-tail/` (boards that slide into the back of a 4P4C plug,
for servos and Qwiic). KiCad 9, pcb2gcode and the build scripts run on Buzzkill
(`ros@buzzkill.local:~/projects/nezha-qwiic`); copy results back here.
`uv run tools/plug_tail_pics.py [STOCK_MM]` draws the plug tail in the cable
cavity (`view/plug_tail_section.png`); `bash tools/make_views.sh plugtail` builds
`view/plug_tail.html`, both tails in 3D with a checkbox per layer (F.Cu, mask, paste,
silk, fab, courtyard, Edge.Cuts) plus the isolation and outline cuts read back from the
Carvera program. Refresh `pcb/plug-tail/exports/layers.json` with
`scripts/dump_layers.py` on Buzzkill after the boards change.

## Tinkercad designs: `tinkercad/`

Eric's Tinkercad designs, exported as OBJ on 2026-12-15: one folder per
Tinkercad collection, one per design in it, each with the export as it came
(`tinker.obj` and its colours, `obj.mtl`). `tinkercad-collections.json` is the
index, with each design's Tinkercad URL; designs marked `"downloaded": false`
there (all 25 in the Misc collection) were not exported and have no folder.

## `archive/`

Earlier work, kept for reference:

- the one-piece ring arms and their renders
- the old servo arm STLs
- the motor brackets
- the Tinkercad reference files
- the first `stl_swap` export
- a backup of the SCAD files from before the swappable-arm refactor
- `grippers/` (2026-12-10): the gripper projects before they became `gripper/`:
  the Nezha, servo, block and Cutebot gripper sources, the sensor plate
  (`front_plate.scad`), the gripper plate, the lever gripper concept, the
  all-parts plate with sprues, their old STLs (`stl/`), views and tools

Paths inside the archived files were not updated.

## Headless SolidCraft on Buzzkill

`.mcp.json` also defines `solidcraft-buzzkill`: the SolidCraft MCP server run
headless on Buzzkill over ssh (`tools/buzzkill/solidcraft-remote.sh`). It reads
and writes `~/designs/gears` there. Meshes exported into
`~/designs/gears/view/` show up live at <http://buzzkill:8765/> (three.js
viewer, follows the newest file). `tools/buzzkill/sync.sh deploy` copies the
scripts to Buzzkill; `sync.sh pull` copies saved designs into
`solidcraft/buzzkill/` to open in the Mac app.

`solidcraft-buzzkill-gui` drives the full SolidCraft app instead, running on
Buzzkill in a virtual display (`tools/buzzkill/gui.sh`: Xvfb `:77`, control
port 7878, x11vnc, noVNC). Everything listens on Buzzkill's localhost;
`tools/buzzkill/sync.sh vnc` starts it and tunnels noVNC to
<http://localhost:6080/vnc.html?autoconnect=1&resize=scale>.
