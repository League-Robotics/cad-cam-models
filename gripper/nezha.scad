// The gripper on the Nezha motor: the Nezha frame and its caster post. One of
// the gripper family's three frames (README.md): Nezha motor (this file), 9 g
// servo (two_plate.scad, cutebot.scad: the same print) and standard servo
// (standard.scad). The arms are lib/jaws.scad's gear arms (the cross-hub one on
// the motor, the idler on the second axle) with any of the swappable jaws.
//
// The frame is lib/gears.scad's (models/nezha_frame.stl, the user's own
// Part Designer frame) with its front redone (trial 2026-12-10, approved by the
// user the same day) so the Cutebot's caster post (lib/caster_post.scad, the
// same print) pins on, as it does on the centred 9 g frame.
//
// The Nezha frame's front wall (the plate the axles go through, y 5.4..13.2
// in the Nezha set's coordinates) plays the 9 g frame's floor: its arm layer
// is the same 7.6 thick, 0.2 above the wall (0.4 on the 9 g). Changes:
//   land   the wall's top edge (z 31.6) raised to the gear teeth's reach
//          plus 1 (z = axle + 14 = 33.7, as the 9 g frame's top_x[0]) over
//          four units centred on the jaws, so the post stands clear of the
//          teeth;
//   holes  two blind pin holes, 8 deep, down into that face at the jaws'
//          centre +-8 (the post's mating pins), at the post's hole height;
//   redrill the cross hole at x 62.2, z 11.8: Part Designer left a ledge in
//          it under the top face (the "tab" seen from above; the one seen
//          through the hole at x 70.2 is a brace on the base plate beside the
//          motor, above the floor, and stays);
//   filled the frame's old front-edge holes under the land (blind, 8 deep,
//          at x 54.2 and 70.2: 16 apart but centred 4.1 off the jaws), and
//          the wall's top row of cross holes (z 27.8) at x 62.2, 70.2, 78.2:
//          the new holes would break into all of them (the axles, and so the
//          hole columns, are half a unit off the jaws' centre).
//
// Robot coordinates, as cutebot_gripper.scad: X across (jaws on x = 0), Y
// back (ahead negative), Z up from the ground. The Nezha set is placed with
// its arm layer on the Cutebot gripper's (z 19.22..26.82) and its axles at
// the same y (-22.3), so the Cutebot post and caster sit exactly where they
// do on the Cutebot: x = nezha_x - 66.3, y = -2.6 - nezha_z, z = nezha_y + 5.82.
//
// part: "assembly", "frame" (the new frame, in the Nezha set's coordinates:
// also its print, base plate down, as the old frame printed), "frame_robot",
// "post", "print_post" (on its back face), "clash" (what the arms hit at theta; empty = clear),
// "arm_clash" (the two jaws against each other). show: "all" or one of
// "frame", "old_frame", "motor", "motor_nub", "idler_nub", "left_ext",
// "right_ext", "post", "caster", "pins", "floor".

use <lib/gears.scad>
use <lib/jaws.scad>
include <../scad/lego.scad>
include <lib/caster_post.scad>

part = "assembly";
show = "all";
ext = "cube";           // the swappable jaws: "ball", "cube", "cube_low", "can"
theta = 20;
$fn = 48;

/* [Nezha set, from nezha_gripper.scad] */
motor_axis = [54.3, 19.7];
idler_axis = [78.3, 19.7];
gear_y = 21.0;
jaw_x = (motor_axis[0] + idler_axis[0]) / 2;   // 66.3
wall_y = [5.4, 13.2];                          // the front wall
wall_top = 31.6;

/* [The new front] */
gear_reach = 13;                               // the 24T gears' outside radius
land_top = motor_axis[1] + gear_reach + 1;     // 33.7, as the 9 g frame's front face
land_x = [jaw_x - 16, jaw_x + 16];             // four units under the post
filled_x = [62.2, 70.2, 78.2];                 // top-row cross holes the new holes would cut
filled_z = 27.8;
old_front_x = [54.2, 70.2];                    // the old front-edge holes under the land
fill_bottom = 23.5;                            // they are 8 deep from z 31.6; the cross holes below (z 19.8) reach 23.0
redrill = [[62.2, 11.8]];                      // cross holes with a stray tab in them (x, z)
hole_x = [jaw_x - 8, jaw_x + 8];               // the post's mating pins
hole_depth = 8;

/* [Placement on the robot] */
z_off = 11.22 - wall_y[0];                     // the wall's bed face on the Cutebot floor's (11.22)
hole_y = 15.02 - z_off;                        // the post's holes: the Cutebot floor's mid-height (9.2)
y_off = -22.3 + motor_axis[1];                 // the axles at the Cutebot's y
module to_robot() multmatrix([[1, 0, 0, -jaw_x], [0, 0, -1, y_off], [0, 1, 0, z_off], [0, 0, 0, 1]]) children();

/* [The Cutebot post, as cutebot_gripper.scad] */
floor_y0 = y_off - land_top;                   // -36.3
floor_z = [11.22, 18.82];
caster_top_z = caster_h;
post_min = ring_post_depth;                    // the beam is in the arm layer

module nezha_frame_old() difference() {        // nezha_gripper.scad's frame
    frame();
    translate([89, 13.0, 7.6]) cube([10, 21.4 - 13.0, 3]);
}

module nezha_frame_caster() difference() {
    union() {
        nezha_frame_old();
        // one block over the land's width: fills the old front-edge holes and the top-row cross holes
        // under it, and stands 2.1 proud as the land (one solid instead of plugs flush with the faces)
        translate([land_x[0], wall_y[0], fill_bottom]) cube([land_x[1] - land_x[0], wall_y[1] - wall_y[0], land_top - fill_bottom]);
    }
    for (x = hole_x) translate([x, hole_y, land_top]) rotate([180, 0, 0]) pd_blind_pin_hole(hole_depth, ext = 1);
    // re-drill the cross holes that carry Part Designer's stray tabs, clean
    for (p = redrill) translate([p[0], wall_y[0], p[1]]) rotate([-90, 0, 0]) pd_pin_hole(wall_y[1] - wall_y[0], taper = false);
}

function shown(c) = show == "all" || show == c;
module at(p) translate([p[0], gear_y, p[1]]) rotate([90, 0, 0]) children();
module arms(t) {
    at(motor_axis) rotate(t) {
        if (shown("motor_nub")) color("orange") nub_arm(-1);
        if (shown("left_ext")) color("mediumseagreen") arm_part(ext);
    }
    at(idler_axis) rotate(-t) {
        if (shown("idler_nub")) color("royalblue") nub_arm(1);
        if (shown("right_ext")) color("mediumseagreen") handed(1) arm_part(ext, 1);
    }
}

module post() caster_post(floor_y0, floor_z, [-8, 8], caster_top_z, post_min, "Cutebot");

if (part == "frame") nezha_frame_caster();
else if (part == "frame_robot") to_robot() nezha_frame_caster();
else if (part == "post") post();
else if (part == "print_post") caster_post_print(floor_y0, floor_z, [-8, 8], caster_top_z, post_min, "Cutebot");
else if (part == "clash") intersection() {
    to_robot() arms(theta);
    union() { to_robot() { nezha_frame_caster(); import("../scad/models/nezha_motor.stl"); } post(); caster_on_post(floor_y0, floor_z, caster_top_z, post_min); caster_post_pins(floor_y0, floor_z, [-8, 8]); }
}
else if (part == "arm_clash") to_robot() intersection() {
    at(motor_axis) rotate(theta) arm_part(ext);
    at(idler_axis) rotate(-theta) handed(1) arm_part(ext, 1);
}
else if (part == "assembly") {
    to_robot() {
        arms(theta);
        if (shown("frame")) color("lightgray") nezha_frame_caster();
        if (shown("old_frame")) color("lightgray") nezha_frame_old();
        if (shown("motor")) color("hotpink") import("../scad/models/nezha_motor.stl");
    }
    if (shown("post")) color("darkseagreen") post();
    if (shown("caster")) caster_on_post(floor_y0, floor_z, caster_top_z, post_min);
    if (shown("pins")) caster_post_pins(floor_y0, floor_z, [-8, 8]);
    if (show == "floor") color("gainsboro") translate([-80, -90, -1]) cube([160, 160, 1]);
}

echo(nezha = true, land_top = land_top, floor_y0 = floor_y0, hole_y = hole_y, hole_x_robot = hole_x - [jaw_x, jaw_x], z_off = z_off);
if (part == "caster_fit") intersection() {   // the caster against the frame, post and pins; empty = clear
    caster_on_post(floor_y0, floor_z, caster_top_z, post_min);
    union() { to_robot() nezha_frame_caster(); post(); caster_post_pins(floor_y0, floor_z, [-8, 8]); }
}
if (part == "hole_wall") difference() {     // a 0.4 shell round each new hole, past its counterbore, less the frame; empty = solid walls
    for (x = hole_x) translate([x, hole_y, land_top - hole_depth]) difference() { cylinder(r = 3.7, h = hole_depth); translate([0, 0, -1]) cylinder(r = 3.3, h = hole_depth + 2); }
    nezha_frame_caster();
}
if (part == "pin_fit") intersection() {      // the post's pins against the frame (they should only fill their holes)
    caster_post_pins(floor_y0, floor_z, [-8, 8]);
    to_robot() nezha_frame_caster();
}
