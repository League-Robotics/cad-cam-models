// Display holder for the projector lamp in scad/bulb.scad, FOURTH DRAFT
// 2026-11-30: built round the measured lamp model, and no twist lock.
//
// Three prints and three M3 x 35 screws:
//   body   the wide disc, a boss in its middle and the cage on the boss, one
//          print. A large hole runs up through disc and boss; near the top it
//          narrows on a 45 deg cone (prints without support) to an opening the
//          glass and the tab pass through.
//   inner  the inner base, a plain cylinder: a loose bore for the lamp's
//          brass base and a round recess in its top that the flange lies in,
//          a little shallower than the flange is thick.
//   cap    the flange cap, a flat ring. Eric, 2026-11-30: "we don't need to
//          twist it in. If we're going to screw it in, we just need to slip it
//          over the top of the bulb, which means it needs to have a 1.5-inch
//          diameter or more (slightly more) on the top. It then needs to have
//          a hole for the upward tab ... I'm just going to bolt the whole
//          thing down." So: a round hole just over the glass, a slot for the
//          tab, and the screws clamp it down on the parts of the flange that
//          reach past the hole (the wide end's rim and the narrow end's two
//          corners beside the tab).
// Putting it together: lamp into the inner base, cap down over the glass onto
// the flange (tab through its slot), the stack up into the body from
// underneath (the cap's chamfer seats on the cone), three screws from
// underneath through inner base and cap into heat-set inserts in the boss.
// The cage touches nothing: it is the bumper.
// History: draft 1 (base + cage, a lip bridged over a twist-lock recess: "hard
// to print because it's got some unsupported space"), draft 2 (these three
// prints, but the cap a twist lock cut to a flange guessed from a photo: the
// first cap was too small), draft 3 (the cage's bars leaned in at 45 deg, each on
// its own, to a cone that began in mid-air between them and closed to a point:
// Eric, "it's all rough at the top ... be more attentive to the angles").
// Draft 4's cage top: the bars lean in at 60 deg from level (a 30 deg overhang),
// the ring that joins them grows out of the bars as pointed arches, so no
// layer starts in mid-air, and it ends in an open ring, not a point.
//
// Datum: origin on the lamp's axis, Z = 0 the underside of the disc (the
// table), Z up. The flange's narrow end and tab point to +Y, as in bulb.scad.
// Screws at 0, 120, 240 deg, bars at 30, 90, ... (one over the tab, one over the wide end).
//
// part = "assembly" (show = "all" | "body" | "inner" | "cap" | "screws" |
//        "lamp_base" | "lamp_flange" | "lamp_glass" | "lamp_coating" | "lamp_inside"),
//        "body", "inner", "cap" in place; the prints are "body" (already on
//        the bed), "print_inner", "print_cap"; "print" is all three on a bed,
//        checks, each must be empty:
//          "clash"   every print against the lamp in place
//          "cap_on"  the cap against the glass, collar and tab as it comes down over them
//          "load"    the body against the lamp + inner + cap on their way up into it
//        and one that must NOT be empty:
//          "held"    the cap against the flange lifted off its seat

include <bulb.scad>     // the lamp: its sizes, and base(), flange(), glass() ...

part = "assembly";
show = "all";

/* [Our picks] */
disc_d      = 110;    // disc: wide so it does not tip
plate_t     = 6;      // disc thickness
edge_chamf  = 1.5;
plug_r      = 32;     // inner base and cap radius: the "large hole" is this + fit
plug_lift   = 0.3;    // inner base's underside above the table, so the disc carries the weight
boss_wall   = 4;      // boss wall round the hole
open_r      = 24;     // opening in the boss's top: glass (19.05) and the tab pass through
bore_clear  = 0.8;    // bore over the lamp's base, on the diameter; holes print about 0.4 small: loose
bore_extra  = 3;      // bore deeper than the lamp's base: the flange carries it, not the terminal
bore_floor  = 2;      // plastic under the bore
rec_clear   = 0.6;    // recess radius over the flange's reach
squeeze     = 0.2;    // recess shallower than the flange by this, so the cap bears on the flange
cap_hole_d  = 40;     // cap's hole: 1.5 in glass + 1.9; prints about 0.4 small, ~0.75 a side
slot_clear  = 0.8;    // tab slot round the tab, per side
cap_t       = 3;      // cap thickness
cap_chamf   = 1.5;    // cap's top outer edge, the face that seats on the body's cone
bar_n       = 6;
bar_w       = 6;      // bar, tangential (4 in draft 3: whippy at 110 mm tall)
bar_t       = 5;      // bar, radial
side_gap    = 7;      // glass to the bars' inner faces
top_gap     = 3;      // dome to the leaning bars
lean        = 60;     // the bars' lean above the knee, from level: a 30 deg overhang (45 printed rough)
arch_h      = 24;     // height of the pointed arches between the bars, knee to point
ring_h      = 6;      // solid ring above the arches' points
fit         = 0.2;    // inner base and cap in the body's hole, per side
screw_n     = 3;
screw_r     = 28;     // screw circle
screw_len   = 35;     // M3 x 35 cap screws
insert_d    = 4;      // M3 heat-set insert hole (wiki guideline), right through the boss; set from the top
screw_d     = 3.4;    // M3 clearance
head_d      = 6.5;    // M3 cap head pocket
head_h      = 3.7;

// ---- derived ---- (glass_r, glass_top, dome_z, wide_r ... come from bulb.scad, in the lamp's frame)
bore_d    = base_d + bore_clear;
bore_h    = flange_drop + bore_extra;
seat_z    = plug_lift + bore_floor + bore_h;     // the recess floor: the flange's underside
inner_top = seat_z + flange_t - squeeze;         // inner base's top
cap_z0    = seat_z + flange_t;                   // cap's underside: it rests on the flange
cap_top   = cap_z0 + cap_t;
cone_z0   = cap_top - cap_chamf;                 // the body's cone starts here, at the plug's radius
cone_z1   = cone_z0 + plug_r - open_r;           // and reaches the opening here
boss_top  = plug_lift + head_h + screw_len + 1;  // the screw ends 1 short of the boss's top
boss_r    = plug_r + fit + boss_wall;
rec_r     = max(wide_r, norm([tip_w / 2, tip_y])) + rec_clear;   // recess radius
tab_reach = norm([tab_w / 2, tip_y]);            // the tab's outer corners, from the axis
lamp_top  = seat_z + glass_top;                  // top of the dome
dome_top_z = seat_z + dome_z;                    // centre of the dome
bar_ri    = glass_r + side_gap;                  // bars' inner radius
bar_ro    = bar_ri + bar_t;
// where the bars turn in: their leaning inner face passes top_gap clear of the dome
knee_z    = dome_top_z + ((glass_r + top_gap) - bar_ri * sin(lean)) / cos(lean);
top_z     = knee_z + arch_h + ring_h;            // top of the crown's ring
top_in_r  = bar_ri - (top_z - knee_z) / tan(lean);   // the hole left in the top
arch_hw   = bar_ro * sin(180 / bar_n);           // an arch's half width at the knee (reaches into the bars)
arch_overhang = atan(norm([arch_hw / arch_h, 1 / tan(lean)]));   // steepest overhang in the crown, off vertical

echo(seat_z = seat_z, inner_top = inner_top, cap_z0 = cap_z0, cap_top = cap_top, cone_z1 = cone_z1,
     boss_top = boss_top, boss_r = boss_r, rec_r = rec_r, lamp_top = lamp_top, knee_z = knee_z,
     top_z = top_z, top_in_r = top_in_r, arch_overhang = arch_overhang, bar_ri = bar_ri, bar_ro = bar_ro, bore_d = bore_d, tab_reach = tab_reach,
     rim_under_cap = wide_r - cap_hole_d / 2);
assert(cap_hole_d >= glass_d + 1.5, "the cap must slip over the glass");
assert(wide_r - cap_hole_d / 2 >= 2.5, "too little of the flange's wide end under the cap");
assert(open_r > glass_r + 2 && open_r > tab_reach + slot_clear + 1, "glass and tab must pass the opening");
assert(screw_r - screw_d / 2 - rec_r >= 2 && plug_r - screw_r - screw_d / 2 >= 2, "inner base walls round the screws");
assert(screw_r - insert_d / 2 - open_r >= 2, "insert wall to the opening");
assert(bar_ro <= boss_r, "the bars stand on the boss");
assert(boss_top - cone_z1 >= 4, "boss too thin over the cone");
assert(boss_top - (cone_z0 + plug_r - screw_r) >= 6, "not enough boss for the insert");
assert(seat_z + tab_h < boss_top + 30 && knee_z > boss_top);
assert(arch_overhang <= 42, "the crown overhangs too far to print clean");
assert(top_in_r >= 5 && top_z > lamp_top + 5, "the crown must end in an open ring above the dome");

// the lamp in the holder: its flange's underside on the recess floor
module place(lift = 0) translate([0, 0, seat_z + lift]) children();
module at_screws() for (i = [0 : screw_n - 1]) rotate(i * 360 / screw_n) translate([screw_r, 0, 0]) children();

// ---- inner base ----
module inner() difference() {
    translate([0, 0, plug_lift]) cylinder(r = plug_r, h = inner_top - plug_lift);
    translate([0, 0, plug_lift + bore_floor]) cylinder(d = bore_d, h = inner_top);
    translate([0, 0, seat_z - 0.5]) cylinder(d1 = bore_d, d2 = bore_d + 1, h = 0.5 + eps);   // lead-in
    translate([0, 0, seat_z]) cylinder(r = rec_r, h = flange_t);                             // the flange's recess
    at_screws() {
        translate([0, 0, plug_lift - eps]) cylinder(d = screw_d, h = inner_top);
        translate([0, 0, plug_lift - eps]) cylinder(d = head_d, h = head_h + eps);
    }
}

// ---- flange cap ----
module cap_hole_2d() {
    circle(d = cap_hole_d);
    // slot for the tab, out from the hole to just past the flange's narrow end
    translate([-tab_w / 2 - slot_clear, 0]) square([tab_w + 2 * slot_clear, tip_y + slot_clear]);
}
module cap() difference() {
    translate([0, 0, cap_z0]) rotate_extrude() polygon([[0, 0], [plug_r, 0], [plug_r, cap_t - cap_chamf],
                                                        [plug_r - cap_chamf, cap_t], [0, cap_t]]);
    translate([0, 0, cap_z0 - eps]) linear_extrude(cap_t + 2 * eps) cap_hole_2d();
    at_screws() translate([0, 0, cap_z0 - eps]) cylinder(d = screw_d, h = cap_t + 2 * eps);
}

// ---- body: disc, boss and cage ----
// One bar's outline in the (radius, height) plane: straight up, then in at `lean`.
function bar_outline() = [[bar_ri, boss_top - eps], [bar_ro, boss_top - eps], [bar_ro, knee_z],
    [top_in_r + bar_t, top_z], [top_in_r, top_z], [bar_ri, knee_z]];
// The crown: the leaning outline swept right round, with a pointed arch cut
// between each pair of bars, so the shell grows sideways out of the bars.
module crown() difference() {
    rotate_extrude() polygon([[bar_ri, knee_z], [bar_ro, knee_z], [top_in_r + bar_t, top_z], [top_in_r, top_z]]);
    for (i = [0 : bar_n - 1]) rotate(i * 360 / bar_n) rotate([90, 0, 90])
        linear_extrude(bar_ro + 1) polygon([[-arch_hw, knee_z - eps], [arch_hw, knee_z - eps], [0, knee_z + arch_h]]);
}

module body() difference() {
    union() {
        // disc, chamfered top and bottom edges
        rotate_extrude() polygon([[0, 0], [disc_d / 2 - edge_chamf, 0], [disc_d / 2, edge_chamf],
            [disc_d / 2, plate_t - edge_chamf], [disc_d / 2 - edge_chamf, plate_t], [0, plate_t]]);
        cylinder(r = boss_r, h = boss_top);
        for (i = [0 : bar_n - 1]) rotate(30 + i * 360 / bar_n)
            rotate([90, 0, 0]) linear_extrude(bar_w, center = true) polygon(bar_outline());
        crown();
    }
    // the large hole: straight, then the 45 deg cone, then the opening.
    // Turned half a facet so no bar edge lands exactly on a facet corner.
    rotate(180 / $fn) rotate_extrude() polygon([[0, -eps], [plug_r + fit, -eps], [plug_r + fit, cone_z0 - fit],
        [open_r, cone_z1], [open_r, boss_top + eps], [0, boss_top + eps]]);
    // insert holes, from the cone right through the boss's top
    at_screws() translate([0, 0, cone_z0]) cylinder(d = insert_d, h = boss_top);
}

module screws() color("#6f767d") at_screws() {
    translate([0, 0, plug_lift + 0.7]) cylinder(d = 5.5, h = 3);
    translate([0, 0, plug_lift + 0.7]) cylinder(d = 3, h = 3 + screw_len);
}

// the lamp's solid envelope, and its solids hulled along a move of `dz`
module lamp_solid() place() { base(true); flange(true); glass_solid(); }
module tab_only() translate([-tab_w / 2, tip_y - tab_t, 0]) cube([tab_w, tab_t, tab_h]);
module swept(dz) { for (i = [0 : $children - 1]) hull() { place() children(i); place(dz) children(i); } }

if (part == "assembly") {
    if (show == "all" || show == "body") color("#e8c547") body();
    if (show == "all" || show == "inner") color("#f29a00") inner();
    if (show == "all" || show == "cap") color("#4a7fd0") cap();
    if (show == "all" || show == "screws") screws();
    if (show == "all" || show == "lamp_base") color("#b08d3c") place() base();
    if (show == "all" || show == "lamp_flange") color("#d4a93c") place() flange();
    if (show == "all" || show == "lamp_inside") color("#8a8f96") place() inside();
    if (show == "all" || show == "lamp_coating") color("#1c1c1e") place() coating();
    if (show == "all" || show == "lamp_glass") color("#cfe8f0", 0.35) place() glass();
}
else if (part == "body") body();
else if (part == "inner") inner();
else if (part == "cap") cap();
else if (part == "print_inner") translate([0, 0, -plug_lift]) inner();
else if (part == "print_cap") translate([0, 0, -cap_z0]) cap();
else if (part == "lamp") lamp_solid();
else if (part == "print") {
    body();
    translate([disc_d / 2 + plug_r + 8, plug_r + 4, -plug_lift]) inner();
    translate([disc_d / 2 + plug_r + 8, -plug_r - 4, -cap_z0]) cap();
}
else if (part == "clash") intersection() { union() { body(); inner(); cap(); } lamp_solid(); }
// the cap coming down = the lamp going up through it; the flange is what it lands on
else if (part == "cap_on") intersection() { cap(); swept(-(glass_top + 10)) { glass_solid(); cylinder(d = collar_d, h = collar_h); tab_only(); } }
else if (part == "load") intersection() {
    body();
    union() {
        swept(-(top_z + 10)) { cylinder(d = collar_d, h = collar_h); linear_extrude(flange_t) flange_2d(); tab_only(); glass_solid(); }
        // the stack below the cap's seat (the seat itself is a contact)
        translate([0, 0, -top_z]) cylinder(r = plug_r, h = top_z + cone_z0 - 0.3);
    }
}
else if (part == "held") intersection() { cap(); place(0.5) linear_extrude(flange_t) flange_2d(); }
