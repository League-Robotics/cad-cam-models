#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["trimesh", "numpy", "scipy", "networkx", "shapely", "rtree", "matplotlib", "cairosvg"]
# ///
"""Dimensioned blueprints of HWLine (scad/hwline_case.scad), in blueprint.py's style.

    uv run tools/hwline_pics.py

    view/hwline_board.svg, .png   the HiWonder line follower: the user's measurements and our guesses
    view/hwline_case.svg, .png    the LEGO tray, with sections through a clip and a rear lip
    view/hwline_blueprint.html    both sheets on one page
    grippers/hwline_case/views.png  the standard four-view

Blue dimensions are the user's measurements (board) or our design (tray); orange
ones are scaled off the user's photos. The numbers are read from the scad file.
"""
import os
import re
import sys
from pathlib import Path

BREW = "/opt/homebrew/lib"     # cairosvg dlopens libcairo: see blueprint.py
if sys.platform == "darwin" and Path(BREW).is_dir() and BREW not in os.environ.get("DYLD_FALLBACK_LIBRARY_PATH", ""):
    os.environ["DYLD_FALLBACK_LIBRARY_PATH"] = BREW
    os.execv(sys.executable, [sys.executable, *sys.argv])

import cairosvg  # noqa: E402
import numpy as np  # noqa: E402
import trimesh  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from blueprint import BG, DIM, FONT, FRAME, HIDDEN, INK, LABEL, chain, esc, load, view_lines  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SCAD = ROOT / "scad" / "hwline_case.scad"
GUESS = "#c2560c"


class V(dict):
    __getattr__ = dict.__getitem__


def numbers():
    """The scad file's plain top-level numbers and lists."""
    out = V()
    for k, v in re.findall(r"^(\w+) = ([-\d.]+|\[[-\d., ]+\]);", SCAD.read_text(), re.M):
        out[k] = eval(v)
    return out


N = numbers()


class Sheet:
    def __init__(self, w, h, title, sub):
        self.w, self.h = w, h
        self.o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="{FONT}">',
                  f'<rect width="{w}" height="{h}" fill="{BG}"/><defs>']
        for n, c in (("d", DIM), ("g", GUESS)):
            self.o.append(f'<marker id="{n}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
                          f'orient="auto-start-reverse"><path d="M0 1L10 5L0 9z" fill="{c}"/></marker>')
        self.o += [f'</defs><rect x="16" y="16" width="{w - 32}" height="{h - 32}" fill="none" stroke="{FRAME}" stroke-width="2"/>']
        self.text(36, 48, title, 20, INK, bold=True)
        self.text(36, 70, sub, 13, LABEL)

    def text(self, x, y, s, size=13, fill=LABEL, anchor="start", bold=False):
        for i, line in enumerate(s.split("\n")):
            self.o.append(f'<text x="{x:.1f}" y="{y + i * size * 1.25:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"'
                          f'{" font-weight=\"700\"" if bold else ""}>{esc(line)}</text>')

    def save(self, name):
        svg = "\n".join(self.o + ["</svg>"])
        (ROOT / "view" / f"{name}.svg").write_text(svg)
        cairosvg.svg2png(bytestring=svg.encode(), write_to=str(ROOT / "view" / f"{name}.png"), output_width=int(1.5 * self.w))
        print(f"view/{name}.svg, .png")
        return svg


class View:
    """A view on a sheet: (u, v) model mm map to the sheet, v up (flip: v down)."""

    def __init__(self, sh, label, x, y, s, u0, v0, flip=False):
        self.sh, self.s, self.x, self.y, self.u0, self.v0 = sh, s, x, y, u0, v0
        self.k = 1 if flip else -1
        self.label = label

    def p(self, u, v):
        return self.x + self.s * (u - self.u0), self.y + self.k * self.s * (v - self.v0)

    def mesh(self, m, eye, up, su=1, sv=1, hidden=True, width=1.3):
        vis, hid, _ = view_lines(m, eye, up, 30.0, 2200, hidden=hidden)
        tf = lambda u, v: self.p(su * u, sv * v)
        if hid:
            self.sh.o.append(f'<path d="{chain(hid, tf)}" fill="none" stroke="{HIDDEN}" stroke-width="0.7" stroke-dasharray="4,3"/>')
        self.sh.o.append(f'<path d="{chain(vis, tf)}" fill="none" stroke="{INK}" stroke-width="{width}" stroke-linejoin="round"/>')

    def title(self, u, v, text):
        x, y = self.p(u, v)
        self.sh.text(x, y, text, 14, LABEL, bold=True)

    def h(self, u0, u1, v, text, at, guess=False, side=0):
        """Horizontal dimension at v = at, with extension lines from v."""
        c, m = (GUESS, "g") if guess else (DIM, "d")
        (x0, y), (x1, _), (_, ye) = self.p(u0, at), self.p(u1, at), self.p(u0, v)
        o = self.sh.o
        for x in (x0, x1):
            o.append(f'<line x1="{x:.1f}" y1="{ye:.1f}" x2="{x:.1f}" y2="{y + (4 if y > ye else -4):.1f}" stroke="{c}" stroke-width="0.6"/>')
        self._line(x0, y, x1, y, c, m, abs(x1 - x0) < 26)
        if side:
            xe = max(x0, x1) + 20 if side > 0 else min(x0, x1) - 20
            self.sh.text(xe, y + 4, text, 13, c, "start" if side > 0 else "end")
        else:
            self._label((x0 + x1) / 2, y, text, c)

    def vdim(self, v0, v1, u, text, at, guess=False, side=1):
        c, m = (GUESS, "g") if guess else (DIM, "d")
        (x, y0), (_, y1), (xe, _) = self.p(at, v0), self.p(at, v1), self.p(u, v0)
        for y in (y0, y1):
            self.sh.o.append(f'<line x1="{xe:.1f}" y1="{y:.1f}" x2="{x + (4 if x > xe else -4):.1f}" y2="{y:.1f}" stroke="{c}" stroke-width="0.6"/>')
        self._line(x, y0, x, y1, c, m, abs(y1 - y0) < 26)
        self.sh.text(x + 7 * side, (y0 + y1) / 2 + 4, text, 13, c, "start" if side > 0 else "end")

    def _line(self, x0, y0, x1, y1, c, m, outside):
        o = self.sh.o
        if not outside:
            o.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{c}" marker-start="url(#{m})" marker-end="url(#{m})"/>')
            return
        a, b = np.array([x0, y0]), np.array([x1, y1])      # too short: arrows from outside
        d = (b - a) / np.linalg.norm(b - a) * 16
        for tip, tail in ((a, a - d), (b, b + d)):
            o.append(f'<line x1="{tail[0]:.1f}" y1="{tail[1]:.1f}" x2="{tip[0]:.1f}" y2="{tip[1]:.1f}" stroke="{c}" marker-end="url(#{m})"/>')

    def _label(self, x, y, text, c):
        w = 7.9 * len(text) + 6
        self.sh.o.append(f'<rect x="{x - w / 2:.1f}" y="{y - 8:.1f}" width="{w:.1f}" height="16" fill="{BG}"/>')
        self.sh.text(x, y + 4.5, text, 13, c, "middle")

    def note(self, u, v, text, at, guess=False, anchor="start"):
        c = GUESS if guess else LABEL
        (x, y), (tx, ty) = self.p(u, v), self.p(*at)
        self.sh.o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" fill="{c}"/><line x1="{x:.1f}" y1="{y:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{c}" stroke-width="0.8"/>')
        self.sh.text(tx + (4 if anchor == "start" else -4 if anchor == "end" else 0), ty + 4, text, 12.5, c, anchor)

    def section(self, mesh, x, fill, box):
        """Cut the mesh at model x and fill it, (y, z) on the sheet, clipped to box (y0, z0, y1, z1)."""
        from shapely.geometry import box as sbox
        from shapely.ops import unary_union
        sec = mesh.section(plane_origin=[x, 0, 0], plane_normal=[1, 0, 0])
        if sec is None:
            return
        T = np.array([[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, -x], [0, 0, 0, 1]], float)
        flat, _ = sec.to_2D(to_2D=T)
        g = unary_union(flat.polygons_full).intersection(sbox(*box))
        for poly in getattr(g, "geoms", [g]):
            if poly.is_empty or poly.geom_type != "Polygon":
                continue
            d = "".join("M" + "L".join("%.1f %.1f" % self.p(*q) for q in r.coords) + "Z" for r in [poly.exterior, *poly.interiors])
            self.sh.o.append(f'<path d="{d}" fill="{fill}" fill-rule="evenodd" stroke="{INK}" stroke-width="1.1"/>')


def board_sheet(m):
    sh = Sheet(1640, 1480, "HWLINE: HIWONDER 8-CHANNEL LINE FOLLOWER, THE BOARD", "mm. Blue: your measurements.")
    sh.text(310, 70, "Orange: scaled off your photos, about +-0.5. Please correct any that are wrong.", 13, GUESS)
    hw, body, D, s = N.board_w / 2, N.board_d - N.tab_d, N.board_d, 10.5
    cx = 770
    # from above
    a = View(sh, "top", cx, 250, s, 0, 0)
    a.title(-hw, 12.6, "TOP: LED SIDE UP, SENSOR EDGE AWAY FROM YOU")
    a.mesh(m, (0, 0, 1), (0, 1, 0), hidden=False)
    a.h(-hw, hw, 0, f"{N.board_w}", 9.2)
    a.vdim(-D, 0, hw, f"{D}", hw + 14)
    a.vdim(-body, 0, hw, f"{body:g}\n(31 - 11.3)", hw + 2.5)
    a.vdim(-D, -body, N.tab_w / 2, f"{N.tab_d}", 34)
    a.h(-N.tab_w / 2, N.tab_w / 2, -D, f"{N.tab_w}", -D - 7.4)
    a.h(-N.slot_x - N.slot_w / 2, -N.slot_x + N.slot_w / 2, N.slot_y, f"slot {N.slot_w}", N.slot_y)
    a.vdim(N.slot_y - N.slot_d / 2, N.slot_y + N.slot_d / 2, -N.tab_w / 2 + 3, f"slot {N.slot_d}", -N.tab_w / 2 - 2.5, side=-1)
    a.h(-N.slot_x, N.slot_x, N.slot_y, f"slots {2 * N.slot_x:g} c-c", -D - 4, True)
    a.vdim(N.slot_y, 0, N.slot_x, f"{-N.slot_y}", 5, True)
    a.vdim(N.hdr_y, 0, -10, f"{-N.hdr_y}", -5, True, side=-1)
    a.note(N.button[0], N.button[1], "KEY button, 2.23 high", (hw - 4, -24), True, "middle")
    a.note(N.sta[0], N.sta[1], "STA", (38, -16.5), True, "middle")
    a.note(N.pwr[0], N.pwr[1], "PWR", (45, -16.5), True, "middle")
    a.note(-N.sens_pairs[3] / 2, N.led_y, "S1 ... S8 LEDs, right at the front edge", (-hw + 3, 4), True)
    a.note(26.5, -0.1, "no LED here or at the mirrored spot: clips go here", (14, 4), True)
    a.note(N.sock_pin_x[0], N.sock_pin_y, "socket pins, 1.87 up", (-hw + 1, -24), True)
    # from behind
    b = View(sh, "rear", cx, 800, s, 0, 0)
    b.title(-hw, 9.6, "REAR: FROM THE TAB SIDE, SENSORS DOWN")
    b.mesh(m, (0, -1, 0), (0, 0, 1))
    b.vdim(-N.sens[2], 0, hw - 2, f"sensor {N.sens[2]}", hw + 3)
    b.vdim(0, N.pcb_t, hw, f"board {N.pcb_t}", hw + 14)
    b.vdim(N.pcb_t, N.pcb_t + N.button_h, hw - 1, f"button {N.button_h}", hw + 3)
    b.vdim(-N.sock_h, 0, -hw, f"socket {N.sock_h}", -hw - 3, side=-1)
    b.vdim(N.pcb_t, N.pcb_t + N.pin_up, -50, f"pins {N.pin_up}", -hw - 3, side=-1)
    b.note(N.chip[0] + 2, N.pcb_t + N.chip_h, f"chips and LEDs at most {N.chip_h}", (8, 6))
    b.h(-hw, -N.tab_w / 2, -N.sock_h, f"two sockets fill the side: {hw - N.tab_w / 2:g}", -9.5)
    # from below: same x, the front edge now at the bottom
    c = View(sh, "bottom", cx, 1280, s, 0, 0, flip=False)
    c.k = 1
    c.title(-hw, -D - 2.6, "BOTTOM: SENSOR SIDE (ROLLED TOWARD YOU, SO LEFT STAYS LEFT)")
    c.mesh(m, (0, 0, -1), (0, -1, 0), sv=-1, hidden=False)
    for i, p in enumerate(N.sens_pairs):
        c.h(-p / 2, p / 2, -N.sens_back - N.sens[1] / 2, f"sensors {4 - i} and {5 + i}: {p}", 5.2 + 3.2 * i)
    for i, x in enumerate(sorted(q * p / 2 for p in N.sens_pairs for q in (-1, 1))):
        X, Y = c.p(x, -9.1)
        sh.text(X, Y, f"{i + 1}", 13, LABEL, "middle", True)
    xs = N.sens_pairs[2] / 2
    c.h(xs - N.sens[0] / 2, xs + N.sens[0] / 2, -N.sens_back - N.sens[1], f"{N.sens[0]}", -12.2, side=1)
    c.vdim(-N.sens_back - N.sens[1], -N.sens_back, N.sens_pairs[3] / 2, f"{N.sens[1]}", hw + 4)
    c.vdim(-N.sens_back, 0, hw, f"{N.sens_back} back\nfrom the edge", hw + 10)
    c.vdim(-body, -body + N.sock_d, -hw, f"{N.sock_d}", -hw - 3, side=-1)
    c.note(-32, -body, "sockets open backward, beside the tab", (-50, -24.5), True)
    return sh.save("hwline_board")


def case_sheet(m, bm):
    sh = Sheet(1640, 1900, "HWLINE: LEGO TRAY (FIRST DRAFT)", "mm. One print, underside on the bed, no supports. Holes: Part Designer printed pin holes on the 8 mm grid.")
    hw, D, s, cx = N.board_w / 2, N.board_d, 10.3, 770
    body = D - N.tab_d
    lo, hi = m.bounds
    bar0 = lo[1]
    bar1 = bar0 + 7.6
    barc = (bar0 + bar1) / 2
    a = View(sh, "top", cx, 230, s, 0, 0)
    a.title(lo[0], 9.4, "TOP: FRONT OF THE ROBOT IS UP")
    a.mesh(m, (0, 0, 1), (0, 1, 0), hidden=False)
    a.h(lo[0], hi[0], 2.3, f"{hi[0] - lo[0]:.1f}", 6)
    a.vdim(lo[1], hi[1], lo[0], f"{hi[1] - lo[1]:.1f}", -hi[0] - 3, side=-1)
    a.vdim(barc, 0, 24, f"{-barc:.1f}: hole line to\nboard's front edge", hi[0] + 2)
    a.vdim(bar0, bar1, -27.8, "7.6\n(1 unit)", -36, side=-1)
    a.h(-27.8, 27.8, bar0, "55.6 (7 units)", bar0 - 7)
    for i in range(6):
        a.h(-24 + 8 * i, -16 + 8 * i, barc, "8", bar0 - 3.2)
    for i in range(7):
        X, Y = a.p(-24 + 8 * i, barc)
        sh.text(X, Y + 5, f"{i + 1}", 14, DIM, "middle", True)
    a.h(-N.clip_x, N.clip_x, 1, f"clips {2 * N.clip_x:g} c-c, {N.clip_w} wide, between the LEDs", 3.9)
    a.note(-35, -15.5, "open under the sockets,\nplugs go in from behind", (-54, -22))
    a.note(0, -29, "open under the\n14 solder holes", (4, -22))
    a.note(22, -30.4, "fixed lip over the\ntab's corner (2)", (42, -26))
    a.note(34, -5, "window for each sensor", (29, -14.5))
    b = View(sh, "rear", cx, 860, s, 0, 0)
    b.title(lo[0], 12.5, "REAR: THE FACE THAT GOES AGAINST THE ROBOT")
    b.mesh(m, (0, -1, 0), (0, 0, 1), hidden=False)
    b.vdim(0, 7.6, hi[0], "7.6 (1 unit)", hi[0] + 2)
    b.vdim(0, 3.8, 27.8, "3.8", 33)
    for i in (1, 3, 5):
        b.note(-24 + 8 * i, 3.8, f"{i + 1}" + (" centre" if i == 3 else ""), (-24 + 8 * i, 10), anchor="middle")
    b.h(-16, 0, 0, "16", -2.6)
    b.h(0, 16, 0, "16", -2.6)
    sh.text(*b.p(-27.8, -5.6), "Holes 2, 4, 6 horizontal (front to back). Holes 1, 3, 5, 7 vertical.", 14, DIM)
    # sections with the board in
    seated = bm.copy()
    seated.apply_translation([0, 0, N.seat])
    for j, (x, t, y0) in enumerate([(N.clip_x, f"SECTION THROUGH A CLIP (x = {N.clip_x}), BOARD IN", 1230),
                                    (20.5, "SECTION THROUGH A REAR LIP AND SENSOR 6 (x = 20.5), BOARD IN", 1590)]):
        c = View(sh, "sec", 1180, y0, 25, 0, 0)
        box = (-41, -8, 4, 12)
        c.title(-44, 11, t)
        c.section(m, x, "#e8c547", box)
        c.section(seated, x, "#5b7690", box)
        if j == 0:
            c.note(-0.3, 7, "clip: 0.8 over the board;\nthe wall bends 0.8 forward", (3, 9.5))
            c.vdim(0, N.seat, 2.3, f"seat {N.seat}", 4.5)
            c.vdim(N.seat, N.seat + N.pcb_t, 2.3, f"{N.pcb_t}", 8.5)
            c.note(1.6, 2, "free front wall, 1.4 thick", (3, -2.5))
        else:
            c.note(-30.3, 7.2, "lip: 1.2 over the tab", (-28, 9.6))
            c.note(-35, 6, "LEGO bar", (-42, 8), anchor="end")
            c.vdim(-(N.sens[2] - N.seat), 0, -2, f"{N.sens[2] - N.seat:.1f}: sensors stand\nbelow the tray", 4.5)
            c.h(bar0, -D - 0.5, 0, "7.6", -2.6)
    v = [f"In: tab's rear corners under the two lips, board tilted up at the front,",
         "then press the front edge down past the two clips.",
         "Out: pull the front wall forward at a clip and push the board up."]
    sh.text(36, 1790, "\n".join(v), 14, INK)
    sh.text(36, 1860, f"VOL {m.volume / 1000:.1f} cm3, about {m.volume / 1000 * 1.24:.0f} g PLA solid. {'WATERTIGHT' if m.is_watertight else 'NOT WATERTIGHT'}", 13, LABEL)
    return sh.save("hwline_case")


def main():
    from four_view import four_view
    four_view(ROOT / "grippers" / "hwline_case" / "views.png", "HWLine LEGO tray (first draft): the print, underside on the bed", SCAD, ['part="case"'])
    bm, cm = load(SCAD, ["-D", 'part="board"']), load(SCAD, ["-D", 'part="case"'])
    a, b = board_sheet(bm), case_sheet(cm, bm)
    fix = lambda s: re.sub(r'width="\d+" height="\d+" font', 'style="width:100%;height:auto;display:block" font', s, count=1)
    (ROOT / "view" / "hwline_blueprint.html").write_text(
        '<!doctype html><meta charset="utf-8"><title>HWLine blueprints</title>'
        '<body style="margin:0 auto;max-width:1640px;background:#cbd5e1;font:16px system-ui">'
        '<p style="padding:8px 16px;margin:0"><a href="hwline_case.html">3D model</a></p>'
        f'{fix(a)}<div style="height:16px"></div>{fix(b.replace("url(#", "url(#t").replace(chr(34) + "d" + chr(34) + " viewBox", chr(34) + "td" + chr(34) + " viewBox").replace(chr(34) + "g" + chr(34) + " viewBox", chr(34) + "tg" + chr(34) + " viewBox"))}')
    print("view/hwline_blueprint.html")


if __name__ == "__main__":
    main()
