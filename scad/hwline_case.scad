// FIRST DRAFT (2026-12-08): HWLine, a LEGO tray for the HiWonder 8-channel line
// follower (LineFollower_8CH v1.0).
//
// The user: a tray to plop the board in, snapping in, one LEGO unit, with a
// 7-hole LEGO section beside the through holes on the tab, the holes
// alternating vertical and horizontal, the centre one horizontal; it goes on the
// front of a robot. The LEDs along the front edge must stay visible.
//
// One print. The board drops in from above, LEDs up and sensors down through
// windows in the floor: the tab's rear corners go under two fixed lips, then
// the front edge presses down past two clips on the front wall. The clips
// stand in the two places the front edge has no LED. The front wall is free of
// the floor for clip_span round each clip, so it bends along its layers.
//
// Coordinates: the robot's: x to the right, y forward, z up, seen from above with
// the LEDs up and the button on the right. x = 0 the board's centre line, y = 0
// the board's front (sensor) edge, z = 0 the tray's underside (the bed).
// Prints as modelled: no supports.

include <lego.scad>

/* [Show] */
// "case", "print" (the same, on the bed), "board" (alone, z = 0 its underside), "assembly" (with `show`), "clash" (tilt, slide)
part = "assembly";
// assembly: "all", or one of "case", "pcb", "sensors", "sockets", "top", "leds", "button"
show = "all";
tilt = 0;                 // board turned up at the front about the tab's rear edge, deg
slide = 0;                // board moved forward
$fn = 64;
eps = 0.01;

/* [Measured (the user, 2026-12-08)] */
board_w = 107;            // side to side
board_d = 31;             // front to back, with the tab
tab_w = 51;
tab_d = 11.3;             // the tab, out from the main body
pcb_t = 1.56;
slot_w = 16;              // the tab's two slots, end to end
slot_d = 4.2;
sock_d = 4.81;            // white sockets, front to back
sock_h = 5;               // under the board
sens = [4.9, 6.1, 6.5];   // sensor block: side to side, front to back, down
sens_pairs = [8.2, 38.15, 67.9, 97.44];   // centre to centre: 4-5, 3-6, 2-7, 1-8
sens_back = 1.56;         // sensors' front face behind the board's front edge
pin_up = 1.87;            // the sockets' pins above the board
button_h = 2.23;          // above the board
chip_h = 0.9;             // everything else on top, at most

/* [Guessed: scaled off the user's photos, +-0.5] */
corner_r = 1;
slot_x = 14.5;            // slot centres, +-x
slot_y = -23;
hdr_y = -29;              // the row of 14 holes
hdr_n = 14;
hdr_p = 2.54;
sock_gap = 0.4;           // between the two sockets; together they fill the side
sock_pin_y = -13.7;
sock_pin_x = [-50.2, -47.7, -45.2, -42.6, -36.8, -34.3, -31.7, -29.1];
button = [51.7, -10.4];   // centre
button_s = [3.2, 4.2];
led = [2.4, 1.1];         // the S1 ... S8 LEDs, one in front of each sensor
led_y = -0.85;
sta = [41, -12.7];
pwr = [44.3, -12.7];
chip = [0.3, -12, 5.3];   // the processor: x, y, side

/* [Our picks] */
clear = 0.3;              // board edge to tray, per side
seat = 4.8;               // height of the board's underside
floor_t = 1.6;
wall = 2;                 // end and rear walls
sens_gap = 0.5;           // sensor to window, side to side
ledge = 1.6;              // under the ends and the rear edge
clip_x = 26.5;            // clips, +-x: no LED there
clip_w = 6;
clip_span = 36;           // length of front wall free to bend, centred on the clip
clip_t = 1.4;             // its thickness
clip_grip = 0.8;          // over the board's front edge
slit = 0.8;               // between the free wall and the floor
lip_grip = 1.2;           // the fixed lips, over the tab's rear edge
lip_gap = 0.15;
lip_x = [19.3, 24.9];     // outside the 14 holes and the end horizontal pin holes
cells = 7;
hdr_half = lip_x[0];      // opening under the solder holes
sock_room = 3.7;          // floor opening ahead of the sockets: their pins, and their swing on the way in

/* [Derived] */
unit = pd_unit;
height = pd_cell;                         // 7.6, one unit
top_z = seat + pcb_t;                     // the board's top face; the walls stop here so the LEDs show from the front
hw = board_w / 2;
body_d = board_d - tab_d;                 // 19.7
out_x = hw + clear + wall;
wall_y = 0.1 + slit;                      // inner face of the free front wall
front_y = wall_y + clip_t;
bar_y1 = -board_d - clear - pd_edge;      // the bar's front face: a pin's end stops at its cell, clear of the board
bar_y0 = bar_y1 - pd_cell;
bar_half = cells * unit / 2 - pd_edge;
sens_x = [for (s = [-1, 1], p = sens_pairs) s * p / 2];
sock_y = -body_d + sock_d;                // the sockets' front
sock_x1 = -tab_w / 2;
function horizontal(i) = (i - (cells - 1) / 2) % 2 == 0;   // the centre hole and every second one from it

echo(outside = [2 * out_x, front_y - bar_y0, height], sensors_below_tray = sens[2] - seat,
     sockets_below_tray = sock_h - seat, button_above_unit = top_z + button_h - height,
     bar_hole_line_behind_front_edge = -(bar_y0 + bar_y1) / 2,
     clip_strain_pct = 100 * 12 * clip_grip * clip_t / pow(clip_span, 2));
assert(sens[2] > seat, "the sensors look out below the tray");
assert(top_z + lip_gap + 0.9 <= height, "lips fit inside the unit");
assert(12 * clip_grip * clip_t / pow(clip_span, 2) < 0.015, "clip strain, PLA");
assert(lip_x[0] > hdr_p * (hdr_n - 1) / 2 + 1, "lips clear of the solder holes");

// ---- the board: z = 0 its underside ------------------------------------------
module rrect(x0, x1, y0, y1, r) translate([x0 + r, y0 + r]) offset(r = r) square([x1 - x0 - 2 * r, y1 - y0 - 2 * r]);
module box_at(c, s, z0, h) translate([c[0] - s[0] / 2, c[1] - s[1] / 2, z0]) cube([s[0], s[1], h]);

module pcb() linear_extrude(pcb_t) difference() {
    union() {
        rrect(-hw, hw, -body_d, 0, corner_r);
        rrect(-tab_w / 2, tab_w / 2, -board_d, -body_d + 3, corner_r);
    }
    for (s = [-1, 1]) translate([s * slot_x, slot_y]) hull()
        for (t = [-1, 1]) translate([t * (slot_w - slot_d) / 2, 0]) circle(d = slot_d);
    for (i = [0 : hdr_n - 1]) translate([(i - (hdr_n - 1) / 2) * hdr_p, hdr_y]) circle(d = 1, $fn = 16);
}
module sensors() for (x = sens_x) difference() {
    box_at([x, -sens_back - sens[1] / 2], sens, -sens[2], sens[2]);
    for (d = [-1.4, 1.4]) translate([x, -sens_back - sens[1] / 2 + d, -sens[2] - 1]) cylinder(d = 2, h = 2, $fn = 24);
}
// the two sockets, opening backward
module sockets() {
    w = (hw + sock_x1 - sock_gap) / 2;
    for (x0 = [-hw, -hw + w + sock_gap]) difference() {
        translate([x0, -body_d + eps, -sock_h]) cube([w, sock_d - eps, sock_h + eps]);
        translate([x0 + 0.8, -body_d - 1, -sock_h + 0.8]) cube([w - 1.6, sock_d, sock_h - 1.6]);
    }
}
module top_parts() {
    for (x = sock_pin_x) translate([x, sock_pin_y, pcb_t]) cylinder(d = 0.8, h = pin_up, $fn = 16);
    box_at([chip[0], chip[1]], [chip[2], chip[2]], pcb_t, chip_h);
}
module leds() {
    for (x = sens_x) box_at([x, led_y], led, pcb_t, chip_h);
    for (p = [sta, pwr]) box_at(p, led, pcb_t, chip_h);
}
module key() { box_at(button, button_s, pcb_t, button_h - 0.7); translate([button[0], button[1], pcb_t]) cylinder(d = 2, h = button_h, $fn = 32); }

module place() translate([0, slide - board_d, seat]) rotate([tilt, 0, 0]) translate([0, board_d, 0]) children();
module board() { pcb(); sensors(); sockets(); top_parts(); leds(); key(); }

// ---- the tray ------------------------------------------------------------------
module block(x0, x1, y0, y1, z0, z1) translate([min(x0, x1), y0, z0]) cube([abs(x1 - x0), y1 - y0, z1 - z0]);
module yz(x0, w, pts) translate([x0, 0, 0]) rotate([90, 0, 90]) linear_extrude(w) polygon(pts);

module body() {
    rib0 = -sens_back - sens[1] - 0.74 - 2.2;      // the long rib behind the sensors
    // floor: main body, then under the tab
    block(-out_x, out_x, -body_d - clear - wall, clear + eps, 0, floor_t);
    block(-lip_x[1], lip_x[1], bar_y1 - eps, -body_d, 0, floor_t);
    // front wall
    block(-out_x, out_x, clear, front_y, 0, top_z);
    // ends, with a ledge under the board
    for (s = [-1, 1]) {
        block(s * (hw + clear), s * out_x, -body_d - clear - wall, clear + eps, 0, top_z);
        block(s * (hw - ledge), s * (hw + clear + eps), -body_d - clear, clear + eps, 0, seat);
    }
    // rear edge, button side
    block(tab_w / 2 + 2.3, out_x, -body_d - clear - wall, -body_d - clear, 0, top_z);
    block(tab_w / 2 - 1, out_x, -body_d - clear - eps, -body_d + ledge, 0, seat);
    // ribs the board lies on
    block(-hw, hw, rib0, rib0 + 2.2, 0, seat);
    block(-1.15, 1.15, slot_y - 3, clear + eps, 0, seat);
    for (s = [-1, 1]) {
        block(s * 22.4, s * lip_x[1], bar_y1 - eps, rib0 + eps, 0, seat);
        block(s * (clip_x - 3), s * (clip_x + 3), rib0, clear, 0, seat);        // under the clips
        for (x = [11.6, 41.3]) block(s * (x - 1), s * (x + 1), rib0, clear, 0, seat);
        block(s * lip_x[0], s * lip_x[1], bar_y1 - eps, hdr_y + 2, 0, seat);    // under the lips
    }
    // the LEGO bar
    block(-bar_half, bar_half, bar_y0, bar_y1, 0, height);
}

// fixed lip over a rear corner of the tab: its underside rises so the board can come in tilted
module lips() for (s = [-1, 1]) yz(s > 0 ? lip_x[0] : -lip_x[1], lip_x[1] - lip_x[0], [
    [bar_y1 - 0.3, seat - 0.3], [-board_d - clear, seat - 0.3], [-board_d - clear, top_z + lip_gap],
    [-board_d + lip_grip, top_z + lip_gap + 0.5], [-board_d + lip_grip, height - 0.05], [bar_y1 - 0.3, height - 0.05]]);   // 0.05 under the bar: coplanar tops break the mesh

// clip: a 38 degree underside that lands on the board's top edge, a ramp on top
module clips() for (s = [-1, 1]) yz(s * clip_x - clip_w / 2, clip_w, [
    [front_y, top_z - 1], [wall_y + 0.3, top_z - 1], [wall_y + 0.3, top_z + 0.1 - 0.78 * (wall_y + 0.3)],
    [-clip_grip, top_z + 0.1 + 0.78 * clip_grip * 0.6], [-clip_grip, top_z + 0.1 + 0.78 * clip_grip * 0.6 + 0.2],
    [0.3, height], [front_y, height]]);

module case() {
    difference() {
        body();
        // sensor windows, open forward to the wall
        for (x = sens_x) block(x - sens[0] / 2 - sens_gap, x + sens[0] / 2 + sens_gap, -sens_back - sens[1] - 0.74, clear, -1, height);
        // free the front wall round each clip
        for (s = [-1, 1]) block(s * (clip_x - clip_span / 2), s * (clip_x + clip_span / 2), 0.1, wall_y, -1, height);
        // the sockets and their plugs: open below and behind
        block(-out_x - 1, sock_x1 + 0.4, -body_d - 10, sock_y + sock_room, -1, height);
        // solder holes: open below
        block(-hdr_half, hdr_half, bar_y1, hdr_y + 2, -1, seat + eps);
        // LEGO holes
        for (i = [0 : cells - 1]) translate([(i - (cells - 1) / 2) * unit, 0, 0])
            if (horizontal(i)) translate([0, bar_y0, height / 2]) rotate([-90, 0, 0]) pd_pin_hole(pd_cell, taper = false, ext = 0.5);
            else translate([0, (bar_y0 + bar_y1) / 2, 0]) pd_pin_hole(height);
    }
    lips();
    clips();
}

function shown(c) = show == "all" || show == c;
if (part == "case" || part == "print") case();
else if (part == "board") board();
else if (part == "assembly") {
    if (shown("case")) color("#e8c547") case();
    place() {
        if (shown("pcb")) color("#1d2a3a") pcb();
        if (shown("sensors")) color("#333") sensors();
        if (shown("sockets")) color("white") sockets();
        if (shown("top")) color("silver") top_parts();
        if (shown("leds")) color("#e74c3c") leds();
        if (shown("button")) color("#f5f0dc") key();
    }
}
else if (part == "clash") intersection() { case(); place() board(); }
