// Elecfreaks Cutebot (the round micro:bit robot): a model for laying out robots and
// designing parts that fit it. FIRST DRAFT (2026-12-11): envelopes from the scan.
//
// The Cutebot Pro is modelled part by part in cutebot_pro.scad. robot = "pro" here is the
// Pro's first-draft envelope from the same scan, kept only to compare with.
//
// Source: the Carvera line-laser scan of both robots, 2026-11-05 (the "Cutebot duo"
// project in robot-projects/carvera), turned into outlines by cutebots/scan_extract.py.
// The scan sees only from above, so:
//   - outlines, heights and holes of everything visible from above are measured;
//   - each layer is an envelope: a solid from the deck below up to its measured top
//     (the motors, gearboxes and wiring under the upper decks are not modelled);
//   - nothing under the lower deck is modelled yet (caster, line sensors): the
//     robot stands on its wheels only.
//
// Robot frame (datum): +x the robot's right, +y forward (the micro:bit / sonar end),
// +z up, mm. Origin on the ground, on the centreline, under the wheel axle.
//
//   openscad -D 'part="all"' cutebots/cutebot.scad
//   part: all | pcb | inserts | body (with the micro:bit posts) | deck | screws | battery | microbit | tyres | hubs

include <scan/cutebot_pro_outlines.scad>
include <scan/cutebot_outlines.scad>

robot = "cutebot";  // "cutebot", or "pro" for the Pro's first-draft envelope
part = "all";
$fn = 48;

eps = 0.01;
pcb_t = 1.6;            // the lower deck PCB's thickness (assumed: a standard board)

// ---------------------------------------------------------------- Cutebot Pro
// Every hole and boss is on one 8 mm LEGO grid (projects/cutebot-pro/README.md);
// the positions below are the grid values, the scan agrees to 0.3 mm.
pro = [
    ["lower_top", 20.18],               // lower deck surface (scan median; 11-04 scan 20.2)
    ["upper_top", 36.12],               // upper deck surface
    ["battery_top", 58.47],             // battery box top
    ["wheel_r", 25.5],                  // wheel radius (51 mm across; fits 25.3-25.6)
    ["wheel_x", [37.3, 54.2]],          // wheel inner and outer faces, |x|
    ["axle_z", 25.5],
    ["mb_y", 52.0],                     // micro:bit board centre, y (11-04: 51.4; duo profiles 51.5-53)
    ["deck_front", 42.5],               // the upper deck ends here (the scan spills forward in the micro:bit's shadow)
    ["posts", [[18.5, 21.5], [54.0, 56.5], 49.0]],   // micro:bit guide posts: |x| range, y range, top
    ["mb_top", 67.8],                   // micro:bit top edge (11-04: 68 +- 1)
    // lower deck threaded inserts: (x, y); flange ~6.5-7.1 across, ~1 mm proud
    ["inserts", [[-32, 64], [32, 64], [-8, 80], [8, 80]]],
    // upper deck rows at x = +-16, y = -24 ... 24 by 8:
    ["pins", [for (x = [-16, 16]) for (y = [-16, 0, 16]) [x, y]]],    // LEGO pin holes, 4.8
    ["bosses", [for (x = [-16, 16]) for (y = [-8, 8]) [x, y]]],       // threaded, 2.4 bore
    ["heads", [for (x = [-16, 16]) for (y = [-24, 24]) [x, y]]],      // battery-holder screw heads
    ["head_proud", 1.5],                // the heads stand this far above the deck (z_rim 37.4-37.8)
];

// ---------------------------------------------------------------- Cutebot
// Round deck 85.5 across (Elecfreaks: 85.68), its centre 16.8 mm ahead of the axle.
// The pin holes at x = +-24 and the screw at x = -16 are on an 8 mm pitch.
cb = [
    ["lower_top", 12.46],
    ["upper_top", 35.86],
    ["battery_top", 52.38],
    ["wheel_r", 17.6],                  // 35.2 across (fits 17.61, 17.63)
    ["wheel_x", [29.7, 42.2]],
    ["axle_z", 17.75],
    ["mb_y", 25.0],
    ["deck_front", 17.0],
    ["posts", [[18.5, 21.5], [27.0, 30.5], 41.0]],
    ["disc", [16.8, 42.75]],            // the round deck: centre y, radius (circle fit to the scan)
    ["wheel_slot", [29.0, -17.5, 19.0]],  // the deck's cut-outs for the wheels: |x| from, y from, y to
    ["mb_top", 59.6],
    ["inserts", [[-16, 45.3], [16, 45.3]]],                          // H26, H27: 2.5 bore
    ["pins", [[-24, -6.1], [24, -6.1]]],                             // H20, H22: 4.4-4.5
    ["bosses", [[-16, -6.0], [16, -6.0]]],                           // H21 measured; +16 ASSUMED (mirror)
    ["heads", [[-28.2, -10.8], [28.2, -10.8], [-28.2, 13.1], [28.2, 13.1]]],   // corner screws
    ["head_proud", 1.0],                // z_rim 36.7-37.2 over a 35.9 deck
];

P = robot == "pro" ? pro : cb;
function v(key) = P[search([key], P)[0]][1];

lower = robot == "pro" ? cutebot_pro_lower : cutebot_lower;
mid = robot == "pro" ? cutebot_pro_mid : cutebot_parts;
mid_tops = robot == "pro" ? cutebot_pro_mid_tops : cutebot_parts_tops;
upper = robot == "pro" ? cutebot_pro_upper : cutebot_upper;
battery = robot == "pro" ? cutebot_pro_battery[0] : cutebot_battery[0];   // [1] is the micro:bit strip

lower_top = v("lower_top");
upper_top = v("upper_top");

echo(robot = robot, lower_top = lower_top, upper_top = upper_top, battery_top = v("battery_top"),
     wheel_d = 2 * v("wheel_r"), mb_top = v("mb_top"));
assert(v("wheel_x")[0] < v("wheel_x")[1]);
assert(upper_top > lower_top + pcb_t);

module polys(list) for (p = list) polygon(p);

// the lower deck's outline: the traced scan, or for the Cutebot a true circle with the wheel slots
module lower_outline() if (robot == "pro") polys(lower); else let (d = v("disc"), w = v("wheel_slot"))
    difference() {
        translate([0, d[0]]) circle(r = d[1], $fn = 180);
        for (s = [-1, 1]) translate([s > 0 ? w[0] : -w[0] - 30, w[1]]) offset(r = 1, $fn = 16) offset(delta = -1) square([30, w[2] - w[1]]);
    }

// lower deck PCB, with the insert bores
module pcb() difference() {
    translate([0, 0, lower_top - pcb_t]) linear_extrude(pcb_t) lower_outline();
    for (p = v("inserts")) translate([p[0], p[1], lower_top - pcb_t - 1]) cylinder(d = 2.5, h = pcb_t + 2);
}

// brass inserts' flanges on the lower deck
module inserts() for (p = v("inserts")) translate([p[0], p[1], lower_top - eps]) difference() {
    cylinder(d = 6.5, h = 1 + eps);
    translate([0, 0, -1]) cylinder(d = 2.5, h = 3);
}

// everything on the lower deck below the upper deck: sockets, the micro:bit connector,
// the side housings (each polygon up to its own measured top)
module body() for (i = [0 : len(mid) - 1])
    translate([0, 0, lower_top - eps]) linear_extrude(mid_tops[i] - lower_top + eps) polygon(mid[i]);

// the upper deck, as a solid envelope down to the lower deck, with its holes
module deck() difference() {
    translate([0, 0, lower_top - eps]) linear_extrude(upper_top - lower_top + eps) intersection() {
        polys(upper);
        translate([-100, -100]) square([200, 100 + v("deck_front")]);
    }
    for (p = v("pins")) translate([p[0], p[1], upper_top - 7.8]) cylinder(d = 4.8, h = 7.8 + 1);
    for (p = v("bosses")) translate([p[0], p[1], upper_top - 6]) cylinder(d = 2.4, h = 7);
}

// domed screw heads on the upper deck
module screws() for (p = v("heads")) translate([p[0], p[1], upper_top - eps])
    resize([5, 5, v("head_proud") + eps]) difference() {
        sphere(d = 5, $fn = 24);
        translate([0, 0, -5]) cube(10, center = true);
    }

// (from the lower deck up: the box overhangs the upper deck's front edge)
module battery_box() translate([0, 0, lower_top - eps])
    linear_extrude(v("battery_top") - lower_top + eps) polygon(battery);

// the two guide posts either side of the micro:bit, in front of it
module posts() let (p = v("posts")) for (s = [-1, 1])
    translate([s > 0 ? p[0][0] : -p[0][1], p[1][0], lower_top - eps]) cube([p[0][1] - p[0][0], p[1][1] - p[1][0], p[2] - lower_top + eps]);

// micro:bit standing in its edge connector, LEDs forward (+y)
mb = [51.6, 1.6, 42];   // width, thickness, height (micro:bit V2)
module microbit() {
    translate([-mb[0] / 2, v("mb_y") - mb[1] / 2, v("mb_top") - mb[2]]) cube(mb);
    // the 5 x 5 LEDs on the front face
    for (i = [-2 : 2], j = [-2 : 2])
        translate([i * 4.6 - 0.6, v("mb_y") + mb[1] / 2 - eps, v("mb_top") - 21 + j * 4.6 - 0.9])
            cube([1.2, 0.6, 1.8]);
}

module wheel_at(side) let (x0 = v("wheel_x")[0], x1 = v("wheel_x")[1])
    translate([side * (x0 + x1) / 2, 0, v("axle_z")]) rotate([0, 90, 0]) children();

module tyres() for (s = [-1, 1]) wheel_at(s) let (w = v("wheel_x")[1] - v("wheel_x")[0], r = v("wheel_r"))
    difference() {
        cylinder(r = r, h = w, center = true, $fn = 96);
        cylinder(r = r - 4, h = w + 1, center = true, $fn = 96);
    }

module hubs() for (s = [-1, 1]) wheel_at(s) let (w = v("wheel_x")[1] - v("wheel_x")[0], r = v("wheel_r"))
    difference() {
        cylinder(r = r - 4 + eps, h = w - 2, center = true, $fn = 96);
        for (k = [0 : 5]) rotate(k * 60) translate([r / 2 - 1, 0, 0]) cylinder(r = r / 5, h = w, center = true);
    }

module show(name) if (part == "all" || part == name) children();

show("pcb") color("#1f6f4a") pcb();
show("inserts") color("#c8a04a") inserts();
show("body") color("#2b2b2e") { body(); posts(); }
show("deck") color(robot == "pro" ? "#e8e4da" : "#f2c230") deck();
show("screws") color("#9aa0a8") screws();
show("battery") color("#3a3b40") battery_box();
show("microbit") color("#202024") microbit();
show("tyres") color("#151515") tyres();
show("hubs") color(robot == "pro" ? "#e8e4da" : "#f2c230") hubs();
