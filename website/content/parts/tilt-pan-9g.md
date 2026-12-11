---
title: Servo tilt-pan head
summary: A tilt table and a pan head for a small camera, each driven by a 9 g servo.
group: cameras
weight: 20
source: https://github.com/League-Robotics/cad-cam-models/tree/main/tilt9g
facts:
  - [Tilts, "From 20° past flat one way to 140° the other"]
  - [Prints, "6: a frame, two gear arms, a table, a pan frame, a spline plate"]
  - [Camera mounts on, "4 × 5 LEGO pin holes, on the top and on one side"]
hardware:
  - 2 9 g micro servos, with their tab screws and a short horn screw
  - 1 LEGO axle, 3 studs long
  - 8 LEGO friction pins, 2 studs long
model:
  axes:
    - [x, "along the tilt axis"]
    - [y, "across"]
    - [z, "up; the frame stands on its LEGO wall"]
  pieces:
    - {id: frame, label: Frame, note: "The 9 g gripper's frame with three more LEGO layers under the servo", color: "#e8c547", move: -1, scad: tilt9g/tilt9g.scad, set: {part: world, theta: -90, show: frame}}
    - {id: spline_arm, label: Driven arm, note: Presses onto the tilt servo's spline, group: Tilt, color: "#f29a00", scad: tilt9g/tilt9g.scad, set: {part: world, theta: -90, show: spline}}
    - {id: bottom_arm, label: Bottom arm, note: "The gripper's idler arm turned over; turns on the LEGO axle", group: Tilt, color: "#4a7fd0", scad: tilt9g/tilt9g.scad, set: {part: world, theta: -90, show: bottom}}
    - {id: table, label: Table, note: "3 × 7 pin holes, pinned across both arms", group: Tilt, color: "#3cb371", move: 1, scad: tilt9g/tilt9g.scad, set: {part: world, theta: -90, show: table}}
    - {id: spline_plate, label: Spline plate, note: Pins to the middle of the table; the pan servo's spline presses in, group: Pan, color: "#f29a00", move: 1, scad: tilt9g/tilt9g.scad, set: {part: world, theta: -90, show: pan_plate}}
    - {id: pan_frame, label: Pan frame, note: Holds the pan servo upside down; the camera pins to its top or side, group: Pan, color: "#e2dccf", move: 1, scad: tilt9g/tilt9g.scad, set: {part: world, theta: -90, show: pan_frame}}
    - {id: servo, label: Tilt servo, group: Not printed, bought: true, color: "#3b3e41", scad: tilt9g/tilt9g.scad, set: {part: world, theta: -90, show: servo}}
    - {id: pan_servo, label: Pan servo, group: Not printed, bought: true, move: 1, color: "#3b3e41", scad: tilt9g/tilt9g.scad, set: {part: world, theta: -90, show: pan_servo}}
downloads:
  - {name: frame, title: Frame, set_name: Tilt, note: Print 1, stl: tilt9g/frame.stl, color: "#e8c547"}
  - {name: spline_arm, title: Driven arm, set_name: Tilt, note: "Print 1; the same as the 9 g gripper's", stl: gripper/stl/arms/9g_spline_arm.stl, color: "#f29a00"}
  - {name: right_arm, title: Bottom arm, set_name: Tilt, note: "Print 1; the 9 g gripper's idler arm", stl: gripper/stl/arms/idler_arm.stl, color: "#4a7fd0"}
  - {name: table, title: Table, set_name: Tilt, note: Print 1, stl: tilt9g/table.stl, color: "#3cb371"}
  - {name: pan_frame, title: Pan frame, set_name: Pan, note: Print 1, stl: tilt9g/pan_frame.stl, color: "#e2dccf"}
  - {name: spline_plate, title: Spline plate, set_name: Pan, note: Print 1, stl: tilt9g/spline_plate.stl, color: "#f29a00"}
---

## How it works

The tilt half is the [geared gripper](/gripper/)'s 9 g servo frame with three more LEGO layers under the servo: a plate, a layer for a second arm, and another plate. Leave out the gripper's idler arm and the driven arm can fold flat over the servo. A second arm, turned over, turns on a LEGO axle in the new layer, on the same line as the servo's shaft. The table pins across both arms, so it is held on both sides of the servo and tilts about the shaft. The frame still works as a gripper frame.

The pan half pins onto the middle 3 × 3 holes of the table. The pan servo hangs upside down in the pan frame, and its spline presses into the spline plate on the table. When the servo turns, it turns its own body, the frame and the camera. The pan frame is an L with a 4 × 5 grid of pin holes on its top and another down one side, so the camera can pin on either.

Tilt comes first, then pan.

## Printing

Every file is already turned the way it should print, so don't rotate it. Print one of each. The driven arm and the bottom arm are the same prints as the 9 g gripper's driven and idler arms.

## Putting it together

1. Push the driven arm into the frame from the side, as for the gripper.
2. Slide the tilt servo in from the front under the arm, lift it onto the spline, and screw up through its tabs. The holes in the two bottom plates let the screwdriver through.
3. Slide the bottom arm in, turned over, and push the 3-stud axle up through the bottom plate, the arm and the plate above it.
4. Pin the table across the two arms with four 2-stud pins.
5. Drop the pan servo into the pan frame with its wire out of the open side, and screw down through its tabs.
6. Press the spline plate onto the pan servo's spline and screw the short horn screw down through the plate into the spline.
7. Pin the spline plate to the middle of the table with four 2-stud pins.

The frame's LEGO wall has Technic pin holes, so the head mounts onto a LEGO-compatible robot.
