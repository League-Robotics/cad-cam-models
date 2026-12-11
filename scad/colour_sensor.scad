// ELECFREAKS PlanetX colour sensor ("Colour V2.0" on the board), one of the
// Nezha parts (FIRST DRAFT, 2026-12-11). Modelled from the user's four photos
// in ref/nezha_parts/ (photos.home project "Nezhaparts"), scaled off the LEGO
// panel it sits on: the two pins in the motor-end bracket are 16 mm apart,
// and the other bracket's holes sit 6 units (48) from them.
//
// The board is held at each end by a white two-piece bracket (a front half
// and a back half, clamping the PCB between them), 2 x 3 units in plan, with
// a Technic pin hole in each corner: 4 holes, 2 rows of 2, 16 mm apart
// across and 48 along. The 4P4C socket hangs off the back of one bracket, its
// plug opening at the module's end.
//
// Coordinates: Z = 0 on the back face of the PCB (the side with the palette
// print and the socket). The sensor faces -Z, toward the floor. X along the
// module, the socket end at -X. The origin is the module's centre; the holes
// are at x = +-24, y = +-8.
//
// From the face-on photo (to ~0.3 mm): the bracket outlines (16 x 24, 56
// overall), the hole positions, the lens block's outline and the windows.
// From the side and end photos (perspective, ~0.5 mm): the heights. Guessed:
// the PCB's length under the brackets and its thickness (1.6), the socket's
// inside.

/* [View] */
// "assembly", or one component: "pcb", "brackets", "lens", "socket",
// "parts" (the small parts on the front), "windows" (the lens block's LED and
// sensor windows), "contacts", "label" (the socket's)
part = "assembly";
// false when another file includes this one for its modules
show_part = true;

include <lego.scad>

/* [Grid] */
lego = technic_beam_hole_spacing;
cs_holes = [[-24, -8], [-24, 8], [24, -8], [24, 8]];

/* [PCB] */
pcb_t = 1.6;                 // guess
pcb = [44, 22.8];            // runs into each bracket; its length a guess

/* [Brackets] */
br_x = [12, 28];             // |x| of each bracket's inner and outer end
br_w = 24;                   // across (y)
br_r = 2.0;                  // corner rounding in plan
front_t = 4.0;               // front half, below the PCB's front face
back_w = 23;                 // back halves are a little narrower
back_inner = [14.2, 14.5];   // |x| of the back halves' inner ends: socket end, motor end
back_t = [4.9, 2.1];         // back halves over the PCB's back face: socket end, motor end
recess_d = 4.8;              // round recesses in the front face
recess_depth = 1.0;
recesses = [[16, 8], [20, 3.6]];   // per quadrant, mirrored to all four

/* [Lens block (front)] */
lens = [16.7, 22.6];         // the black block's outline
lens_c = [1.5, 0];           // its centre: 1.5 toward the motor end
lens_t = 3.3;                // below the PCB's front face
lens_r = 2.4;
win_c_d = 4.3;               // the centre window (the colour sensor chip)
win_d = 3.5;                 // the four LED windows
win_off = [5.0, 4.7];        // LED windows' offsets along x and y from the centre
win_depth = 0.4;

/* [Socket (back)] */
sock_x = [-29.6, -14.2];     // 1.6 proud of the bracket end
sock_w = 10.2;
sock_z = [2.3, 13.2];        // its top 2.6 up inside the back half
plug = [7.0, 3.5, 10.5];     // plug opening: width, z from, z to
plug_depth = 12;
latch = [3.2, 1.5];          // latch slot: width, extra height past the opening

$fn = 48;

module rrect(p0, p1, r) {
    translate([p0[0] + r, p0[1] + r]) offset(r) square([p1[0] - p0[0] - 2 * r, p1[1] - p0[1] - 2 * r]);
}

module slab(p0, p1, z0, z1, r) translate([0, 0, z0]) linear_extrude(z1 - z0) rrect(p0, p1, r);

// A Technic pin hole through z0..z1: the library's bore with its shoulder
// counterbore at both faces.
module pin_hole_through(z0, z1) {
    cb_r = technic_pin_connector_outer_diameter / 2 - technic_pin_connector_shoulder_wall_thickness;
    r = technic_hole_diameter / 2;
    d = technic_pin_connector_shoulder_depth;
    translate([0, 0, z0]) rotate_extrude() polygon([[0, -1], [cb_r, -1], [cb_r, d], [r, d],
        [r, z1 - z0 - d], [cb_r, z1 - z0 - d], [cb_r, z1 - z0 + 1], [0, z1 - z0 + 1]]);
}

// All four holes, also for parts built around the sensor.
module pin_holes() {
    for (h = cs_holes) translate(h) pin_hole_through(-pcb_t - front_t, back_t[0]);
}

module pcb() color("#2fb5e0") difference() {
    translate([-pcb[0] / 2, -pcb[1] / 2, -pcb_t]) cube([pcb[0], pcb[1], pcb_t]);
    pin_holes();
}

module bracket(s) {   // s = -1 the socket end, +1 the motor end
    i = s < 0 ? 0 : 1;
    x0 = s < 0 ? -br_x[1] : br_x[0];
    x1 = s < 0 ? -br_x[0] : br_x[1];
    bx0 = s < 0 ? -br_x[1] : back_inner[1];
    bx1 = s < 0 ? -back_inner[0] : br_x[1];
    difference() {
        union() {
            slab([x0, -br_w / 2], [x1, br_w / 2], -pcb_t - front_t, -pcb_t + 0.01, br_r);
            slab([bx0, -back_w / 2], [bx1, back_w / 2], -pcb_t, back_t[i], br_r);
        }
        for (h = cs_holes) if (sign(h[0]) == s) translate(h) pin_hole_through(-pcb_t - front_t, back_t[i]);
        for (r = recesses, sy = [-1, 1]) translate([s * r[0], sy * r[1], -pcb_t - front_t - 0.01])
            cylinder(d = recess_d, h = recess_depth + 0.01);
    }
}

module brackets() color("#f2f2ee") { bracket(-1); bracket(1); }

module lens_block() color("#151517") difference() {
    slab([lens_c[0] - lens[0] / 2, -lens[1] / 2], [lens_c[0] + lens[0] / 2, lens[1] / 2], -pcb_t - lens_t, -pcb_t + 0.01, lens_r);
    window_cuts();
}

module window_spots() {
    translate(lens_c) children(0);
    for (o = [[win_off[0], 0], [-win_off[0], 0], [0, win_off[1]], [0, -win_off[1]]]) translate(lens_c + o) children(1);
}

module window_cuts() translate([0, 0, -pcb_t - lens_t - 0.01]) window_spots() {
    cylinder(d = win_c_d, h = win_depth + 0.01);
    cylinder(d = win_d, h = win_depth + 0.01);
}

// The windows' floors with the chips in them: grey, the LEDs white, the
// colour chip brown.
module windows() translate([0, 0, -pcb_t - lens_t + win_depth]) window_spots() {
    union() { color("#6b6d70") translate([0, 0, -0.05]) cylinder(d = win_c_d, h = 0.05);
              color("#6b4a2e") translate([-1, -1, -0.3]) cube([2, 2, 0.3]); }
    union() { color("#6b6d70") translate([0, 0, -0.05]) cylinder(d = win_d, h = 0.05);
              color("#f4f1e4") translate([-0.8, -0.5, -0.3]) cube([1.6, 1.0, 0.3]); }
}

// A column of small parts beside the lens block (resistors, capacitors).
module parts() color("#5a4a3a") for (k = [-3:3]) translate([-8.9 - 0.8, k * 1.9 - 0.4, -pcb_t - 0.5]) cube([1.6, 0.8, 0.5]);

module socket() color("#9a9da1") difference() {
    translate([sock_x[0], -sock_w / 2, sock_z[0]]) cube([sock_x[1] - sock_x[0], sock_w, sock_z[1] - sock_z[0]]);
    // plug opening in the end face, latch slot on its far side
    translate([sock_x[0] - 1, -plug[0] / 2, plug[1]]) cube([plug_depth + 1, plug[0], plug[2] - plug[1]]);
    translate([sock_x[0] - 1, -latch[0] / 2, plug[2] - 0.01]) cube([plug_depth / 2 + 1, latch[0], latch[1]]);
}

// the four contacts, along the plug opening's PCB side
module contacts() color("#c9a13b")
    for (k = [0:3]) translate([sock_x[0] + 3, (k - 1.5) * 1.27 - 0.25, plug[1] - 0.01]) cube([plug_depth - 3, 0.5, 0.6]);

// the light blue label on the socket's back
module label() color("#5cc3ea")
    translate([sock_x[0] + 0.6, -sock_w / 2 + 0.6, sock_z[1] - 0.01]) cube([sock_x[1] - sock_x[0] - 1.2, sock_w - 1.2, 0.25]);

module colour_sensor() {
    pcb();
    brackets();
    lens_block();
    windows();
    parts();
    socket();
    contacts();
    label();
}

echo(str("colour sensor: ", 2 * br_x[1], " x ", br_w, " x ", sock_z[1] + pcb_t + front_t,
         " (along x across x high, socket to front face)"));
assert(br_x[1] - cs_holes[3][0] == lego / 2, "holes half a unit in from the ends");

if (show_part) {
    if (part == "assembly") colour_sensor();
    else if (part == "pcb") pcb();
    else if (part == "brackets") brackets();
    else if (part == "lens") lens_block();
    else if (part == "windows") windows();
    else if (part == "parts") parts();
    else if (part == "socket") socket();
    else if (part == "contacts") contacts();
    else if (part == "label") label();
}
