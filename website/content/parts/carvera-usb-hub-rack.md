---
title: Carvera USB hub rack
summary: Hangs a Waveshare USB hub on the back of the Carvera's power supply, behind the back panel.
group: machines
weight: 60
repo: carvera
source: https://github.com/Busboombot/carvera-scan/blob/main/design/usb-hub-rack/usb_hub_rack.scad
facts:
  - [Holds, "A Waveshare USB hub, on six hooks through its mounting slots"]
  - [Hangs on, "The back face of the Carvera's power supply"]
  - [Prints, "2: the plate and a pair of brackets, glued"]
hardware:
  - A Waveshare USB hub with 10 × 3.6 mm mounting slots
  - Superglue
model:
  iso: [-1.0, 1.55, 0.9]
  axes:
    - [x, "across the power supply"]
    - [y, "toward the machine's back panel; 0 is the back face of the power supply"]
    - [z, "up; 0 is the top of the power supply"]
  pieces:
    - {id: plate, label: Plate, note: "Flat on the power supply; six hooks for the hub", color: "#e8c547", scad: design/usb-hub-rack/usb_hub_rack.scad, set: {part: plate}}
    - {id: angle, label: Brackets, note: "Over the top of the power supply, glued to the plate", color: "#f29a00", scad: design/usb-hub-rack/usb_hub_rack.scad, set: {part: angle}}
    - {id: hub, label: USB hub, note: "A stand-in; its outline is a guess", group: Not printed, bought: true, move: 1, color: "#3b3e41", scad: design/usb-hub-rack/usb_hub_rack.scad, set: {part: hub}}
    - {id: psu, label: Power supply, note: A stand-in, group: Not printed, bought: true, mode: ghost, move: -1, color: "#b0b0b0", scad: design/usb-hub-rack/usb_hub_rack.scad, set: {part: psu}}
downloads:
  - {name: usb_hub_plate, title: Plate, set_name: Rack, note: "Print 1, hooks up", scad: design/usb-hub-rack/usb_hub_rack.scad, set: {part: print_plate}, color: "#e8c547"}
  - {name: usb_hub_angle, title: Brackets, set_name: Rack, note: "Both brackets in one file", scad: design/usb-hub-rack/usb_hub_rack.scad, set: {part: print_angle}, color: "#f29a00"}
---

## How it works

The hub has six mounting slots in its base plate, in two rows of three. A printed plate lies flat against the back of the Carvera's power supply, as tall as the supply, with six hooks standing out of it, one for each slot. Two brackets glued to the plate's top hook over the top of the power supply and hold it there.

Put the hub over the hook heads, push it flat on the plate and slide it down 1 mm. Each slot's top edge then rests on its hook's neck, and the lip of the head sits in front of the hub's plate, so the hub can't come off forward. Lift it 1 mm to take it off.

The hub's outline in the model is a guess from a photo, and the bottom hooks come close to it, so measure your hub before you print. With the plate behind the hub, about 5 mm is left to the back panel. The parts have been printed; the notes don't yet say how they fit.

## Printing

The files are already turned the way they print.

- **Plate:** back face down, hooks up.
- **Brackets:** both in one file, top face down, short leg up.

## Putting it together

1. Glue the brackets on, one flush with each side of the plate. The short leg comes down over the plate's top and is glued to its front face.
2. Hang the rack on the back of the power supply, the brackets over its top.
3. Hang the hub on the hooks and slide it down to lock it.
