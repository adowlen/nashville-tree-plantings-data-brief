# Nashville Tree Plantings - What Root Nashville Recorded, Seasons 1-8 (Machine Readable brief, 2026-12-07)

Analysis of the Root Nashville Tree Tracker public viewer layer (76,999 recorded plantings, planting seasons October 2018 to September 2026, pulled 2026-12-07): plantings by season, program, genus and species, size at planting, and recorded geography. The community planning area field is recorded on only 210 of 76,999 records and is reported on that basis only.

## Contents
- brief-draft.md - the brief
- stats.json - every figure in the brief
- sources.md - per-figure source audit
- verification.md - pre-flight audit record, methods checklist, verification ledger, story gate
- reviewer-notes.md - thesis (recorded before analysis, with documented revision) and challenge list
- charts/ - five data charts (matplotlib)
- hero.png - generated illustration with composited headline
- code/ - pull_data.py, audit.py, build_stats.py, charts.py, verify_independent.py, hero_composite.py
- data/ - trees_raw.csv (76,999 rows), audit_output.txt, pull_log.json, verify_independent_output.json

## Dependencies (matches code imports, sync gate section 10.3)
- pull_data.py: requests, pandas (plus standard library json)
- audit.py: pandas, numpy (plus standard library json, collections)
- build_stats.py: pandas, numpy (plus standard library json, collections)
- charts.py: matplotlib (plus standard library json)
- verify_independent.py: standard library only (csv, json, collections, statistics)
- hero_composite.py: Pillow (plus standard library glob)

## Reproduce
python3 code/pull_data.py && python3 code/audit.py && python3 code/build_stats.py && python3 code/verify_independent.py && python3 code/charts.py

## License
Brief text and derived data products: CC BY 4.0 (see LICENSE). Underlying records are Metro Nashville government open data.

## Reuse and citation
Please cite: Machine Readable, "Nashville tree plantings: 76,999 recorded, one program at 46.0 percent" (2026-12-07), https://github.com/adowlen/nashville-tree-plantings-data-brief

Part of Machine Readable: https://adowlen.github.io/machine-readable/
