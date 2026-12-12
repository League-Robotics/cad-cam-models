// Classic: the standard Nezha two-plate robot (photos ref/nezha_parts/
// 20261211-103548..103618, the yellow robot with orange wheels; FIRST DRAFT
// 2026-12-11).
//
// Two 11 x 19 plates, the motors between them with their socket ends
// forward and the wheels at about the middle (axle at row 9). The top plate
// is a cut plate turned end for end (robot_plate.scad's "3x3", so its hole is
// at rows 12-14, behind the axle: the cables go down through it). The brick
// sits over the wheels, its back end just over the hole's front edge (the
// user, 2026-12-11: the brick's weight belongs over the wheels), its micro:bit
// end forward and its J sockets out the left side. The reflectance sensor stands on the bottom plate's front
// edge, back side up, its sensors just ahead of the plates. In front of them a
// printed bar on long pins in the bottom plate's front-edge holes carries
// the EV3 ball caster (photos Classic-20261211-1717*, 2026-12-11). Two round 3L connectors hold the plates apart at the back corners.
//
// Robot coordinates: robots/lib.scad. show: "all" or one component.

include <lib.scad>

show = "all";
function shown(c) = show == "all" || show == c;

/* [Layout] */
axle_row = 9;                       // the motors' (and wheels') axle
socket_fwd = true;                  // the motor boxes run forward of the axle
brick_row = 3;                      // the brick's front bottom-hole row (its x = -32 row): its back end 4 over the hole
sensor_row = 2;                     // the reflectance sensor's side-bracket hole row: the cans hang just ahead of the plate (photos Classic-20261211-1717*)
bottom_hole = "none";
top_hole = "3x3";                   // rows 6-8 as cut; turned, rows 12-14
top_turned = true;
spacers = [[-40, row_y(19)], [40, row_y(19)]];

axle_y = row_y(axle_row);
brick_at = [0, row_y(brick_row) + 32];      // the brick's centre: its x = -32 hole row on brick_row
// the sensor on the bottom plate: its side brackets' bottoms (4.2 below the
// PCB's front face) on the plate's top face
rs_z = bottom_face + 4.2 + 1.6;

/* [Caster bar] */
// lib.scad's caster_bar, as in the photos Classic-20261211-171717 (from below)
// and -171728 (side): it stands bar_gap ahead of the bottom plate's front
// face on two long orange pins in the plate's front-edge holes (x = +-16,
// z 4), the sensor's cans in the gap behind it, the bar level with the
// plate. The caster's pins go into its front face at the same height (z 4),
// so its top is about level with the plate's top and, with the robot level,
// the ball is 4.4 above the ground: the robot tips forward onto it.
bar_plate_x = [-16, 16];
bar_gap = 14;                       // plate face to the bar (photo: 13-14); the cans end 13.6 ahead
bar_caster_top = u / 2 + caster_pin_down;   // 7.75: the caster's pins at z 4

// ---- the robot ----
if (shown("bottom_plate")) bottom_plate(bottom_hole);
if (shown("top_plate")) top_plate(top_hole, top_turned);
for (c = ["body", "output", "socket"]) if (shown(str("motor_", c))) motors(axle_y, socket_fwd, [c]);
for (c = ["hub", "rim", "tyre", "pins"]) if (shown(str("wheel_", c))) wheels(axle_y, [c]);
for (b = BRICK) if (shown(str("brick_", b[0]))) at_brick(brick_at, 90) brick([b[0]]);
for (c = ["pcb", "brackets", "back_parts", "sensors"]) if (shown(str("rs_", c))) translate([0, row_y(sensor_row), rs_z]) reflectance([c]);
if (shown("caster_bar")) caster_bar(0, -1, bar_plate_x, bar_gap, bar_caster_top);
if (shown("bar_pins")) caster_bar_pins(0, -1, bar_plate_x, bar_gap);
if (shown("caster")) caster_on_bar(0, -1, bar_gap, bar_caster_top);
if (shown("spacers")) for (p = spacers) spacer(p[0], p[1]);

echo(str("classic: axle y ", axle_y, ", floor z ", floor_z, ", brick y ", brick_at[1] - 40, "..", brick_at[1] + 40,
         ", top hole rows ", top_turned ? "12-14" : "6-8"));
