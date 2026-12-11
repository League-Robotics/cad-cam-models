---
title: Geared gripper
summary: A two-jaw gripper for LEGO robots, as parts that combine. A frame for the motor (9 g servo, Nezha motor or standard servo), a mount for the robot, a caster post for the height, and swappable jaws.
group: grippers
weight: 10
source: https://github.com/League-Robotics/cad-cam-models/tree/main/gripper
facts:
  - [Frames, "9 g servo, Nezha motor, standard servo"]
  - [Mounts, "two-plate robot, Cutebot Pro"]
  - [Jaws, "ball, cube, low cube, short cube, can"]
  - [Stands on, a LEGO EV3 ball caster ahead of the jaws]
hardware:
  - "The motor: a 9 g micro servo, an ELECFREAKS Nezha motor or a standard servo"
  - "LEGO axles: one 3 studs long for the 9 g frame, 2 studs for the others"
  - LEGO EV3 ball caster
  - LEGO friction pins, 2 studs long
  - "Glue; 2 M3 socket-head screws for the Cutebot Pro"
model:
  iso: [-1.0, -1.35, 0.95]
  axes:
    - [x, "across the robot; the jaws are centred on x = 0"]
    - [y, "back from the tip of the robot's nose; the jaws reach toward −y"]
    - [z, "up from the ground"]
  pieces:
    - {id: frame, label: 9 g frame, note: "The main frame: a floor of pin holes, the servo standing on it", color: "#e8c547", scad: gripper/cutebot.scad, set: {ext: cube, show: frame}}
    - {id: tab, label: Cutebot Pro tab, note: "Lies on the robot's nose over its bosses; pins into the frame's back wall", color: "#e2dccf", move: 1, scad: gripper/cutebot.scad, set: {ext: cube, show: tab}}
    - {id: post, label: Caster post, note: Pins into the front of the frame's floor and carries the caster, color: "#9b6bc4", move: -1, scad: gripper/cutebot.scad, set: {ext: cube, show: post}}
    - {id: spline_arm, label: Driven gear arm, note: Presses onto the servo spline, color: "#f29a00", scad: gripper/cutebot.scad, set: {ext: cube, show: spline_arm}}
    - {id: idler_arm, label: Idler gear arm, note: Turns on the LEGO axle, color: "#4a7fd0", scad: gripper/cutebot.scad, set: {ext: cube, show: idler_arm}}
    - {id: cube_left, label: "Cube jaw, left", note: On the driven arm, group: Cube jaws, color: "#3cb371", scad: gripper/cutebot.scad, set: {ext: cube, show: left_ext}}
    - {id: cube_right, label: "Cube jaw, right", note: On the idler arm, group: Cube jaws, color: "#3cb371", scad: gripper/cutebot.scad, set: {ext: cube, show: right_ext}}
    - {id: can_left, label: "Can jaw, left", note: Turn the cube jaws off first, group: Can jaws, mode: "off", color: "#e07b39", scad: gripper/cutebot.scad, set: {ext: can, show: left_ext}}
    - {id: can_right, label: "Can jaw, right", group: Can jaws, mode: "off", color: "#e07b39", scad: gripper/cutebot.scad, set: {ext: can, show: right_ext}}
    - {id: servo, label: 9 g servo, group: Not printed, bought: true, color: "#a4abb3", scad: gripper/cutebot.scad, set: {ext: cube, show: servo}}
    - {id: axle, label: LEGO axle, note: 3 studs long, group: Not printed, bought: true, color: "#4a4f55", scad: gripper/cutebot.scad, set: {ext: cube, show: axle}}
    - {id: pins, label: LEGO pins, note: 2 studs long, group: Not printed, bought: true, color: "#4a4f55", scad: gripper/cutebot.scad, set: {ext: cube, show: pins}}
    - {id: caster, label: EV3 ball caster, note: "LEGO part; model by SquareD, CC BY-SA", group: Not printed, bought: true, move: -1, color: "#7d858d", scad: gripper/cutebot.scad, set: {ext: cube, show: caster}}
    - {id: nose, label: Cutebot Pro nose, note: "A simple stand-in, not the real shape", group: Not printed, bought: true, mode: ghost, color: "#d8d8d8", scad: gripper/cutebot.scad, set: {ext: cube, show: cutebot}}
downloads:
  - {name: 9g_frame, title: 9 g servo frame, set_name: Frames (print 1), note: "The two-plate robot and the Cutebot Pro use this one", stl: gripper/stl/frames/9g_frame.stl, color: "#e8c547"}
  - {name: nezha_frame, title: Nezha motor frame, set_name: Frames (print 1), note: "Takes the Cutebot caster post", stl: gripper/stl/frames/nezha_frame.stl, color: "#e8c547"}
  - {name: standard_frame, title: Standard servo frame, set_name: Frames (print 1), note: "No caster post yet", stl: gripper/stl/frames/standard_frame.stl, color: "#e8c547"}
  - {name: 9g_spline_arm, title: "Driven arm, 9 g servo", set_name: Gear arms (the driven arm for your motor, and an idler arm), note: On the servo spline, stl: gripper/stl/arms/9g_spline_arm.stl, color: "#f29a00"}
  - {name: nezha_drive_arm, title: "Driven arm, Nezha motor", set_name: Gear arms (the driven arm for your motor, and an idler arm), note: Cross hub on the motor's axle, stl: gripper/stl/arms/nezha_drive_arm.stl, color: "#f29a00"}
  - {name: standard_spline_arm, title: "Driven arm, standard servo", set_name: Gear arms (the driven arm for your motor, and an idler arm), note: On the servo spline, stl: gripper/stl/arms/standard_spline_arm.stl, color: "#f29a00"}
  - {name: idler_arm, title: Idler arm, set_name: Gear arms (the driven arm for your motor, and an idler arm), note: Every frame; turns on a LEGO axle, stl: gripper/stl/arms/idler_arm.stl, color: "#4a7fd0"}
  - {name: two_plate_block, title: Two-plate robot block, set_name: Mounts (print 1), note: Between two 11 × 19 LEGO plates 3 units apart, stl: gripper/stl/mounts/two_plate_block.stl, color: "#e2dccf"}
  - {name: cutebot_tab, title: Cutebot Pro tab, set_name: Mounts (print 1), note: Screws to the nose's two bosses, stl: gripper/stl/mounts/cutebot_tab.stl, color: "#e2dccf"}
  - {name: post_cutebot, title: Cutebot post, set_name: Caster posts (print 1), note: "The Cutebot Pro, and the Nezha frame", stl: gripper/stl/posts/post_cutebot.stl, color: "#9b6bc4"}
  - {name: post_level, title: Level post, set_name: Caster posts (print 1), note: "Two-plate robot; cube jaws 16.4 mm off the ground", stl: gripper/stl/posts/post_level.stl, color: "#9b6bc4"}
  - {name: post_low, title: Low post, set_name: Caster posts (print 1), note: "Two-plate robot; cube jaws 8.4 mm off the ground", stl: gripper/stl/posts/post_low.stl, color: "#9b6bc4"}
  - {name: post_front, title: Front post, set_name: Caster posts (print 1), note: "Two-plate robot; cube jaws 0.4 mm off the ground; not for the can jaws", stl: gripper/stl/posts/post_front.stl, color: "#9b6bc4"}
  - {name: cube_left, title: "Cube jaw, left", set_name: Jaws (a left and a right), note: For a 26 mm foam cube, stl: gripper/stl/jaws/cube_left.stl, color: "#3cb371"}
  - {name: cube_right, title: "Cube jaw, right", set_name: Jaws (a left and a right), note: For a 26 mm foam cube, stl: gripper/stl/jaws/cube_right.stl, color: "#3cb371"}
  - {name: cube_low_left, title: "Low cube jaw, left", set_name: Jaws (a left and a right), note: Reaches down to a cube on the floor, stl: gripper/stl/jaws/cube_low_left.stl, color: "#3cb371"}
  - {name: cube_low_right, title: "Low cube jaw, right", set_name: Jaws (a left and a right), note: Reaches down to a cube on the floor, stl: gripper/stl/jaws/cube_low_right.stl, color: "#3cb371"}
  - {name: cube_short_left, title: "Short cube jaw, left", set_name: Jaws (a left and a right), note: "32 mm tall, for a gripper near the floor", stl: gripper/stl/jaws/cube_short_left.stl, color: "#3cb371"}
  - {name: cube_short_right, title: "Short cube jaw, right", set_name: Jaws (a left and a right), note: "32 mm tall, for a gripper near the floor", stl: gripper/stl/jaws/cube_short_right.stl, color: "#3cb371"}
  - {name: ball_left, title: "Ball jaw, left", set_name: Jaws (a left and a right), note: For a 40 mm ball; needs supports, stl: gripper/stl/jaws/ball_left.stl, color: "#3cb371"}
  - {name: ball_right, title: "Ball jaw, right", set_name: Jaws (a left and a right), note: For a 40 mm ball; needs supports, stl: gripper/stl/jaws/ball_right.stl, color: "#3cb371"}
  - {name: can_left, title: "Can jaw, left", set_name: Jaws (a left and a right), note: For a 66 mm drink can, stl: gripper/stl/jaws/can_left.stl, color: "#e07b39"}
  - {name: can_right, title: "Can jaw, right", set_name: Jaws (a left and a right), note: For a 66 mm drink can, stl: gripper/stl/jaws/can_right.stl, color: "#e07b39"}
---

## How it works

Two printed gear arms mesh like a pair of LEGO 24-tooth gears. The motor turns one arm, and the other arm turns the opposite way on a LEGO axle, so the jaws close together. The jaws pin onto the arms with LEGO pins, so you can swap them for what you want to pick up.

The gripper comes as parts that combine:

- **A frame for your motor.** The 9 g servo frame is the main one. The Nezha motor frame and the standard servo frame take the same arms and jaws.
- **A mount for your robot.** The two-plate robot's block and the Cutebot Pro's tab both pin into the 9 g frame's back wall.
- **A caster post.** It pins onto the front of the frame and carries a LEGO EV3 ball caster, so the gripper rides at a set height. There is one post per height.
- **A pair of jaws.**

The 3D view shows the gripper on a Cutebot Pro.

## What to print

| Robot | Frame | Mount | Caster post | Driven arm |
|---|---|---|---|---|
| Two-plate robot | 9 g servo | Two-plate block | Level, low or front | 9 g servo |
| Cutebot Pro | 9 g servo | Cutebot Pro tab | Cutebot | 9 g servo |
| Nezha motor | Nezha motor | (none yet) | Cutebot | Nezha motor |
| Standard servo | Standard servo | (pin it on) | (none yet) | Standard servo |

Every set also needs the idler arm and a pair of jaws.

The Nezha frame's front was redone in December 2026 so the caster post fits. That version hasn't been printed yet, and it has no robot mount yet. The standard servo frame has no caster post yet.

## Printing

Every file is already turned the way it should print, so don't rotate it. Print one frame, the driven arm for your motor, the idler arm, one mount and one caster post for your robot, and a left and a right of whichever jaw you want.

- **Frames** print as the files are turned. The 9 g frame prints on its back wall.
- **Mounts** print flat.
- **Caster posts** print on their back face. Each has its name on its top.
- **Cube and low cube jaws** print on their outer face, with the gripping texture up. **Can jaws** print flat. **Ball jaws** stand on the cup and need supports under the base.

## Putting it together

**On a servo** (9 g or standard):

1. Slide both gear arms into the frame from the side, with their teeth meshed so the two jaws will be level.
2. Push the LEGO axle through the frame and the idler arm.
3. Set the servo to the angle you want for closed, then fit the frame over it so the spline presses into the driven arm.
4. Screw through the servo's tabs into the frame.

**On the Nezha motor:**

1. Set both gear arms in the frame's channel with their teeth meshed so the two jaws will be level. The driven arm, with the cross-shaped hole, goes on the motor's side.
2. Push a LEGO axle in through the frame's front wall into each arm's hub, so it reaches the motor's face.

**Then, for every frame:**

1. Pin a jaw to each gear arm with two friction pins. The left jaw goes on the driven arm.
2. Pin the mount to the frame's back wall. On the two-plate robot, the block pins up into the top plate's front three rows first, and the wall rows you use set the height.
3. Pin the caster post into the two front holes of the frame's floor, and pin the caster onto the post.
4. Glue the pinned joints once everything fits.

The frames are covered in LEGO Technic pin holes, so a gripper can also pin straight onto a LEGO-compatible robot.
