// Gripper: the two-plate robot with the 9 g servo gripper on its front
// (photos ref/nezha_parts/20261211-103703..103724, the yellow robot with red
// wheels and the orange ring jaws; FIRST DRAFT 2026-12-11).
//
// The front of the robot is gripper/two_plate.scad's design, imported as its
// exported pieces (robots/build.py writes them to robots/src/two_plate/ with
// that file's settings, below): the block between the plates' front rows,
// the servo frame pinned to it, the arms with the swappable jaws, the caster
// post and caster, the reflectance sensor standing on the bottom plate with
// its cans in the "cans" plate's pockets, and both plates. Round it, from
// robots/lib.scad: the motors (their output ends forward, the axle at row 7,
// where two_plate.scad puts them), the wheels, and the brick across the back
// of the top plate with its J sockets facing forward and the micro:bit end
// to the right.
//
// Robot coordinates: robots/lib.scad (the same as two_plate.scad's). show:
// "all" or one component.

include <lib.scad>

show = "all";
function shown(c) = show == "all" || show == c;

/* [two_plate.scad, as exported] */
// ext = "can", stance = "level", sensor_mount = "top" (build.py passes these)
TWO_PLATE = ["bottom_plate", "top_plate", "block", "frame", "servo", "spline_arm", "idler_arm", "left_ext",
             "right_ext", "axle", "post", "caster", "pins", "pcb", "brackets", "back_parts", "sensors"];
module two_plate(c) import(str("src/two_plate/", c, ".stl"));

/* [Layout] */
axle_row = 7;
socket_fwd = false;                 // the output ends forward: the boxes run back from the axle
brick_at = [0, 116];                // across the back: its bottom holes on rows 13..17
brick_turn = 180;                   // J sockets forward, micro:bit end to the right

axle_y = row_y(axle_row);

for (c = TWO_PLATE) if (shown(c)) two_plate(c);
for (c = ["body", "output", "socket"]) if (shown(str("motor_", c))) motors(axle_y, socket_fwd, [c]);
for (c = ["hub", "rim", "tyre", "pins"]) if (shown(str("wheel_", c))) wheels(axle_y, [c]);
for (b = BRICK) if (shown(str("brick_", b[0]))) at_brick(brick_at, brick_turn) brick([b[0]]);

echo(str("gripper: axle y ", axle_y, ", floor z ", floor_z));
