# Universal Flora web identity and sharing metadata

The landing page is at `https://simple-minds-studios.github.io/universal-flora/`. GitHub Pages should be configured with source **Deploy from a branch**, branch `main`, folder **/docs**.

## Implemented in /docs
- Responsive `index.html` with clear scientific versus artistic status
- HTML title, description, robots, canonical URL, color theme, CreativeWork JSON-LD
- Open Graph title, description, site name, canonical URL and image for Facebook, iMessage, and other link unfurlers
- X/Twitter large-summary card and description
- SVG favicon, 16/32 PNG favicons, multi-size favicon.ico
- 180x180 PNG Apple touch icon and a 192x192 PNG icon with a web manifest
- Pages-friendly 404 page and robots.txt

## Social-preview image provenance
The page's image metadata presently points at the GitHub-generated repository card:
`https://opengraph.githubassets.com/1/Simple-Minds-Studios/universal-flora`
This is a **temporary public fallback**, not a copy of the final bespoke Universal Flora image. Replace both the `og:image` and `twitter:image` values in `docs/index.html` with the same absolute HTTPS URL once the studio's original JPEG social-preview artwork is committed to `docs/`. Apple Messages doesn't have its own dedicated card icon; it reads Open Graph and browser/Apple icons.

GitHub's **repository-level** Social preview is a separate setting. Upload the reviewed JPEG under **Settings → General → Social preview**. It cannot be changed with the current connector.

## Repository-level settings
The repo already has a suitable description; the homepage metadata field is blank and topics currently only list botanical and botany. In GitHub's About panel, set website to `https://simple-minds-studios.github.io/universal-flora/` and optionally add topics `botanical-art`, `scientific-illustration`, `cosmic-art`, `digital-atlas`, `simple-minds-studios` (pending studio approval). The connector doesn't expose repository-settings mutations.

## Rights
No license has been selected. Do not automatically add an open-source license to the artwork, inventory, prompts, or designs.

## Verification
1. Confirm GitHub Pages deploys at the site URL with no 404.
2. Open `favicon.svg`, `favicon.ico`, `apple-touch-icon.png`, `site.webmanifest`.
3. View page source: title, description, canonical, `og:*`, `twitter:*` and icon links.
4. Test link sharing in Apple Messages and Facebook after deployment; card caches may need a refresh.
