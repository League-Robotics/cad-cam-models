// Elecfreaks Cutebot Pro (micro:bit robot), part by part. SECOND DRAFT (2026-12-11).
//
// Sources (cutebots/README.md has the details):
//   - Elecfreaks' top-view render (ref/cutebot_pro/elecfreaks_top_render.png), registered
//     to the 8 mm grid to 0.03 mm: the lower deck's outline, the print on both decks, and
//     where the visible parts sit (cutebots/pro_render.py);
//   - the Carvera scans of 2026-11-04 and 2026-11-05: heights (cutebots/pro_measure.py);
//   - photos of the robot with the upper deck off, its underside and the upper deck
//     (ref/cutebot_pro/, cutebots/pro_photos.py): the upper deck's outline, and the parts the
//     render can't see (under the upper deck, underneath);
//   - Eric (2026-12-11): both decks are 1.6 mm FR4, the upper deck's top is 16.2 above the
//     lower deck's top, every boss is on the 8 mm LEGO grid;
//   - downloaded models (cutebots/parts/): micro:bit (Kitronik, V1.5), KiCad's socket,
//     headers, JST PH, capacitors, LQFP-48.
//
// Robot frame (datum): +x the robot's right, +y forward (the micro:bit / sonar end), +z up,
// mm. Origin on the ground, on the centreline, on the grid row through the middle pin holes;
// every hole and boss is on the 8 mm grid through the origin. The axle is 0.5 mm ahead of it.
//
//   openscad -D 'part="all"' cutebots/cutebot_pro.scad
//   part: all, or one of the names in the show() list at the bottom

include <scan/pro_decks.scad>

part = "all";
hide = [];          // parts to leave out; the upper deck and all on it:
                    // ["upper_deck", "upper_print", "plating", "press_nuts", "upper_screws", "battery"]
$fn = 40;
eps = 0.01;
skin = 0.2;         // the top 0.2 mm of each deck is split into its print colours, side by side
                    // (no two surfaces at one height: viewers z-fight them)

// ------------------------------------------------------------------ decks
pcb_t = 1.6;                    // both decks, FR4 (Eric)
lower_top = 20.1;               // lower deck surface over the ground (both scans: 20.05, 20.09)
upper_top = lower_top + 16.2;   // 36.3 (Eric; the scans read 36.1-36.2)
lower_bot = lower_top - pcb_t;  // 18.5: the caster fills this
upper_bot = upper_top - pcb_t;  // 34.7: the standoffs' length is upper_bot - lower_top

// lower deck holes
inserts = [[-32, 64], [32, 64], [-8, 80], [8, 80]];     // threaded inserts, flange on top
insert_flange = [6.5, 1.0];                             // diameter, height above the deck (scan)
insert_bore = 2.5;
standoff_xy = [for (x = [-16, 16]) for (y = [-24, 24]) [x, y]];   // the upper deck's screws
caster_screws = [[-7.8, 62], [7.8, 62]];                // render; heads 5.6 across
rivets = [for (x = [-19.2, 19.2]) for (y = [13.6, -12.9]) [x, y]];   // motor-housing push rivets (photo)
motor_slot = [19, 14.5];                                // x, y: the motors' encoders go through it

// upper deck holes, rows at x = +-16 from y = 24 (front) to -24 by 8
pin_holes = [for (x = [-16, 16]) for (y = [-16, 0, 16]) [x, y]];   // LEGO pin holes, plated
pin_d = 4.8;
nuts = [for (x = [-16, 16]) for (y = [-8, 8]) [x, y]];             // press nuts (threaded bosses)
nut_flange = [6.0, 1.0];       // under the deck
box_screws = [[0, 42.5], [0, -32.5]];                              // hold the battery box, heads below

// ------------------------------------------------------------------ parts on the decks
battery = [20.5, [-32.5, 46.5], 58.6];   // width, y range, top (scans: 20.5 wide, 58.5-58.8)
battery_r = 3;                           // plan corner radius (photo)
battery_edge = 2;                        // top edge round

axle_y = 0.5;                            // the shaft in the render; the scans' wheel fits 0 ... 1
axle_z = 25.5;                           // (scan fits 25.0-25.6)
housing_x = [10.5, 32.5];                // motor housings, |x| (render; 11-04 scan 32.2-32.6)
housing_y = [-6.8, 8.0];                 // (render; scans -6.7 ... 8.2)
housing_top = 31.8;                      // (scans)

edge_conn = [56.8, 6.0, 10.7];           // micro:bit edge connector: length, depth, height (render, scans)
edge_conn_y = 53.0;                      // its centre (render: 50 ... 56)
mb_y = 52.8;                             // the slot, and the micro:bit board's centre (render)
mb_top = 67.3;                           // micro:bit's top edge (scans 67.1-67.2, 68 +- 1)
mb_bottom = mb_top - 42;                 // 25.3: 5.5 into the connector

sonar_xy = [0, 67.3];                    // 2 x 4 socket, 4 along x (render; scan top 28.8-29.0)
headlight_x = 32.0;                      // 8 mm LEDs lying, pointing forward (render; scan top 28.6-29.2)
headlight_y = [74.6, 85.8];              // flange back face, dome tip (render)
headlight_z = lower_top + 4.5;

wheel = [51, 36.4, 55.0];                // diameter, inner face |x| (render), outer face |x| (scans 54.75, render 55.8)

assert(upper_bot - lower_top > housing_top - lower_top, "the housings fit under the upper deck");
assert(battery[2] > upper_top);
echo(standoff_length = upper_bot - lower_top, battery_height = battery[2] - upper_top, mb_bottom = mb_bottom);

// ------------------------------------------------------------------ helpers
module stl(name) import(str("parts/", name, ".stl"), convexity = 6);
module at(xy, z = 0) for (p = xy) translate([p[0], p[1], z]) children();
module mirror_x() { children(); mirror([1, 0, 0]) children(); }
module rbox(size, r) linear_extrude(size[2]) offset(r) square([size[0] - 2 * r, size[1] - 2 * r], center = true);
module print2d(list) for (p = list) polygon(p[0], p[1]);     // [[points, paths], ...] from pro_decks.scad

// ------------------------------------------------------------------ decks
module lower_holes(h = 4) {
    at(inserts) cylinder(d = 4.2, h = h);
    at(standoff_xy) cylinder(d = 3.2, h = h);
    at(caster_screws) cylinder(d = 2.7, h = h);
    at(rivets) cylinder(d = 3.5, h = h);
    translate([0, axle_y, 0]) rbox([motor_slot[0], motor_slot[1], h], 1);
}
// the deck's top skin, one colour at a time: "white" is what the blue and cream don't cover
module lower_skin2d(which) intersection() {
    polygon(pro_lower_outline);
    if (which == "blue") print2d(pro_lower_blue);
    else if (which == "cream") difference() { print2d(pro_lower_cream); print2d(pro_lower_blue); }
    else difference() { polygon(pro_lower_outline); print2d(pro_lower_blue); print2d(pro_lower_cream); }
}
module lower_deck() difference() {
    union() {
        translate([0, 0, lower_bot]) linear_extrude(pcb_t - skin) polygon(pro_lower_outline);
        translate([0, 0, lower_top - skin]) linear_extrude(skin) lower_skin2d("white");
    }
    translate([0, 0, lower_bot - 1]) lower_holes();
}
module lower_print(which) difference() {
    translate([0, 0, lower_top - skin]) linear_extrude(skin) lower_skin2d(which);
    translate([0, 0, lower_bot - 1]) lower_holes();
}

module upper_holes(h = 4) {
    at(pin_holes) cylinder(d = pin_d, h = h);
    at(nuts) cylinder(d = 2.6, h = h);
    at(standoff_xy) cylinder(d = 3.2, h = h);
    at(box_screws) cylinder(d = 2.2, h = h);
}
module upper_deck() difference() {
    union() {
        translate([0, 0, upper_bot]) linear_extrude(pcb_t - skin) polygon(pro_upper_outline);
        translate([0, 0, upper_top - skin]) linear_extrude(skin) difference() {
            polygon(pro_upper_outline);
            print2d(pro_upper_blue);
        }
    }
    translate([0, 0, upper_bot - 1]) upper_holes();
}
module upper_print() difference() {
    translate([0, 0, upper_top - skin]) linear_extrude(skin) intersection() {
        print2d(pro_upper_blue);
        polygon(pro_upper_outline);
    }
    translate([0, 0, upper_bot - 1]) upper_holes();
}

// plating rings round the pin holes, both faces
module plating() for (z = [upper_top, upper_bot - 0.05]) at(pin_holes, z) difference() {   // rings standing 0.05 proud
    cylinder(d = pin_d + 1.6, h = 0.05);
    translate([0, 0, -1]) cylinder(d = pin_d, h = 2);
}

// ------------------------------------------------------------------ hardware
module standoffs() at(standoff_xy, lower_top) difference() {
    cylinder(d = 5 / cos(30), h = upper_bot - lower_top, $fn = 6);     // M3, 5 mm across flats
    translate([0, 0, -1]) cylinder(d = 2.6, h = 20);
}

module pan_head(d, h) resize([d, d, h]) difference() { sphere(d = d, $fn = 32); translate([0, 0, -d]) cube(2 * d, center = true); }

module screws() {                                                   // the lower deck's
    at(caster_screws, lower_top - eps) pan_head(5.6, 1.6);
    at(standoff_xy, lower_bot + eps) mirror([0, 0, 1]) pan_head(5.6, 1.5);
}
module upper_screws() {                                             // the upper deck's
    at(standoff_xy, upper_top - eps) pan_head(5.6, 1.5);              // scan: tops 37.4-37.8
    at(box_screws, upper_bot + eps) mirror([0, 0, 1]) pan_head(4, 1.3);
}

module inserts_() at(inserts, lower_top - eps) difference() {
    cylinder(d = insert_flange[0], h = insert_flange[1] + eps);
    translate([0, 0, -1]) cylinder(d = insert_bore, h = 3);
}
module press_nuts() at(nuts, upper_bot - nut_flange[1]) difference() {
    cylinder(d = nut_flange[0], h = nut_flange[1] + eps);
    translate([0, 0, -1]) cylinder(d = 2.6, h = 3);
}

// ------------------------------------------------------------------ battery box (on the upper deck)
module battery_box() translate([0, (battery[1][0] + battery[1][1]) / 2, upper_top - eps]) {
    L = battery[1][1] - battery[1][0];
    H = battery[2] - upper_top + eps;
    hull() {
        rbox([battery[0], L, H - battery_edge], battery_r);
        translate([0, 0, H - battery_edge]) minkowski() {
            rbox([battery[0] - 2 * battery_edge, L - 2 * battery_edge, eps], max(battery_r - battery_edge, 0.5));
            sphere(r = battery_edge, $fn = 16);
        }
    }
}

// ------------------------------------------------------------------ motors
// Blue housings over N20 gearmotors on the axle line, held by push rivets through tabs.
module housings() mirror_x() difference() {
    union() {
        translate([housing_x[0], housing_y[0], lower_top - eps])
            cube([housing_x[1] - housing_x[0], housing_y[1] - housing_y[0], housing_top - lower_top + eps]);
        for (r = rivets) if (r[0] > 0) hull() {                       // the tabs under the rivets
            translate([r[0], r[1], lower_top - eps]) cylinder(d = 9, h = 1.5);
            translate([r[0] - 4.5, r[1] > 0 ? housing_y[1] - 1 : housing_y[0], lower_top - eps]) cube([9, 1, 1.5]);
        }
    }
    // hollow for the motor, open at the inner end, a hole for the shaft at the outer
    translate([housing_x[0] - 1, axle_y - 6.1, lower_top + 0.3]) cube([housing_x[1] - housing_x[0], 12.2, 10.3]);
    translate([housing_x[1] - 2, axle_y, axle_z]) rotate([0, 90, 0]) cylinder(d = 4, h = 5);
}

module rivet_heads() at(rivets, lower_top + 1.5 - eps) resize([7, 7, 3]) difference() {
    sphere(d = 7, $fn = 32);
    translate([0, 0, -7]) cube(14, center = true);
}

// N20: can with flats (12 wide, 10 tall), gearbox 12 x 10, encoder board and magnet at the inner end
n20_can = [10.0, 23.0];         // |x|
n20_gear = [23.0, 31.5];
module n20() mirror_x() translate([0, axle_y, axle_z]) {
    translate([n20_can[0], 0, 0]) rotate([0, 90, 0]) intersection() {
        cylinder(d = 12, h = n20_can[1] - n20_can[0]);
        cube([10, 12, 40], center = true);
    }
    translate([n20_gear[0], -6, -5]) cube([n20_gear[1] - n20_gear[0], 12, 10]);
    translate([n20_gear[1] - eps, 0, 0]) rotate([0, 90, 0]) difference() {          // D shaft into the hub
        cylinder(d = 3, h = wheel[1] + 4 - n20_gear[1]);
        translate([1, -2, -1]) cube([2, 4, 20]);
    }
}
module bushings() mirror_x() translate([housing_x[1] - eps, axle_y, axle_z]) rotate([0, 90, 0]) cylinder(d = 4.5, h = 0.8);   // brass, render
module encoders() mirror_x() translate([0, axle_y, 0]) {
    translate([9.0, -6.5, 14]) cube([1, 13, axle_z + 6 - 14]);           // the board, through the slot
    translate([5.8, 0, axle_z]) rotate([0, 90, 0]) cylinder(d = 6, h = 3.2);   // the magnet
    translate([10.0, -4.5, 13.5]) cube([4, 9, 4.5]);                       // its connector, under the deck
}

// ------------------------------------------------------------------ wheels
module tyres() mirror_x() translate([(wheel[1] + wheel[2]) / 2, axle_y, axle_z]) rotate([0, 90, 0])
    rotate_extrude($fn = 96) translate([18.5, 0]) offset(r = 3, $fn = 16) offset(delta = -3)
        translate([0, -(wheel[2] - wheel[1]) / 2]) square([wheel[0] / 2 - 18.5, wheel[2] - wheel[1]]);

module hubs() mirror_x() translate([0, axle_y, axle_z]) rotate([0, 90, 0]) difference() {
    union() {
        translate([0, 0, wheel[1] + 0.5]) cylinder(r = 18.6, h = wheel[2] - wheel[1] - 1.5, $fn = 72);
        translate([0, 0, wheel[1] - 1.5]) cylinder(d = 8, h = 2.1);         // adapter onto the motor shaft
    }
    for (k = [0 : 4]) rotate(k * 72) translate([0, 0, wheel[1] + 6]) linear_extrude(20)   // five windows
        polygon([[3.5, 1.2], [16.5, 5.5], [16.5, -5.5]]);
}

// ------------------------------------------------------------------ micro:bit and its connector
module edge_connector() difference() {
    translate([0, edge_conn_y, lower_top - eps]) rbox([edge_conn[0], edge_conn[1], edge_conn[2] + eps], 1.2);
    translate([-26.3, mb_y - 0.95, mb_bottom]) cube([52.6, 1.9, 20]);
}
module edge_pins() for (s = [-1, 1]) translate([-27, edge_conn_y + s * (edge_conn[1] / 2 + 0.7) - 0.7, lower_top - eps]) cube([54, 1.4, 0.3]);

// Kitronik's V1.5 model: x along the board's height (edge at +17.72), y through it (front +), z across
module microbit_place() multmatrix([[0, 0, 1, 0], [0, 1, 0, mb_y - 1.28], [-1, 0, 0, mb_bottom + 17.72], [0, 0, 0, 1]]) children();
module microbit() microbit_place() stl("microbit_board");
module microbit_parts() microbit_place() stl("microbit_parts");
module microbit_pads() microbit_place() stl("microbit_pads");

// ------------------------------------------------------------------ on the lower deck
// KiCad parts: origin at pin 1, z up from the board surface
module sonar_socket() {
    translate([sonar_xy[0], sonar_xy[1], lower_top]) rotate(90) translate([1.27, 3.81, 0]) stl("socket_2x04");
    translate([-0.2, 60, lower_top - eps]) difference() {                                    // the "iic" clip (photo)
        rbox([7.6, 7.2, 2.5], 0.5);
        translate([0, 0, -1]) rbox([4.4, 4.0, 5], 0.3);
    }
}
module headlights() mirror_x() translate([headlight_x, 0, headlight_z]) rotate([-90, 0, 0]) {
    translate([0, 0, headlight_y[0]]) cylinder(d = 9, h = 1.2);
    translate([0, 0, headlight_y[0] + 1.2 - eps]) cylinder(d = 8, h = headlight_y[1] - headlight_y[0] - 5.2);
    translate([0, 0, headlight_y[1] - 4]) sphere(d = 8);
}
module headlight_leads() mirror_x() for (i = [0 : 3]) translate([headlight_x - 3.81 + 2.54 * i, 0, 0]) {
    translate([-0.25, 73, lower_top - eps]) cube([0.5, 0.5, headlight_z - lower_top]);
    translate([-0.25, 73, headlight_z - 0.25]) cube([0.5, headlight_y[0] - 73 + eps, 0.5]);
}

// 3 x 4 headers at the rear corners, turned 19.5 deg along the deck's edge (render):
// row 0 signal (blue left, yellow right), row 1 V (red), row 2 G (black, rearmost)
module header_row(r, s) translate([s * 24.5, -32.4, lower_top]) rotate(s * 19.5)
    translate([3.81, 2.54 - 2.54 * r, 0]) rotate(-90) stl("header_1x04");
module i2c_header() translate([-21.1, 43.85 + 3.81, lower_top]) stl("header_1x04");     // render

module jsts() {
    translate([21.4, 46.6, lower_top]) rotate(90) translate([-1, 0.5, 0]) stl("jst_ph_2_vertical");   // "M" socket
    // upper deck: its battery socket hangs underneath
    translate([-6.5, -23, upper_bot]) mirror([0, 0, 1]) rotate(90) stl("jst_ph_2_horizontal");
}
module caps() for (p = [[-15.1, 36.7], [-10.6, 17.2]]) translate([p[0], p[1], lower_top]) stl("cap_elec_6.3x7.7");
module lqfp() translate([0.3, 28.7, lower_top]) stl("lqfp48");
module buzzer() translate([-4.8, 40.8, lower_top - eps]) difference() {                      // 9.7 across (photo)
    cylinder(d = 9.7, h = 5.5 + eps, $fn = 48);
    translate([0, 0, 4.5]) cylinder(d = 2, h = 2);
}
module chips() {
    translate([-12.0, 11.8, lower_top - eps]) rbox([4, 4, 3], 0.3);                          // 2R2 inductor
    for (p = [[20, 36.8, 0], [-28.6, -12.4, 0], [28.6, -12.4, 0], [9.0, -19.6, 90]])
        translate([p[0], p[1], lower_top - eps]) rotate(p[2]) rbox([4.9, 3.9, 1.6], 0.2);   // SOIC-8
    translate([-8.85, -18.6, lower_top - eps]) rbox([8.7, 3.9, 1.6], 0.2);                   // 74HC164
}
module rear_parts() {
    translate([-0.3, -14.0, lower_top - eps]) rbox([7.5, 5.8, 7], 0.3);                       // battery socket (JST XH 2)
    translate([-0.4, -29.7, lower_top - eps]) rbox([13.6, 4.4, 4.5], 0.3);                    // slide switch
}
module dark_rear() {
    translate([1.3, -34.4, lower_top + 1.2]) rbox([3, 4.8, 2], 0.3);                         // its lever
    translate([11, -37.2, lower_top - eps]) rbox([6, 8, 4.5], 0.8);                          // IR receiver, lying
}

// ------------------------------------------------------------------ underneath
// Fixed roller (doesn't swivel): a black U-bracket screwed under the deck by the two screws
// (nuts inside), its arms down either side of a ribbed barrel roller on an axle along x
// (photos Caster-20261211-*: underside mapped onto the deck, end view scaled to the 18.5
// from the deck's underside to the ground).
roller = [13, 22];                      // diameter, length
roller_axle = [66, roller[0] / 2];      // y, z: it touches the ground
bracket_x = 14.5;                       // the arms' outer faces, |x|
bracket_arm = 2.3;                      // arm thickness
bracket_y = [55, 70];                   // the base plate's extent along y
bracket_t = 2;                          // base plate thickness
module caster() difference() {
    union() {
        translate([0, (bracket_y[0] + bracket_y[1]) / 2, lower_bot - bracket_t])
            rbox([2 * bracket_x, bracket_y[1] - bracket_y[0], bracket_t + eps], 1.5);
        for (s = [-1, 1]) translate([s * (bracket_x - bracket_arm / 2), 0, 0]) rotate([0, 90, 0])
            linear_extrude(bracket_arm, center = true) hull() {               // the arm, in the y-z plane
                translate([-(lower_bot - 0.5), bracket_y[0] + 1]) square([0.5, bracket_y[1] - bracket_y[0] - 2]);
                translate([-roller_axle[1], roller_axle[0]]) circle(r = 4);
            }
    }
    at(caster_screws, lower_bot - 5) cylinder(d = 3.2, h = 10);
    translate([0, 62, lower_bot - 5]) linear_extrude(10) {                    // the LEGO cross between the nuts
        square([4.8, 1.8], center = true); square([1.8, 4.8], center = true);
    }
}
module caster_nuts() at(caster_screws, lower_bot - bracket_t - 2.4) cylinder(d = 6.4, h = 2.4 + eps, $fn = 6);   // M3
// the barrel: widest in the middle, a hub each end; six grooves round it
module caster_ball() translate([0, roller_axle[0], roller_axle[1]]) rotate([0, 90, 0]) difference() {
    rotate_extrude($fn = 64) polygon([[0, -roller[1] / 2], [2.5, -roller[1] / 2], [2.5, -roller[1] / 2 + 1.2],
        [4.2, -roller[1] / 2 + 1.2], [roller[0] / 2, -2.5], [roller[0] / 2, 2.5], [4.2, roller[1] / 2 - 1.2],
        [2.5, roller[1] / 2 - 1.2], [2.5, roller[1] / 2], [0, roller[1] / 2]]);
    for (k = [0 : 5]) rotate(k * 60 + 30) for (m = [0, 1]) mirror([0, 0, m])
        translate([0, 0, 3.5]) rotate([0, 0, 0]) linear_extrude(5.5, scale = 0.4)
            translate([roller[0] / 2 - 0.6, 0]) square([2.4, 2.6], center = true);
}
module caster_axle() translate([-bracket_x - 0.3, roller_axle[0], roller_axle[1]]) rotate([0, 90, 0]) cylinder(d = 2.5, h = 2 * bracket_x + 0.6);
module under_parts() {
    for (s = [-1, 1]) translate([s * 32, -22.5, lower_bot - 4 + eps]) rbox([9.5, 4.5, 4], 0.3);   // motor cable sockets
    translate([0, -37.3, lower_bot - 2.5 + eps]) rbox([7.5, 5, 2.5], 0.4);                        // micro-USB
}
module under_dark() {
    for (x = [-40, -8, 8, 40]) translate([x, 53, lower_bot - 1 + eps]) rbox([3, 2.6, 1], 0.2);   // line sensors
    for (s = [-1, 1]) translate([s * 52.5, 35.5, lower_bot - 1.6 + eps]) rbox([5, 5, 1.6], 0.3); // RGB LEDs
    translate([45, 50.5, lower_bot - 1.5 + eps]) rbox([4, 4, 1.5], 0.3);                         // Training button
}

// ------------------------------------------------------------------ assembly
module show(name) if ((part == "all" || part == name) && len([for (h = hide) if (h == name) 1]) == 0) children();

show("lower_deck") color("#f4f5f2") lower_deck();
show("lower_blue") color("#1c5288") lower_print("blue");
show("lower_cream") color("#f3edc8") lower_print("cream");
show("upper_deck") color("#f4f5f2") upper_deck();
show("upper_print") color("#1c5288") upper_print();
show("plating") color("#c8ccd2") plating();
show("standoffs") color("#c9a227") standoffs();
show("screws") color("#c8ccd2") screws();
show("inserts") color("#c8ccd2") inserts_();
show("press_nuts") color("#c8ccd2") press_nuts();
show("upper_screws") color("#c8ccd2") upper_screws();
show("battery") color("#1b1b1d") battery_box();
show("housings") color("#3a7fc4") housings();
show("rivets") color("#f4f4f2") rivet_heads();
show("motors") color("#b8bcc2") n20();
show("bushings") color("#c9a227") bushings();
show("encoders") color("#3a6b35") encoders();
show("tyres") color("#151515") tyres();
show("hubs") color("#8a8d91") hubs();
show("edge_connector") color("#5fb0e6") edge_connector();
show("edge_pins") color("#c9a227") edge_pins();
show("microbit") color("#202024") microbit();
show("microbit_parts") color("#5a5d63") microbit_parts();
show("microbit_pads") color("#c9a227") microbit_pads();
show("sonar_socket") color("#151515") sonar_socket();
show("headlights") color("#f0eeea", 0.85) headlights();
show("headlight_leads") color("#b8bcc2") headlight_leads();
show("headers_signal_l") color("#2456c8") header_row(0, -1);
show("headers_signal_r") color("#e8d22c") header_row(0, 1);
show("headers_v") color("#d02a2a") { header_row(1, -1); header_row(1, 1); }
show("headers_g") color("#151515") { header_row(2, -1); header_row(2, 1); i2c_header(); }
show("jsts") color("#f2efe6") jsts();
show("caps") color("#c4c8ce") caps();
show("lqfp") color("#262628") lqfp();
show("buzzer") color("#202022") buzzer();
show("chips") color("#262628") chips();
show("rear_parts") color("#f2efe6") rear_parts();
show("dark_rear") color("#151515") dark_rear();
show("caster") color("#202020") caster();
show("caster_ball") color("#2c2c2e") caster_ball();
show("caster_hardware") color("#c8ccd2") { caster_nuts(); caster_axle(); }
show("under_parts") color("#f2efe6") under_parts();
show("under_dark") color("#262628") under_dark();
