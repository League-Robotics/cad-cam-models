---
title: Carvera camera bracket
summary: A printed copy of the aluminium angle on the Makera Carvera's head, with a square cap a camera screws under. A sleeve for a 9 mm line laser glues on if you want one.
group: machines
weight: 10
repo: carvera
source: https://github.com/Busboombot/carvera-scan/tree/main/design/camera-bracket
facts:
  - [Fits, "The Carvera head, on the angle's three 6-32 screws"]
  - [Camera screw, "1/4-20, up through the cap"]
  - [Prints, "1 bracket, plus a laser sleeve if you want it"]
hardware:
  - The three 6-32 screws from the aluminium angle it replaces
  - A 1/4-20 screw for the camera
  - "For the laser version: a 9 mm line laser, an M3 heat-set insert, an M3 set screw and glue"
model:
  iso: [-1.0, -1.55, 0.9]
  axes:
    - [x, "across the front of the head; the two-hole leg is at x = 0"]
    - [y, "toward the back; the one-hole leg faces you at y = 0"]
    - [z, "up; 0 is the underside of the cap"]
  pieces:
    - {id: bracket, label: Bracket, note: "The angle cut to 56 mm, with the 1 × 1 in cap on its lower end", color: "#e8c547", scad: design/camera-bracket/camera_bracket.scad, set: {part: bracket}}
    - {id: sleeve, label: Laser sleeve, note: Glued up the outside corner, group: Laser version, color: "#f29a00", move: -1, scad: design/camera-bracket/camera_bracket.scad, set: {part: sleeve}}
    - {id: laser, label: 9 mm line laser, note: A stand-in, group: Not printed, bought: true, move: -1, color: "#3b3e41", scad: design/camera-bracket/camera_bracket.scad, set: {part: laser_assembly, show: laser}}
downloads:
  - {name: camera_bracket, title: Bracket, set_name: Bracket, note: Print 1, scad: design/camera-bracket/camera_bracket.scad, set: {part: print}, color: "#e8c547"}
  - {name: laser_sleeve, title: Laser sleeve, set_name: Laser version, note: "Print 1, standing on its end, with a brim", scad: design/camera-bracket/camera_bracket.scad, set: {part: sleeve_print}, color: "#f29a00"}
---

## How it works

The Carvera's head has a short aluminium angle on it, held by three 6-32 screws into threaded inserts. This bracket is a printed copy of that angle, cut to 56 mm, with a 1 × 1 in square cap on its lower end. A camera hangs under the cap on a 1/4-20 screw that goes down through the cap from inside the L.

The inserts stand a little proud of the head, so the bracket's inside faces have round pockets that clear them. The wall is the same thickness as the aluminium, so the screws you took out are still the right length.

The laser version adds a sleeve for a 9 mm line laser up the outside corner. It is a separate print, glued on. The laser points down, flush with the cap, and an M3 set screw from the front holds it at the angle you turn it to. All three 6-32 screws can still be reached with the sleeve on.

## Printing

The files are already turned the way they print.

- **Bracket:** on the outside face of its two-hole leg. The pockets then open upward and need no supports.
- **Laser sleeve:** standing on its lower end. It is tall and small on the bed, so give it a 5 mm brim.

The first bracket's pockets were too tight, so they were made bigger. The bracket in this file is the one with the bigger pockets.

## Putting it together

1. Take the aluminium angle off the head and screw the bracket on in its place, with the same three screws.
2. Screw the camera on under the cap with a 1/4-20 screw.

For the laser version:

1. Melt the M3 insert into the hole in the front of the sleeve.
2. Stand the bracket and the sleeve on a flat table, so the sleeve's end is flush with the cap's underside, and glue the sleeve into the bracket's outside corner.
3. Push the laser up into the sleeve from below, turn it until the line is where you want it, and tighten the set screw.
