# Verification - Nashville Root Nashville Tree Plantings brief, 2026-12-07

Python environment: system python3 (pandas, numpy, requests, matplotlib, Pillow verified importing together at run start; same interpreter as the 2026-12-04 package).

## Thesis (story gate 13.1, recorded before the full analysis, in reviewer-notes.md)
Original thesis recorded before analysis, and the revised thesis after the planning-area finding, are both recorded in reviewer-notes.md. The findings support the revised thesis as written; the revision is documented there (thesis changes, numbers do not).

## Pre-flight audit
Script: code/audit.py. Output: data/audit_output.txt. Result: AUDIT PASS, run before build_stats, charts, and prose.

- Zero/null sentinel handling: dbh_size records 0 on 634 rows, no nulls and no negatives; 0 is mapped to unknown and excluded from every size denominator. Size-known rows are 76,365; size-unknown rows are 634 (0.82 percent). No other numeric field is used in a rate.
- Matched-vs-excluded sample (polarity / sentinel check): size-unknown records by season are recorded in the audit (Season 7: 351 of 634; Season 1: 117; Season 4: 103; all other seasons 28 or fewer), so the excluded population differs by season and is flagged in the brief Methods and the size section; size-known by season is also recorded. The inequality used is dbh_size greater than 0 for known, which matches the code comment and the brief basis.
- Numerator/denominator unit agreement: every share is recorded plantings over recorded plantings for the same stated population (all rows, or the 76,365 size-known rows, or the 210 area-known rows, stated at the point of use); asserted in the audit basis and reproduced by the independent verifier.
- Categorical exhaustiveness: audit records Counters for every categorical column used: planting_season (8 values, 5,510 to 16,171), corr_planting_season (8 values plus 2 null), program_name (39 spellings plus 151 null; top Cumberland River Compact 35,421), corr_program_name (37 spellings plus 2 null), corr_genus_name (79 raw spellings, including Quercus 10,960 and a line-break variant at 1,155, and Cladrastis with a trailing space at 701; build_stats groups after stripping, giving Quercus 12,115), corr_species_name (216 spellings), Comm_Plan_Area (10 values plus 76,789 null), corr_tree_type (Broad leaf 69,290; Needles 7,709), corr_family_name (38 values). No hardcoded categorical filter drops a variant silently; the genus grouping rule is stated in the brief.
- Nullable denominator trap: Comm_Plan_Area shares are computed over the full 76,999 rows including the null category (76,789, 99.73 percent), and the determined and not-determined shares sum to 1.0 in the audit. Area counts are additionally reported on the 210 area-known basis, labeled as such, never as full-population shares.
- Other field completeness: geometry present on all 76,999 rows; cultivar null on 71,164; corr_program_name null on 2; planting_season null on 0.

## Join hygiene (Section 10.2)
- No external join and no spatial join is performed. The tracker carries no shared join key with crash, sidewalk, or other layers beyond point location; a proximity-only spatial join was not forced, and the brief states this. The pick text mentioned joins; the data gates outrank the pick text.
- Physical scale: 76,999 point records across Davidson County (lat 35.977 to 36.398, lon -87.030 to -86.524 in this pull), printed alongside the shares in the brief. No GIS segment counts are used.
- Built-in internal control group: the corrected-field cross-checks inside the single service - planting_season matches corr_planting_season on 76,997 of 76,999 rows, and program_name vs corr_program_name differences are quantified in the audit (for example Metro Government 14,195 vs 14,265), showing where the corrected field changes a ranking basis; the independent verifier's csv-only recomputation also reproduces stats.json (data/verify_independent_output.json).

## Methods checklist (Section 3)
- Base rates and exposure: shares are planting shares over the full recorded population of each stated group. No exposure denominator (land area, existing canopy, population by area) is available in this layer, and the planning-area field is 99.73 percent unrecorded, so no per-area rate is computed or implied; the brief states this prominently in the planning-area section.
- Direction of causality: no causal claim is made; season, program, and genus patterns are described, not attributed, and the What this might mean section carries reporting-coverage and recording-practice alternatives.
- Category and definition changes over the window: checked through the field Counters and corrected fields - genus whitespace variants, program vs corrected-program differences, and the sparse planning-area field are all flagged in the brief; season movement is presented with the reporting-coverage caveat.
- Exact date range: planting seasons Season 1 (Oct 2018 - Sept 2019) through Season 8 (Oct 2025 - Sept 2026) as recorded in planting_season, stated in the brief, stats.json, and Methods.
- Joins: none. Match-rate item not applicable, with the reason recorded above.
- Small counts: planning-area counts are printed with their 210-record basis and their underlying counts; no percentage on a small count is printed without its count. All other groups in rankings carry counts in the thousands except the smallest program entries, which are printed with counts.
- Official definitions: season labels, program names, genus and species names, tree type, and planning-area names are the service's own field values, used as recorded (genus grouped only on whitespace, documented).

## Independent verification
Script: code/verify_independent.py (separate csv-only implementation, standard library). Output: data/verify_independent_output.json. PASS: all 12 checks pass - rows 76,999 equals server count; top value and count match for season, genus, program, and planning area; category counts sum to 76,999 for each of those fields; dbh known rows 76,365 and median 1.0; human-scale 26.35 per day.

## Sync gate (Section 10.3)
- README dependency list matches code imports (requests/pandas for pull; pandas/numpy for audit and build; matplotlib for charts; Pillow for hero composite; standard library only for the verifier).
- Every number in brief-draft.md cross-checked against stats.json after the final build_stats run, including derived figures (22,663 / 76,999 = 29.43 percent for the top two genera; 49,616 / 76,999 = 64.44 percent for the top two programs; 41,068 / 76,999 = 53.33 percent for Seasons 6 to 8; 73,565 / 76,365 = 96.33 percent for dbh 1.0 and 2.0; 76,999 / 2,922 = 26.35 per day).

## Story gate (Section 13)
- Thesis: above and in reviewer-notes.md, recorded before the full analysis, with the documented revision.
- Cold reader: COMPLETED 2026-12-07 (fresh-context subagent reader who saw ONLY the finished brief text). Return: (1) Point: "Nashville's recorded tree plantings since 2018 are heavily concentrated - one program accounts for nearly half of 76,999 plantings, most trees go in very small, and recent seasons show a big jump - but the tracker can't tell you where in the city most of them went or whether they survived." (2) Most memorable number: "210 - the planning area is filled in for only 210 of 76,999 records (0.27 percent)." (3) Bored/lost: the genus and species section, where back-to-back lists felt like a data dump after the concentration point was made. Story gate PASS: the returned point matches the revised recorded thesis in substance, including the planning-area gap, which is a headline-level finding carried in the one-line summary itself (the summary prints both the 76,999 / 46.0 percent concentration and the 210-record area basis), so the memorable number is one of the brief's two headline findings, not a stray figure. The bored point is recorded; no figure was changed.
- Human-scale conversion: headline carries one, labeled derived - 76,999 recorded plantings over 2,922 days averages 26.35 recorded plantings per day (stats.json human_scale_derived).

## Hero check
hero.png was viewed after compositing: generated illustration (volunteers planting young magnolia and oak saplings along a Nashville street under a mature canopy tree, golden-hour light, brand palette dark charcoal, amber, and teal), headline composited over a gradient scrim in the clean dark top field, all four lines fully inside the frame and legible. PASS. Source art in hero_source/.

## Chart check
All five charts were viewed after rendering (plantings by season, top genera, top programs, planning areas on the 210-record basis, dbh_size distribution at 6 or less with the 105 records above 6 noted in the title and in stats.json). Area and program label clipping found on the first render was fixed and the fixed charts were re-viewed: every label is fully inside its frame. Every chart labels its basis.

## Publication status
BLOCKED on repo creation, 2026-12-07: the GitHub connector search confirms repo adowlen/nashville-tree-plantings-data-brief does not exist, and repo creation through the connector has historically returned 403; the standing route is creation through the signed-in GitHub web session, which this build run cannot perform. The package is complete and ready to push unchanged once the repo exists. Catalog, Pages, follow_up_log, and metrics updates are therefore not yet applied; the follow_up_log row is staged in this verification file's companion note and must be added at publication. LICENSE in this package is byte-identical to the canonical CC BY 4.0 text used in prior repos (18,658 bytes; git blob SHA 10fabd90118f7ce38bb2e4753e105e744442a429, computed locally).
