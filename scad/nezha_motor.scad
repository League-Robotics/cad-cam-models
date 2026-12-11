// ELECFREAKS Nezha smart motor (2026-12-11). Replaces the old mesh
// models/nezha_motor.stl, which had the right box and holes but the output
// as a square block and the box's ends rounded instead of its long edges
// (the user, from the photos ref/nezha_parts/Motor-*.jpg). Sizes and hole
// places are the old mesh's; the output disc, the back boss and the socket
// are from the photos (scaled off the 23.6 box).
//
// The box: 71.6 long, 23.6 square in section, its four long edges rounded,
// both ends square. The output turns about an axis across the box near one
// end: a red disc on the front face, with a cross axle hole and four pin
// holes on a 16 mm circle (they turn with it; modelled square to the box), and
// a small boss on the back face. Pin holes straight through the box top to
// bottom: a 2 x 2 group round the output axis and one more along. The 4P4C
// socket is in the far end.
//
// Coordinates: the origin on the output axis, on the front face (the one the
// red disc stands on). The output axis is y, the disc toward -y. x along the
// box, the socket end at +x. z up, through the pin holes.
// `legacy = true` puts it where the old mesh was (gripper/lib/gears.scad's
// frame): the origin there is at [54.2, 29.4, 19.4].

/* [View] */
// "assembly", or one component: "body", "output", "socket"
part = "assembly";
legacy = false;
// false when another file includes this one for its modules
show_part = true;

include <lego.scad>

/* [Box] */
box_x = [-11.8, 59.8];       // the output axis is 11.8 from the near end
box_s = 23.6;                // square section, y 0..23.6 back, z -11.8..11.8
edge_r = 3.0;                // the long edges' rounding
z_holes = [[-8, 3.8], [-8, 19.8], [8, 3.8], [8, 19.8], [40, 3.8]];   // [x, y], through in z

/* [Output] */
disc_d = 22;                 // red disc
disc_t = 8;                  // stands proud of the front face
disc_chamfer = 0.8;
disc_holes_r = 8;            // pin holes round the axis
boss_d = 7;                  // on the back face
boss_t = 2;
back_hole_depth = 7;         // blind pin holes in the back face, round the boss

/* [Socket] */
sock_win = [10.5, 10];       // window in the end face (y, z)
sock_open = [6.8, 6.0];      // plug opening
sock_recess = 0.6;
sock_depth = 10;

legacy_at = [54.2, 29.4, 19.4];
$fn = 48;
eps = 0.01;

module rounded_box() {
    // round the edges along x only: a hull of four x-cylinders
    hull() for (y = [edge_r, box_s - edge_r], z = [-box_s / 2 + edge_r, box_s / 2 - edge_r])
        translate([box_x[0], y, z]) rotate([0, 90, 0]) cylinder(r = edge_r, h = box_x[1] - box_x[0]);
}

// A Technic pin hole along z through z0..z1, counterbored at both faces.
module pin_hole_z(z0, z1) {
    cb = technic_pin_connector_outer_diameter / 2 - technic_pin_connector_shoulder_wall_thickness;
    r = technic_hole_diameter / 2;
    d = technic_pin_connector_shoulder_depth;
    h = z1 - z0;
    translate([0, 0, z0]) rotate_extrude() polygon([[0, -1], [cb, -1], [cb, d], [r, d], [r, h - d], [cb, h - d], [cb, h + 1], [0, h + 1]]);
}

// A cross axle hole along z, 0..h: the axle's cross (technic_axle_spline_width
// across, arms 2.0 wide) clipped by its circle.
axle_arm = 2.0;
module axle_hole(h) translate([0, 0, -1]) linear_extrude(h + 2) intersection() {
    circle(d = technic_axle_spline_width + 0.1);
    union() { square([technic_axle_spline_width + 1, axle_arm], center = true);
              square([axle_arm, technic_axle_spline_width + 1], center = true); }
}

module body() color("#f2f2ee") difference() {
    union() {
        rounded_box();
        translate([0, box_s - eps, 0]) rotate([-90, 0, 0]) cylinder(d = boss_d, h = boss_t + eps);
    }
    for (h = z_holes) translate([h[0], h[1], 0]) pin_hole_z(-box_s / 2, box_s / 2);
    // back face: blind pin holes round the axis and the boss's axle hole
    for (a = [0:90:270]) translate([disc_holes_r * cos(a), box_s + eps, disc_holes_r * sin(a)])
        rotate([90, 0, 0]) technic_blind_pin_hole(back_hole_depth);
    translate([0, box_s + boss_t, 0]) rotate([90, 0, 0]) translate([0, 0, 1]) axle_hole(6 - 2);
    // the socket's window in the far end
    translate([box_x[1] - sock_recess, box_s / 2 - sock_win[0] / 2, -sock_win[1] / 2]) cube([sock_recess + 1, sock_win[0], sock_win[1]]);
}

module output() color("#e0201b") difference() {
    rotate([90, 0, 0]) translate([0, 0, -eps]) hull() {
        cylinder(d = disc_d, h = disc_t - disc_chamfer + eps);
        cylinder(d = disc_d - 2 * disc_chamfer, h = disc_t + eps);
    }
    // through the disc: the axle and four pin holes (bore, counterbore at the outer face)
    rotate([90, 0, 0]) axle_hole(disc_t);
    for (a = [0:90:270]) translate([disc_holes_r * cos(a), 0, disc_holes_r * sin(a)]) rotate([90, 0, 0]) pin_hole_z(0, disc_t);
}

module socket() color("#a5a8ac") difference() {
    translate([box_x[1] - sock_depth, box_s / 2 - sock_win[0] / 2 + 0.2, -sock_win[1] / 2 + 0.2])
        cube([sock_depth - sock_recess, sock_win[0] - 0.4, sock_win[1] - 0.4]);
    translate([box_x[1] - sock_depth + 1.5, box_s / 2 - sock_open[0] / 2, -sock_open[1] / 2]) cube([sock_depth, sock_open[0], sock_open[1]]);
}

module nezha_motor() { body(); output(); socket(); }

module placed() if (legacy) translate(legacy_at) children(); else children();

echo(str("Nezha motor: box ", box_x[1] - box_x[0], " x ", box_s, " x ", box_s, ", disc ", disc_d, " x ", disc_t));

if (show_part) placed() {
    if (part == "assembly") nezha_motor();
    else if (part == "body") body();
    else if (part == "output") output();
    else if (part == "socket") socket();
}
