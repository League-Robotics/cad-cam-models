// Portal: a student design, the blue and purple robot (photos
// ref/nezha_parts/20261211-103627..103651; FIRST DRAFT 2026-12-11).
//
// A purple 9 x 12 panel underneath and a blue 11 x 12 deck on top (in the
// robot it is blue beams; modelled as a panel for now), the motors between
// them with their outputs forward (axle at row 5) and the purple wheels
// toward the front. The brick stands on the deck behind the axle, its centre
// between the wheels and the caster (the user, 2026-12-11), under two
// printed supports (photos ref/nezha_parts/Support-*): each one piece, an
// upside-down U over the robot, its legs on the deck's outer columns and an
// L-foot at the bottom of each leg pinned down into the deck, the feet
// pointing toward the other support. On the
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
cols = 9;                           // the purple panel
deck_cols = 11;                     // the blue deck: the supports' legs on its outer columns
rows = 12;
side = -deck_cols * u / 2;          // -44: the motors' faces on the deck's long edge, as the classic (the
                                    // purple panel is narrower; the motors pin into it at x = +-24)
axle_row = 5;
socket_fwd = false;                 // outputs forward, the boxes run back
brick_at = [0, 60];                 // along the robot, micro:bit end forward: y 20..100, centre 24 behind the axle
support_y = [row_y(2), row_y(12)];  // the supports' legs: 12 (feet back) and 92 (feet forward)
caster_x = [-24, 24];               // the back face's edge holes the caster bar pins into

axle_y = row_y(axle_row);

/* [Support (one print)] */
sup_half = 40;                      // its legs' centres, x = +-40: the deck's columns 1 and 11
sup_legs = 8;                       // cells up each leg, the bar in the top one: over the brick (43.7) with room
sup_foot = 3;                       // the foot's holes, the leg's bottom cell the first

// The support is one print shaped like a Technic beam frame: every run is a
// beam 7.8 thick with round ends (a hull of two end discs), so the U's
// outer corners are rounded as on an L lift arm and the feet end round. The
// frame (legs and bar) is rounded in its own x-z plane; the feet are rounded
// in plan and flat underneath, standing on the deck. cell_hole() is the pin
// hole through one cell along an axis; the holes turn 90 degrees from cell to
// cell along the legs and the bar, as on the print; the feet's holes are
// vertical, into the deck.
bt = 7.8;                           // beam thickness and width
module cell_hole(axis) {
    if (axis == "x") rotate([0, 90, 0]) translate([0, 0, -4]) technic_pin_hole_fast(1);
    else if (axis == "y") rotate([-90, 0, 0]) translate([0, 0, -4]) technic_pin_hole_fast(1);
    else translate([0, 0, -4]) technic_pin_hole_fast(1);
}
module disc_y(p) translate(p) rotate([90, 0, 0]) cylinder(d = bt, h = bt, center = true, $fn = 48);   // round in x-z
module disc_z(p) translate(p) cylinder(d = bt, h = bt, center = true, $fn = 48);                       // round in plan

// The support in its own coordinates: on the deck's top face (z = 0), its
// legs at x = +-sup_half on y = 0, the feet along +y, the bar across the top.
module support() difference() {
    top = (sup_legs - 0.5) * u;
    union() {
        hull() for (sx = [-1, 1]) disc_y([sx * sup_half, 0, top]);                          // bar
        for (sx = [-1, 1]) {
            hull() { disc_y([sx * sup_half, 0, top]); translate([sx * sup_half, 0, u / 2]) cube(bt, center = true); }  // leg, square at the deck
            hull() for (j = [0, sup_foot - 1]) disc_z([sx * sup_half, j * u, u / 2]);       // foot
        }
    }
    for (sx = [-1, 1]) {
        for (i = [1 : sup_legs - 2]) translate([sx * sup_half, 0, (i + 0.5) * u]) cell_hole(i % 2 == 1 ? "x" : "y");
        for (j = [0 : sup_foot - 1]) translate([sx * sup_half, j * u, u / 2]) cell_hole("z");
    }
    for (i = [0 : 2 * sup_half / u]) translate([-sup_half + i * u, 0, (sup_legs - 0.5) * u]) cell_hole(i % 2 == 0 ? "z" : "y");
}
module support_at(y, feet_back) translate([0, y, top_face]) rotate(feet_back ? 0 : 180) support();

if (shown("bottom_panel")) panel(cols, rows, 0);
if (shown("deck")) panel(deck_cols, rows, top_z0);
for (c = ["body", "output", "socket"]) if (shown(str("motor_", c))) motors(axle_y, socket_fwd, [c], side);
for (c = ["hub", "rim", "tyre", "pins"]) if (shown(str("wheel_", c))) wheels(axle_y, [c], side);
for (b = BRICK) if (shown(str("brick_", b[0]))) at_brick(brick_at, 90) brick([b[0]]);
if (shown("supports")) { support_at(support_y[0], true); support_at(support_y[1], false); }
for (c = GRIPPER) if (shown(c)) gripper_piece(c);
if (shown("caster_bar")) caster_bar(rows * u, 1, caster_x);
if (shown("bar_pins")) caster_bar_pins(rows * u, 1, caster_x);
if (shown("caster")) caster_on_bar(rows * u, 1);

echo(str("portal: axle y ", axle_y, ", motor boxes y ", axle_y - 11.8, "..", axle_y + 59.8, ", panels 0..", rows * u));
