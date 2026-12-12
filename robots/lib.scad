// Nezha robot library: the parts of the collection (nezha_parts/) and the
// LEGO pieces round them, placed in robot coordinates, for robot files to
// assemble (robots/*.scad). Started 2026-12-11.
//
// Robot coordinates (as scad/robot_plate.scad and gripper/two_plate.scad):
// X across (0 on the plates' centre column, columns at -40..40), Y back from
// the plates' front edge (rows at 4..148), Z up from the bottom plate's
// cell. The standard chassis is two 11 x 19 panel plates 3 units apart, the
// bottom plate's cell z 0..8, the top plate's 32..40, with the Nezha motors
// between them along Y and the wheels out the sides; the ground is at
// floor_z.
//
// The Nezha parts are imported from nezha_parts/stl/<part>/<component>.stl
// (each in the part's own coordinates; `uv run nezha_parts/build.py` makes
// them), so the robots never depend on how a part is modelled.
//
//     include <lib.scad>

include <../scad/lego.scad>
use <../scad/robot_plate.scad>
use <../gripper/lib/caster_post.scad>
use <../scad/caster_drop_plate.scad>

PARTS = "../nezha_parts/stl/";

/* [Chassis] */
u = 8;
plate_t = 7.8;                      // the bought plates (robot_plate.scad)
plate_off = (u - plate_t) / 2;      // each plate centred in its 8 mm cell
gap_units = 3;                      // the motors between the plates
top_z0 = u + gap_units * u;         // 32: the top plate's cell
top_face = top_z0 + plate_off + plate_t;    // 39.9: what stands on the top plate
bottom_face = plate_off + plate_t;          // 7.9: the bottom plate's top face
half_w = 11 * u / 2;                // 44: the plates' long edges

/* [Drive] */
axle_z = u + gap_units * u / 2;     // 20: the motors centred between the plates
motor_out = -half_w;                // the motor's front face (the red disc's) on the plate edge
disc_t = 8;                         // nezha_motor.scad
tyre_R = 43.4;                      // the black O-ring tyre in the rim's groove
tyre_r = 1.2;
tyre_z = 2;                         // the groove, from the hub's inner face
wheel_r = tyre_R + tyre_r;          // 44.6
floor_z = axle_z - wheel_r;         // -24.6: the ground, on the wheels

$fn = 32;

function col_x(c) = (c - 6) * u;    // column 1..11
function row_y(r) = (r - 0.5) * u;  // row 1..19

module part_stl(part, comps) for (c = comps) import(str(PARTS, part, "/", c, ".stl"));

// ---- plates ---------------------------------------------------------------

// hole: robot_plate.scad's cut ("none", "3x3_9", "cans", ...)
module bottom_plate(hole = "none") translate([0, 0, plate_off]) robot_plate(hole);
// turned: the plate end for end, so a cut at rows r0..r1 lands at rows 20-r1..20-r0
module top_plate(hole = "none", turned = false) translate([0, 0, top_z0 + plate_off])
    if (turned) translate([0, 19 * u, 0]) rotate(180) robot_plate(hole); else robot_plate(hole);

// ---- motors and wheels ----------------------------------------------------

// The motor's own coordinates (nezha_motor.scad): origin on the output axis
// at the front face, the disc toward -y, the socket end at +x, z through the
// pin holes. Here: the front face on the plate's long edge, the disc out the
// side, the axis across at axle_y. socket_fwd: the socket end toward the
// front (the box runs forward of the axle), else back. s: -1 left, +1 right.
// out: the motors' front faces' x (the plates' long edge, -half_w, by default)
module at_motor(s, axle_y, socket_fwd, out = motor_out) mirror([s > 0 ? 1 : 0, 0, 0])
    translate([out, axle_y, axle_z])
        multmatrix(socket_fwd ? [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 1, 0]]
                              : [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, -1, 0]]) children();

// comps: "body", "output", "socket"
module motors(axle_y, socket_fwd, comps, out = motor_out) for (s = [-1, 1]) at_motor(s, axle_y, socket_fwd, out) part_stl("nezha_motor", comps);

// The wheel hub's own coordinates: its axis z, the floor (z 0..8, its outer
// face at z = 0, the rim z 0..5 beside it) and the cup (z 8..15.2, bore
// 23.5). Here the cup faces the motor and the red disc (22 x 8) sits inside
// it, the floor's inner face (z = 8) on the disc's outer face, the cup's rim
// 0.8 off the motor box; 2L pins go in through the floor into the disc (the
// user, 2026-12-11: the red part goes inside the wheel's big annulus).
module at_wheel(s, axle_y, out = motor_out) mirror([s > 0 ? 1 : 0, 0, 0])
    translate([out - disc_t - 8, axle_y, axle_z]) multmatrix([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]]) children();

module tyre() translate([0, 0, tyre_z]) rotate_extrude($fn = 96) translate([tyre_R, 0]) circle(tyre_r, $fn = 16);

// the two 2L pins in through the hub's floor (from its outer face) into the disc
module wheel_pins() for (y = [-8, 8]) translate([0, y, 0]) {
    cylinder(d = 4.8, h = 16);
    translate([0, 0, -0.4]) cylinder(d = 6.2, h = 0.8);
}

// comps: "hub", "rim", "tyre", "pins"
module wheels(axle_y, comps, out = motor_out) for (s = [-1, 1]) at_wheel(s, axle_y, out) for (c = comps) {
    if (c == "tyre") tyre();
    else if (c == "pins") wheel_pins();
    else part_stl("wheel_hub_80mm", [c]);
}

// ---- the brick ------------------------------------------------------------

// The brick's own coordinates: x along (-40 the micro:bit end, +40 the motor
// end), +y the J1-J4 side, its bottom at z = 0. Its bottom holes are on the
// grid at x = -32, -24, -16, 32 and y = -16..16, so `at` must put them on
// plate holes. turn: degrees about z (0: micro:bit end toward -x).
module at_brick(at, turn) translate([at[0], at[1], top_face]) rotate(turn) children();

BRICK = [["case_base", ["grey"]], ["case_top", ["white", "button"]], ["sockets", ["jack", "jack_dark", "gold"]],
         ["socket_marks", ["iic", "j", "m"]], ["microbit", ["pcb"]], ["microbit_parts", ["led", "switch", "dot", "usb"]]];
module brick(comps) for (b = BRICK) if (len([for (c = comps) if (c == b[0]) 1]) > 0) part_stl("nezha_brick", b[1]);

// ---- sensors --------------------------------------------------------------

// comps: "pcb", "brackets", "back_parts", "sensors" (reflectance_sensor.scad's own coordinates)
module reflectance(comps) part_stl("reflectance_sensor", comps);
// comps: "pcb", "brackets", "lens", "windows", "parts", "socket", "contacts", "label"
module colour_sensor(comps) part_stl("colour_sensor", comps);

// ---- LEGO and small printed pieces ---------------------------------------

// A 2L friction pin along +z from z = 0 (its collar at z = 8).
module pin_2l_z() { cylinder(d = 4.8, h = 16); translate([0, 0, 7.6]) cylinder(d = 6.2, h = 0.8); }

// A round 3L pin connector standing between the plates at a plate hole,
// pinned up and down (the corner spacers).
module spacer(x, y) translate([x, y, bottom_face]) difference() {
    cylinder(d = 7.4, h = top_z0 + plate_off - bottom_face);
    translate([0, 0, -1]) cylinder(d = 4.8, h = 30);
}

caster_h = 28;                      // beam top to the ball's bottom (caster_post.scad)
caster_pin_down = 3.75;

// ---- general panels and beams --------------------------------------------

// A cols x rows Technic panel plate, one unit thick, in robot coordinates
// (x centred, y from 0 at its front edge, its cell z0..z0+8): pin holes
// down through every cell, and round the edge every even cell has a
// horizontal hole in from the face instead (as robot_plate.scad, which is
// this for 11 x 19).
module panel(cols, rows, z0 = 0) {
    function edge_h(c, r) = (r == 1 || r == rows) ? (c % 2 == 0) : (c == 1 || c == cols) ? (r % 2 == 0) : false;
    xc = function(c) (c - (cols + 1) / 2) * u;
    translate([0, 0, z0 + plate_off]) difference() {
        translate([-cols * u / 2, 0, 0]) cube([cols * u, rows * u, plate_t]);
        for (c = [1 : cols], r = [1 : rows]) {
            x = xc(c); y = (r - 0.5) * u;
            if (!edge_h(c, r)) translate([x, y, 0]) technic_pin_hole_fast(1);
            else if (r == 1) translate([x, 0, plate_t / 2]) rotate([-90, 0, 0]) technic_blind_pin_hole(u);
            else if (r == rows) translate([x, rows * u, plate_t / 2]) rotate([90, 0, 0]) technic_blind_pin_hole(u);
            else if (c == 1) translate([-cols * u / 2, y, plate_t / 2]) rotate([0, 90, 0]) technic_blind_pin_hole(u);
            else translate([cols * u / 2, y, plate_t / 2]) rotate([0, -90, 0]) technic_blind_pin_hole(u);
        }
    }
}

// A straight Technic beam n holes long: its first hole at the origin, the
// rest along +x, 8 apart, the holes along y (the beam lies in the x-z
// plane, 7.4 high in z, 7.8 thick in y centred on y = 0, rounded ends).
module beam(n) difference() {
    hull() for (i = [0, n - 1]) translate([i * u, 7.8 / 2, 0]) rotate([90, 0, 0]) cylinder(d = 7.4, h = 7.8);
    for (i = [0 : n - 1]) translate([i * u, -7.8 / 2, 0]) rotate([-90, 0, 0]) technic_pin_hole_fast(1);
}

// A printed bar that carries the EV3 caster on a plate's front (dir = -1)
// or back (dir = +1) face at y_face: pinned into the plate's edge holes
// (x = plate_x, z 4) and taking the caster's two pins (x = +-8) lower down,
// at the height that puts the ball on the ground.
// gap: the bar stands this far off the face on long pins (0: against it);
// top: the caster's beam top (default: the ball on the ground).
bar_t = 7.8;
caster_top = floor_z + caster_h;            // 3.4: the caster's beam top
caster_pin_z = caster_top - caster_pin_down;
module caster_bar(y_face, dir, plate_x, gap = 0, top = caster_top) {
    pin_z = top - caster_pin_down;
    w = max(plate_x) + 4;
    y0 = dir < 0 ? y_face - gap - bar_t : y_face + gap;
    difference() {
        translate([-w, y0, pin_z - 4]) cube([2 * w, bar_t, max(bottom_face, pin_z + 4) - pin_z + 4]);
        for (x = plate_x) translate([x, y0 - 1, u / 2]) rotate([-90, 0, 0]) cylinder(d = 4.9, h = bar_t + 2);
        for (x = [-8, 8]) translate([x, y0 - 1, pin_z]) rotate([-90, 0, 0]) cylinder(d = 4.9, h = bar_t + 2);
    }
}
// its two pins into the plate's edge holes (a 2L pin; with a gap, a long pin
// from 8 into the plate to the bar's outer face)
module caster_bar_pins(y_face, dir, plate_x, gap = 0) for (x = plate_x)
    if (gap == 0) translate([x, y_face + dir * bar_t, u / 2]) rotate([dir < 0 ? -90 : 90, 0, 0]) translate([0, 0, -0.8]) pin_2l_z();
    else translate([x, y_face + dir * (gap + bar_t), u / 2]) rotate([dir < 0 ? -90 : 90, 0, 0]) cylinder(d = 4.8, h = 8 + gap + bar_t);
// The caster drop plate (scad/caster_drop_plate.scad, 3d.busboom.org/caster-drop-plate)
// in place of the bar: a 1 x 5 beam whose end holes (x = +-16) are pinned into
// the plate's edge holes (z 4) and whose middle three, drop_plate_drop lower,
// take the caster's pins. On the front face (y_face, dir = -1), gap ahead of it.
drop_plate_drop = 3.5;
drop_caster_top = u / 2 - drop_plate_drop + caster_pin_down;   // 4.25: the caster's beam top
module drop_plate_bar(y_face, gap = 0) translate([-20, y_face - gap - u, u / 2 - (u / 2 + drop_plate_drop)]) plate();
// the caster on the bar's outer face, its pins into the bar
module caster_on_bar(y_face, dir, gap = 0, top = caster_top) {
    y = y_face + dir * (gap + bar_t);
    if (dir < 0) translate([0, y, top]) rotate([0, 0, 180]) caster();
    else translate([0, y, top]) caster();
}
