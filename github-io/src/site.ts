/**
 * What the page needs to know about where it is served.
 *
 * The same build is published on GitHub Pages (under a path) and on
 * `https://cadbuildr--starter-template.cadbuildr.io` (at the root), so every URL of a
 * file that ships with the page is resolved against the page itself.
 */
import type { SerializedMeshPayload } from '@cadbuildr/sdk-react'

/** URL of a file that ships next to `index.html`. */
export function siteUrl(path: string): string {
  return new URL(path, document.baseURI).href
}

/**
 * Foundation 0.4+ has a compiled core, so PyPI has no wheel a browser can
 * install. Each release is also built for Pyodide (wasm) and hosted here.
 */
export const FOUNDATION_VERSION = '0.4.2'
export const FOUNDATION_WHEEL_URL =
  'https://storage.googleapis.com/cadbuildr-pyodide-wheels/cadbuildr-foundation/' +
  `cadbuildr_foundation-${FOUNDATION_VERSION}-cp39-abi3-emscripten_4_0_9_wasm32.whl`

/**
 * kernel-api serves CADbuildr's own project sites
 * (`https://cadbuildr--<project>.cadbuildr.io`) without a key. An SDK key is
 * tied to the exact origins it lists, so the key built into the page is only
 * used elsewhere (GitHub Pages).
 */
export const ON_CADBUILDR_SITE = /^cadbuildr--[a-z0-9-]+\.cadbuildr\.io$/.test(window.location.hostname)

/**
 * `CadbuildrProvider` asks for a key or a token. On a CADbuildr project site
 * it gets this placeholder token and a fetch that leaves the header out.
 */
export const KEYLESS_TOKEN = 'cadbuildr-site'
export const keylessFetch: typeof fetch = (input, init) => {
  const headers = new Headers(init?.headers)
  headers.delete('authorization')
  return fetch(input, { ...init, headers })
}

/**
 * The mesh of one example as built when the site was published
 * (`cadbuildr artifact build examples/<id>.py -o public/cadbuildr`), or null
 * when this copy of the site has none. It has the shape kernel-api answers,
 * so `MeshGroup` draws both.
 */
export async function loadBuiltMesh(id: string): Promise<SerializedMeshPayload | null> {
  try {
    const manifestUrl = siteUrl('cadbuildr/manifest.json')
    const response = await fetch(manifestUrl)
    if (!response.ok) return null
    const manifest = (await response.json()) as {
      version?: number
      entries?: { id: string; artifacts: { mesh: { url: string } } }[]
    }
    const entry = manifest.version === 1 ? manifest.entries?.find((e) => e.id === id) : undefined
    if (!entry) return null
    const mesh = await fetch(new URL(entry.artifacts.mesh.url, manifestUrl))
    return mesh.ok ? ((await mesh.json()) as SerializedMeshPayload) : null
  } catch {
    return null
  }
}
