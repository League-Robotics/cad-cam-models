# /// script
# dependencies = ["numpy", "pyyaml", "pillow"]
# ///
"""Labelled pictures of the gripper family into gripper/views/.

Usage: uv run tools/gripper_pics.py [nezha_iso nezha_side nezha_front nezha_top family mount_holes]

Exports the pieces with website/build.py's OpenSCAD export (cached in website/.cache), packs
them as the site does and draws them orthographically, to scale, with labels and leader lines
in tools/gripper_pics.html (headless Chrome). Robot coordinates: X across, Y back, Z up.
"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'website'))
import build
from PIL import Image

HERE = Path(__file__).parent
OUT = HERE.parent / 'gripper' / 'views'
Y, O, B, G, P, K, D, W, R = '#e8c547', '#f29a00', '#4a7fd0', '#3cb371', '#9b6bc4', '#a4abb3', '#4a4f55', '#e2dccf', '#d9534f'

def ex(scad, **defs): return build.read_stl(build.export('gears', scad, defs))
def box(lo, hi):
    lo, hi = np.array(lo, float), np.array(hi, float)
    c = np.array([[x, y, z] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])])
    f = [(0,1,3),(0,3,2),(4,6,7),(4,7,5),(0,4,5),(0,5,1),(2,3,7),(2,7,6),(0,2,6),(0,6,4),(1,5,7),(1,7,3)]
    return c[np.array(f)]
def bb(t): v = t.reshape(-1, 3); return v.min(0), v.max(0)

def render(name, pieces, iso, labels=(), title='', sub='', w=1400, h=1000, scale=None, scalebar=None, margin=None, out=None):
    """pieces: [(triangles, colour, mode)]; labels: [(html, anchor xyz or list of them or None, (fx, fy))]"""
    ps, meshes = [], {}
    for i, (t, c, *m) in enumerate(pieces):
        ps.append({'id': f'p{i}', 'label': '', 'color': c, **({'mode': m[0]} if m and m[0] else {})})
        meshes[f'p{i}'] = t
    js = build.model_js('', '', ps, meshes, {'iso': list(iso)})
    lab = {'LABELS': [{'text': t, 'at': (np.round(np.array(a, float), 2).tolist() if a is not None else None), 'pos': list(p)} for t, a, p in labels],
           'TITLE': title, 'SUB': sub}
    extra = ''.join(f'window.{k}={json.dumps(v)};' for k, v in {'SCALE': scale, 'SCALEBAR': scalebar, 'MARGIN': margin, 'SIZE': [w, h]}.items() if v)
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        (td / 'model.js').write_text(js)
        (td / 'labels.js').write_text(''.join(f'window.{k}={json.dumps(v)};' for k, v in lab.items()) + extra)
        (td / 'p.html').write_text((HERE / 'gripper_pics.html').read_text().replace('@SITE@', (build.SITE / 'static').as_uri()))
        subprocess.run([build.CHROME, '--headless=new', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files',
                        '--hide-scrollbars', '--no-first-run', f'--user-data-dir={td}/prof', '--force-device-scale-factor=2', '--virtual-time-budget=20000',
                        f'--window-size={w},{h}', f'--screenshot={td}/s.png', (td / 'p.html').as_uri()], capture_output=True, timeout=180)
        dest = Path(out) if out else OUT / f'{name}.png'
        dest.parent.mkdir(parents=True, exist_ok=True)
        Image.open(td / 's.png').convert('RGB').save(dest, optimize=True)
    print('wrote', dest)

TRIAL = 'gripper/nezha.scad'
def nezha_set(ext='cube', theta=20, frame='frame'):
    d = dict(ext=ext, theta=theta)
    return {k: ex(TRIAL, show=k, **d) for k in [frame, 'motor', 'motor_nub', 'idler_nub', 'left_ext', 'right_ext', 'post', 'caster', 'pins']}

def nezha_iso():
    m = nezha_set()
    ground = box([-60, -110, -1], [60, 10, 0])
    pieces = [(m['frame'], Y), (m['motor'], K), (m['motor_nub'], O), (m['idler_nub'], B), (m['left_ext'], G), (m['right_ext'], G),
              (m['post'], P), (m['caster'], '#7d858d'), (m['pins'], D), (ground, '#d8dde2', 'ghost')]
    lo, hi = bb(m['post']); flo, fhi = bb(m['frame']); mlo, mhi = bb(m['motor']); clo, chi = bb(m['caster'])
    render('nezha_caster_iso', pieces, [-0.9, -1.35, 0.75], [
        ('<b>Nezha motor</b>', [20, -22, 58.8], (0.70, 0.12)),
        ('<b>Nezha frame, front redone</b>its front wall is the floor under the arms', [30, -30, 19.02], (0.74, 0.30)),
        ('<b>Cutebot caster post</b>the same print as on the Cutebot', [-6, -45, 28], (0.03, 0.30)),
        ('<b>Gear arms</b>driven (orange), idler (blue)', [-26, -30, 20], (0.03, 0.50)),
        ('<b>Cube paddle jaws</b>any of the jaws fit: ball, cube, low cube, can', [[-17, -80, 15], [25, -75, 30]], (0.03, 0.80)),
        ('<b>EV3 ball caster</b>', [0, -60, 10], (0.62, 0.90)),
    ], 'Nezha gripper with the Cutebot caster post',
       'The Nezha frame placed with its arm layer exactly where the 9 g gripper\'s is on the Cutebot, so the same post and caster fit. Jaws open 20°. Seen from the front right.')

def nezha_side():
    m = nezha_set()
    ground = box([-60, -110, -1], [60, 10, 0])
    pieces = [(m['frame'], Y), (m['motor'], K), (m['motor_nub'], O), (m['idler_nub'], B), (m['left_ext'], G), (m['right_ext'], G),
              (m['post'], P), (m['caster'], '#7d858d'), (m['pins'], D), (ground, '#bfc5cb')]
    jl, jh = bb(m['left_ext'])
    render('nezha_caster_side', pieces, [-1, 0, 0], [
        ('<b>Nezha motor</b>on top', [0, -22, 50], (0.42, 0.20)),
        ('<b>Nezha frame</b>back plate (to the robot) and the floor under the arms', [0, -2, 40], (0.04, 0.20)),
        ('<b>Post\'s back face = frame\'s front face</b>the gear teeth\'s reach + 1, as on the 9 g frame', [0, -36.3, 27], (0.42, 0.34)),
        ('<b>2L pins</b>8 mm into the frame, 8 into the post', [0, -36.3, 15], (0.04, 0.62)),
        (f'<b>Jaws {jl[2]:.1f} mm off the ground</b>as on the Cutebot', [0, -90, jl[2]], (0.78, 0.66)),
        ('<b>Ball on the ground</b>caster beam top 28 mm up', [0, -57, 0.5], (0.20, 0.90)),
    ], 'Nezha gripper with the Cutebot caster post, from the side', 'Front of the robot to the right. Orthographic, to scale.', scalebar=20)

def nezha_front():
    old = ex(TRIAL, show='old_frame', theta=20); new = ex(TRIAL, show='frame', theta=20)
    sh = np.array([-70, 0, 0])
    render('nezha_frame_front', [(old + sh, '#c9ccd0'), (new, Y)], [0, -1, 0.0001], [
        ('<b>Old</b>', [sh[0], -36, 60], (0.20, 0.13)),
        ('<b>New</b>', [0, -36.3, 60], (0.68, 0.13)),
        ('<b>Raised land, 2.1 mm proud</b>4 units wide, centred on the jaws: the post\'s back face clears the gear teeth', [14, -36.3, 18], (0.64, 0.80)),
        ('<b>2 blind pin holes, 8 deep</b>16 apart, 8 either side of the jaws\' centre: the post\'s pins', [[-8, -36.3, 15.0], [8, -36.3, 15.0]], (0.24, 0.80)),
    ], 'Nezha frame, seen straight from the front: old and new', 'Same scale. The floor under the arms is the bottom band; the motor sits on the frame above it.', scalebar=20, margin=[0.06, 0.06, 0.18, 0.24])

def nezha_top():
    floor = lambda t: t[np.all(t[:, :, 2] <= 19.05, axis=1)]   # the floor only: everything above its top face cut away
    old = floor(ex(TRIAL, show='old_frame', theta=20)); new = floor(ex(TRIAL, show='frame', theta=20))
    sh = np.array([-70, 0, 0])
    render('nezha_frame_top', [(old + sh, '#c9ccd0'), (new, Y)], [0, -0.0001, 1], [
        ('<b>Old</b>', [sh[0], -36, 19], (0.20, 0.13)),
        ('<b>New</b>', [0, -36.3, 19], (0.68, 0.13)),
        ('<b>Front of the robot</b>', None, (0.45, 0.92)),
        ('<b>2 cross holes under the land filled</b>(and the old front-edge holes) the new pin holes would break into them', [[-4.1, -30.4, 19.02], [11.9, -30.4, 19.02]], (0.64, 0.80)),
        ('<b>Re-drilled clean</b>Part Designer had left a ledge (the tab) in this hole', [-4.1, -14.4, 19.02], (0.10, 0.80)),
        ('<b>Clean now</b>the other tab was a brace beside the motor (above the floor, cut away here) seen through the hole. The brace stays', [3.9, -14.4, 19.02], (0.33, 0.80)),
        ('<b>Raised land</b>', [-14, -35.5, 19.02], (0.47, 0.70)),
    ], 'Nezha frame floor from above: old and new', 'Same scale. Only the floor under the arms: everything above its top face (the back plate, the braces beside the motor) is cut away.', scalebar=20, margin=[0.06, 0.06, 0.18, 0.24])

ROT = np.array([[0, 0, -1], [1, 0, 0], [0, -1, 0]])   # servo coordinates -> robot, as cutebot_gripper.scad on_servo()
def family():
    from PIL import ImageDraw, ImageFont
    CB, BG, SG = 'gripper/cutebot.scad', 'gripper/two_plate.scad', 'gripper/lib/servo_frame.scad'
    UNROT = np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]])   # servo_gripper.scad draws its assembly turned rotate([90, 0, 0])
    std = lambda show: ex(SG, servo='standard', show=show, ext='cube', theta=20) @ (ROT @ UNROT).T
    tiles = {
        'nezha': [(ex(TRIAL, show='frame'), Y), (ex(TRIAL, show='motor'), K)],
        '9g': [(ex(CB, show='frame', hide=['servo']), Y), (ex(CB, show='servo'), K)],
        'std': [(std('frame'), Y), (std('servo'), K)],
        'block': [(ex(BG, part='block'), B)],
        'tab': [(ex(CB, part='tab'), B)],
        'p_level': [(ex(BG, part='post', stance='level'), P)],
        'p_low': [(ex(BG, part='post', stance='low'), P)],
        'p_front': [(ex(BG, part='post', stance='front'), P)],
        'p_cutebot': [(ex(CB, part='post'), P)],
        'ball': [(ex(TRIAL, show='left_ext', ext='ball'), G), (ex(TRIAL, show='right_ext', ext='ball'), G)],
        'cube': [(ex(TRIAL, show='left_ext', ext='cube'), G), (ex(TRIAL, show='right_ext', ext='cube'), G)],
        'cube_low': [(ex(TRIAL, show='left_ext', ext='cube_low'), G), (ex(TRIAL, show='right_ext', ext='cube_low'), G)],
        'can': [(ex(TRIAL, show='left_ext', ext='can'), G), (ex(TRIAL, show='right_ext', ext='can'), G)],
    }
    TW, TH, SC = 520, 400, 3.6
    tmp = Path(tempfile.mkdtemp())
    for k, ps in tiles.items():
        render(k, ps, [-0.9, -1.35, 0.75], w=TW, h=TH, scale=SC, margin=[0.02, 0.02, 0.02, 0.02], out=tmp / f'{k}.png')
    rows = [
        ('Frames: one per motor', [('nezha', 'Nezha motor frame', 'front redone for the caster post'), ('9g', '9 g servo frame', 'the Cutebot and two-plate robot\'s frame (one print)'), ('std', 'Standard servo frame', 'the caster post does not work on it yet: redo later')]),
        ('Robot mounts', [('block', 'Two-plate robot block', 'pins between the plates and into the frame\'s back wall'), ('tab', 'Cutebot Pro tab', 'screws to the nose; pins into one wall row'), (None, 'Nezha frame mount', 'not drawn yet: its back-plate holes sit half a unit off the 9 g frame\'s')]),
        ('Caster posts: one per height', [('p_level', 'Level', 'two-plate robot'), ('p_low', 'Low', 'two-plate robot'), ('p_front', 'Front', 'two-plate robot'), ('p_cutebot', 'Cutebot', 'also fits the Nezha frame')]),
        ('Jaws: swap on every frame', [('ball', 'Ball', 'from the Nezha set'), ('cube', 'Cube', ''), ('cube_low', 'Low cube', ''), ('can', 'Can', '')]),
    ]
    pad, head, cap = 30, 52, 64
    Wd = pad * 2 + 4 * TW
    Ht = 120 + sum(head + (TH + cap) for _ in rows) + pad
    sheet = Image.new('RGB', (Wd * 2, Ht * 2), 'white'); d = ImageDraw.Draw(sheet)
    F = lambda sz, b=False: ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf' if b else '/System/Library/Fonts/Supplemental/Arial.ttf', sz * 2)
    d.text((pad * 2, 24 * 2), 'The gripper family: what combines with what', font=F(30, True), fill='#1d2226')
    d.text((pad * 2, 66 * 2), 'Every piece at the same scale, from the front right, placed as on the robot. Yellow frames, dark motors and servos (not printed), blue mounts, purple posts, green jaws.', font=F(17), fill='#555')
    y = 120
    for title, items in rows:
        d.text((pad * 2, y * 2), title, font=F(22, True), fill='#1d2226'); d.line([(pad * 2, (y + 36) * 2), ((Wd - pad) * 2, (y + 36) * 2)], fill='#c7ccd1', width=3)
        y += head
        for i, (k, name, note) in enumerate(items):
            x = pad + i * TW
            if k: sheet.paste(Image.open(tmp / f'{k}.png'), (x * 2, y * 2))
            else: d.rectangle([(x + 20) * 2, (y + 20) * 2, (x + TW - 20) * 2, (y + TH - 20) * 2], outline='#c7ccd1', width=3)
            d.text(((x + 14) * 2, (y + TH + 4) * 2), name, font=F(18, True), fill='#1d2226')
            if note: d.text(((x + 14) * 2, (y + TH + 30) * 2), note, font=F(14), fill='#555')
        y += TH + cap
    L = 20 * SC
    d.line([((Wd - pad - L) * 2, (Ht - 30) * 2), ((Wd - pad) * 2, (Ht - 30) * 2)], fill='#1d2226', width=6)
    d.text(((Wd - pad - L) * 2, (Ht - 58) * 2), '20 mm', font=F(15), fill='#1d2226')
    sheet.save(OUT / 'family.png', optimize=True); print('wrote', OUT / 'family.png')

def mount_holes():
    CB = 'gripper/cutebot.scad'
    g9 = ex(CB, show='frame', hide=['servo']); nz = ex(TRIAL, show='frame')
    sh = np.array([75, 0, 0])
    dots = []
    for x in [-16, -8, 0, 8, 16]:
        for z in [24, 32, 40, 48]:
            dots.append(box([x + 75 - 0.9, 0.0, z - 0.9], [x + 75 + 0.9, 0.4, z + 0.9]))   # on the 9 g frame's back face (y -0.5)
            dots.append(box([x - 0.9, -2.2, z - 0.9], [x + 0.9, -1.8, z + 0.9]))           # on the Nezha frame's back face (y -2.6)
    pieces = [(g9 + sh, Y), (nz, Y)] + [(d, R) for d in dots]
    render('mount_holes', pieces, [0, 1, 0.0001], [
        ('<b>9 g frame</b> (Cutebot, two-plate robot)', [75, 0, 58], (0.10, 0.13)),
        ('<b>Nezha frame</b>', [0, 0, 60], (0.62, 0.13)),
        ('<b>Red: where the mounts\' pins go</b>the Cutebot tab uses one row, the two-plate block two. On the 9 g frame every dot is in a hole', [75 - 16, 0.4, 24], (0.03, 0.86)),
        ('<b>On the Nezha frame they miss</b>its holes are 4 mm to the side (half a hole spacing) and 1.1 mm lower', [[-8, -1.8, 24], [8, -1.8, 32]], (0.55, 0.86)),
    ], 'Why the Nezha frame needs its own mount', 'Seen from behind (from the robot), same scale, both frames placed so their arms and caster posts line up.', scalebar=20, margin=[0.06, 0.06, 0.18, 0.24])

if __name__ == '__main__':
    names = sys.argv[1:] or ['nezha_iso', 'nezha_side', 'nezha_front', 'nezha_top', 'family', 'mount_holes']
    for n in names: globals()[n]()
