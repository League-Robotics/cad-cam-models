// The 9 g frame pinned flush onto the front edge of a 19 x 11 plate by the
// horizontal holes in its floor's back edge (2026-12-11), for the 3D viewer
// view/frame_9g.html (tools/make_views.sh frame9g). The frame is the print
// itself (stl/frames/9g_frame.stl), turned back from the bed.
// Robot coordinates (two_plate.scad): X across, Y back from the plate's front
// edge, Z up; the jaws and the plate's centre line on x = 0.
include <two_plate.scad>
part = "mount";
show = "frame";                 // "frame", "plate", "pins", "new_holes", "clash"
plate_rows = 5;                 // the plate's front rows shown
new_x = [for (z = back_edge_z) frame_x - z];
hole_z = (floor_z0 + floor_z1) / 2;
echo(new_holes_x = new_x, columns_x = grid_x, hole_z = hole_z, plate_holes_x = edge_x);

module printed_frame() rotate([90, 0, 0]) translate([0, 0, -back_y]) import("stl/frames/9g_frame.stl");
module plate_front() translate([0, 0, hole_z - lego_plate_t / 2]) intersection() {
    robot_plate("none");
    translate([-60, -1, -1]) cube([120, plate_rows * u + 1, 12]);
}
module mount_pins() for (x = new_x) translate([x, back_y, hole_z]) pin_2l();

// turned half round, so the viewer opens on the mounting edge
rotate([0, 0, 180]) {
    if (show == "frame") printed_frame();
    else if (show == "plate") plate_front();
    else if (show == "pins") mount_pins();
    else if (show == "new_holes") for (x = new_x) translate([x, back_y + 0.05, hole_z]) rotate([-90, 0, 0])
        difference() { cylinder(d = 7.4, h = 0.4, $fn = 48); translate([0, 0, -1]) cylinder(d = 6.4, h = 3, $fn = 48); }
    else if (show == "clash") intersection() { printed_frame(); plate_front(); }
}
