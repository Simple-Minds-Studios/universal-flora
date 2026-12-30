# Volume I — production intake (30 December 2026)

**Status: staged for editorial review; not published or approved.**

Volume I covers five Michigan / Great Lakes species (UF-I-01 through UF-I-05), with three registers per species: microscopy-inspired, botanical, and cosmic.

- **14/15 original image files verified by SHA-256** against the submitted production-records JSON.
- **5/5 botanical** plates verified, including UF-I-04 extracted byte-for-byte from the preserved canonical HTML.
- **5/5 cosmic** plates verified; new work remains pending review.
- **4/5 microscopy-inspired** plates verified; new work remains pending review.
- **Missing:** `UF-I-04-microscopic.webp` (White Water Lily). Expected SHA-256: `e63d69d8dbffef6b60de37c34d19a716c979e61d9b782d653c44abf5baf35e71` (629240 bytes).
- Review two identified plate-text defects before public release.

**Editorial safeguard:** Do not overwrite `atlas/canonical/`, `atlas/archive/`, or `docs/index.html`. The site's GitHub Pages landing page already exists under `docs/`. The future Volume I gallery should be a separate `docs/volume-i/` page linked from the existing homepage.

**Important:** This status commit tracks production intake only; it does **not** include the artwork binaries and does **not** activate the gallery. The 14-image verified package is a separate review deliverable awaiting upload and editorial approval.