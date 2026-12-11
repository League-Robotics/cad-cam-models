---
title: Carvera laser and endoscope mount
summary: Holds a line laser and a small USB endoscope side by side on the Carvera head, both pointing down.
group: machines
weight: 30
repo: carvera
source: https://github.com/Busboombot/carvera-scan/blob/main/design/laser-mount/laser_scope_mount.scad
facts:
  - [Holds, "A 9 mm line laser and a 7.16 mm USB endoscope, 45 mm apart"]
  - [Fits, "The Carvera head, on the angle's three 6-32 screws"]
  - [Prints, "3: bracket, laser sleeve, endoscope mount"]
hardware:
  - A 9 mm line laser
  - A USB endoscope, 7.16 mm across
  - Two M3 heat-set inserts and two M3 set screws
  - The three 6-32 screws from the aluminium angle on the head
  - Glue
model:
  axes:
    - [x, "across the front of the head; the endoscope is 45 mm to the right of the laser"]
    - [y, "toward the back; the bracket's front leg is at y = 0"]
    - [z, "up; 0 is the bottom of all three parts"]
  pieces:
    - {id: bracket, label: Bracket, note: "Screws to the head; the arm holds the endoscope mount", color: "#e8c547", scad: design/laser-mount/laser_scope_mount.scad, set: {part: assembly, show: bracket}}
    - {id: sleeve, label: Laser sleeve, note: Glued up the bracket's outside corner, color: "#f29a00", move: -1, scad: design/laser-mount/laser_scope_mount.scad, set: {part: assembly, show: sleeve}}
    - {id: scope_mount, label: Endoscope mount, note: Two pins into the arm, then glued, color: "#4a7fd0", move: 1, scad: design/laser-mount/laser_scope_mount.scad, set: {part: assembly, show: scope_mount}}
    - {id: laser, label: Line laser, note: A stand-in, group: Not printed, bought: true, color: "#3b3e41", scad: design/laser-mount/laser_scope_mount.scad, set: {part: assembly, show: laser}}
    - {id: endoscope, label: Endoscope, note: A stand-in, group: Not printed, bought: true, color: "#232527", scad: design/laser-mount/laser_scope_mount.scad, set: {part: assembly, show: endoscope}}
downloads:
  - {name: scope_bracket, title: Bracket, set_name: Mount, note: Print 1, scad: design/laser-mount/laser_scope_mount.scad, set: {part: bracket_print}, color: "#e8c547"}
  - {name: laser_sleeve, title: Laser sleeve, set_name: Mount, note: "Print 1, standing on its end", scad: design/laser-mount/laser_scope_mount.scad, set: {part: sleeve_print}, color: "#f29a00"}
  - {name: scope_mount, title: Endoscope mount, set_name: Mount, note: "Print 1, standing on its end", scad: design/laser-mount/laser_scope_mount.scad, set: {part: scope_print}, color: "#4a7fd0"}
---

## How it works

This starts from the [Carvera camera bracket](/carvera-camera-bracket/) with its laser sleeve: a printed copy of the aluminium angle on the head, with a 9 mm line laser up its outside corner. The bracket here also has an arm out to the right, and a third print, the endoscope mount, pins onto it. That puts a USB endoscope 45 mm to the right of the laser, pointing down beside it.

The endoscope mount is a tube with an M3 set screw, like the laser sleeve, and two pins that go into two holes in the arm. Its bottom is flush with the bracket's and the sleeve's. The cables come out of the tops of the tubes.

The endoscope's size was given as "1.716 mm", which would be very thin for a USB endoscope, so the tube is made for one 7.16 mm across. Check yours before you print. The parts have been printed; the notes don't yet say how they fit on the machine.

## Printing

The files are already turned the way they print, and none needs supports.

- **Bracket:** on the outside face of its two-hole leg, with the arm standing up and its holes opening upward.
- **Laser sleeve** and **endoscope mount:** standing on their bottoms. They were printed together with a 5 mm brim.

## Putting it together

1. Melt an M3 insert into the hole in the front of the sleeve and another into the endoscope mount.
2. Stand all three parts on a flat table, bottoms down, with the endoscope mount's pins in the arm's holes. Glue the sleeve into the bracket's outside corner and the endoscope mount to the arm.
3. Take the aluminium angle off the head and screw the bracket on in its place, with the same three screws.
4. Push the laser and the endoscope up into their tubes from below and tighten the set screws.
