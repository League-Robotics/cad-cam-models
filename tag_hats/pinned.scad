// Pinned tag hat: a tag plate that is pinned down to the robot and stays there. DRAFT 2026-12-17, not printed.
//
// Eric, 2026-12-17: two full-width 7-unit beams with holes all the way through, and between them a
// 7 x 7 flat, half a unit high, no holes. The printed tag label (a little over 2 1/8 in, 54 mm) sticks
// on the flat; pins through the beams hold the hat on the robot. The other tag hats lift off; this one
// does not.
//
// Left to right: beam (1 x 7) | flat (7 x 7) | beam (1 x 7), 9 x 7 cells in all.
//
// Eric, 2026-12-17: the flat is flush with the beams' tops, with faint alignment grooves for the label,
// centred, 2 1/8 in apart. It prints upside down, label face on the bed, so that face takes the bed's texture.
//
// One print, turned over, no supports.
//
// Datum: x = y = 0 the middle of the hat, z = 0 its underside (the face on the robot). The beams run along y.
//
// part: "hat" | "print" (the hat as it goes on the bed) | "assembly" with show = all | hat | label | pins
include <../scad/lego.scad>

part = "assembly";
show = "all";

/* [Eric's numbers] */
beam_cells = 7;               // each beam's length, holes
flat_cells = 7;               // the flat's width between the beams
flat_t = 4;                   // half a unit
groove_pitch = 2.125 * 25.4;  // 53.975: the alignment grooves, centre to centre, both ways

/* [Our picks] */
flat = "top";                 // "top": the flat is level with the beams' tops, 3.6 clear under it (Eric, 2026-12-17)
                              // "bottom": the flat lies on the robot, the label between the beams, 3.6 down
groove = [0.5, 0.2];          // the grooves: wide, deep (one first layer)
corner_r = 3.8;               // the outer corners, as a liftarm's end
label = [groove_pitch, groove_pitch, 0.15];       // the tag label, for the pictures

$fn = 64;
eps = 0.01;

/* [Derived] */
u = pd_unit;
t = pd_cell;                                   // 7.6: the beams' height
cols = flat_cells + 2;                         // 9
half = [cols * u / 2 - pd_edge, beam_cells * u / 2 - pd_edge];   // 35.8, 27.8
flat_w = flat_cells * u;                       // 56: the beams' inner faces are on the cell lines
flat_z = flat == "top" ? t - flat_t : 0;
function cy(i) = (i - (beam_cells + 1) / 2) * u;
beam_x = (cols - 1) / 2 * u;                   // 32: the hole rows

echo(size = [2 * half[0], 2 * half[1], t], flat = [flat_w, 2 * half[1], flat_t], flat_z = flat_z,
     hole_rows_apart = 2 * beam_x, label_margin = (flat_w - label[0]) / 2);
assert(flat == "bottom" || flat == "top");
assert(groove_pitch / 2 + groove[0] / 2 < min(flat_w / 2, half[1]), "a groove is off the flat");
assert(label[0] <= flat_w && label[1] <= 2 * half[1], "the label is bigger than the flat");

module hat() {
    difference() {
        intersection() {
            linear_extrude(t) offset(r = corner_r) square([2 * (half[0] - corner_r), 2 * (half[1] - corner_r)], center = true);
            union() {
                for (s = [-1, 1]) translate([s * (flat_w / 2 + (half[0] - flat_w / 2) / 2), 0, t / 2])
                    cube([half[0] - flat_w / 2, 2 * half[1] + 1, t + 1], center = true);          // beams
                translate([-flat_w / 2 - eps, -half[1] - 1, flat_z]) cube([flat_w + 2 * eps, 2 * half[1] + 2, flat_t]);   // flat
            }
        }
        for (s = [-1, 1]) {                                                    // grooves: a square, its lines run out to the flat's edges
            translate([s * groove_pitch / 2, 0, flat_z + flat_t - groove[1] / 2 + eps]) cube([groove[0], 2 * half[1] + 2, groove[1] + 2 * eps], center = true);
            translate([0, s * groove_pitch / 2, flat_z + flat_t - groove[1] / 2 + eps]) cube([flat_w, groove[0], groove[1] + 2 * eps], center = true);
        }
        for (s = [-1, 1], i = [1 : beam_cells]) translate([s * beam_x, cy(i), 0]) mirror([0, 0, flat == "top" ? 1 : 0]) translate([0, 0, flat == "top" ? -t : 0]) pd_pin_hole(t);
    }
}

// ---- for pictures ----
module label() translate([-label[0] / 2, -label[1] / 2, flat_z + flat_t]) cube(label);
module pins() for (s = [-1, 1], i = [1, beam_cells]) translate([s * beam_x, cy(i), -t])   // a 2L pin at each corner
    cylinder(d = 4.8, h = 2 * t);

module component(n) {
    if (n == "hat") color("#e8c547") hat();
    if (n == "label") color("#f7f7f2") label();
    if (n == "pins") color("#3a3d42") pins();
}

if (part == "hat") hat();
else if (part == "print") { if (flat == "top") translate([0, 0, t]) rotate([180, 0, 0]) hat(); else hat(); }
else if (show == "all") for (n = ["hat", "label", "pins"]) component(n);
else component(show);
