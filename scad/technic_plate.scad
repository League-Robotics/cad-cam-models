// Technic plate: a flat LEGO plate one unit thick, cols x rows cells (19 x 3 by
// default), used the way VEX IQ plates are: a flat panel with a pin hole in every
// cell. FIRST DRAFT 2026-12-13 (Eric: "a normal LEGO plate, 19 by 3"). Two printed
// 2026-12-13 (catmull, verlet: PLA, 0.20 mm, no supports, 1 h 13, 16.5 g each): good.
//
// Same hole pattern as the bought 11 x 19 panel (robot_plate.scad, LEGO 39369) and
// the full-hole-grid rule (2026-11-03): a vertical pin hole through every cell,
// except round the outside edge, where every other cell has a horizontal hole in
// from the edge face instead. The corners and the odd cells along each edge keep
// the vertical hole, the even cells get the horizontal one.
//
// Corners rounded about the corner holes (r 3.8, 2026-12-13).
//
// Datum: origin at the -x -y corner of the 8 mm cell grid, z = 0 the bottom face
// (on the bed). Columns run along +x (the long way), rows along +y. Every outside
// face sits pd_edge in from the cell grid, as in Part Designer. Prints as modelled.
//
// part: "plate" | "print" (the same: it prints flat, bottom face down)
include <lego.scad>

part = "plate";
cols = 19;                    // cells along x
rows = 3;                     // cells along y
$fn = 32;

/* [From lego.scad: Part Designer's printed fits] */
u = pd_unit;                  // 8
t = pd_cell;                  // 7.6, one unit thick
edge_depth = u;               // horizontal edge holes: in from the face, through the edge cell

/* [Our picks] */
corner_r = u / 2 - pd_edge;   // 3.8: corners round about the corner holes, like a liftarm's end

/* [Derived] */
size = [cols * u - 2 * pd_edge, rows * u - 2 * pd_edge, t];
// an edge cell with the horizontal hole: even position along its edge (as robot_plate.scad)
function h_cell(c, r) = (r == 1 || r == rows) ? (c % 2 == 0) : (c == 1 || c == cols) ? (r % 2 == 0) : false;
function cx(c) = (c - 0.5) * u;
function cy(r) = (r - 0.5) * u;
n_h = len([for (c = [1 : cols], r = [1 : rows]) if (h_cell(c, r)) 1]);
echo(str("TECHNIC plate ", cols, " x ", rows, ": ", size[0], " x ", size[1], " x ", size[2],
         " mm, ", cols * rows - n_h, " vertical holes, ", n_h, " horizontal"));
assert(cols >= 2 && rows >= 2);
assert(corner_r > 0 && corner_r <= u / 2 - pd_edge, "a corner round past the cell would cut into the edge");
assert(edge_depth - pd_edge < u + u / 2 - pd_cb_r, "edge holes run into the next cell's counterbore");

module plate() difference() {
    linear_extrude(t) hull() for (c = [1, cols], r = [1, rows])   // the outline, corners rounded
        translate([cx(c) + sign(c - 1.5) * (u / 2 - pd_edge - corner_r), cy(r) + sign(r - 1.5) * (u / 2 - pd_edge - corner_r)])
            circle(r = corner_r, $fn = 64);
    for (c = [1 : cols], r = [1 : rows]) if (!h_cell(c, r))
        translate([cx(c), cy(r), 0]) pd_pin_hole(t, taper = true);   // cone on the bed face
    for (c = [1 : cols], r = [1 : rows]) if (h_cell(c, r)) {
        // from the face the cell sits on, pointing in
        if (r == 1)         translate([cx(c), pd_edge, t / 2]) rotate([-90, 0, 0]) pd_blind_pin_hole(edge_depth, taper = false);
        else if (r == rows) translate([cx(c), rows * u - pd_edge, t / 2]) rotate([90, 0, 0]) pd_blind_pin_hole(edge_depth, taper = false);
        else if (c == 1)    translate([pd_edge, cy(r), t / 2]) rotate([0, 90, 0]) pd_blind_pin_hole(edge_depth, taper = false);
        else                translate([cols * u - pd_edge, cy(r), t / 2]) rotate([0, -90, 0]) pd_blind_pin_hole(edge_depth, taper = false);
    }
}

plate();
