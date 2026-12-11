// The Cute Cage: the second, lighter LEGO cage round the Elecfreaks Cutebot
// Pro, modelled 2026-12-11 from photos of the printed cage (photos.home
// project "cute-cage", 4 photos) on the grid of the first cage
// (cutebot_cage.scad), whose plate maker, nose, robot stand-in and caster it
// uses. Sizes are hole counts from the photos, placed on the robot's 8 mm
// grid (see cutebot_cage.scad); they are not measured from the prints.
//
// Grid: cell (i, j, k) is centred on x = 8 i, y = 8 j, z = 24 + 8 k (k = 0 a
// plate lying on the lower deck; k = 2 one on the upper deck).
//
// The pieces (13 prints, 8 designs; each _l / _r pair is symmetric across
// x, so the right one is the same print as the left):
//   nose      the first cage's nose: 5 x 2 on the lower deck, M3 into the
//             front bosses (+-8, 80); the EV3 caster pins into its front face
//   crossbar  13 x 1 on the lower deck at y = 64 (j = 8, k = 0), M3 into the
//             side bosses (+-32, 64); its ends reach past the deck and carry
//             the side frames; open in the middle over the robot's header
//   side      a sideways grid ahead of each wheel (i = -+6, j = 4 ... 8,
//             k = 0 ... 3, and j = 3 at k = 3 over the tyre); its front column
//             (j = 8) is the corner post, standing on the crossbar's end
//   fbar      the front bar, 11 x 3 (i = -5 ... 5, j = 8, k = 2 ... 4), in front of
//             the micro:bit, pinned at its ends into the corner posts and the
//             side rails; a one-cell gap under it shows the crossbar's screws
//   rail      side rail, 1 x 12 along the top (i = -+6, j = -3 ... 8, k = 4)
//   plate     3 x 9 on top over the wheel (i = -5 ... -3, j = -3 ... 5, k = 4)
//   beam      1 x 9 beside the battery (i = -2, j = -3 ... 5, k = 4)
//   riser     1 x 7 on the upper deck (i = -2, j = -3 ... 3, k = 2) with two
//             posts (j = +-1, k = 3) up to the beam; M3 at j = +-3, the robot's
//             own screw places (+-16, +-24), whose screws it replaces;
//             recesses over the bosses at j = +-1
// Top layer, x: rail | plate | beam | the battery, open | beam | plate | rail.
// Pins: the rails, plates and beams side by side along x (even j); rail
// onto the side frame and beam onto the riser posts, vertical; the front bar
// into post and rail along x; the post onto the crossbar's end, vertical.
//
// Not seen in the photos, so chosen here: the riser's posts (j = +-1) and its
// screws' places (the photo shows one screw at the riser's rear end); the
// crossbar's opening (a 1.6 front strip over i = -1 ... 1).
//
// Clearances (from the scan): the top layer is 0.8 over the tyres (top
// z 51.0, the layer's bottom 51.8).
//
// part: "all", a piece in place (names in `pieces`), "robot", "caster",
// "pins", "screws", "clash", "print_<piece>" (on the bed).

use <cutebot_cage.scad>
include <lego.scad>

/* [View] */
part = "all";
$fn = 32;

u = pd_unit;            // 8
e = pd_edge;            // 0.2
deck_lo = 20.2;         // lower deck's top (scan)
deck_hi = 36.1;         // upper deck's top (scan)
z_k0 = deck_lo - e + u / 2;                                   // 24.0
rail_dz = deck_hi - e + u / 2 - (z_k0 + 2 * u);               // -0.1: the riser sits on the upper deck
nose_face = u * 11 + u / 2 - e;                               // 91.8: the caster pins on here
first_nose_face = u * 12 + u / 2 - e;                         // 99.8: where cutebot_cage.scad puts the caster
open_half = u + u / 2 - e;                                    // 11.8: the crossbar's opening, i = -1 ... 1
strip = 1.6;                                                  // the crossbar's front strip across the opening

function c3(c) = [u * c[0], u * c[1], z_k0 + u * c[2]];

// ---------- the pieces (left side; the right ones are mirrors) ----------

module crossbar() difference() {
    gplate([-6, 8, 0], [6, 8, 0], [["+z", "all"]], screws = [[-4, 8, 0], [4, 8, 0]]);
    translate([-open_half, c3([0, 8, 0])[1] - u / 2 - 1, deck_lo - 1]) cube([2 * open_half, u - e - strip + 1, u + 2]);
}
// the post's bottom cell takes a vertical hole onto the crossbar's end in place of its sideways one
module side_l() difference() {
    union() {
        gplate([-6, 3, 0], [-6, 8, 3], [["+z", "alt", 1]], skip = [[-6, 3, 0], [-6, 3, 1], [-6, 3, 2], [-6, 8, 0]]);
        translate(c3([-6, 8, 1]) - [u / 2 - e, u / 2 - e, u / 2 - e]) cube(u - 2 * e);
    }
    translate(c3([-6, 8, 1]) - [0, 0, u / 2 - e]) pd_blind_pin_hole(u, taper = false, ext = 2);
}
module fbar() gplate([-5, 8, 2], [5, 8, 4], [["-x", "alt", 0], ["+x", "alt", 0], ["+z", "alt", 0], ["-z", "alt", 0]]);
module rail_l() gplate([-6, -3, 4], [-6, 8, 4], [["+z", "alt", 1]]);
module plate_l() gplate([-5, -3, 4], [-3, 5, 4], [["-x", "alt", 0], ["+x", "alt", 0]]);
module beam_l() gplate([-2, -3, 4], [-2, 5, 4], [["+z", "alt", 1]]);
module riser_l() {
    gplate([-2, -3, 2], [-2, 3, 2], [["+z", "all"]], screws = [[-2, -3, 2], [-2, 3, 2]],
           heads = [[-2, -1, 2], [-2, 1, 2]], dz = rail_dz);
    for (j = [-1, 1]) gplate([-2, j, 3], [-2, j, 3], [["+z", "all"]], grow = [["-z", 2 * e - rail_dz]], dz = 0);
}

pieces = ["nose", "crossbar", "side_l", "side_r", "fbar", "rail_l", "rail_r", "plate_l", "plate_r",
          "beam_l", "beam_r", "riser_l", "riser_r"];
colors = [["nose", "#8e6bd6"], ["crossbar", "#8e6bd6"], ["side", "#8e6bd6"], ["fbar", "#f29a00"],
          ["rail", "#7a5cc4"], ["plate", "#f29a00"], ["beam", "#e8a33a"], ["riser", "#e07b39"]];
function str_of(l, k = 0) = k >= len(l) ? "" : str(l[k], str_of(l, k + 1));
function bname(p) = let(n = len(p)) n > 2 && p[n - 2] == "_" ? str_of([for (k = [0 : n - 3]) p[k]]) : p;
function is_r(p) = len(p) > 2 && p[len(p) - 1] == "r" && p[len(p) - 2] == "_";
function col(p) = [for (c = colors) if (c[0] == bname(p)) c[1]][0];

module left(b) {
    if (b == "nose") nose();
    if (b == "crossbar") crossbar();
    if (b == "side") side_l();
    if (b == "fbar") fbar();
    if (b == "rail") rail_l();
    if (b == "plate") plate_l();
    if (b == "beam") beam_l();
    if (b == "riser") riser_l();
}
module piece(p) if (is_r(p)) mirror([1, 0, 0]) left(bname(p)); else left(bname(p));

// on the bed
module print_left(b) {
    if (b == "nose") translate([0, 0, -(z_k0 - u / 2 + e)]) nose();
    else if (b == "side") translate([0, 0, 6 * u + u / 2 - e]) rotate([0, -90, 0]) side_l();       // outer face down
    else if (b == "fbar") translate([0, 0, -(8 * u - u / 2 + e)]) rotate([90, 0, 0]) fbar();       // back face down
    else if (b == "riser") translate([0, 0, -(c3([0, 0, 2])[2] + rail_dz - u / 2 + e)]) riser_l();
    else if (b == "crossbar") translate([0, 0, -(z_k0 - u / 2 + e)]) crossbar();
    else translate([0, 0, -(c3([0, 0, 4])[2] - u / 2 + e)]) left(b);                                // the top layer
}

// ---------- the pins and screws (for the views) ----------

module pins_l() {
    for (j = [3, 5, 7]) pin_at(between([-6, j, 3], 2, 1), 2);                     // side frame - rail
    pin_at(between([-6, 8, 0], 2, 1), 2);                                         // crossbar's end - corner post
    for (k = [2, 4]) pin_at(between([-5, 8, k], 0, -1), 0);                       // front bar - post, rail
    for (j = [-2, 0, 2, 4]) {
        pin_at(between([-5, j, 4], 0, -1), 0);                                    // rail - plate
        pin_at(between([-3, j, 4], 0, 1), 0);                                     // plate - beam
    }
    for (j = [-1, 1]) pin_at(between([-2, j, 3], 2, 1), 2);                       // riser post - beam
}
module pins() { pins_l(); mirror([1, 0, 0]) pins_l(); }
module screws() {
    for (p = [[-8, 80], [8, 80], [-32, 64], [32, 64]]) screw_at(p, deck_lo);
    for (x = [-16, 16], y = [-24, 24]) screw_at([x, y], deck_hi + rail_dz);
}
module caster_here() translate([0, nose_face - first_nose_face, 0]) caster_placed();

// ---------- output ----------

if (part == "all") {
    for (p = pieces) color(col(p)) piece(p);
    robot();
    caster_here();
    color("#222") pins();
    screws();
}
else if (part == "robot") robot();
else if (part == "caster") caster_here();
else if (part == "pins") pins();
else if (part == "screws") screws();
else if (part == "clash") intersection() {
    union() { for (p = pieces) piece(p); caster_here(); }
    robot();
}
else if (len(part) > 6 && [for (k = [0 : 5]) part[k]] == ["p", "r", "i", "n", "t", "_"]) let(p = str_of([for (k = [6 : len(part) - 1]) part[k]]))
    if (is_r(p)) mirror([1, 0, 0]) print_left(bname(p)); else print_left(bname(p));
else piece(part);
