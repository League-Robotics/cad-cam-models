---
title: Raspberry Pi frame
summary: An open LEGO frame around a Raspberry Pi 4, with pin holes on every face and windows for the ports.
group: frames
weight: 10
status: draft
source: https://github.com/League-Robotics/cad-cam-models/blob/main/scad/pi_frame.scad
facts:
  - [Fits, Raspberry Pi 4]
  - [Size, "11 × 11 LEGO units, 5 high"]
  - [Prints, "5: a base, two side windows, two top bars"]
  - [Mounts with, LEGO Technic pins]
hardware:
  - 8 LEGO friction pins, 2 studs long
model:
  iso: [-1.0, -1.45, 0.95]
  axes:
    - [x, "along the Pi; its USB and Ethernet end at +x"]
    - [y, "across the Pi; its power and HDMI edge at −y"]
    - [z, "up; 0 is the underside of the frame"]
  ends: [SD card end, USB end]
  pieces:
    - {id: base, label: Base, note: "Two end bars, two deck bars and the four posts the Pi sits on", color: "#3cb371", move: -1, scad: scad/pi_frame.scad, set: {part: base}}
    - {id: window_a, label: Side window, note: "Two rails and two posts", color: "#f29a00", scad: scad/pi_frame.scad, set: {part: window_a}}
    - {id: window_b, label: Other side window, note: The same print turned round, color: "#4a7fd0", scad: scad/pi_frame.scad, set: {part: window_b}}
    - {id: top_bars, label: Top bars, note: Two of the same print, color: "#e8c547", move: 1, scad: scad/pi_frame.scad, set: {part: top_bars}}
    - {id: pins, label: LEGO pins, note: "8, 2 studs long", group: Not printed, bought: true, color: "#3b3e41", scad: scad/pi_frame.scad, set: {part: pins}}
    - {id: pi, label: Raspberry Pi 4, note: "A rough stand-in, from the published drawing", group: Not printed, bought: true, color: "#2f7d46", scad: scad/pi_frame.scad, set: {part: pi}}
downloads:
  - {name: base, title: Base, set_name: Frame, note: Print 1, stl: grippers/pi_frame/base.stl, color: "#3cb371"}
  - {name: window, title: Side window, set_name: Frame, note: Print 2, stl: grippers/pi_frame/window.stl, color: "#f29a00"}
  - {name: top_bar, title: Top bar, set_name: Frame, note: Print 2, stl: grippers/pi_frame/top_bar.stl, color: "#e8c547"}
  - {name: plate, title: All five pieces, set_name: One bed, note: "The base, both windows and both top bars on one bed, 114 × 164 mm", stl: grippers/pi_frame/plate.stl, color: "#3cb371"}
---

## How it works

The frame is the edges of a box around the Pi, with LEGO pin holes on every face, so you can attach it to a robot from any side. It has the same 11 × 11 footprint as our [Nezha brick cage](/nezha-brick-cage/).

The Pi lies flat in the middle on four posts. Each post is a 6 mm support with a thin pin on top that goes through one of the Pi's mounting holes. You melt the top of the pin down over the board to hold it. We copied the posts from a Yahboom mount that fits a Pi.

The board sits high enough that its ports line up with the open sides. USB and Ethernet come out of one end, power and HDMI out of a side window, and the SD card out of the other end.

This is a first draft. Check the fit on your own Pi before you build on it.

## Printing

Every file is already turned the way it should print. The base prints on its bottom, the windows on their outer faces and the top bars on their tops. Print one base, two windows and two top bars, or the file with all five on one bed.

## Putting it together

1. Set the Pi on the base's four posts, with the pins through its mounting holes.
2. Melt the top of each pin down over the board. This is permanent.
3. Push pins into both ends of the base's two end bars and the two top bars.
4. Slide each side window on from its side, onto those pins.
