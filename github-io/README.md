# starter-template site

The landing page of the template, live at
<https://cadbuildr--starter-template.cadbuildr.io> and
<https://cadbuildr.github.io/starter-template/>. Vite + React; the model is
drawn with [@cadbuildr/sdk-react](https://www.npmjs.com/package/@cadbuildr/sdk-react).

## How the model gets on the page

The page shows `examples/office-sign.py`.

1. **Built when the site is published.** The CADbuildr CLI turns the example
   into a mesh, a GLB, a STEP zip and a thumbnail, with a `manifest.json` that
   lists them. From the repository root, in an environment that has the
   package's dependencies installed:

   ```sh
   cadbuildr artifact build github-io/examples/office-sign.py -o github-io/public/cadbuildr
   ```

   The page reads `cadbuildr/manifest.json` and draws
   `cadbuildr/office-sign/mesh.json`. Nothing else is downloaded.

2. **In the browser, when there is no built mesh.** The page starts Pyodide,
   installs Foundation and the `starter` wheel from `public/local-starter/`,
   runs the same example and asks the CADbuildr kernel API for the mesh. On
   the project's own site (`cadbuildr--<project>.cadbuildr.io`) that needs no
   key; anywhere else it needs a publishable key (below).

## Local dev

```sh
npm install
npm run sync-starter-wheel   # builds ../dist/*.whl and copies it into public/local-starter/
npm run dev                  # http://localhost:3009
```

## Configuration

`.env.local` (gitignored), only for the in-browser path outside cadbuildr.io:

```ini
# Publishable keyId, from https://hub.cadbuildr.com/settings
VITE_CADBUILDR_SDK_KEY_ID=<your keyId>

# Optional: another kernel API
# VITE_KERNEL_API_BASE_URL=https://...
```

## Publishing

[`.github/workflows/deploy-pages.yml`](../.github/workflows/deploy-pages.yml)
builds the site on every push to `main`, deploys it to GitHub Pages and pushes
the built files to the `gh-pages` branch. The CADbuildr site host publishes
that branch (`[tool.cadbuildr.project.site]` in `pyproject.toml`). URLs in the
build are relative, so the same files work at a domain root and under a path.
