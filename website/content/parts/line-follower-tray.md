---
title: Line follower tray
summary: A one-unit-high LEGO tray that the HiWonder 8-channel line follower snaps into.
group: cameras
weight: 40
status: draft
source: https://github.com/League-Robotics/cad-cam-models/blob/main/scad/hwline_case.scad
facts:
  - [Holds, HiWonder 8-channel line follower]
  - [Prints, "1, underside down, no supports"]
  - [Height, One LEGO unit]
  - [Mounts with, "7 LEGO Technic pin holes"]
hardware:
  - LEGO pins to attach it
model:
  iso: [-1.0, -1.4, 1.1]
  axes:
    - [x, "across; the button at +x, the sockets at −x"]
    - [y, "forward; 0 the board's front edge, the LEGO bar at −y"]
    - [z, "up; 0 the tray's underside, the LEDs face up"]
  pieces:
    - {id: tray, label: Tray, note: "7-hole LEGO bar, two fixed lips, two clips between the LEDs, a window for each sensor", color: "#e8c547", move: -1, scad: scad/hwline_case.scad, set: {part: assembly, show: case}}
    - {id: pcb, label: Line follower board, note: Our model of the board, from measurements and photos, group: Not printed, bought: true, move: 1, color: "#27456e", scad: scad/hwline_case.scad, set: {part: assembly, show: pcb}}
    - {id: sensors, label: Sensors, note: "Eight, looking down 1.7 mm below the tray", group: Not printed, bought: true, move: 1, color: "#3b3e41", scad: scad/hwline_case.scad, set: {part: assembly, show: sensors}}
    - {id: sockets, label: Sockets, note: Open backward beside the tab, group: Not printed, bought: true, move: 1, color: "#f2f2ee", scad: scad/hwline_case.scad, set: {part: assembly, show: sockets}}
    - {id: leds, label: LEDs, note: Along the front edge and by the button, group: Not printed, bought: true, move: 1, color: "#e74c3c", scad: scad/hwline_case.scad, set: {part: assembly, show: leds}}
    - {id: button, label: Button, group: Not printed, bought: true, move: 1, color: "#d8cfae", scad: scad/hwline_case.scad, set: {part: assembly, show: button}}
    - {id: top, label: Socket pins and chips, group: Not printed, bought: true, move: 1, color: "#b9bec4", scad: scad/hwline_case.scad, set: {part: assembly, show: top}}
downloads:
  - {name: line_follower_tray, title: Tray, note: Print 1, stl: grippers/hwline_case/hwline_case.stl, color: "#e8c547"}
---

This is a first draft. It hasn't been printed and tried on the board yet.

## How it works

The board drops in from above with its LEDs up, and its sensors look down through windows in the floor, 1.7 mm below the tray. The two back corners of its tab go under two fixed lips. Then the front edge presses down past two clips on the front wall. The clips stand in the two places along the front edge where there is no LED, so all the LEDs stay in view.

The front wall is cut free of the floor on each side of a clip, so it can bend out as the board goes in and spring back over it.

Behind the tab is a bar of seven LEGO pin holes. They alternate up-and-down and front-to-back, and the centre one is front-to-back. The tray is meant to go on the front of a robot.

## Printing

Print one, underside down, the way the file is turned. It needs no supports.

## Putting it together

1. Tilt the board up at the front and slide the back corners of its tab under the two lips.
2. Press the front edge down until it snaps past the two clips.
3. Pin the tray to the front of your robot through the bar.
