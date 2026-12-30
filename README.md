# UNIVERSAL FLORA

### A Botanical Atlas in the Wider Frame

**Project site:** [Universal Flora — GitHub Pages](https://simple-minds-studios.github.io/universal-flora/)  
**Studio:** [Simple Minds Studios](https://simplemindsstudios.com)  
**Site identity and sharing metadata:** [Branding / favicon / Open Graph notes](docs/BRANDING.md)

> **The plant remains botanically legible while the universe becomes habitat.**

A project of [Simple Minds Studios](https://simplemindsstudios.com), exploring botanical structure across three distinct registers: **botanical illustration, microscopic interpretation, and cosmological translation**.

The core method retains recognizable plant morphology while using visual analogy to connect scales. Imagined cosmic environments are **artistic interpretations**, not astronomical observations or scientifically demonstrated mechanisms. Microscopy-inspired imagery is **not** claimed to be micrographs.

## Editorial status — 30 December 2026

| Register | Status |
| --- | --- |
| Original atlas | 21 canonical plates; canonical HTML preserved intact |
| Regional expansion | 200 species in five volumes, 40 each |
| Canonical species within master | 21 approved original records |
| Proposed species | 179 editorial proposals **not yet approved** |
| Original cosmic artworks | 6 existing; 15 missing/placeholder in canonical HTML |
| New microscopy | Experimental companion register, not retroactively canonical |

**Important:** An expanded catalog is a **production plan**, not 200 finished, scientifically validated, or approved artworks. The CSV contains editorially selected species and creative prompts; validate taxonomy, geographic distributions, ecological claims, and every image before public release.

## Regional volumes

| Volume | Region | Entries |
| --- | --- | ---: |
| I | Michigan / Great Lakes | 40 |
| II | Prairie | 40 |
| III | Desert Southwest | 40 |
| IV | Pacific / Chaparral | 40 |
| V | Appalachia / Eastern Forest | 40 |

State flowers are a possible **special sequence**, not a replacement for the regional plan.

## Repository guide

- [`data/working/`](data/working/) — 200-entry master inventory and quick index; **working**, not canonical.
- [`data/canonical/`](data/canonical/) — approved original 21 species/plate reference and original inventory; original records not overwritten.
- [`data/regions/`](data/regions/) — one CSV per regional volume, 40 entries each.
- [`production/queues/`](production/queues/) — model-specific assignments: botanical, cosmic, microscopy.
- [`atlas/canonical/`](atlas/canonical/) — complete original approved 21-plate HTML snapshot, including embedded artwork; preserved byte-for-byte.
- [`atlas/archive/`](atlas/archive/) — earlier HTML edition, archival, not the canonical replacement.
- [`docs/`](docs/) — production rules, evidence labels, original notes and roadmap.
- [`scripts/validate_catalog.py`](scripts/validate_catalog.py) — invariant checks on master inventory.

## Working rules

1. Keep the approved original 21 plate IDs, species names, cosmic titles, and assets unchanged until a separately reviewed revision is authorized.
2. For proposed records, a plausible name, distribution, or morphological description is **not** a verified scientific claim.
3. Botanical images must preserve diagnostic form. The cosmic counterpart **inherits that morphology**, instead of using generic galaxy art.
4. The microscopic register uses structural interpretation and must disclose that it is not observational imaging. No simulated magnification label may be presented as measured.
5. Credit original image creators, preserve source files, record tool/prompt and production date, and keep approved assets separate from works in progress.
6. Publication is a curatorial decision; adding files to a repository does not constitute approval.

See [Working protocol](docs/WORKFLOW.md) and [Scientific and provenance rules](docs/PROVENANCE.md).

**License:** Not yet specified. All rights reserved pending an explicit studio licensing decision; do not assume the data, prompts, or artworks are openly licensed.
