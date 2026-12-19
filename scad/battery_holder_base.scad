// A LEGO base for a 4 x 18650 battery holder (the black one with solder tabs underneath), the cells
// wired in series. MOCKUP 2026-12-15, not printed. Photos: photos.home project "battholder", copied to
// ref/battholder/.
//
// Eric (2026-12-15): a one-unit LEGO plate, posts that lift the holder by the length of its tabs (4),
// the series wires run back and forth in that gap, channels for them, and one more LEGO unit at one end of the batteries for a strain relief.
// v2 (Eric, the same day): plastic rivets, not screws. Each post has a pin through the holder's hole,
// melted down into the hole's recess with a soldering iron. Solder all the wires first: the tabs and
// wires cannot be reached once the rivets are melted.
//
// 10 x 11 cells, one unit thick: the holder stands over the 10 x 10, the eleventh row is past its
// "-" end. One print, flat on its underside, no supports.
//
// All four cells lie the same way round (the + and - moulded in the holder), so each series link runs
// the whole length: + of one cell to - of the next. The links go down between the posts, each in its
// own lane between ribs; the pack's + comes back down the lane along the right edge. No wire crosses
// another under the holder. Both leads leave over the middle of the extra row, where a zip tie goes
// down through the plate in a curved tunnel and round them.
//
// LEGO holes: the full grid, the edge cells alternating with holes in from the side. Left out: under the
// eight posts and the four "-" tabs, and the two cells the zip tie's tunnel takes. No hole opens straight
// under a tab, so a pin or bolt from below cannot touch one.
//
// Datum: x = y = 0 the middle of the holder, x across the batteries, y along them, +y the holder's "+"
// end; z = 0 the underside (the bed). The extra row is at y = -44.
//
// part: "base" | "print" (the same) | "assembly" with show = all | base | holder | tabs | cells |
//       links | lead_plus | lead_minus | tie | rivets (the melted heads); there the
//       base's pins are cut off level with the recess's floor, as the iron leaves them
include <lego.scad>

part = "assembly";
show = "all";

/* [Measured: Eric, 2026-12-15] */
holder = [78.3, 76.8, 20.88];   // across the batteries, along them, high
hole_d = 3.28;
hole_dx = 19;                   // centre to centre (the photo agrees)
hole_dy = 54.88;
tab_dy = (73.4 + 72.4) / 2;     // 72.9: the tabs wiggle, so the mean of his two
tab_h = 4;
wall = 1.3;
floor_t = 1.5;                  // the holder's floor at the holes: Eric's pick (the walls measure 1.3)
recess = [5.3, 1];              // round each hole inside the holder: diameter, depth ("something like that", "at most")

/* [Off the photos: guesses, for the picture and the pockets only] */
tab = [1.5, 0.5];               // a tab's width and thickness; the tabs are in line with the holes
ring_d = 5.6;                   // the raised ring round each hole underneath

/* [From lego.scad] */
u = pd_unit;                    // 8
t = pd_cell;                    // 7.6: one unit

/* [Our picks] */
cols = 10; rows = 11;
post_d = 6;                     // all eight
pin_d = 3;                      // in the 3.28 hole
pilot_d = 0.8;                  // blind hole up the middle of each post: the slicer walls it and the post prints
                                // solid, not 15 % infill (sliced 2026-12-18: a 6 post is about half hollow without it)
pin_over = 1.5;                 // pin above the holder's floor, to melt: a little more than fills the recess
rib = [1.4, 44, 3];             // on the webs between the hole columns; 1 short of the holder
rib_x = [-24, -16, 0, 8, 16, 24, 32];
fence = [1.4, 7];               // the bits of wall that keep the + lead in, at the right edge
pocket = [4.4, 4.2, 0.8];       // round each tab: room for its tip and the solder
tie_w = 4;                      // the zip tie's tunnel: for ties up to 3.6 wide
tie_r = [6.2, 8.8];             // its inner and outer radius
tie_up = 3;                     // its centre above the plate
tie_y = -44.6;
corner_r = u / 2 - pd_edge;
wire_d = 2.3;                   // 18 AWG silicone, for the picture

$fn = 64;
eps = 0.01;

/* [Derived] */
top = t;
seat = top + tab_h;             // the holder's underside
edge = cols * u / 2 - pd_edge;  // 39.8
y_hi = edge;
y_lo = -(rows - cols / 2) * u + pd_edge;  // -47.8
hx = [for (i = [0 : 3]) (i - 1.5) * hole_dx];
function cx(c) = (c - (cols + 1) / 2) * u;
function cy(r) = (cols + 1) / 2 * u - r * u;        // row 1 at the + end, row 11 the extra one
function at_edge(c, r) = c == 1 || c == cols || r == 1 || r == rows;
function horizontal(c, r) = at_edge(c, r) && (c == 1 || c == cols ? r % 2 == 0 : min(c, cols + 1 - c) % 2 == 0);
function near(v, list, d) = min([for (q = list) abs(v - q)]) < d;
function left_out(c, r) =
    (abs(abs(cy(r)) - hole_dy / 2) < 2 && near(cx(c), hx, 3)) ||   // posts
    (r == cols && near(cx(c), hx, 3)) ||                           // the "-" tabs, over full cells
    (r == rows && abs(cx(c)) < 5);                                 // the zip tie

n_v = len([for (c = [1 : cols], r = [1 : rows]) if (!left_out(c, r) && !horizontal(c, r)) 1]);
n_h = len([for (c = [1 : cols], r = [1 : rows]) if (!left_out(c, r) && horizontal(c, r)) 1]);
echo(size = [2 * edge, y_hi - y_lo, seat], vertical = n_v, horizontal = n_h, total_height = seat + holder[2], tabs_y = tab_dy / 2);
assert(holder[0] / 2 <= edge && holder[1] / 2 <= y_hi, "the holder hangs over the base");
assert(rib[2] < tab_h, "the ribs would hold the holder up");
assert(tab_h > wire_d, "the wire does not fit under the holder");
assert(top - pocket[2] > t / 2 + pd_pin_r + 0.4, "a tab pocket breaks into a side hole");
assert(top + tie_up - tie_r[1] > 1.5, "the zip tie's tunnel is too near the underside");

head = PI * recess[1] / 12 * (pow(recess[0], 2) + recess[0] * hole_d + pow(hole_d, 2));
echo(recess_volume = head, pin_volume_above_its_floor = PI / 4 * pow(pin_d, 2) * (recess[1] + pin_over));
assert(pin_d < hole_d && post_d > hole_d + 2);

module outline() offset(r = corner_r) translate([-edge + corner_r, y_lo + corner_r])
    square([2 * (edge - corner_r), y_hi - y_lo - 2 * corner_r]);

module side_hole(c, r) {            // in from the nearest side face, blind, half a 2L pin
    if (c == 1 || c == cols) translate([sign(cx(c)) * edge, cy(r), t / 2]) rotate([0, -sign(cx(c)) * 90, 0]) pd_blind_pin_hole(taper = false);
    else translate([cx(c), r == 1 ? y_hi : y_lo, t / 2]) rotate([r == 1 ? 90 : -90, 0, 0]) pd_blind_pin_hole(taper = false);
}
module tie_ring(r0, r1, w) translate([0, tie_y, top + tie_up]) rotate([90, 0, 0])
    difference() { cylinder(r = r1, h = w, center = true); cylinder(r = r0, h = w + 1, center = true); }

module base(melted = false) {
        difference() {
            linear_extrude(top) outline();
            for (c = [1 : cols], r = [1 : rows]) if (!left_out(c, r)) {
                if (horizontal(c, r)) side_hole(c, r); else translate([cx(c), cy(r), 0]) pd_pin_hole(t);
            }
            for (x = hx, s = [-1, 1]) translate([x - pocket[0] / 2, s * tab_dy / 2 - pocket[1] / 2, top - pocket[2]]) cube([pocket[0], pocket[1], 5]);
            tie_ring(tie_r[0], tie_r[1], tie_w);
        }
        for (i = [0 : 3], s = [-1, 1]) translate([hx[i], s * hole_dy / 2, top - eps])
            {
            difference() {
                cylinder(d = post_d, h = tab_h + eps);
                translate([0, 0, eps]) cylinder(d = pilot_d, h = tab_h + eps);   // to the pin's foot; the pin stays solid
            }
            h = tab_h + floor_t + (melted ? -recess[1] : pin_over);
            translate([0, 0, tab_h]) cylinder(d = pin_d, h = h - tab_h - 0.4);
            translate([0, 0, h - 0.4 - eps]) cylinder(d1 = pin_d, d2 = melted ? pin_d : pin_d - 0.8, h = 0.4 + eps);
        }
        for (x = rib_x) translate([x, 0, top - eps]) linear_extrude(rib[2] + eps)
            hull() for (s = [-1, 1]) translate([0, s * (rib[1] - rib[0]) / 2]) circle(d = rib[0]);
        for (r = [2 : 2 : rows - 1]) translate([edge - fence[0] - 0.05, cy(r) - fence[1] / 2, top - eps]) cube([fence[0], fence[1], rib[2] + eps]);
}

// ---- the rest, for pictures ----
module holder() translate([0, 0, seat]) difference() {
    translate([-holder[0] / 2, -holder[1] / 2, 0]) cube(holder);
    for (x = hx) translate([x - (hole_dx - 1.2) / 2, -holder[1] / 2 + wall, floor_t]) cube([hole_dx - 1.2, holder[1] - 2 * wall, 30]);
    for (s = [-1, 1]) translate([s * holder[0] / 2 - 5, -20, 11]) cube([10, 40, 20]);     // the finger cut-outs
    for (x = hx, s = [-1, 1]) translate([x, s * hole_dy / 2, -1]) { cylinder(d = hole_d, h = 5); translate([0, 0, 1 + floor_t - recess[1]]) cylinder(d1 = hole_d, d2 = recess[0], h = recess[1] + eps); }
}
module tabs() for (x = hx, s = [-1, 1]) {
    translate([x - tab[0] / 2, s * tab_dy / 2 - tab[1] / 2, top]) cube([tab[0], tab[1], tab_h + 3]);
    translate([x - 4, s * (holder[1] / 2 - wall - 0.8) - 0.4, seat + 3]) cube([8, 0.8, 15]);
}
module cells() for (x = hx) translate([x, -32.5, seat + floor_t + 9.2]) rotate([-90, 0, 0]) {
    cylinder(d = 18.2, h = 64); cylinder(d = 6, h = 65.5); }
wz = top + 0.3 + wire_d / 2;
module wire(p, z = wz) for (i = [0 : len(p) - 2]) hull() for (q = [p[i], p[i + 1]]) translate([q[0], q[1], z]) sphere(d = wire_d, $fn = 16);
ty = tab_dy / 2;
lane = [-20, 4, 20];
module links() for (i = [0 : 2]) wire([[hx[i] + 1.6, ty], [hx[i] + 3.5, ty - 1.2], [lane[i], 22], [lane[i], -22], [hx[i + 1] - 3.5, -ty + 1.2], [hx[i + 1] - 1.6, -ty]]);
function turn(s) = [for (a = [0 : 15 : 90]) [s * (1.3 + 3 - 3 * sin(a)), -44.2 + 3 * cos(a)]];   // along the row, then out
module lead_plus() wire(concat([[hx[3] + 1.6, ty], [34, ty - 1], [35.6, 31], [35.6, -38], [32.5, -41.2]], turn(1), [[1.3, -62]]));
module lead_minus() wire(concat([[hx[0], -ty - 1.6], [hx[0] + 3, -41.2]], turn(-1), [[-1.3, -62]]));
module tie() {
    intersection() { tie_ring(7, 8.2, 3); translate([-20, tie_y - 5, 0]) cube([40, 10, top + 0.3]); }
    for (s = [-1, 1]) hull() { translate([s * 6.6, tie_y, top]) cube([1.2, 3, 0.6], center = true); translate([s * 3, tie_y, wz + 1.6]) cube([1.2, 3, 0.8], center = true); }
    translate([-3.5, tie_y - 1.5, wz + 1.2]) cube([7, 3, 1.2]);
}
module rivets() for (x = hx, s = [-1, 1]) translate([x, s * hole_dy / 2, seat + floor_t - recess[1]]) cylinder(d1 = hole_d, d2 = recess[0], h = recess[1]);

module component(n) {
    if (n == "base") color("#e8c547") base(melted = true);
    if (n == "holder") color("#3a3d42") holder();
    if (n == "tabs") color("#c9ced4") tabs();
    if (n == "cells") color("#3c9d6b") cells();
    if (n == "links") color("#3f7fd0") links();
    if (n == "lead_plus") color("#d0352b") lead_plus();
    if (n == "lead_minus") color("#222222") lead_minus();
    if (n == "tie") color("#f2f2ee") tie();
    if (n == "rivets") color("#c8553d") rivets();
}
if (part == "base" || part == "print") base();
else if (show == "all") for (n = ["base", "holder", "tabs", "cells", "links", "lead_plus", "lead_minus", "tie", "rivets"]) component(n);
else component(show);
