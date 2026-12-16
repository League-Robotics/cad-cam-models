// Pi camera mount: an Arducam 12 MP Camera Module 3 (IMX708, ribbon cable) facing straight up on a
// 3 x 3 LEGO base. FIRST DRAFT 2026-12-15, not printed (Eric: 3 x 3 holes, one unit high, a cover on
// that, and weld posts: a standoff under the board so the ribbon can come out, and a thinner pin
// through each of its holes, melted down with a soldering iron).
//
// v2 (Eric, 2026-12-15): the lens over the middle hole; a margin without holes round the 3 x 3 is fine.
//
// v3 (2026-12-15): posts and pins from Eric's old mount (Tinkercad "Raspi Camera", fzU2dovMkVv, measured
// from his OBJ export): 20.9 x 12.55 apart, standoff 4, pin 2 x 3. Its standoffs were only 2 tall, with
// a notch in the cover for the ribbon; here they are 6 and the cover is whole.
//
// One print, flat on its underside, posts up, no supports. Nine pin holes, all up from below: the
// margin puts the sides off the LEGO grid, so they have none. The cover closes the top, so the holes
// are blind: 8 deep, which takes half a 2L pin, with the step for the pin's lip at the far end.
//
// The margin is 1.2 at the sides and 3.2 at the back, under the standoffs; none on the ribbon side.
// The whole board is inside the base's outline.
//
// Datum: x = y = 0 the middle hole and the lens, z = 0 the underside (the bed). The lens looks along
// +z; the ribbon leaves toward -y.
//
// part: "mount" | "print" (the same) | "assembly" with show = all | mount | board | lens | socket | ribbon | melted
include <lego.scad>

part = "assembly";
show = "all";

/* [Published: Raspberry Pi Camera Module 3 drawing, as in pi_camera_case.scad; Arducam says theirs has the same size and holes] */
board = [25, 23.862, 1.12];   // across, along the ribbon, thick
hole_d = 2.2;
hole_dx = 21;
lens_y = 9.462;               // from the board's ribbon edge
hole_y = [9.424, 21.862];     // the two rows, from the ribbon edge
socket = [19.6, 5.71, 2.75];  // the ribbon socket under the board, at its edge
body = [10.8, 3.5];           // the camera's square part: side, height
lens = [5.75, 7];             // its round part: diameter, height

/* [Eric's numbers; the posts are his old Tinkercad mount's] */
cells = 3;
post_dx = 20.9;               // the drawing's holes are 21 x 12.44
post_dy = 12.55;
post_d = 4;                   // standoff: wider than the board's hole
pin_d = 2;                    // in the 2.2 hole
pin_h = 3;                    // the weld pin above the standoff

/* [From lego.scad: Part Designer's printed fits] */
u = pd_unit;                  // 8
hole_deep = u;                // half a 2L pin

/* [Our picks] */
cover_t = 1.6;                // solid over the blind holes: 9.6 in all, one LEGO brick
post_h = 6;                   // standoff, the same as the Pi's weld posts (pi_frame.scad): 3.2 under the socket
side_margin = 1.2;            // past the 3 x 3 block, each side: the standoffs stand whole on it
back_margin = 3.2;            // past it at the back
corner_r = 2.5;               // the base's upright corners

$fn = 64;
eps = 0.01;

/* [Derived] */
half = cells * u / 2 - pd_edge;        // 11.8: the 3 x 3 block
base_x = half + side_margin;           // 13
base_y = [-half, half + back_margin];  // -11.8 to 15
top = hole_deep + cover_t;             // the cover's top
board_z = top + post_h;                // the board's underside
y0 = -lens_y;                          // the board's ribbon edge: the lens is over the middle hole
holes = [for (sx = [-1, 1], y = hole_y) [sx * hole_dx / 2, y0 + y]];          // the drawing's
posts = [for (sx = [-1, 1], sy = [-1, 1]) [sx * post_dx / 2, y0 + (hole_y[0] + hole_y[1]) / 2 + sy * post_dy / 2]]; // same centre
function c(i) = (i - (cells + 1) / 2) * u;

echo(base = [2 * base_x, base_y[1] - base_y[0], top], board_z = board_z, posts = posts, lens_at = y0 + lens_y,
     under_socket = post_h - socket[2], lens_top = board_z + board[2] + lens[1], pin_past_board = pin_h - board[2]);
assert(post_h - socket[2] >= 2, "no room for the ribbon under the socket");
assert(min([for (p = posts) min(base_x - abs(p[0]), base_y[1] - p[1])]) >= post_d / 2, "a standoff hangs over the base's edge");
assert(board[0] / 2 <= base_x && y0 >= base_y[0] && y0 + board[1] <= base_y[1], "the board is past the base");
assert(min([for (p = posts) p[1]]) - post_d / 2 >= y0 + socket[1] + 0.5, "a standoff hits the ribbon socket");
assert(post_d > hole_d + 1.5);
assert(max([for (i = [0 : 3]) norm(posts[i] - holes[i])]) <= (hole_d - pin_d) / 2, "the pins would not go through the drawing's holes");

module outline() offset(r = corner_r) translate([-base_x + corner_r, base_y[0] + corner_r])
    square([2 * (base_x - corner_r), base_y[1] - base_y[0] - 2 * corner_r]);

// up from the underside, blind: a printed pin hole whose top counterbore ends at hole_deep
module blind_below() intersection() {
    pd_pin_hole(hole_deep, taper = true);
    translate([0, 0, -2]) cylinder(d = 20, h = hole_deep + 2);
}

module mount() {
    difference() {
        linear_extrude(top) outline();
        for (x = [1 : cells], y = [1 : cells]) translate([c(x), c(y), 0]) blind_below();
    }
    for (p = posts) translate([p[0], p[1], top - eps]) cylinder(d = post_d, h = post_h + eps);   // standoffs
    for (p = posts) translate([p[0], p[1], board_z - 1]) {   // weld pins, chamfered at the tip
        cylinder(d = pin_d, h = 1 + pin_h - 0.4);
        translate([0, 0, 1 + pin_h - 0.4 - eps]) cylinder(d1 = pin_d, d2 = pin_d - 0.8, h = 0.4 + eps);
    }
}

// ---- the camera, for pictures ----
module board() difference() {
    translate([-board[0] / 2, y0, board_z]) cube(board);
    for (p = holes) translate([p[0], p[1], board_z - 1]) cylinder(d = hole_d, h = 4);
}
module lens() translate([0, y0 + lens_y, board_z + board[2]]) {
    translate([-body[0] / 2, -body[0] / 2, 0]) cube([body[0], body[0], body[1]]);
    cylinder(d = lens[0], h = lens[1]);
}
module socket() translate([-socket[0] / 2, y0, board_z - socket[2]]) cube(socket);
module ribbon() {                                       // 16 wide, out of the socket and down past the base
    z = board_z - 1.4;
    p = concat([[y0 + 3, z], [y0 - 3, z]], [for (a = [75 : -15 : 0]) [y0 - 3 - 5 * cos(a), z - 5 + 5 * sin(a)]], [[y0 - 8, 0]]);
    for (i = [0 : len(p) - 2]) hull() for (q = [p[i], p[i + 1]])
        translate([0, q[0], q[1]]) rotate([0, 90, 0]) cylinder(d = 0.3, h = 16, center = true, $fn = 8);
}
module melted() for (p = posts) translate([p[0], p[1], board_z + board[2]])   // about what the iron leaves
    intersection() { scale([1, 1, 0.5]) sphere(d = 3.8); translate([-5, -5, 0]) cube(10); }

module component(n) {
    if (n == "mount") color("#e8c547") mount();
    if (n == "board") color("#27456e") board();
    if (n == "lens") color("#3a3d42") lens();
    if (n == "socket") color("#f2f2ee") socket();
    if (n == "ribbon") color("#b79a5a") ribbon();
    if (n == "melted") color("#c8553d") melted();
}

if (part == "mount" || part == "print") mount();
else if (show == "all") for (n = ["mount", "board", "lens", "socket", "ribbon"]) component(n);
else component(show);
