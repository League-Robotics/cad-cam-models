// Portal: a student design, the blue and purple robot (photos
// ref/nezha_parts/20261211-103627..103651; FIRST DRAFT 2026-12-11).
//
// A narrower chassis than the classic: a purple 9 x 12 panel underneath and
// a blue 9 x 12 deck on top (in the robot it is blue beams; modelled as a
// panel for now), the motors between them with their outputs forward
// (axle at row 5) and the purple wheels toward the front. The brick stands
// on the deck inside a blue beam portal: an 8L upright beside each corner of
// the brick and an 11L beam across the top at the front and the back. On the
// front, gripper/two_plate.scad's servo gripper with the blue mesh cube
// paddles, its mount block between the panels' front rows. At the back a
// printed bar on the purple panel's back face carries the EV3 ball caster.
// Not modelled: the grey beams and modules round the back, the cables.
//
// Robot coordinates: robots/lib.scad. show: "all" or one component.

include <lib.scad>

show = "all";
function shown(c) = show == "all" || show == c;

/* [two_plate.scad, as exported] */
// ext = "cube", stance = "level", sensor_mount = "top" (build.py passes these)
GRIPPER = ["block", "frame", "servo", "spline_arm", "idler_arm", "left_ext", "right_ext", "axle"];
module gripper_piece(c) import(str("src/two_plate_cube/", c, ".stl"));

/* [Layout] */
cols = 9;
rows = 12;
side = -cols * u / 2;               // -36: the panels' long edge, where the motors' faces are
axle_row = 5;
socket_fwd = false;                 // outputs forward, the boxes run back
brick_at = [0, row_y(2) + 32];      // along the robot, micro:bit end forward: y 4..84
upright_x = 40;                     // beside the brick, just outside the panels
upright_y = [row_y(2), row_y(10)];  // 12 and 76
upright_n = 8;                      // holes 36..92
cross_n = 11;                       // across the top, x -40..40
caster_x = [-24, 24];               // the back face's edge holes the caster bar pins into

axle_y = row_y(axle_row);
top_hole_z = u / 2 + top_z0 + (upright_n - 1) * u;   // 92

module upright(x, y) translate([x, y, top_z0 + u / 2]) rotate([0, -90, 0]) beam(upright_n);
module crossbeam(y) translate([-(cross_n - 1) * u / 2, y, top_hole_z]) beam(cross_n);

if (shown("bottom_panel")) panel(cols, rows, 0);
if (shown("deck")) panel(cols, rows, top_z0);
for (c = ["body", "output", "socket"]) if (shown(str("motor_", c))) motors(axle_y, socket_fwd, [c], side);
for (c = ["hub", "rim", "tyre", "pins"]) if (shown(str("wheel_", c))) wheels(axle_y, [c], side);
for (b = BRICK) if (shown(str("brick_", b[0]))) at_brick(brick_at, 90) brick([b[0]]);
if (shown("uprights")) for (x = [-upright_x, upright_x], y = upright_y) upright(x, y);
if (shown("crossbeams")) { crossbeam(upright_y[0] - 7.8); crossbeam(upright_y[1] + 7.8); }
for (c = GRIPPER) if (shown(c)) gripper_piece(c);
if (shown("caster_bar")) caster_bar(rows * u, 1, caster_x);
if (shown("bar_pins")) caster_bar_pins(rows * u, 1, caster_x);
if (shown("caster")) caster_on_bar(rows * u, 1);

echo(str("portal: axle y ", axle_y, ", motor boxes y ", axle_y - 11.8, "..", axle_y + 59.8, ", panels 0..", rows * u));
