# Universal Flora — 200-Species Regional Production Plan

Status: EDITORIAL EXPANSION, NOT an approved 200-plate atlas. Created 2026-12-30.

## Structure

- Original five regional volumes are preserved, each now expanded to 40 species / 40 working plate IDs.
- 21 original approved canonical plates are carried forward with original data, names, IDs and approved cosmic titles unchanged.
- 179 NEW species have prospective IDs and creative briefs, but do NOT claim canonical approval.
- No duplicate scientific species names across the entire set (200 unique binomials).
- Existing artwork stays in its own approved files. This CSV does not generate or replace any images.
- The 15 missing cosmic counterparts in the original 21 remain MISSING, not falsely flagged complete.
- V-05 Eastern Hemlock / Needle Cathedral and V-06 Bloodroot / First Light are recovered as proposals reserved in prior discussions.
- Historical original-pilot subjects Eastern White Pine, Dwarf Lake Iris, Sweet Crabapple and Great Mullein are included as proposed additions to Michigan/Great Lakes. White Trillium remains in Volume V; no duplicate generated.
- Great Mullein (Verbascum thapsus) is naturalized/introduced, included only to preserve historical lineage; not to be labeled native.
- Cultivated apple blossom (Malus domestica) and original Agave americana canonical names are not retconned or silently changed.

## Role split

- Botanical image model: use `botanical_model_prompt`; do not overwrite 21 existing botanical assets. For 179 proposals, create image and submit for botanical/taxonomy review.
- Cosmic image model: use `cosmic_model_prompt`; build on the accepted botanical anatomy. Preserve six existing cosmic assets. Recover 15 missing originals where possible before replacement.
- Microscopy model: use `microscopy_model_prompt`; output art inspired by plausible cellular or reproductive anatomy. Never call these micrographs or measured magnification.
- Each model returns filename matching the corresponding `suggested_*_filename`, plus the `production_plate_id`.
- For newly proposed species, `proposed_cosmic_title` is a working title and `approved_cosmic_title` stays blank until curatorial approval.

## Scientific review

Species names, distribution and native status for new rows were selected editorially. They have NOT been checked individually against an authoritative taxonomic database. Before public release, validate each entry with reference portals in the CSV. Ecosystems described are representative, not a geolocation or guarantee of presence in a specific county. State flowers are a separate future project.

Useful portals:
- Michigan Flora — https://michiganflora.net/
- MSU regional lists — https://www.canr.msu.edu/nativeplants/plant_facts/local_info/
- Lady Bird Johnson Wildflower Center — https://www.wildflower.org/plants/
- Calflora — https://www.calflora.org/
- USDA PLANTS — https://plants.sc.egov.usda.gov/home/

## CSV format

The comprehensive master has 52 columns: 30 fields retained from the prior canonical CSV plus 22 extra production/validation fields. CSV is UTF-8 with BOM for convenient Excel import. Five 40-species CSVs have identical columns; all can be concatenated and keyed by `production_plate_id`. `record_order` runs from 1–200. A shorter quick index provides 19 sortable fields. Three additional model-queue CSV files (botanical, cosmic, microscopy) each contain all 200 entries with only the relevant model prompt, dependency filename and review status. UF-V-04 microscopy companion was submitted as Study 01 in chat but is not yet approved for canonical incorporation.
