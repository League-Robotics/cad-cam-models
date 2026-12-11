# Agent notes: cad-cam-models

Read [README.md](README.md) for the layout, parts and tools.

## Robot Garage wiki

This project is listed on the Robot Garage wiki under CAD Design Projects:
http://robot-garage.home/cad-design-projects/lego-robot-parts. Keep that page current
when the project changes (how: http://robot-garage.home/agents). Read the
design guidelines, tips and tricks first:
http://robot-garage.home/cad-design-projects/guidelines, and add any new
standing rule from Eric there, dated, as well as here.

The milled boards in `pcb/` have their own wiki page:
http://robot-garage.home/cad-design-projects/milled-pcbs.

## Website (3d.busboom.org)

The source is `website/` (field reference: [website/README.md](website/README.md)).
Each part is one file, `website/content/parts/<slug>.md`, and the files there are
the list of what is published. A part is at `https://3d.busboom.org/<slug>/`; never
rename a slug once it is live. Leave out `archive/`, test pieces and scratch pages.

Rebuild and check:

1. `uv run website/build.py` builds `website/www` (`--only SLUG ...` for some parts).
2. `bash website/run.sh` builds and runs it in Docker at http://127.0.0.1:8782.
3. `make -C /Volumes/Proj/proj/home-projects/busboom-home-network/services/3d-site check`
   (add `test` to run the container test too).

Publish: show Eric the local site and wait for his approval. Then send a
busboom-home-network session: "Deploy 3d-site version `<version>`. Changed: `<one or
two lines>`. Checked locally at http://127.0.0.1:8782." The version is in
`website/www/version.json`. Never deploy to the public server from here, and keep
secrets and server access out of this repo.

## Standing rules

- The website's STL downloads are CC0 1.0; parts from Eric's other CAD
  projects, and draft designs labelled as drafts, may appear (Eric, 2026-12-09).
