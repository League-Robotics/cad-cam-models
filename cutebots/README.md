# Cutebots

Models of the two Elecfreaks micro:bit robots, the **Cutebot Pro** and the round
**Cutebot**, for laying out robots and designing parts that fit them (started
2026-12-11). No CAD for either robot is published (GrabCAD, Thingiverse,
Printables, Onshape and the Elecfreaks wiki were searched on 2026-12-11), so
both are built from our own measurements.

Open `view/pro.html` or `view/cutebot.html` (3D viewer; tick **Scan surface**
to see the raw Carvera scan over the model). Pictures: `img/`.

| Robot | Model | State |
|---|---|---|
| Cutebot Pro | `cutebot_pro.scad` | Second draft: part by part, from Elecfreaks' render, two scans and photos |
| Cutebot | `cutebot.scad` | First draft: envelopes from the scan, nothing under the deck |

## Cutebot Pro

Frame: +x the robot's right, +y forward (the micro:bit end), +z up, mm. The origin is
on the ground, on the centreline, on the grid row through the middle pin holes. Every
hole and boss is on the 8 mm grid through the origin. The axle is 0.5 mm ahead of it,
at z 25.5.

### Where the numbers come from

| Source | What it gives |
|---|---|
| Elecfreaks' top-view render, `ref/cutebot_pro/elecfreaks_top_render.png` | The lower deck's outline, the print on both decks, the positions of visible parts. It is an orthographic CAD view and fits the 8 mm grid to 0.03 mm (`pro_render.py`) |
| Carvera scans, 2026-11-04 and 2026-11-05 (`robot-projects/carvera`, projects `cutebot-pro`, `cutebot-duo`) | Heights: lower deck 20.1, battery box top 58.6, housings 31.8, the micro:bit 67.3, the wheels; hole positions (`pro_measure.py`) |
| Photos, `ref/cutebot_pro/Cutebotpro-*.jpg` (photos.home project `nezhaparts`, prefix `Cutebotpro`) | The upper deck's outline, and the parts the render can't see: under the upper deck, underneath. Mapped onto the robot frame with a camera fit or a homography (`pro_photos.py`) |
| Eric, 2026-12-11 | Both decks 1.6 mm FR4; the upper deck's top 16.2 above the lower deck's top; every boss on the 8 mm grid |
| Downloaded models, `parts/` | micro:bit, sonar socket, headers, JST PH, capacitors, LQFP-48 (below) |

Checked against the 2026-11-05 scan: 83% of the visible surface is within 1 mm of it,
and the median difference is 0.3 mm.

### Not known, or approximate

- **Caster**: a fixed roller (it doesn't swivel), modelled from the `Caster-*` photos: a
  U-bracket on the two screws at (±7.8, 62), a 13 × 22 ribbed barrel on an axle along x
  at y 66, touching the ground. Sizes are scaled from the photos (about ±0.5 mm), not calipered.
- **Heights not measured** for the slide switch, the IR receiver, the rear JST, the
  buzzer and the chips. They are guesses.
- **Motors** are modelled as N20s (12 × 10) to fit the housings. The real gearbox and
  can lengths aren't measured. Pololu's N20 model was 6.6 mm too long.
- **micro:bit** is Kitronik's V1.5 model. The outline and buttons match V2's, but the
  back is V1.5's.
- **Print under the upper deck and the battery box** is filled in from the photo and
  the nearest visible print. It only shows when those parts are hidden.
- The upper deck's outline comes from a photo trace, not the render, so it is good to about 0.5 mm.

### Files

| File | What |
|---|---|
| `cutebot_pro.scad` | The model. `part=` one component or `all`; `hide=[...]` leaves parts out (e.g. the upper deck and all on it) |
| `pro_render.py` | Registers the render; writes the deck outlines (spline-smoothed) and print, `scan/pro_decks.scad` |
| `pro_photos.py` | Maps the photos onto the robot frame (`scan/pro_ortho_*.png`, 0.1 mm/px, 8 mm grid drawn) and traces the upper deck |
| `pro_measure.py` | Measures the parts on both scans: `scan/pro_measurements.json` |
| `parts/` | Third-party part meshes (below) and `step2stl.py` (FreeCAD) |

Rebuild: `uv run cutebots/pro_photos.py`, then `uv run cutebots/pro_render.py`, then
`uv run cutebots/build.py pro`.

### Part models in `parts/`

| File | Source | Licence |
|---|---|---|
| `microbit_board/_parts/_pads.stl` | Kitronik, BBC micro:bit V1.5 STEP (kitronik.co.uk/blog/bbc-microbit-cad-resources) | "free of charge for your own designs and renders"; no formal licence |
| `socket_2x04`, `header_1x04`, `jst_ph_2_vertical`, `jst_ph_2_horizontal`, `cap_elec_6.3x7.7`, `lqfp48` | KiCad 3D library (gitlab.com/kicad/libraries/kicad-packages3D) | CC-BY-SA 4.0 with KiCad's exception for designs that use them |
| `buzzer_12x9.5` | KiCad | Not used: the robot's buzzer is 9.7 across, so it is modelled |

KiCad's parts are in their own frame: origin at pin 1, z up from the board's surface.
The micro:bit's frame is x along the board's height (connector edge at +17.72), y through
the board (front +), z across it.

**Before publishing STLs** on 3d.busboom.org (CC0), leave out the parts above, or check
their licences: they are not ours to relicense.

## Cutebot

Round deck 85.5 across (Elecfreaks: 85.68), its centre 16.8 ahead of the axle; the pin
holes at x = ±24 are on an 8 mm pitch. Everything is an envelope from the
2026-11-05 scan (`scan_extract.py`): a solid from the deck below up to its measured
top. `cutebot.scad` also has the Pro's first-draft envelope (`robot="pro"`) for comparison.

To finish it: photos from the sides, front, back and underneath (with a ruler), and the
deck's thickness, the wheel width and the screw size.

## Build

    uv run cutebots/scan_extract.py     # the Cutebot's outlines (and the Pro's first draft), from the scan
    uv run cutebots/build.py [pro] [cutebot]
    uv run cutebots/assemble.py [pro] [cutebot]   # one-file models: model/<robot>.3mf, .glb, .stl

`build.py` writes `stl/<robot>/<part>.stl`, `img/<robot>.png` and `view/<robot>.html`;
parts and colours come from the .scad's `show()` lines.
