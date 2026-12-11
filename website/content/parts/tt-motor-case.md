---
title: TT motor case
summary: Cases that give a TT gearmotor with an encoder LEGO pin holes. Three or five units high.
group: frames
weight: 60
status: draft
source: https://github.com/League-Robotics/cad-cam-models/blob/main/scad/tt_motor_case.scad
facts:
  - [Fits, "The red TT gearmotor with its encoder cover"]
  - [Size, "11 LEGO units long, 3 or 5 high"]
  - [Prints, "2: the case and its cap"]
  - [Mounts with, LEGO Technic pins]
hardware:
  - "For the 3-unit case with screws: 4 M3 self-tapping screws"
model:
  iso: [-1.0, 1.5, 0.9]
  axes:
    - [x, "along the motor; 0 is the shaft"]
    - [y, "across; the shaft side (out of the robot) at −y, the back row of holes at +y"]
    - [z, "up; 0 is the shaft's centre"]
  ends: [Gearbox end, Connector end]
  pieces:
    - {id: body5, label: "Case, 5 units", note: "Back row of pin holes, and rails above and below the motor with holes through their faces", group: 5 units high, color: "#e8c547", scad: scad/tt_motor_case.scad, set: {part: body, cells: 5}}
    - {id: cap5, label: "Cap, 5 units", note: "Closes the shaft side; four hooks click into windows in the rails", group: 5 units high, color: "#f29a00", scad: scad/tt_motor_case.scad, set: {part: cap, cells: 5}}
    - {id: body3, label: "Case, 3 units", note: Thin side walls; turn the 5-unit case off first, group: 3 units high, mode: "off", color: "#4a7fd0", scad: scad/tt_motor_case.scad, set: {part: body, cells: 3, retain: pegs}}
    - {id: cap3, label: "Cap, 3 units", note: Held by four pegs, group: 3 units high, mode: "off", color: "#3cb371", scad: scad/tt_motor_case.scad, set: {part: cap, cells: 3, retain: pegs}}
    - {id: motor, label: TT gearmotor, group: Not printed, bought: true, color: "#3b3e41", scad: scad/tt_motor_case.scad, set: {part: motor, cells: 5}}
downloads:
  - {name: tt_case_5_body, title: Case, set_name: 5 units high, note: Print 1, scad: scad/tt_motor_case.scad, set: {part: print_body, cells: 5, $fn: 64}, color: "#e8c547"}
  - {name: tt_case_5_cap, title: Cap, set_name: 5 units high, note: Print 1, scad: scad/tt_motor_case.scad, set: {part: print_cap, cells: 5, $fn: 64}, color: "#f29a00"}
  - {name: tt_case_3_body, title: Case, set_name: "3 units high, pegged cap", note: Print 1, scad: scad/tt_motor_case.scad, set: {part: print_body, cells: 3, retain: pegs, $fn: 64}, color: "#4a7fd0"}
  - {name: tt_case_3_cap, title: Cap with pegs, set_name: "3 units high, pegged cap", note: Print 1, scad: scad/tt_motor_case.scad, set: {part: print_cap, cells: 3, retain: pegs, $fn: 64}, color: "#3cb371"}
  - {name: tt_case_3_body_screws, title: Case, set_name: "3 units high, screwed cap", note: "Print 1; for M3 self-tapping screws", scad: scad/tt_motor_case.scad, set: {part: print_body, cells: 3, retain: screws, $fn: 64}, color: "#4a7fd0"}
  - {name: tt_case_3_cap_screws, title: Cap for screws, set_name: "3 units high, screwed cap", note: Print 1, scad: scad/tt_motor_case.scad, set: {part: print_cap, cells: 3, retain: screws, $fn: 64}, color: "#3cb371"}
---

## How it works

The case holds a red TT gearmotor, the kind with an encoder cover, and gives it LEGO pin holes. It is 11 units long. The motor lies along the robot's plate with its shaft pointing out of the side of the robot and its connector facing in. A row of pin holes one unit deep runs along the back and stands on the plate. The motor itself hangs past the plate's edge.

The motor drops into the case from the shaft side, and a flat cap closes it. The cap has holes for the shaft and for the small nubs on the motor. There is an opening at the motor end for the connector's plug.

There are two heights:

- **3 units high.** The side walls are thin and notched around the round part of the motor. The cap is held by four pegs that press into the case past each end of the motor, or by four M3 self-tapping screws if you print the screw version.
- **5 units high.** Thicker rails run above and below the motor, with pin holes through their faces. The cap has four hooks that slide down inside the rails and click into windows. To take the cap off, press each hook in through its window with a small screwdriver.

This is still a mockup. The 3-unit case was changed after a first test print, and neither size is finished.

## Printing

Every file is already turned the way it should print. The case prints on its back face, and the cap flat. Print one case and the cap that goes with it.

## Putting it together

1. Lower the motor into the case from the open side, with its connector toward the back row of holes.
2. Put the cap on over the shaft. Press the pegs or the hooks home, or drive in the four screws.
3. Pin the back row of holes to the robot's plate.
