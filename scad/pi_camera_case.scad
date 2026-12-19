// Pi camera case: a thin case for a Raspberry Pi 4 or 5, vented at the sides, the camera inside with its
// lens through the lid, and a 1/4-20 heat-set insert on its back for a camera positioning rig.
// v6 (2026-12-13). v5 was printed 2026-12-13; its lid (30 spacing, 2.2 pins) did not fit Eric's camera.
//   v2 (Eric): the camera inside, hung from the lid; no vents in the lid.
//   v3 (Eric): the large lid fits his M12 lens holder, measured. A lid for CS lenses comes later.
//   v4 (Eric): lozenge keys, not Woodruff.
//   v5 (Eric): the Pi turned over, its underside to the back wall and the heat sink toward the camera;
//              no vents in the back. Pi and camera on plastic rivets: a support wider than the board's
//              hole, a pin narrower than it, melted down over the board. Only the lid has screws.
//   v6 (Eric, from the v5 print): the large camera's holes are 34 apart and 1.95 across, so pins 1.85;
//              insert holes 7.4 (was 7) and 4.4 (was 4).
//   Eric assembled it 2026-12-13: the v5 case, mount and keys with the v6 large lid. The larger insert
//   holes have not been printed, nor has lid_small.
//
// Prints, all flat and without supports:
//   case       open-topped tray, back wall on the bed, with the Pi's four rivets
//   lid_large  for 38 x 38 camera boards with an M12 lens (IMX296 etc.); big_pitch is the
//              board's hole spacing. Lids print outside face down; a tab closes the case's open end
//              above the USB sockets
//   lid_small  for the 25 x 24 Raspberry Pi camera modules (v1, v2, v3), holes 21 x 12.5
//   mount      block for the 1/4-20 insert, glued to the back
//   key        two small lozenges (round ends): half in the mount's pockets, half in the case's slots
//
//   openscad -D 'part="case"' ...        one part, in its print orientation
//   part = "plate"                       all the prints laid out; "assembly" with show = one component
//
// Datum: x and y are the Pi's own board coordinates (x 0 the SD card end, 85 the USB end; y 0 the
// power / HDMI edge, 56 the GPIO edge), z = 0 the case's back face (the bed), the lid toward +z.
include <raspberry_pi.scad>

/* [Part] */
part = "assembly";
show = "all";
big_pitch = 34;             // the large camera board's holes: Eric measured about 34 on his; Raspberry Pi and Waveshare's are 30

/* [Published: maker drawings] */
big_board = 38;             // IMX296 boards: Raspberry Pi GS camera, Waveshare; Arducam
small_board = [23.862, 25]; // Raspberry Pi camera modules: along the cable, across
small_lens = 9.462;         // lens from the board's cable edge
small_holes_x = [-0.038, 12.4]; // hole rows from the lens, away from the cable edge (14.5 and 2 from the far edge)
small_holes_y = 21;

/* [Measured by Eric, 2026-12-13: his M12 lens holder, heights above the camera's circuit board] */
holder_sq_h = 4.9;          // top of the square part
holder_h = 8.9;             // top of the round part, the lens unscrewed
holder_d = 14.03;           // the round part, centred on the square

/* [Measured by Eric on the v5 print, 2026-12-13] */
big_hole_d = 1.95;          // his large camera board's holes
big_pin_d = 1.85;           // his pick for the pins; the 2.2 ones measured 2.19

/* [Eric's numbers] */
sink_h = 8;                 // his heat sinks, about
rivet_h = 4;                // the rivet's pin, from the support up: through the board, the rest to melt
ins_hole_d = 7.4;           // 1/4-20 heat-set insert: its plain end measures 7.15; the Carvera parts' 7 was too small (2026-12-13)
ins_len = 9;                // the insert is at least this long
m3_ins_d = 4.4;             // M3 heat-set insert: its plain end measures 4.22, hole at least 4.35; 4 was too small (2026-12-13)
pi_pin_d = 2.4;             // pin for the Pi's 2.7 holes: pi_frame.scad's, which fits

/* [Our picks] */
back_t = 3;                 // back wall
stand_h = 4;                // under the Pi: the SD card slot is 1.5, the soldered pins 2 to 3
front_h = 23.5;             // the Pi's component face to the lid: the sockets are 16; the large camera
                            // takes 9.5 under the lid, the heat sink 10.4, and the ribbon runs between
lid_t = 3;
x_in = [-2.8, 85.6];        // inside; the SD card stands 2.5 out of the board's end
x_out = [-5.2, 88];         // the USB end's face is flush with the sockets
y_in = [-0.8, 56.8];
y_out = [-4, 60];
drop_y = -2.8;              // channels in the power side's wall: the sockets stand up to 2.5 past the board
corner_r = 3;               // the mount's corners
ear_x = [-1.2, 84];         // the M3 screws
ear_y = [-4.1, 60.1];
ear_d = 8;
m3_ins_depth = 12;
m3_clear_d = 3.4;
support_d = 6;              // the Pi's supports
big_post_d = 5;
small_pin_d = 1.9;          // pin for the small camera's 2.2 holes
small_post_d = 4.5;
pilot_d = 0.8;              // blind hole up the middle of a support wider than pilot_over: the slicer walls it,
pilot_over = 5;             // and the support prints solid, not 15 % infill (sliced 2026-12-18: 6 across is
                            // about half hollow without it; 5 and under print solid as they are)
big_post_h = holder_sq_h + 0.5; // lid to camera board: the holder's square part stops 0.5 under the lid
small_post_h = 2.5;         // the small camera's body comes up into the lid's opening
big_lens_d = 15;            // round the holder's round part, 0.5 a side
small_lens_sq = 12;         // Camera Module 3's body is 10.8 square
lens_ease = 1;              // the openings' outside edges, at 45
tab_clear = 0.2;            // the lid's tab in the case's open end, each side
tab_inset = 0.1;            // and its outer face, in from the lid's edge
axis_x = 42.5;              // lens and 1/4-20 share this axis
axis_y = 20;                // as near the Pi's camera socket (y 11.5) as the 38 board lets it
mount = [34, 30, 12];
key_len = 10;               // a lozenge, round ends (Eric)
key_t = 4;
key_deep = 3;               // into the mount
key_x = 11;                 // keys each side of the insert
key_clear = 0.15;           // each side
vent_w = 3;
vent_pitch = 6;

$fn = 64;
eps = 0.01;

z_under = back_t + stand_h;            // the Pi's underside, on the supports
z_face = z_under + pi_board[2];        // its component face
z_rim = z_face + front_h;
z_usb = z_face + 16;                   // the sockets' tops
win_z = [z_face - 3, z_face + 7.5];    // windows for the plugs on the power side
windows = [[4.7, 17.7], [19.3, 46.2], [48.6, 58.4]]; // USB-C; the two micro HDMI; audio (Pi 4)
sd_y = [18.5, 37.5];
sd_top = 17;                           // the card's window, from the back face up
vent_top = z_rim - 5;
cam_under = front_h - big_post_h - 1.6 - 2.5; // component face to the large camera's ribbon socket

module box(x, y, z) translate([x[0], y[0], z[0]]) cube([x[1] - x[0], y[1] - y[0], z[1] - z[0]]);
module at_ears() for (x = ear_x, y = ear_y) translate([x, y, 0]) children();
module at_posts() for (h = pi_holes) translate([h[0], h[1], 0]) children();
module at_big() for (sx = [-1, 1], sy = [-1, 1]) translate([axis_x + sx * big_pitch / 2, axis_y + sy * big_pitch / 2, 0]) children();
module at_small() for (x = small_holes_x, s = [-1, 1]) translate([axis_x + x, axis_y + s * small_holes_y / 2, 0]) children();

echo(case_outside = [x_out[1] - x_out[0], ear_y[1] - ear_y[0] + ear_d, z_rim], with_lid = z_rim + lid_t, z_under = z_under, z_face = z_face,
     holder_past_lid = holder_h - big_post_h - lid_t, sink_to_camera = cam_under - 2.4 - sink_h);
assert(mount[2] - key_deep >= 3, "the key's pocket is too near the mount's outer face");
assert(mount[2] >= ins_len + 2, "no room for the melt behind the insert");
assert(key_x - key_t / 2 - key_clear - ins_hole_d / 2 >= 3, "the key's pocket is too near the insert");
assert(axis_y - big_board / 2 >= y_in[0] + 1, "the large camera board touches the wall");
assert(cam_under - 2.4 - sink_h >= 3, "no room for the ribbon between the heat sink and the camera");
assert(holder_h - big_post_h >= lid_t, "the lens holder stops inside the lid: a wide lens could not screw down");
assert(y_in[0] - ear_y[0] - m3_ins_d / 2 >= 1, "the M3 insert is too near the inside wall");
assert(z_rim - z_usb >= 2, "the USB sockets touch the lid");

// a melt rivet: the support from z = 0 up, then the pin
module rivet(d, h, pin_d) {
    difference() {
        translate([0, 0, -1]) cylinder(d = d, h = h + 1);
        if (d > pilot_over) cylinder(d = pilot_d, h = h + eps);   // from the support's foot to the pin's; the pin stays solid
    }
    translate([0, 0, h - eps]) cylinder(d = pin_d, h = rivet_h - 0.4 + eps);
    translate([0, 0, h + rivet_h - 0.4 - eps]) cylinder(d1 = pin_d, d2 = pin_d - 0.8, h = 0.4 + eps);
}

// square corners: the ears round them off, and a rounded corner there left a sliver of a notch
module outline() { translate([x_out[0], y_out[0]]) square([x_out[1] - x_out[0], y_out[1] - y_out[0]]); at_ears() circle(d = ear_d); }
module stadium(len, w) hull() for (s = [-1, 1]) translate([0, s * (len - w) / 2]) circle(d = w);
module key_hole() stadium(key_len + 2 * key_clear, key_t + 2 * key_clear);

module case() {
    difference() {
        linear_extrude(z_rim, convexity = 10) outline();
        box(x_in, y_in, [back_t, z_rim + 1]);
        at_ears() translate([0, 0, z_rim - m3_ins_depth]) cylinder(d = m3_ins_d, h = 50);
        // power side: windows for the plugs, and channels for the sockets to drop past
        for (w = windows) {
            box(w, [y_out[0] - 1, 1], win_z);
            box(w, [drop_y, 1], [win_z[0], z_rim + 1]);
        }
        // USB end: open to the rim, so the sockets drop in (either order: Pi 4 and Pi 5)
        box([x_in[1] - 1, x_out[1] + 1], [0.8, 55.2], [z_under - 1, z_rim + 1]);
        // SD end: a window at the card, and a notch in the back so fingers get hold of it
        box([x_out[0] - 1, x_in[0] + 1], sd_y, [-1, sd_top]);
        box([x_out[0] - 1, 2], sd_y, [-1, back_t + 1]);
        // the keys' slots, right through the back
        for (s = [-1, 1]) translate([axis_x + s * key_x, axis_y, -1]) linear_extrude(back_t + 2) key_hole();
        // vents, in the sides only
        for (x = [4.5 : vent_pitch : 78]) box([x - vent_w / 2, x + vent_w / 2], [y_in[1] - 1, y_out[1] + 1], [z_under - 1, vent_top]);
        for (x = [7.5 : vent_pitch : 76]) box([x - vent_w / 2, x + vent_w / 2], [y_out[0] - 1, 1],
            [x > windows[2][1] + 2 ? z_under - 1 : win_z[1] + 3, vent_top]);
        for (y = [4 : vent_pitch : 53]) box([x_out[0] - 1, x_in[0] + 1], [y - vent_w / 2, y + vent_w / 2],
            [y > sd_y[0] - 3 && y < sd_y[1] + 3 ? sd_top + 3 : z_under - 1, vent_top]);
    }
    at_posts() translate([0, 0, back_t]) rivet(support_d, stand_h, pi_pin_d);
}

// ---- lids, as mounted: z = 0 the inside face, +z the outside. Printed the other way up ----
module lid_plate() {
    linear_extrude(lid_t, convexity = 10) outline();
    // USB end: down to just above the sockets, slotted for air
    difference() {
        box([x_in[1], x_out[1] - tab_inset], [0.8 + tab_clear, 55.2 - tab_clear], [-(z_rim - z_usb - 1), 1]);
        for (y = [7 : vent_pitch : 50]) box([x_in[1] - 1, x_out[1] + 1], [y - vent_w / 2, y + vent_w / 2], [-(z_rim - z_usb - 2.8), -1]);
    }
}
module lid_holes() at_ears() translate([0, 0, -1]) cylinder(d = m3_clear_d, h = lid_t + 2);

module lid_large() {
    difference() {
        lid_plate();
        lid_holes();
        translate([axis_x, axis_y, -1]) cylinder(d = big_lens_d, h = lid_t + 2);
        translate([axis_x, axis_y, lid_t - lens_ease]) cylinder(d1 = big_lens_d, d2 = big_lens_d + 4 * lens_ease, h = 2 * lens_ease);
    }
    at_big() mirror([0, 0, 1]) rivet(big_post_d, big_post_h, big_pin_d);
}

module lid_small() {
    difference() {
        lid_plate();
        lid_holes();
        translate([axis_x, axis_y, -1]) linear_extrude(lid_t + 2) square(small_lens_sq, center = true);
        translate([axis_x, axis_y, lid_t - lens_ease]) linear_extrude(2 * lens_ease, scale = 1 + 4 * lens_ease / small_lens_sq) square(small_lens_sq, center = true);
    }
    at_small() mirror([0, 0, 1]) rivet(small_post_d, small_post_h, small_pin_d);
}
module lid_print() translate([0, 56, lid_t]) rotate([180, 0, 0]) children();

// ---- mount and key ----
// z = 0 the outer face (the rig's side, on the bed), mount[2] the glue face
module mount() difference() {
    linear_extrude(mount[2]) offset(corner_r) square([mount[0] - 2 * corner_r, mount[1] - 2 * corner_r], center = true);
    translate([0, 0, -1]) cylinder(d = ins_hole_d, h = mount[2] + 2);   // right through: the melt has somewhere to go
    for (s = [-1, 1]) translate([s * key_x, 0, mount[2] - key_deep - 0.2]) linear_extrude(key_deep + 1) key_hole();
}
// a lozenge standing on the bed, long in y
key_h = key_deep + back_t - 0.2;        // stops just short of the case's inside face
module key() linear_extrude(key_h) stadium(key_len, key_t);

// ---- stand-ins ----
module heat_sink() translate([22.25, 25.5, z_face + 2.4]) {             // on the Pi 4's chip
    cube([15, 14, 2]);
    for (i = [0 : 4]) translate([i * 3.3, 0, 0]) cube([1.8, 14, sink_h]);
}
// the camera boards' backs
z_big = z_rim - big_post_h - 1.6;
z_small = z_rim - small_post_h - 1.12;
module tube(od, id, h) difference() { cylinder(d = od, h = h); translate([0, 0, -1]) cylinder(d = id, h = h + 2); }
module camera_large() translate([axis_x, axis_y, z_big]) {              // Waveshare IMX296-130's drawing, Eric's lens holder
    difference() {
        translate([-19, -19, 0]) cube([38, 38, 1.6]);
        for (sx = [-1, 1], sy = [-1, 1]) translate([sx * big_pitch / 2, sy * big_pitch / 2, -1]) cylinder(d = big_hole_d, h = 4);
    }
    difference() {
        translate([-8.5, -8.5, 1.6]) cube([17, 17, holder_sq_h]);       // 17 square is Waveshare's
        translate([0, 0, 1.6 + 1.5]) cylinder(d = 12, h = 20);
    }
    translate([0, 0, 1.6 + 1.5]) tube(holder_d, 12, holder_h - 1.5);
    translate([-19, -11, -2.5]) cube([5.5, 22, 2.5]);
}
// an M12 lens, a stand-in: 23.6 from the board's back to its front, as Waveshare's
module lens_large() translate([axis_x, axis_y, z_big + 1.6]) {
    translate([0, 0, 3]) cylinder(d = 11.9, h = holder_h + 1 - 3);
    translate([0, 0, holder_h + 1]) cylinder(d = 14, h = 22 - holder_h - 1);
}
module camera_small() translate([axis_x, axis_y, z_small]) {            // Camera Module 3's drawing
    difference() {
        translate([-small_lens, -12.5, 0]) cube([small_board[0], small_board[1], 1.12]);
        for (x = small_holes_x, s = [-1, 1]) translate([x, s * small_holes_y / 2, -1]) cylinder(d = 2.2, h = 4);
    }
    translate([-5.4, -5.4, 1.12]) cube([10.8, 10.8, 3.5]);
    translate([0, 0, 1.12]) cylinder(d = 5.75, h = 7);
    translate([-small_lens, -9.8, -2.75]) cube([5.71, 19.6, 2.75]);
}
// the ribbon: up out of the Pi 4's camera socket, over the heat sink, a loop at the SD end, into the camera
module ribbon(cam_x, z_cam) {
    a = z_face + 12;
    z = z_cam - 1.4;
    p = [[46.5, 11.5, z_face + 5.5], [46.5, 11.5, a - 2], [44.5, 11.8, a], [12, 16.5, a], [10, 17, a + 1], [10, 17, z - 1], [12, 17.5, z],
         [cam_x - 4, axis_y, z], [cam_x, axis_y, z]];
    for (i = [0 : len(p) - 2]) hull() for (q = [p[i], p[i + 1]])
        translate(q) rotate([90, 0, 0]) cylinder(d = 0.4, h = 16, center = true, $fn = 8);
}
module screw(d, len, head_d, head_h) { cylinder(d = head_d, h = head_h); translate([0, 0, -len]) cylinder(d = d, h = len + eps); }

module component(c) {
    if (c == "case") color("#4a7fb5") case();
    if (c == "lid_large") color("#e8c547") translate([0, 0, z_rim]) lid_large();
    if (c == "lid_small") color("#e88b47") translate([0, 0, z_rim]) lid_small();
    if (c == "mount") color("#c8553d") translate([axis_x, axis_y, -mount[2]]) mount();
    if (c == "keys") color("#57a773") for (s = [-1, 1]) translate([axis_x + s * key_x, axis_y, -key_deep]) key();
    if (c == "insert_14") color("#c9a24b") translate([axis_x, axis_y, -mount[2]]) tube(ins_hole_d, 5.2, ins_len);
    if (c == "inserts_m3") color("#c9a24b") at_ears() translate([0, 0, z_rim - 5.8]) tube(m3_ins_d, 2.6, 5.7);
    if (c == "screws_lid") color("#6f767d") at_ears() translate([0, 0, z_rim + lid_t]) screw(2.9, 8, 5.5, 3);
    if (c == "pi_board") color("#1f7a3a") translate([0, 0, z_under]) pi_board_shape();
    if (c == "pi_parts") color("#b8bcc2") translate([0, 0, z_under]) pi_parts();
    if (c == "heat_sink") color("#333a40") heat_sink();
    if (c == "camera_large") color("#27456e") camera_large();
    if (c == "lens_large") color("#59636e") lens_large();
    if (c == "camera_small") color("#27456e") camera_small();
    if (c == "ribbon_large") color("#f2f2ee") ribbon(axis_x - 18, z_big);
    if (c == "ribbon_small") color("#f2f2ee") ribbon(axis_x - small_lens + 1, z_small);
}
common = ["case", "mount", "keys", "insert_14", "inserts_m3", "screws_lid", "pi_board", "pi_parts", "heat_sink"];
large_set = ["lid_large", "camera_large", "lens_large", "ribbon_large"];
small_set = ["lid_small", "camera_small", "ribbon_small"];

if (part == "case") case();
if (part == "lid_large") lid_print() lid_large();
if (part == "lid_small") lid_print() lid_small();
if (part == "mount") mount();
if (part == "key") key();
if (part == "keys") for (s = [0, 1]) translate([s * 10, 0, 0]) key();
if (part == "plate") {
    color("#4a7fb5") case();
    color("#e8c547") translate([105, 0, 0]) lid_print() lid_large();
    color("#e88b47") translate([105, -82, 0]) lid_print() lid_small();
    color("#c8553d") translate([15, -40, 0]) mount();
    for (s = [0, 1]) color("#57a773") translate([45 + s * 10, -38, 0]) key();
}
if (part == "assembly") {
    if (show == "all" || show == "large") for (c = concat(common, large_set)) component(c);
    else if (show == "small") for (c = concat(common, small_set)) component(c);
    else component(show);
}
