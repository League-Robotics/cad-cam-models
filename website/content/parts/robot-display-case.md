---
title: Robot display case
summary: A case with LEGO pin holes for a 1.69 inch Waveshare touch display, with a socket for the robot cable.
group: electronics
weight: 10
status: draft
repo: watch-display
facts:
  - [Holds, "Waveshare ESP32-S3-Touch-LCD-1.69, with its connector board"]
  - [Prints, "2: body, snap-on bezel; no supports"]
  - [Mounts with, "LEGO Technic pins: 20 holes underneath, 8 in the sides"]
hardware:
  - Waveshare ESP32-S3-Touch-LCD-1.69 display board
  - "The display tail: a small milled board with an Amphenol 73306-111LF 4P4C jack, soldered to the display's edge pads"
  - LEGO Technic pins to mount it
model:
  iso: [-1.0, -1.4, 1.1]
  axes:
    - [x, "across the display; the side buttons at +x, USB-C at −x"]
    - [y, "along the display; the connector end at −y"]
    - [z, "out of the screen"]
  pieces:
    - {id: bezel, label: Bezel, note: "Window over the glass; snaps over the body", color: "#f29a00", move: 1, stl: design/viewer/stl/bezel.stl}
    - {id: body, label: Body, note: "LEGO pin holes under and in the sides; the extension holds the connector board and jack", color: "#e8c547", move: -1, stl: design/viewer/stl/body.stl}
    - {id: glass, label: Display glass, group: Not printed, bought: true, color: "#232527", stl: design/viewer/stl/board_glass.stl}
    - {id: pcb, label: Display board, group: Not printed, bought: true, color: "#1c3d2c", stl: design/viewer/stl/board_pcb.stl}
    - {id: tail, label: Connector board, note: Milled, group: Not printed, bought: true, color: "#c8743a", stl: design/viewer/stl/tail_fr4.stl}
    - {id: jack, label: 4P4C jack, note: Amphenol 73306-111LF, group: Not printed, bought: true, color: "#efe6cf", stl: design/viewer/stl/jack_body.stl}
downloads:
  - {name: display_body, title: Body, set_name: Case, note: Print 1; LEGO face down, stl: out/body_print.stl, color: "#e8c547"}
  - {name: display_bezel, title: Bezel, set_name: Case, note: Print 1; face down, stl: out/bezel_print.stl, color: "#f29a00"}
---

## How it works

This case turns a small Waveshare touch display into a screen for a LEGO robot. The robot talks to the display over a serial cable, through a 4P4C jack on a small connector board soldered to the display's edge pads.

The body is one piece. Its back is a LEGO plate with Technic pin holes, so it pins straight onto a robot. The display goes in from the front, parts side first, until the glass rests on a ledge. The connector board passes down through a gap into an extension at one end of the body, and the jack sits in a deeper well there, with the plug opening in the end wall.

The bezel goes over the glass and snaps on. Bumps inside its skirt drop into grooves on the outside of the body. The USB-C port and the three side buttons have openings in the wall.

This is a draft. The sizes all come from Waveshare's 3D model of the board, not from measuring one. An earlier design was printed and couldn't be put together, because the glass is wider than the space under its ledge. This second design passes the fit checks in the model, but hasn't been printed yet.

## Printing

Both files are already turned the way they should print, and neither needs supports. The body prints with its LEGO face down and the open front up. The bezel prints face down, with the skirt up.

## Putting it together

1. Solder the connector board to the display's edge pads.
2. Lower the display into the body from the front, parts first, with the jack going into its well. Stop when the glass rests on the ledge.
3. Snap the bezel on over the glass. To take it off, lever it at the notch in the end.
4. Pin the case onto the robot with LEGO Technic pins.

If the bezel is too loose or won't go on, the snap bumps are the thing to change after the first print.
