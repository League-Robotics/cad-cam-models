---
title: USB power switch case
summary: A two-piece case for an RP2040-Zero that switches a 5 V output over USB.
group: electronics
weight: 30
build:
  render: never
repo: usb-power-switch
source: https://github.com/Busboombot/usb-power-switch/blob/main/design/cad/usb_power_switch.scad
facts:
  - [Holds, "a Waveshare RP2040-Zero on a 39 × 26.6 mm carrier board"]
  - [Prints, "2: bottom and lid"]
  - [Closes with, "hooks at the front, 2 screws at the back"]
hardware:
  - Waveshare RP2040-Zero
  - "The carrier board: single-sided, 1.6 mm, milled, with a 1 kΩ and a 10 kΩ resistor and a 2N3904 or PN2222A transistor"
  - "Two-wire cable, 20 AWG, 3.4 mm across (AM2464)"
  - 2 M2 × 8 self-tapping screws
model:
  iso: [-1.0, -1.4, 1.0]
  axes:
    - [x, "along the case; the USB-C end at 0, the cable leaves at +x"]
    - [y, "across the case"]
    - [z, "up"]
  pieces:
    - {id: lid, label: Lid, note: "Hooks at the front; LED window and button pinholes", color: "#f29a00", move: 1, stl: design/viewer/stl/cable/lid.stl}
    - {id: bottom, label: Bottom, note: "Rails hold the carrier; cable clamp at the back", color: "#e8c547", move: -1, stl: design/viewer/stl/cable/bottom.stl}
    - {id: module, label: RP2040-Zero, group: Not printed, bought: true, color: "#1f56b5", stl: design/viewer/stl/cable/mod_pcb.stl}
    - {id: usb, label: USB-C socket, group: Not printed, bought: true, color: "#c0c0c0", stl: design/viewer/stl/cable/usb.stl}
    - {id: carrier, label: Carrier board, note: Milled, group: Not printed, bought: true, color: "#1d6b3a", stl: design/viewer/stl/cable/carrier_fr4.stl}
    - {id: r1, label: R1, note: Under the carrier, group: Not printed, bought: true, color: "#d9c09a", stl: design/viewer/stl/cable/r1_body.stl}
    - {id: r2, label: R2, group: Not printed, bought: true, color: "#d9c09a", stl: design/viewer/stl/cable/r2_body.stl}
    - {id: q1, label: Q1 transistor, note: Under the carrier, group: Not printed, bought: true, color: "#202020", stl: design/viewer/stl/cable/q1_body.stl}
    - {id: cable, label: Cable, group: Not printed, bought: true, color: "#3b3e41", stl: design/viewer/stl/cable/jacket.stl}
    - {id: screws, label: M2 × 8 screws, note: In from the bottom, group: Not printed, bought: true, color: "#8a9199", move: -2, stl: design/viewer/stl/cable/screws.stl}
# Downloads held back: case_bottom_cable.stl has a zero-thickness skin across its open top
# (the cavity and bottom_region() both stop at ceil_z), so it looks closed. Restore once fixed.
#downloads:
#  - {name: usb_switch_bottom, title: Bottom, set_name: Case, note: Print 1, stl: design/cad/stl/case_bottom_cable.stl, color: "#e8c547"}
#  - {name: usb_switch_lid, title: Lid, set_name: Case, note: Print 1; upside down, stl: design/cad/stl/case_lid_cable.stl, color: "#f29a00"}
#  - {name: carrier_mock, title: Carrier stand-in, set_name: Fit-test stand-ins, note: "Print 1, top face down, to try the case before the board is made", stl: design/cad/stl/carrier_mock_cable.stl, color: "#4a7fd0"}
#  - {name: module_mock, title: RP2040-Zero stand-in, set_name: Fit-test stand-ins, note: Print 1, stl: design/cad/stl/module_mock.stl, color: "#9b6bc4"}
---

## How it works

An RP2040-Zero running CircuitPython switches 5 V on and off when you send it a command over its USB serial port. Whatever is wired to the cable gets the USB port's 5 V while it is on. The first one drives a small line laser.

The RP2040-Zero sits on a small milled carrier board that holds the switch circuit: two resistors and a transistor that switches the load's ground. They hang under the carrier, and the case is deep enough for the transistor standing up.

The bottom is a tray. The carrier drops straight in, with the USB-C socket going down into a slot in the front wall. Rails along the sides hold it up, and two posts at the back stop it sliding back.

The lid has two hooks under its front edge. Put it on front first with the back raised, so the hooks catch in grooves in the front wall, then swing the back down. Two screws from underneath hold the back. They also close the cable clamp, which is split between the two halves and grips the cable with three ridges. The lid has a window over the board's LED and pinholes to reach the BOOT and RESET buttons with a paperclip.

## Printing

Every file is already turned the way it should print. The lid comes upside down.

The two stand-ins let you check the case before the real board is made. The carrier stand-in has blocks where the parts hang underneath, and prints top face down. The RP2040-Zero stand-in is the module's outline as one solid; a real module works too.

## Putting it together

1. Build the carrier: resistors and transistor in from the plain side, then the module and the cable's two wires soldered on the copper side.
2. Drop the carrier into the bottom, USB end first.
3. Lay the cable in the bottom half of the clamp.
4. Hook the lid's front edge into the front wall and swing the back down.
5. Screw the two M2 × 8 screws up through the bottom into the lid.

A few sizes are estimates, such as where the module's first pin is and how far the USB-C sticks out. Check them against your parts before you print. The source also has a version with a pin header in place of the cable, but its board layout is out of date.
