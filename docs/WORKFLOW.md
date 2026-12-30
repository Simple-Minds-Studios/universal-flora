# Artwork production and review

## Register A — Botanical
- Pull an entry from `production/queues/botanical_model_queue.csv`.
- For 21 canonical entries, **reference existing approved botanical artwork**; do not replace it.
- For new proposals, verify species identification and diagnostic morphology, then generate a botanical plate labeled as a proposed draft.

## Register B — Cosmic
- Base the interpretation on the approved or reviewed botanical structure and the record's morphological design logic.
- Preserve existing 6 approved cosmic assets. The 15 missing original counterparts remain missing until recovered or separately authorized for replacement.
- New cosmic titles remain `proposed_cosmic_title` until approved; never promote them to `approved_cosmic_title` without review.

## Register C — Microscopic
- Use anatomical references for plausible focus (tissue, stomata, pollen, sori, veins, etc. as relevant).
- Mark as **microscopy-inspired artwork**. Not a micrograph, not measured magnification, not actual observational data.
- Study 01 / UF-V-04 Northern Maidenhair Fern (*Adiantum pedatum*) — 'Fractured Halo' established the third-register method; do not overwrite original botanical or cosmic images.

## Approval stages
1. **Proposed**: item in 200-species working inventory.
2. **Taxonomy-reviewed**: scientific name, distribution, native status, and morphology validated with references.
3. **Art-reviewed**: anatomy and artwork approved for its specific register.
4. **Approved and published**: editorial decision documented; source and attribution recorded.

All model handoffs should carry `production_plate_id`, `scientific_name`, `volume_number`, intended register, explicit status, and suggested output filename.
