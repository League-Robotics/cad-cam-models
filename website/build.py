# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "pyyaml", "pillow", "hugo==0.171.2"]
# ///
"""Build the 3d.busboom.org site into website/www.

Usage: uv run website/build.py [--parts-only] [--only SLUG ...]

--parts-only builds the parts' files and stops before Hugo, so several can run at once.

Every part is one file, content/parts/<slug>.md. Its front matter names the
pieces of the 3D model and the STL files to offer (README.md has the fields).
For each part this script
  1. exports the pieces with OpenSCAD (cached in .cache until a source changes),
  2. draws the isometric picture, and one of each download, in headless Chrome,
  3. for a finished page (one with downloads): packs the model for the turntable and the
     full viewer (tools/viewer3d, the Robot Garage viewer), writes the downloads
     as binary STL and a zip of them all,
then runs Hugo and writes www/version.json.
"""
import base64, concurrent.futures as cf, datetime, hashlib, io, json, os, re, shutil, struct, subprocess, sys, tempfile, zipfile
from pathlib import Path

import numpy as np
import yaml
from PIL import Image

SITE = Path(__file__).resolve().parent
REPO = SITE.parent
CACHE, GEN, WWW = SITE / '.cache', SITE / 'generated', SITE / 'www'
OPENSCAD = os.environ.get('OPENSCAD') or shutil.which('openscad') or '/Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD'
CHROME = os.environ.get('CHROME', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
# Where `repo:` in a part's front matter points. The parts of other repos are only
# built on a machine that has them checked out beside this one.
PROJECTS = REPO.parent.parent / 'robot-projects'
REPOS = {'gears': REPO, 'carvera': PROJECTS / 'carvera', 'ender': PROJECTS / 'ender',
         'usb-power-switch': PROJECTS / 'usb-power-switch', 'watch-display': PROJECTS / 'watch-display',
         'camera-badge': PROJECTS / 'esp32-s3-cam-ov' / 'case'}
LICENSE = """{title}, from https://3d.busboom.org

To the extent possible under law, Eric Busboom has waived all copyright and
related or neighboring rights to these files. You can copy, change, print and
sell them, for any purpose, without asking and without giving credit.

CC0 1.0 Universal: https://creativecommons.org/publicdomain/zero/1.0/
"""


def die(msg):
    sys.exit(f'build: {msg}')


# ---------- meshes ----------
def read_stl(path):
    """Triangles as an (n, 3, 3) float array, from a binary or ASCII STL."""
    b = Path(path).read_bytes()
    if len(b) >= 84 and len(b) == 84 + 50 * struct.unpack('<I', b[80:84])[0]:
        rec = np.dtype([('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')])
        return np.frombuffer(b, dtype=rec, offset=84)['v'].astype(np.float64)
    v = re.findall(rb'vertex\s+(\S+)\s+(\S+)\s+(\S+)', b)
    if not v:
        die(f'{path}: no triangles')
    return np.array(v, dtype=np.float64).reshape(-1, 3, 3)


def stl_bytes(t):
    n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
    n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
    rec = np.zeros(len(t), dtype=[('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')])
    rec['n'], rec['v'] = n, t
    return b'3d.busboom.org, millimetres'.ljust(80) + struct.pack('<I', len(t)) + rec.tobytes()


def scad_value(v):
    return json.dumps(v) if not isinstance(v, float) else repr(v)


def export(repo, scad, defs):
    """One OpenSCAD export; redone when the arguments or any file it read changed."""
    src = REPOS[repo] / scad
    if not src.exists():
        die(f'missing {src}')
    args = [f'{k}={scad_value(v)}' for k, v in sorted(defs.items())]
    key = hashlib.sha256(json.dumps([repo, scad, args]).encode()).hexdigest()[:16]
    out, deps = CACHE / 'stl' / f'{key}.stl', CACHE / 'stl' / f'{key}.json'
    if out.exists() and deps.exists():
        files = json.loads(deps.read_text())
        if all(os.path.exists(f) and os.path.getmtime(f) == m for f, m in files.items()):
            return out
    out.parent.mkdir(parents=True, exist_ok=True)
    mk = out.with_suffix('.d')
    r = subprocess.run([OPENSCAD, '--backend=manifold', '--export-format=binstl', '-o', str(out), '-d', str(mk),
                        *[x for a in args for x in ('-D', a)], str(src)], capture_output=True, text=True)
    if r.returncode or not out.exists() or re.search(r'^ERROR', r.stderr, re.M):
        out.unlink(missing_ok=True)
        die(f'{scad} {args} failed:\n{r.stderr[-2000:]}')
    for w in re.findall(r'^WARNING.*', r.stderr, re.M)[:3]:
        print(f'  {scad} {args}: {w}')
    names = re.split(r'(?<!\\)\s+', mk.read_text().replace('\\\n', ' ').split(':', 1)[1].strip())
    files = {n.replace('\\ ', ' ') for n in names if n} | {str(src)}
    deps.write_text(json.dumps({f: os.path.getmtime(f) for f in files if os.path.exists(f)}))
    mk.unlink()
    print(f'  exported {scad} {" ".join(args)}')
    return out


def source(item, part):
    """The triangles of a piece or a download: `stl:` is a file, `scad:` + `set:` an export."""
    repo = item.get('repo', part.get('repo', 'gears'))
    if 'stl' in item:
        return read_stl(REPOS[repo] / item['stl'])
    return read_stl(export(repo, item['scad'], item.get('set', {})))


# ---------- the model, packed as tools/viewer3d/pack.py does ----------
def b64(b):
    """Base64 with a space every 16 characters (atob skips them). Unbroken, the triangle
    numbers can spell something like an AWS key id, and the deploy check refuses the site."""
    s = base64.b64encode(b).decode()
    return ' '.join(s[i:i + 16] for i in range(0, len(s), 16))


def pack(meshes):
    big = max(np.abs(t).max() for t in meshes.values())
    q = 0.004 if big < 131 else 0.01 if big < 327 else 0.02
    out = {}
    for name, t in meshes.items():
        uniq, inv = np.unique(np.round(t.reshape(-1, 3) / q).astype(np.int32), axis=0, return_inverse=True)
        idx = inv.reshape(-1).astype('<u2' if len(uniq) < 65536 else '<u4')
        out[name] = {'p': b64(uniq.astype('<i2').tobytes()),
                     'i': b64(idx.tobytes()), 'w': idx.itemsize}
    return q, out


def size_text(t):
    d = t.reshape(-1, 3).max(0) - t.reshape(-1, 3).min(0)
    return ' × '.join(f'{x:.1f}'.removesuffix('.0') for x in d)


def model_js(title, sub, pieces, meshes, extra):
    """The data both the turntable and the viewer load: MESH_Q, VIEW, MESHES."""
    allv = np.concatenate([meshes[p['id']].reshape(-1, 3) for p in pieces])
    lo, hi = allv.min(0), allv.max(0)
    prints = np.concatenate([meshes[p['id']] for p in pieces if not p.get('bought') and p.get('mode') != 'off'])
    groups = {}
    for p in pieces:
        item = {k: p[k] for k in ('id', 'label', 'note', 'mode', 'move') if k in p}
        groups.setdefault(p.get('group', 'Prints'), []).append({**item, 'meshes': [[p['id'], p['color']]]})
    view = {'target': ((lo + hi) / 2).round(2).tolist(), 'lo': lo.round(2).tolist(), 'hi': hi.round(2).tolist(),
            'dist': round(2.0 * float(np.linalg.norm(hi - lo)), 1), 'axes': extra.get('axes', []),
            'ends': extra.get('ends', ['Left', 'Right']), 'variant': '', 'title': title, 'sub': sub,
            'dims': f'{size_text(prints)} mm outside (x × y × z)', 'iso': extra.get('iso', [-1.0, -1.55, 1.05]),
            'groups': [{'name': n, 'items': i} for n, i in groups.items()]}
    q, packed = pack(meshes)
    return (f'const MESH_Q={q:g};const VIEW={json.dumps(view, ensure_ascii=False)};'
            f'const MESHES={json.dumps(packed, separators=(",", ":"))};')


def viewer_page(title):
    """The Robot Garage viewer, unchanged except that it loads this site's copies of everything."""
    page = (REPO / 'tools/viewer3d/template.html').read_text()
    swaps = [
        (r'<link rel="preconnect"[^>]*>\n<link rel="stylesheet"[^>]*>', '<link rel="stylesheet" href="/css/fonts.css">'),
        (r'<script src="https://cdn[^"]*three\.min\.js">', '<script src="/vendor/three-0.147.0.min.js">'),
        (r'<script src="https://cdn[^"]*OrbitControls\.js">', '<script src="/vendor/OrbitControls-0.147.0.js">'),
        (r'<script>/\*DATA\*/</script>', '<script src="model.js"></script>'),
        (r'<a href="\./">All views</a>', '<a href="./" target="_top">Files and description</a>'),
        (r'iso:   \[[^\]]*\]', 'iso: VIEW.iso'),
        (r'/\*TITLE\*/', title.replace('\\', '')),
        (r'\n<!-- The Robot Garage 3D viewer.*?-->', ''),
    ]
    for pat, new in swaps:
        page, n = re.subn(pat, lambda _: new, page, flags=re.S)
        if not n:
            die(f'tools/viewer3d/template.html changed: {pat!r} not found')
    return page


# ---------- pictures ----------
def picture(js, out, w=880, h=660):
    """Draw a model.js in render/still.html with headless Chrome; cached on what it draws."""
    still = (SITE / 'render/still.html').read_text() + (SITE / 'static/js/scene.js').read_text()
    cached = CACHE / 'pic' / (hashlib.sha256(f'{w}x{h}{still}{js}'.encode()).hexdigest()[:20] + '.webp')
    if not cached.exists():
        cached.parent.mkdir(parents=True, exist_ok=True)
        # the window is at least 640 wide: Chrome crops the picture below about 500
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
            t = Path(t)
            (t / 'model.js').write_text(js)
            page = (SITE / 'render/still.html').read_text().replace('@SITE@', (SITE / 'static').as_uri())
            (t / 'still.html').write_text(page)
            subprocess.run([CHROME, '--headless=new', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
                            '--allow-file-access-from-files', '--hide-scrollbars', '--no-first-run', f'--user-data-dir={t}/profile',
                            '--default-background-color=00000000', '--force-device-scale-factor=2', '--virtual-time-budget=20000',
                            f'--window-size={max(w, 640)},{max(w, 640) * h // w}', f'--screenshot={t}/shot.png',
                            (t / 'still.html').as_uri() + f'#{max(w, 640)},{max(w, 640) * h // w}'],
                           capture_output=True, timeout=180)
            if not (t / 'shot.png').exists():
                die(f'Chrome drew no picture for {out}')
            im = Image.open(t / 'shot.png').convert('RGBA')
            if im.getchannel('A').getextrema()[1] == 0:
                die(f'the picture for {out} is empty')
            im.resize((w, h), Image.LANCZOS).save(cached, quality=86, method=6)
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(cached, out)


# ---------- a part ----------
def front_matter(path):
    m = re.match(r'---\n(.*?)\n---\n', path.read_text(), re.S)
    return yaml.safe_load(m.group(1)) if m else die(f'{path}: no front matter')


def build_part(path):
    slug, part = path.stem, front_matter(path)
    if slug in {p.name for p in (SITE / 'static').iterdir()} | {'healthz', 'version.json', 'index.html', '404.html'}:
        die(f'{slug}: that name is taken by the site itself')
    out = GEN / 'static' / slug
    model = part['model']
    pieces = model['pieces']
    for i, p in enumerate(pieces):
        p.setdefault('id', f'piece{i}')
        p.setdefault('label', p['id'])
    meshes = {p['id']: source(p, part) for p in pieces}
    js = model_js(part['title'], part['summary'], pieces, meshes, model)
    shown = [p for p in pieces if p.get('mode') != 'off']
    picture(model_js('', '', shown, {p['id']: meshes[p['id']] for p in shown}, model), out / 'iso.webp')
    prints = np.concatenate([meshes[p['id']] for p in shown if not p.get('bought')])
    data = {'size': part.get('size') or size_text(prints)}
    if part.get('downloads'):
        (out / 'files').mkdir(parents=True, exist_ok=True)
        (out / 'model.js').write_text(js)
        (out / 'viewer.html').write_text(viewer_page(part['title']))
        data['files'] = []
        with zipfile.ZipFile(out / f'{slug}.zip', 'w', zipfile.ZIP_DEFLATED) as z:
            for d in part['downloads']:
                t = source(d, part)
                b = stl_bytes(t)
                (out / 'files' / f"{d['name']}.stl").write_bytes(b)
                z.writestr(f"{slug}/{d['name']}.stl", b)
                one = [{'id': 'p', 'label': '', 'color': d.get('color', '#e8c547')}]
                picture(model_js('', '', one, {'p': t}, {'iso': d.get('iso', [-1.0, -1.55, 1.05])}),
                        out / 'files' / f"{d['name']}.webp", 320, 240)
                data['files'].append({'name': d['name'], 'size': size_text(t), 'bytes': len(b)})
            z.writestr(f'{slug}/LICENSE.txt', LICENSE.format(title=part['title']))
        data['zip_bytes'] = (out / f'{slug}.zip').stat().st_size
        data['model_bytes'] = (out / 'model.js').stat().st_size
    (GEN / 'data/parts').mkdir(parents=True, exist_ok=True)
    (GEN / 'data/parts' / f'{slug}.json').write_text(json.dumps(data))
    print(f'{slug}: {data["size"]} mm, {len(pieces)} pieces' + (f', {len(data["files"])} files' if 'files' in data else ''))


def main():
    only = sys.argv[sys.argv.index('--only') + 1:] if '--only' in sys.argv else None
    paths = sorted(p for p in (SITE / 'content/parts').glob('*.md') if p.stem != '_index')
    if only:
        paths = [p for p in paths if p.stem in only]
    else:
        shutil.rmtree(GEN, ignore_errors=True)
    with cf.ThreadPoolExecutor(6) as ex:
        for f in [ex.submit(build_part, p) for p in paths]:
            f.result()

    if '--parts-only' in sys.argv:
        return
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], cwd=REPO, capture_output=True, text=True).stdout.strip()
    version = f'{datetime.datetime.now():%Y%m%d-%H%M%S}-{commit or "nogit"}'
    shutil.rmtree(WWW, ignore_errors=True)
    subprocess.run(['hugo', '--source', str(SITE), '--destination', str(WWW), '--minify'], check=True)
    (WWW / 'version.json').write_text(json.dumps({'version': version}) + '\n')
    size = sum(f.stat().st_size for f in WWW.rglob('*') if f.is_file())
    print(f'built {WWW} version {version}, {size / 1e6:.1f} MB')


if __name__ == '__main__':
    main()
