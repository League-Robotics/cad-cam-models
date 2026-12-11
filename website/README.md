# The 3d.busboom.org site

A Hugo site of our printable parts: a home page of isometric pictures, and a page
per part with a turntable, the full 3D viewer in a pop-up, and the STL files.

```bash
bash website/run.sh     # build, then run in Docker at http://127.0.0.1:8782
```

It needs `uv`, Docker, OpenSCAD and Google Chrome. Hugo comes with `uv`.
The first build takes a few minutes; after that only changed models are exported again.

This repo builds the site and runs it locally. The network repo checks it and publishes it.
What it requires of this folder is in that repo, `services/3d-site/README.md`.

## Adding or finishing a part

One file, `content/parts/<slug>.md`. The slug is the public link, `/<slug>/`: never rename it.

| Field | What |
|---|---|
| `title`, `summary` | The card's name and its one or two sentences |
| `group`, `weight` | Which section of the home page (`hugo.toml`), and the order in it |
| `status: draft` | Marks a design that isn't proven |
| `repo` | Where the models are, when not here (`REPOS` in `build.py`) |
| `size` | Replaces the measured outside size |
| `model.pieces` | The model in its assembled position: `color`, and `scad` + `set` (OpenSCAD variables) or `stl`. Also `id`, `label`, `note`, `group`, `mode` (on, ghost, off) and `move` (1 rises, -1 drops with Explode) for the viewer, and `bought: true` for what isn't printed |
| `model.iso` | The direction the picture is taken from |
| `downloads` | The STL files: `name` (file name), `title`, `set_name` (heading), `note`, and `stl` or `scad` + `set` |
| `facts`, `hardware`, `source` | The table beside the turntable, and the link to the source |

A part without `downloads` is only a card. To finish one, add `downloads` and the text, give the
pieces labels, and delete its `build: render: never` lines.
[gripper-9g-servo.md](content/parts/gripper-9g-servo.md) and [tilt-table.md](content/parts/tilt-table.md) are the examples.

The site is public. Leave out other companies' models (motors, boards, casters) unless their terms allow it,
and any private names, addresses or paths.

## Files

| | |
|---|---|
| `build.py` | Exports, packs, draws and runs Hugo. Writes `www/`, `generated/` and `.cache/` (none in git) |
| `layouts/`, `static/` | Templates, styles, the turntable (`js/part.js`, `js/scene.js`), three.js and the fonts |
| `render/still.html` | The page headless Chrome draws the pictures with |
| `Dockerfile`, `nginx.conf`, `docker-compose.yml` | The container |

The full viewer is `tools/viewer3d/template.html`; `build.py` only points it at this site's copies of its files.
