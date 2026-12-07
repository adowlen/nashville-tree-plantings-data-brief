# Reviewer notes - Nashville Root Nashville Tree Plantings brief, 2026-12-07

## Thesis (recorded BEFORE the full analysis, story gate section 13.1)
Original, recorded before the pull analysis: Root Nashville plantings recorded in the public tracker grew across eight planting seasons and are concentrated in a small set of genera and in the largest community planning areas, with most trees recorded at a small size at planting.

Revision after analysis (thesis changes, numbers do not): the planning-area part is not supported - Comm_Plan_Area is recorded on only 210 of 76,999 records, so no area concentration can be claimed for the full population. Revised thesis, which the findings support as written: recorded plantings are concentrated by program and by genus, rose in Seasons 6 to 8, and are mostly small at planting, while the tracker's planning-area field is too sparsely recorded to support an area ranking.

## Claims most likely to be challenged
- Every share is a share of recorded plantings in this tracker, not of all trees planted in Davidson County. The brief states this in the opening section.
- Season 8 is recorded as a full October 2025 to September 2026 season label; the brief does not claim when within the season records were entered, and season change can reflect reporting coverage (stated in What this might mean).
- Genus counts group corr_genus_name after stripping trailing whitespace and line-break variants; the raw field splits Quercus into 10,960 and 1,155. Both spellings are in the audit.
- Programs are ranked on program_name as recorded; corr_program_name differs on some records (Metro Government 14,265 corrected against 14,195 recorded). The basis is stated in the brief.
- dbh_size has no unit stated in the pulled layer fields; the brief reports recorded values without naming a unit, and treats 0 (634 records) as unknown.
- Planning-area counts (Green Hills - Midtown 53 and the rest) describe only the 210 area-known records. They are never presented as area shares of all plantings.
- No causal claim is made about why season counts moved.

## Surprises / incomplete checks
- Surprise 1: Comm_Plan_Area is null on 76,789 of 76,999 records (99.73 percent), even though every record carries a point location. This is the brief's main data-quality finding.
- Surprise 2: Season 6 (16,171) is 2.93 times Season 2 (5,510, derived); the last three seasons hold 53.33 percent of all recorded plantings (derived).
- Surprise 3: dbh_size is highly concentrated: 1.0 and 2.0 together are 96.33 percent of size-known records (derived), with a recorded maximum of 72.0 on 2 records.
- Incomplete check: survival or current status of planted trees cannot be computed from this layer (no such field). Flagged in What this might mean and Who can act.
- Incomplete check: no exposure denominator (for example, land area or existing canopy by planning area) is computed, because the planning-area field itself is 99.73 percent unrecorded; the brief says so and implies no per-area rate.
- No join was performed: the pick text mentioned joins, but the tracker carries no clean shared join key with crash or sidewalk layers beyond point location, so no join result is claimed (data gates outrank pick text).

## Cold-reader gate
- See verification.md Story gate section for the fresh-context cold read and its result.
