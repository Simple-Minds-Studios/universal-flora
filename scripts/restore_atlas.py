#!/usr/bin/env python3
"""Reconstruct the two original Universal Flora HTML atlases from upload parts.

The part files are compressed transport objects and never substitute for
canonical HTML; SHA-256 validation makes this restoration byte-exact.
"""
from __future__ import annotations

from hashlib import sha256
from pathlib import Path
import gzip

ROOT = Path(__file__).resolve().parents[1]
ATLAS = ROOT / "atlas"
SOURCES = {
    "archive": (
        "archive/universal_flora_state_edition_v1.html",
        11,
        7057300,
        "0521902767a835fb350f2f78d2409e4d3fa9dce2c473abd7288a13875f608e6c",
    ),
    "canonical": (
        "canonical/universal_flora_final_canonical.html",
        27,
        16721920,
        "9678c58362487cb811912230444a16289452ebc24c4bc27543d39e6ce9258fea",
    ),
}


def main() -> None:
    for key, (relative, expected_parts, expected_bytes, expected_sha) in SOURCES.items():
        source_dir = ATLAS / "source-parts" / key
        parts = sorted(source_dir.glob(f"{key}-*.part"))
        if len(parts) != expected_parts:
            raise SystemExit(
                f"ERROR {key}: expected {expected_parts} parts; found {len(parts)}"
            )
        combined = b"".join(part.read_bytes() for part in parts)
        restored = gzip.decompress(combined)
        digest = sha256(restored).hexdigest()
        if len(restored) != expected_bytes or digest != expected_sha:
            raise SystemExit(
                f"ERROR {key}: restored data failed verification "
                f"(bytes={len(restored)}, SHA-256={digest})"
            )
        destination = ATLAS / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(restored)
        print(f"PASS: restored {destination.relative_to(ROOT)} "
              f"({len(restored):,} bytes; SHA-256 {digest})")


if __name__ == "__main__":
    main()
