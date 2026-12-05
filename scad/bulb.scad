// The display lamp: an old projector lamp, a T12 tube on a medium prefocus
// base with a flange (photos: photos.home/p/bulbholder). A model to design the
// holder round (scad/bulb_holder.scad), 2026-11-30. Get this right first,
// then the case.
//
// Datum: origin on the lamp's axis, Z = 0 the UNDERSIDE OF THE FLANGE, Z up
// (glass up, brass base down). The flange's narrow end, the one with the
// bent-up tab, points to +Y; its wide end with the three holes to -Y.
//
// part = "bulb" (show = "all" | "base" | "flange" | "glass" | "coating" | "inside"),
//        "envelope" (solid, no hollow glass or holes: what a holder must clear)

part = "bulb";
show = "all";

/* [Measured] */     // Eric, calipers, 2026-11-30
base_d      = 24.9;   // brass base below the flange: ".98 in"
glass_d     = 38.1;   // glass tube: "1.5 in"
total_len   = 134.6;  // tip of the bottom contact to the top of the dome: "5.3 in"
flange_drop = 18;     // flange down to the very end of the bottom terminal (taken from the flange's underside)
flange_t    = 1.0;    // flange sheet thickness
flange_len  = 44.9;   // the flange end to end: narrow end's straight edge to the wide end's curved edge
tip_w       = 14.3;   // width of the narrow end's straight edge
corner_w    = 38;     // across the wide end's two corners, where the straight sides meet the arc
collar_d    = 25;     // brass collar just above the flange (first guessed 28)
tab_w       = 6.23;   // bent-up tab: width
tab_h       = 19.4;   // tab length (taken from the flange's underside up; first guessed 12)
contact_d   = 11;     // bottom terminal
hole_big_d  = 6.6;    // three holes in the wide end
hole_small_d = 4;     // two holes in the narrow end

/* [Guessed] */      // read off the two photos; G-numbers are the drawing's labels
tip_y       = 21.7;   // G4  axis to the narrow end's straight edge. Only the 44.9 total is measured:
                      //     this split keeps the photo's proportion, and the wide end's arc (G3 =
                      //     flange_len - tip_y) is taken as centred on the lamp's axis
collar_h    = 5;      // G8  collar height above the flange
tab_t       = 1.0;    //     tab sheet (as the flange)
neck_h      = 16;     // G11 collar top up to where the glass reaches full width
coat_len    = 41;     // G12 black coating, from the top of the dome down
contact_h   = 2;      // G14 how far the terminal stands below the base's shell
// (history: the first cap was cut to the first photo readings, 20.5 / 19 / 13.1 wide
//  end / narrow end / tip width, plus 0.8, and was too small.)

/* [Decoration, not dimensions] */
glass_wall  = 1.0;    // glass thickness
hole_big_r  = 17.5;   // the three big holes are on this radius, 35 deg apart
base_bead   = 3;      // rounded bottom edge of the base shell

$fn = 96;
eps = 0.01;

glass_r   = glass_d / 2;
glass_top = total_len - flange_drop;          // top of the dome above the flange's underside
dome_z    = glass_top - glass_r;              // centre of the dome
wide_r    = flange_len - tip_y;               // G3: axis to the wide end's curved edge
assert(corner_w / 2 < wide_r, "the wide end's corners must lie on its arc");
corner_y  = -sqrt(wide_r * wide_r - corner_w * corner_w / 4);    // the wide end's corners
// each straight side runs from a corner of the narrow end to a corner of the wide end
taper     = atan((corner_w / 2 - tip_w / 2) / (tip_y - corner_y));   // its angle off the centre line
mid_w     = tip_w + 2 * tip_y * tan(taper);   // G6: width across the flange level with the axis (follows)
echo(glass_top = glass_top, dome_z = dome_z, wide_r = wide_r, corner_y = corner_y, taper = taper, mid_w = mid_w);

// ---- the flange's outline, from above ----
module flange_2d() intersection() {
    union() {
        circle(r = wide_r);                              // wide end: inside its arc
        translate([-50, 0]) square([100, tip_y]);        // narrow end: up to its straight edge
    }
    polygon([[-tip_w / 2, tip_y], [tip_w / 2, tip_y],
             [tip_w / 2 + (tip_y + wide_r + 1) * tan(taper), -wide_r - 1],
             [-tip_w / 2 - (tip_y + wide_r + 1) * tan(taper), -wide_r - 1]]);
}

module base(solid = false) {
    // shell below the flange, rounded at the bottom, and the contact
    rotate_extrude() polygon([[0, -flange_drop + contact_h], [base_d / 2 - base_bead, -flange_drop + contact_h],
        for (a = [0 : 15 : 90]) [base_d / 2 - base_bead + base_bead * sin(a), -flange_drop + contact_h + base_bead * (1 - cos(a))],
        [base_d / 2, 0], [0, 0]]);
    translate([0, 0, -flange_drop]) cylinder(d = contact_d, h = contact_h + eps);
    // collar above the flange
    cylinder(d = collar_d, h = collar_h);
}

module flange(solid = false) {
    difference() {
        linear_extrude(flange_t) flange_2d();
        if (!solid) {
            for (a = [-35, 0, 35]) rotate(a) translate([0, -hole_big_r, -1]) cylinder(d = hole_big_d, h = flange_t + 2);
            for (s = [-1, 1]) translate([s * (tip_w / 2 - hole_small_d / 2 - 1), tip_y - hole_small_d / 2 - 2, -1])
                cylinder(d = hole_small_d, h = flange_t + 2);
        }
    }
    // the tab, bent up from the flange's narrow end
    translate([-tab_w / 2, tip_y - tab_t, 0]) cube([tab_w, tab_t, tab_h]);
}

// glass outline in (radius, height): neck swelling from the collar, the tube, the dome
function glass_outline(r_off = 0) = concat(
    [[0, collar_h - eps], [collar_d / 2 - 1 - r_off, collar_h - eps]],
    [for (i = [0 : 12]) let (a = i * 90 / 12)
        [glass_r - r_off - (glass_r - collar_d / 2 + 1) * (1 - sin(a)), collar_h + neck_h * (1 - cos(a))]],
    [for (i = [0 : 18]) let (a = i * 5) [(glass_r - r_off) * cos(a), dome_z + (glass_r - r_off) * sin(a)]]);

module glass_solid() rotate_extrude() polygon(glass_outline());
module glass() difference() {
    glass_solid();
    translate([0, 0, 2 * eps]) rotate_extrude() polygon(glass_outline(glass_wall));
}
// the black coating over the dome: a skin on the outside of the glass
module coating() intersection() {
    difference() {
        rotate_extrude() intersection() { offset(delta = 0.15) polygon(glass_outline()); square(200); }
        glass_solid();
    }
    translate([0, 0, glass_top - coat_len]) cylinder(r = glass_r + 1, h = coat_len + 1);
}
// the works inside, for looks only: two lead wires, a stem and the coil block
module inside() {
    translate([0, 0, collar_h]) cylinder(d1 = 14, d2 = 5, h = 18);          // glass stem
    for (s = [-1, 1]) translate([s * 6, 0, collar_h + 10]) cylinder(d = 1, h = 62, $fn = 12);
    translate([-5, -1.5, 52]) cube([10, 3, 24]);                            // filament coils
    for (z = [48, 80]) translate([-6, -0.5, z]) cube([12, 1, 1]);           // cross supports
}

if (part == "bulb") {
    if (show == "all" || show == "base") color("#b08d3c") base();
    if (show == "all" || show == "flange") color("#d4a93c") flange();
    if (show == "all" || show == "inside") color("#8a8f96") inside();
    if (show == "all" || show == "coating") color("#1c1c1e") coating();
    if (show == "all" || show == "glass") color("#cfe8f0", 0.35) glass();
}
else if (part == "envelope") { base(true); flange(true); glass_solid(); }
