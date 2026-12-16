# starter-template

The starting point for a CAD project in Python with
[CADbuildr](https://cadbuildr.com): a small package with two parts, a round
sign plate and a spacer, and the `CadbuildrSign` assembly that joins three
spacers to the plate's mounting holes with anchors.

![The CADbuildr office sign, rendered in the CADbuildr Prototype app](preview.png)

- Site: <https://cadbuildr--starter-template.cadbuildr.io>
- Hub: <https://hub.cadbuildr.com/projects/cadbuildr/starter-template>

## Get started

```bash
git clone https://github.com/cadbuildr/starter-template.git
cd starter-template
uv sync
```

Open the folder in [CADbuildr Prototype](https://cadbuildr.com/downloads)
(File → Open folder) and press **Play** on `starter/office_sign_assy.py`. Edit
the file and press Play again to see the change.

Without Prototype, the file still runs as a plain script:

```bash
uv run python starter/office_sign_assy.py
```

## What's in here

```
├── starter/
│   ├── cadbuildr_plate_part.py   the plate: logo and name cut through, 3 mounting holes, anchors mount_0..2
│   ├── spacer_part.py            a spacer with a screw hole, anchor top
│   └── office_sign_assy.py       the assembly: each spacer's top joined to a mount_<i>
├── tests/                        pytest checks of the parts and joints
├── github-io/                    the project site (Vite + React)
└── pyproject.toml
```

## How the parts fit

An anchor is a named frame on a part. The plate puts one under each mounting
hole (`mount_0`, `mount_1`, `mount_2`, Z out of the back face); the spacer
has one on its top face (`top`). The assembly joins them:

```python
self.add_joint(RigidJoint(parent_anchor=plate.anchor("mount_0"), child_anchor=spacer.anchor("top"), flip=True))
```

The holes and the anchors come from the same `mount_points()`, so if you move
a hole, its spacer moves with it.

## Edges: chosen one by one

Nothing is filleted wholesale. Each edge treatment picks its edges with an
`EdgeFinder` and says why: the plate's front rim gets a 0.6 mm chamfer (the
edge people see and touch; the back rim sits on the wall), and the spacer's
screw hole gets a 0.5 mm lead-in at both ends.

## Make it your own

1. Rename `starter/` to your package and update `pyproject.toml`
   (`[project].name`, `[tool.hatch.build.targets.wheel].packages`).
2. Write your parts. A part is a class that adds operations (sketches,
   extrusions, fillets…) to itself and anchors where other parts attach.
3. Assemble them with joints between anchors.
4. Keep `github-io/` for a site of your own: `.github/workflows/deploy-pages.yml`
   builds it on every push to `main` and pushes it to the `gh-pages` branch.
   This repository's own site is published from that branch by the
   CADbuildr site host (`[tool.cadbuildr.project.site]` in `pyproject.toml`).

## Develop

```bash
uv sync
uv run pytest
```

## License

MIT. Fork freely.
