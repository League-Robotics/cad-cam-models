---
title: Caster drop plate
summary: A five-hole LEGO beam with its middle three holes 3.5 mm lower, to set a caster at the right height.
group: frames
weight: 50
source: https://github.com/League-Robotics/cad-cam-models/blob/main/scad/caster_drop_plate.scad
facts:
  - [Holes, "5 in a row; the middle 3 are 3.5 mm lower"]
  - [Prints, "1, flat on a hole face"]
  - [Mounts with, LEGO Technic pins]
hardware:
  - LEGO pins to attach it
model:
  iso: [-0.6, -1.6, 0.7]
  axes:
    - [x, "along the beam"]
    - [y, "through the holes"]
    - [z, "up; 0 is the bottom of the middle section"]
  pieces:
    - {id: plate, label: Drop plate, note: "One hole, down 3.5 mm, three holes, back up, one hole", color: "#e8c547", scad: scad/caster_drop_plate.scad, set: {part: plate}}
downloads:
  - {name: caster_drop_plate, title: Drop plate, set_name: Plate, note: Print 1, scad: scad/caster_drop_plate.scad, set: {part: print, $fn: 64}, color: "#e8c547"}
  - {name: caster_drop_plate_x4, title: Four drop plates, set_name: Plate, note: Four on one bed, stl: grippers/caster_drop_plate/caster_drop_plate_x4.stl, color: "#e8c547"}
---

## How it works

It is a LEGO beam five holes long. The two end holes are where a normal beam's would be. The middle three sit 3.5 mm lower. Pin the ends to the robot and the caster to the middle holes, and the caster sits 3.5 mm lower than it would on a straight beam.

We made it for the caster at the front of a robot on 86 mm wheels.

## Printing

Print it flat on one of its hole faces, the way the file is turned. The four-plate file has four of them on one bed.

## Putting it together

1. Pin the two end holes to the robot.
2. Pin the caster to the three lower holes.
