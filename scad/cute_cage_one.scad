// The Cute Cage in one print (DRAFT, 2026-12-11): the Cute Cage
// (cute_cage.scad) joined into a single body, with Eric's own versions of
// three of its parts (~/Downloads, 2026-12-11, copied to ../ref/cute_cage/):
//   cb_front.stl        13 x 1 x 1 on the lower deck at y = 64 (the cute
//                       cage's cross bar): M3 into the side bosses (+-32, 64)
//                       through half-height cells; its middle strip left out
//                       here (Eric, 2026-12-11)
//   cb_cargo_base.stl,  on the upper deck beside the battery, M3 at
//   cb_cargo_riser.stl  (+-16, +-24); here simplified (Eric, 2026-12-11) to a
//                       2 mm screw plate and two risers up to the top plank,
//                       not on LEGO units; the plank's holes over the screws
//                       are the screwdriver's way down
//
// One print, printed upside down (the top face on the bed), then turned
// over: put the six M3 screws in through the arches, set the cage on the
// robot, and drive them through the holes above them.
//
// What joins it:
//   front     the CB front (k = 0) and the front bar (k = 2 ... 4) joined by a
//             filled row at k = 1; the middle three cells open two units
//             high (the sonar socket, the "iic" clip, the caster's screws);
//             over each front screw an arch through the row, front to back,
//             for the screw, and a hole from the top down to it
//   sides     the side frames (as the cute cage) joined to the CB front's
//             ends, the front bar and the rails
//   top       rail, plate and beam made one 5 x 9 plank on each side, one
//             vertical hole per cell (Eric: "a normal hole grid"), the rail
//             running on forward to the front bar
//   cargo     a screw plate (2 thick, 7.6 wide, y -28 ... 28) on the upper
//             deck, held up to the plank by two risers at y = +-16; in the
//             upside-down print the plate's ends overhang: print with supports
//
// Grid: cell (i, j, k) is centred on x = 8 i, y = 8 j, z = 24 + 8 k (k = 0
// lies on the lower deck, k = 2 on the upper deck), as cute_cage.scad. Robot
// frame: cutebots/cutebot_pro.scad (+x right, +y forward, z up from the ground).
//
// part: "cage" (in place), "screws", "print" (upside down on the bed),
//       "cells" (the cell map, coloured by kind, for checking)

include <lego.scad>

/* [View] */
part = "cage";
$fn = 32;

u = pd_unit;                // 8
e = pd_edge;                // 0.2
deck_lo = 20.2;             // the lower deck's top (scan; the model's 20.1)
z_k0 = deck_lo - e + u / 2; // 24.0
function cc(c) = [u * c[0], u * c[1], z_k0 + u * c[2]];
top_face = cc([0, 0, 4])[2] + u / 2 - e;    // 59.8: on the bed in the print

/* [Screws] */
m3_d = 3.4;
screw_floor = 4;            // the floor's top, up from the cell's bottom face (as cutebot_cage.scad)
pocket_d = 7.2;             // the head's pocket above the floor
flange_d = 7.2;             // under the front screws: the inserts' flanges stand 1 ... 1.5 proud
flange_h = 1.8;
arch_w = 7.2;               // the front screws' arches, across
arch_top = cc([0, 0, 1])[2] + u / 2 - e - 0.8;   // 35.0: the arch's crown, 1.2 under the front bar
driver_d = 5.2;             // the screwdriver goes down the pin holes, opened a little

// ---------- the cells: [i, j, k, kind], left half and the centre column ----------
// kinds: "x" "y" "z" a pin hole along that axis; "screw_lo" / "screw_hi" a
// screw cell (half height: a floor with the M3 hole); "arch" the cell over a
// front screw
front = [for (i = [-6 : 0]) if (abs(i) > 1) [i, 8, 0, i == -4 ? "screw_lo" : "y"]];   // the grill's bottom row: forward-facing holes (Eric, 2026-12-11)
filler = [for (i = [-5 : -2]) [i, 8, 1, i == -4 ? "arch" : "y"]];
fbar = [for (i = [-5 : 0], k = [2 : 4]) [i, 8, k, "y"]];      // over the screws too: the driver's hole crosses them
side = concat([for (j = [4 : 7], k = [0 : 3]) [-6, j, k, "x"]], [for (k = [1 : 3]) [-6, 8, k, "y"]], [[-6, 3, 3, "x"]]);
plank = concat([for (i = [-6 : -2], j = [-3 : 5]) [i, j, 4, "z"]], [for (j = [6 : 8]) [-6, j, 4, "z"]]);
left_cells = concat(front, filler, fbar, side, plank);
function mir(c) = [-c[0], c[1], c[2], c[3]];
cells = concat(left_cells, [for (c = left_cells) if (c[0] != 0) mir(c)]);

function kind(c) = let(l = [for (d = cells) if (d[0] == c[0] && d[1] == c[1] && d[2] == c[2]) d[3]]) len(l) ? l[0] : "";
function axis(k) = k == "x" ? 0 : k == "y" ? 1 : 2;
function nb(c, a, s) = [for (n = [0 : 2]) c[n] + (n == a ? s : 0)];

// ---------- the body ----------
// each cell e in from its faces, reaching through the gap to each neighbour
module cell_body(c) let(p = cc(c), h = u / 2 - e)
    let(lo = [for (a = [0 : 2]) kind(nb(c, a, -1)) != "" ? h + e + 0.01 : h],
        hi = [for (a = [0 : 2]) kind(nb(c, a, 1)) != "" ? h + e + 0.01 : h])
    translate(p - lo) cube(lo + hi);

/* [Screw plate] */
deck_hi = 36.1;             // the upper deck's top (scan)
plate_t = 2;                // Eric: "like 2 mm high"
plate_x = [-16 - (u / 2 - e), -16 + (u / 2 - e)];  // under the plank's inner column
plate_y = [-28, 28];        // past the screws' heads at y = +-24
riser_y = [-16, 16];        // the two risers, 7.6 square, plate to plank
plate_z = deck_hi + 0.1;
plank_bot = cc([0, 0, 4])[2] - u / 2 + e;          // 52.2
upper_screws = [[-16, -24], [-16, 24]];
module extras_l() {
    translate([plate_x[0], plate_y[0], plate_z]) cube([plate_x[1] - plate_x[0], plate_y[1] - plate_y[0], plate_t]);
    for (y = riser_y) translate([plate_x[0], y - (u / 2 - e), plate_z + plate_t - 0.01]) cube([u - 2 * e, u - 2 * e, plank_bot - plate_z - plate_t + 0.02]);
}

// ---------- the holes ----------
// Each cell has a pin hole along its axis, counterbored where it comes out;
// at a neighbour with another kind of hole it stops at the face (blind).
// Edges alternate (Eric, 2026-12-11): on each open face across the cell's
// axis, the cells whose coordinate along that edge is even take a blind hole
// in from the face instead (the first such face wins). The cells the
// screwdriver goes down keep their vertical holes. Holes out through the top
// face (the bed face in the upside-down print) are tapered, as Part Designer's.
drivers = [[-2, -3, 4], [-2, 3, 4], [2, -3, 4], [2, 3, 4]];
faces = [[0, -1], [0, 1], [1, -1], [1, 1], [2, -1], [2, 1]];
function same(a, b) = a[0] == b[0] && a[1] == b[1] && a[2] == b[2];
function edge_face(c) = let(a = axis(c[3]),
        l = [for (f = faces) if (f[0] != a && kind(nb(c, f[0], f[1])) == "" && abs(c[3 - a - f[0]]) % 2 == 0) f])
    len([for (d = drivers) if (same(d, c)) 1]) || (c[1] == 8 && c[2] == 0) ? [] : len(l) ? l[0] : [];   // the grill's bottom row: all forward

module cell_hole(c) let(k = c[3]) if (k == "x" || k == "y" || k == "z") let(f = edge_face(c), p = cc(c)) {
    if (len(f)) let(q = [for (n = [0 : 2]) p[n] + (n == f[0] ? f[1] * (u / 2 - e) : 0)])
        translate(q) rotate(f[0] == 0 ? [0, f[1] > 0 ? -90 : 90, 0] : f[0] == 1 ? [f[1] > 0 ? 90 : -90, 0, 0] : [f[1] > 0 ? 180 : 0, 0, 0])
            pd_blind_pin_hole(u, taper = f == [2, 1], ext = 2);     // tapered from the top face: the bed face
    else let(a = axis(k),
        lo_open = kind(nb(c, a, -1)) == "", hi_open = kind(nb(c, a, 1)) == "",
        lo_same = kind(nb(c, a, -1)) == k, hi_same = kind(nb(c, a, 1)) == k,
        z0 = -(u / 2 - e) - (lo_open ? 1 : lo_same ? e + 0.01 : 0),
        z1 = (u / 2 - e) + (hi_open ? 1 : hi_same ? e + 0.01 : 0))
    translate(p) rotate(a == 0 ? [0, 90, 0] : a == 1 ? [-90, 0, 0] : [0, 0, 0]) {
        translate([0, 0, z0]) cylinder(r = pd_pin_r, h = z1 - z0);
        if (lo_open) translate([0, 0, -(u / 2 - e) - 1]) cylinder(r = pd_cb_r, h = 1 + pd_cb_depth);
        if (hi_open && a == 2 && c[2] == 4)          // out through the top face, the bed face: tapered (pd_pin_hole)
            translate([0, 0, u / 2 - e]) mirror([0, 0, 1]) rotate_extrude($fn = pd_fn)
                polygon([[0, -1], [pd_cb_r, -1], [pd_cb_r, pd_cb_depth], [pd_pin_r, pd_cb_depth + pd_taper], [0, pd_cb_depth + pd_taper]]);
        else if (hi_open) translate([0, 0, (u / 2 - e) - pd_cb_depth]) cylinder(r = pd_cb_r, h = 1 + pd_cb_depth);
    }
}

module screw_cut(c, flange) let(p = cc(c), z0 = p[2] - u / 2 + e) translate([p[0], p[1], 0]) {
    translate([0, 0, z0 - 1]) cylinder(d = m3_d, h = u + 2);
    translate([0, 0, z0 + screw_floor]) cylinder(d = pocket_d, h = u);
    if (flange) translate([0, 0, z0 - 1]) cylinder(d = flange_d, h = flange_h + 1);
}

// the arch over a front screw: through the row front to back, from the
// screw's floor up to a round crown; the screwdriver's hole comes down into it
module arch_cut(c) let(p = cc(c), z0 = cc([0, 0, 0])[2] - u / 2 + e + screw_floor, r = arch_w / 2)
    translate([p[0], p[1], 0]) {
        rotate([-90, 0, 0]) translate([0, 0, -u]) linear_extrude(2 * u) hull() {
            translate([-r, -(z0 + 0.01)]) square([arch_w, 0.01]);
            translate([0, -(arch_top - r)]) circle(r = r);
        }
        translate([0, 0, arch_top - r]) cylinder(d = driver_d, h = top_face - arch_top + r + 1);
    }

module half_extras_cut() {
    for (c = cells) if (c[0] <= 0) {
        if (c[3] == "screw_lo") screw_cut(c, true);
        if (c[3] == "arch") arch_cut(c);
    }
    for (p = upper_screws) translate([p[0], p[1], plate_z - 1]) cylinder(d = m3_d, h = plate_t + 2);
}

module cage() difference() {
    union() {
        for (c = cells) cell_body(c);
        extras_l(); mirror([1, 0, 0]) extras_l();
    }
    for (c = cells) cell_hole(c);
    half_extras_cut(); mirror([1, 0, 0]) half_extras_cut();
}

// ---------- screws, for the views: M3, head 5.5 x 3 ----------
module screw(p, z, l) translate([p[0], p[1], z]) {
    translate([0, 0, -l]) cylinder(d = 3, h = l);
    cylinder(d = 5.5, h = 3);
}
module screws() {
    for (x = [-32, 32]) screw([x, 64], cc([0, 0, 0])[2] - u / 2 + e + screw_floor, 6);
    for (x = [-16, 16], y = [-24, 24]) screw([x, y], plate_z + plate_t, 10);     // M3 x 10: 14 over the plate, screw and head fit in it
}

colours = [["x", "#3a7bd5"], ["y", "#2fb36d"], ["z", "#e8a33a"], ["screw_lo", "#c0392b"], ["arch", "#8e44ad"]];
if (part == "cage") cage();
else if (part == "screws") screws();
else if (part == "print") translate([0, 0, top_face]) rotate([0, 180, 0]) cage();
else if (part == "cells") for (c = cells) color([for (k = colours) if (k[0] == c[3]) k[1]][0]) translate(cc(c)) cube(u - 2 * e, center = true);

echo(cells = len(cells), top_face = top_face, arch_top = arch_top);
