---
title: Camera badge
summary: A snap-lid case, 41 mm square, for an ESP32 camera board, its speaker and a battery. Made to pin on a shirt.
group: electronics
weight: 20
status: draft
repo: camera-badge
facts:
  - [Holds, "Waveshare ESP32-S3-CAM-OV5640 (Rev 1.1), a 26 mm speaker, a 500 mAh battery"]
  - [Depth, "23 mm, 26.9 with the lens ring"]
  - [Prints, "3: case, lid, lens ring; no supports"]
hardware:
  - Waveshare ESP32-S3-CAM-OV5640 board, Rev 1.1
  - 26 × 26 mm speaker, about 4.3 mm thick
  - "500 mAh LiPo, 30 × 36 × 5 or smaller: a protected 503035 cell or Adafruit 1578"
  - 32 mm bar pin
  - Thin foam tape, double-sided tape and a drop of glue
model:
  iso: [-1.0, -1.4, 1.2]
  axes:
    - [x, "across; BOOT at −x, PWR at +x"]
    - [y, "up when worn; USB, I2C and UART at −y, the microSD slot at +y"]
    - [z, "back to front; 0 is the back face, the camera looks along +z"]
  pieces:
    - {id: lid, label: Snap lid, note: "BOOT and PWR tongues, mic and LED holes; four posts hold the board down", color: "#f29a00", move: 1, scad: design/camera_badge.scad, set: {part: lid}}
    - {id: ring, label: Lens ring, note: "Pushes into the lid from inside; reprint only this if the camera height is off", color: "#4a7fd0", move: 1, scad: design/camera_badge.scad, set: {part: ring}}
    - {id: body, label: Case, note: "Openings for USB-C, I2C, UART and microSD; battery shelves; sound slots", color: "#e8c547", move: -1, scad: design/camera_badge.scad, set: {part: body}}
    - {id: board, label: Camera board, note: "Waveshare ESP32-S3-CAM-OV5640, 37 × 37 mm", group: Not printed, bought: true, color: "#1c3d2c", stl: out/viewer_stl/pcb.stl}
    - {id: camera, label: Camera module, note: Stand-in, group: Not printed, bought: true, color: "#232527", scad: design/camera_badge.scad, set: {part: camera}}
    - {id: battery, label: "Battery, 500 mAh", note: "Stand-in, 30 × 36 × 5", group: Not printed, bought: true, color: "#c9a227", scad: design/camera_badge.scad, set: {part: battery}}
    - {id: speaker, label: Speaker, note: "26 × 26 × 4.3, taped to the floor", group: Not printed, bought: true, color: "#2f3133", move: -1, scad: design/camera_badge.scad, set: {part: speaker}}
    - {id: barpin, label: Bar pin, note: 32 mm, glued on the back, group: Not printed, bought: true, color: "#7f868d", move: -1, scad: design/camera_badge.scad, set: {part: barpin}}
downloads:
  - {name: camera_badge_case, set_name: Badge, title: Case, note: Print 1; on its back, stl: out/body_print.stl, color: "#e8c547"}
  - {name: camera_badge_lid, set_name: Badge, title: Snap lid, note: Print 1; on its front face, stl: out/lid_print.stl, color: "#f29a00"}
  - {name: camera_badge_ring, set_name: Badge, title: Lens ring, note: Print 1; on its front face, stl: out/ring_print.stl, color: "#4a7fd0"}
---

## How it works

The case is a stack. The speaker is taped to the floor. The battery lies on two shelves over it. The camera board goes in on top, its sockets facing down, and a snap lid closes the front.

Four posts under the lid hold the board's corners down. Two tongues in the lid press the board's BOOT and PWR buttons. The camera looks out through a separate lens ring that pushes into the lid. If the camera sits higher or lower than the model says, you only reprint the ring.

The USB-C, I2C and UART sockets and the microSD slot all have openings in the case wall. Sound gets out through slots in both sides and a grille in the floor.

This is a first draft. One set has been printed but not yet tried with the board. Only the speaker, the camera's height and the speaker plug were measured. The rest comes from Waveshare's drawings and photo, and the room for the wires to bend behind the plugs is a guess.

## Printing

Every file is already turned the way it should print. None of them need supports.

- **Case** prints on its back.
- **Lid** and **lens ring** print on their front faces.

The first set was PLA at 0.20 mm layers.

## Putting it together

1. Tape the speaker to the floor, between the two shelves.
2. Lay the battery on the shelves with its wires toward the BAT socket's side. Put a strip of thin foam tape over it at the USB end.
3. Plug in the speaker and the battery, tuck the wires into the channel on that side, and lower the board in, sockets down.
4. Press the lens ring into the lid from inside, with a drop of glue, then snap the lid on. To open it, pry at the notch in either side.
5. Glue the bar pin high on the back, above the grille.

Check the battery plug's + and − against the board's markings before you plug it in, because sellers don't agree on polarity. Use a Rev 1.1 board: earlier boards charge at 1 A, which is too much for a 500 mAh cell.
