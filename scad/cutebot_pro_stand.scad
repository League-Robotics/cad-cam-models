// Cutebot Pro stand -- SECOND DRAFT (2026-12-12; the first printed the same day).
// A bench stand that sits under the lower deck, between the wheels, and holds the
// robot with its wheels and caster roller off the table, so the motors can run.
//
// Frame: the robot's (cutebots/cutebot_pro.scad): +x its right, +y forward (the caster
// end), mm; but z = 0 is the TABLE, the stand's bottom. The robot sits `lift` higher
// than on the ground. Datum: on the robot's centreline, its middle pin-hole row.
//
// What it does:
//   - pads, flat tops at deck_z, under bare board only (photo cutebots/scan/pro_ortho_under.png):
//     two at the rear edge (|x| 13..23), two at the front edge (|x| 14..28), a column at (0, 30)
//     in the cream patch;
//   - lips that rise past the deck's edge, 0.5 outside it, and locate it: one across the
//     nose (|x| < 28, the shallow arc only, not the corners), one round each rear corner
//     (from |x| 15.5 round to y -29); 6 above the pads, 4.4 over the deck's top face;
//   - nothing behind the micro-USB charging port (rear centre, |x| < 15.5), nothing under
//     the wheels or the caster, and the base stays on the table side of them.
// Prints as it stands, base down, no supports.
//
//   part: "stand" (the print), "robot" (the Cutebot Pro, lifted, for the viewer),
//         "plug" (the charging plug's room), "clash" (stand ∩ robot and plug: should be empty)

include <../cutebots/scan/pro_decks.scad>   // pro_lower_outline: the lower deck, from Elecfreaks' render

part = "stand";
$fn = 48;
eps = 0.01;

// ---- the robot (cutebots/cutebot_pro.scad)
lower_bot = 18.5;          // lower deck's underside over the ground
pcb_t = 1.6;               // deck thickness
wheel_r = 25.5;            // wheel radius = axle height
wheel_in = 36.4;           // wheels' inner faces, |x|
axle_y = 0.5;
caster_box = [[-15, 54], [15, 73]];   // bracket and roller, x and y extent
usb = [0, -37.3];          // micro-USB socket centre, under the deck, opening to -y

// ---- the stand
lift = 3;                  // wheels and roller this far off the table
deck_z = lower_bot + lift; // 21.5: the pads' tops, the deck's underside
clear = 0.5;               // deck edge to lip, per side
wall = 2.4;                // lip thickness (six 0.4 lines)
lip_up = 6.0;              // lip top over deck_z: 4.4 above the deck's top face (3 in the first print:
                           // too low; the rear pads sit under the servo headers' solder joints, so the
                           // deck slid about on them, Eric 2026-12-12)
lead = 1.0;                // chamfer on the lip's inner top edge
base_t = 3;                // base frame thickness
rail = [17, 23];           // side rails, |x|
foot_in = 6;               // base flange under each lip, inward from the deck edge
front_lip = 28;            // the nose lip only across |x| < this: the outline's corners (|x| 30 ... 40)
                           // were too tight a curve for the real deck (Eric, 2026-12-12), so cut off
usb_gap = 15.5;            // rear lips start here, |x|: the charging port (|x| < 6) and the IR receiver,
                           // lying at x 8..14 and over the rear edge, stay clear
mid_post = [0, 30];        // the middle column
mid_d = [10, 18];          // its diameter at the top, at the base

// pads, each a box clipped to the deck outline: [[x0, y0], [x1, y1]]
rear_pad = [[13, -45], [21, -36.8]];   // behind the 4-pad chip row at y -33 and the header pins' tails at (±22, -36)
front_pad = [[14, 83.5], [28, 99]];    // under the front edge, outside the line sensors (|x| < 10)

echo(deck_z = deck_z, lip_top = deck_z + lip_up, over_deck_top = lip_up - pcb_t);
assert(lip_up > pcb_t, "the lip stands above the deck's top face");
assert(rail[1] < wheel_in - 3, "rails inside the wheels");
assert(rail[0] > caster_box[1][0] + 1, "rails clear the caster");

module deck2d() polygon(pro_lower_outline);
module mirror_x() { children(); mirror([1, 0, 0]) children(); }
module box2d(b) translate(b[0]) square(b[1] - b[0]);

// where the lips go: round the nose; round the rear corners, not the rear centre
module front_zone() translate([-front_lip, 78]) square([2 * front_lip, 40]);
module rear_zone() mirror_x() translate([usb_gap, -60]) square([40, 60 - 29]);

module lip_band2d() difference() { offset(r = clear + wall) deck2d(); offset(r = clear) deck2d(); }
module foot2d() difference() { offset(r = clear + wall) deck2d(); offset(delta = -foot_in) deck2d(); }

module lips() {
    difference() {
        linear_extrude(deck_z + lip_up) intersection() { lip_band2d(); union() { front_zone(); rear_zone(); } }
        // lead-in: a chamfer on the inner top edge, in four 0.25 steps (the outline is concave)
        for (i = [0 : 3]) translate([0, 0, deck_z + lip_up - lead + i * lead / 4])
            linear_extrude(lead / 4 + eps) offset(r = clear + (i + 1) * lead / 4) deck2d();
    }
}

module pads() linear_extrude(deck_z) intersection() {
    offset(r = clear + eps) deck2d();
    mirror_x() { box2d(rear_pad); box2d(front_pad); }
}

module mid_column() translate(mid_post) cylinder(d1 = mid_d[1], d2 = mid_d[0], h = deck_z);

module base() linear_extrude(base_t) {
    intersection() { foot2d(); union() { front_zone(); rear_zone(); } }
    mirror_x() translate([rail[0], rear_pad[0][1] + 6]) square([rail[1] - rail[0], front_pad[0][1] - rear_pad[0][1]]);
    translate([-rail[1], mid_post[1] - 3]) square([2 * rail[1], 6]);             // cross bar at the column
    translate([-rail[1], -36]) square([2 * rail[1], 5]);                         // rear cross bar, under the deck
}

module stand() union() { lips(); pads(); mid_column(); base(); }

// ---- for the viewer and the clash check
module robot() translate([0, 0, lift]) import("../cutebots/model/pro.stl", convexity = 10);
// the charging plug and its cable: micro-USB plug, overmould 11 x 8, out behind the deck
module plug() translate([usb[0], usb[1] - 2.5, lower_bot + lift - 1.25]) rotate([90, 0, 0])
    linear_extrude(40) square([11, 8], center = true);

if (part == "stand") stand();
else if (part == "robot") robot();
else if (part == "plug") plug();
else if (part == "clash") intersection() { stand(); union() { translate([0, 0, 0.05]) robot(); plug(); } }
