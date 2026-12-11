---
title: Camera tilt table
summary: A small hinged stand that clicks to the angle you set by hand. One shape, printed twice and snapped together.
group: cameras
weight: 10
size: 39.6 × 39.6 × 39.6
source: https://github.com/League-Robotics/cad-cam-models/blob/main/scad/tilt_table.scad
facts:
  - [Tilts, "63° either way, clicking every 15°"]
  - [Prints, "2 of the same plate"]
  - [Mounts with, LEGO Technic pins]
hardware:
  - LEGO pins to attach it
model:
  iso: [-1.0, -1.55, 0.8]
  axes:
    - [x, "along the hinge"]
    - [y, "across the hinge"]
    - [z, "up; 0 is the underside of the bottom plate"]
  pieces:
    - {id: bottom, label: Bottom plate, note: Pins to the robot, color: "#e8c547", move: -1, scad: scad/tilt_table.scad, set: {part: bottom}}
    - {id: top, label: Top plate, note: "The same print, turned over; carries the camera", color: "#f29a00", move: 1, scad: scad/tilt_table.scad, set: {part: top, theta: 30}}
downloads:
  - {name: tilt_table_plate, title: Plate, set_name: Clicks every 15°, note: Print 2, stl: grippers/tilt_table/plate.stl, color: "#e8c547"}
  - {name: tilt_table_plate_x2, title: Both plates together, set_name: Clicks every 15°, note: Print 1 instead of the single plate, stl: grippers/tilt_table/plate_x2.stl, color: "#e8c547"}
  - {name: tilt_table_plate_smooth, title: Smooth plate, set_name: No clicks, note: Print 2; held by friction at any angle, stl: grippers/tilt_table/plate_smooth.stl, color: "#f29a00"}
---

## How it works

Each plate has a fork on one hinge edge and a tongue on the other. Turn the second plate over and its tongue lands in the first plate's fork, and the first plate's tongue in its fork. Round buttons on the tongues snap into holes in the forks, and those are the pivot.

Small teeth around the pivot hold the angle. They click into place every 15°, and flat is one of the clicks. If you would rather set any angle, print the smooth plate, which has no teeth.

We made it for small camera boards like the Raspberry Pi and Arduino ones.

## Printing

Print two plates, flat side down, the way the file is turned. Use the file with both plates if they fit on your bed together.

## Putting it together

1. Turn one plate over and set it on the other, with each tongue above a fork.
2. Push them together until the buttons snap into the holes. You can see the buttons through the holes when they are in.
3. Tilt it by hand.

The outer faces are 5 × 5 grids of LEGO Technic pin holes. When the table is flat it is a block 5 units on every side, so it lines up with the LEGO parts around it. The middle three columns of holes go all the way through. The two outer columns are 8 mm deep, which is half of a 2-stud pin.
