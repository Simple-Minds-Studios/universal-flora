#!/usr/bin/env python3
"""Check data invariants. No third-party dependencies."""
from collections import Counter
from pathlib import Path
import csv,sys
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/'data/working/universal_flora_200_regional_master.csv'
with p.open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
errors=[]
if len(rows)!=200:errors.append(f'Expected 200 rows; got {len(rows)}')
vol=Counter(r['volume_number'] for r in rows)
if vol!={x:40 for x in 'I II III IV V'.split()}: errors.append(f'Volumes should have 40 each: {dict(vol)}')
names=[r['scientific_name'].strip().lower() for r in rows]
if len(set(names))!=len(names): errors.append('Duplicate scientific names in working inventory')
ids=[r['production_plate_id'].strip() for r in rows]
if len(set(ids))!=len(ids): errors.append('Duplicate production plate IDs')
canonical=[r for r in rows if r['catalog_status'].startswith('CANONICAL')]
if len(canonical)!=21: errors.append(f'Expected 21 canonical records; got {len(canonical)}')
proposed=[r for r in rows if r['catalog_status'].startswith('PROPOSED')]
if len(proposed)!=179: errors.append(f'Expected 179 proposed records; got {len(proposed)}')
orig=ROOT/'data/canonical/universal_flora_canonical_21_model_reference.csv'
with orig.open(encoding='utf-8-sig',newline='') as f: original=list(csv.DictReader(f))
keys=['record_id','scientific_name','approved_cosmic_title']
a={r['record_id']:r for r in canonical};b={r['record_id']:r for r in original}
if a.keys()!=b.keys(): errors.append('Canonical ID set differs from original 21 reference')
for id in a.keys()&b.keys():
 for key in keys[1:]:
  if a[id][key]!=b[id][key]:errors.append(f'{id}: canonical {key} diverged')
cosmic=Counter(r['cosmic_art_status'] for r in canonical)
if cosmic['EXISTING — embedded in canonical HTML']!=6:errors.append('Expected 6 existing original cosmic artworks')
if cosmic['MISSING — invalid placeholder in canonical HTML']!=15:errors.append('Expected 15 missing original cosmic counterparts')
if errors:
 for x in errors:print('ERROR:',x,file=sys.stderr)
 sys.exit(1)
print('PASS: 200 species, five 40-row volumes, 21 intact canonical, 179 proposed, 6 existing / 15 missing cosmic.')
