# Nashville tree plantings: 76,999 recorded, one program at 46.0 percent

**One-line summary:** The Root Nashville Tree Tracker records 76,999 plantings across eight planting seasons (October 2018 to September 2026), of which Cumberland River Compact records 35,421 (46.0 percent, derived), the two largest genera (Quercus and Magnolia, grouped after stripping whitespace variants) record 22,663 (29.43 percent, derived), and the median recorded size at planting among 76,365 size-known records is 1.0 in the tracker's dbh_size field; the community planning area field is recorded on only 210 of the 76,999 records, so no area ranking in this brief describes the full planting population.

Start with what this dataset counts. Machine Readable pulled the full Root Nashville Tree Tracker public viewer layer from Metro Nashville's ArcGIS service on December 7, 2026; the pulled row count matches the server's own count exactly (76,999). One row is one recorded tree planting, with a planting season, a program name, a corrected genus and species, a size at planting in the dbh_size field, and a point location. Every record carries a point location (latitude 35.977 to 36.398, longitude -87.030 to -86.524 in this pull). The tracker is a record of plantings reported to Root Nashville, not a census of every tree planted in Davidson County, and this brief describes the recorded population only.

## Plantings by season

Recorded plantings by planting season, as recorded in planting_season (all 76,999 records):

- Season 1 (Oct 2018 - Sept 2019): 7,358 (9.56 percent).
- Season 2 (Oct 2019 - Sept 2020): 5,510 (7.16 percent) - the lowest season count.
- Season 3 (Oct 2020 - Sept 2021): 9,973 (12.95 percent).
- Season 4 (Oct 2021 - Sept 2022): 5,932 (7.70 percent).
- Season 5 (Oct 2022 - Sept 2023): 7,158 (9.30 percent).
- Season 6 (Oct 2023 - Sept 2024): 16,171 (21.0 percent) - the highest season count, 2.93 times the Season 2 count (derived).
- Season 7 (Oct 2024 - Sept 2025): 13,167 (17.1 percent).
- Season 8 (Oct 2025 - Sept 2026): 11,730 (15.23 percent). Season 8 is recorded as a full October to September season in the tracker; this brief does not treat its count as a partial-season figure.

The last three seasons together record 41,068 plantings, 53.33 percent of the total (derived). Human scale (derived): 76,999 recorded plantings over the 2,922 days from October 1, 2018 to September 30, 2026 averages 26.35 recorded plantings per day.

## Plantings by program

Program is the tracker's program_name field, used as recorded (39 spellings plus 151 records with no program recorded). The largest programs:

- Cumberland River Compact: 35,421 (46.0 percent).
- Metro Government of Nashville & Davidson Co.: 14,195 (18.44 percent).
- Sustainable Developer: 4,701 (6.11 percent).
- Metro Tree Bank: 4,626 (6.01 percent).
- NTCC Tree Sale Participant: 3,769 (4.89 percent).
- Nashville Tree Foundation: 3,306 (4.29 percent).
- Nashville Tree Conservation Corps: 2,879 (3.74 percent).
- Independent Planter: 1,648 (2.14 percent).

The two largest programs together record 49,616 plantings, 64.44 percent of the total (derived). Program names are as recorded in program_name; the tracker's corrected program field (corr_program_name) differs on some records (for example, it records 14,265 for Metro Government against 14,195 in program_name), and this brief ranks programs on program_name throughout and states that basis at the point of use.

## What was planted: genus and species

Genus is the tracker's corr_genus_name field, grouped after stripping trailing whitespace and line-break variants (the raw field records Quercus under two spellings, 10,960 and 1,155 records, which group to 12,115; the audit records both raw spellings). By grouped genus:

- Quercus: 12,115 (15.73 percent).
- Magnolia: 10,548 (13.70 percent).
- Prunus: 5,609 (7.28 percent).
- Acer: 5,341 (6.94 percent).
- Malus: 4,347 (5.65 percent).
- Liriodendron: 3,927 (5.10 percent).
- Taxodium: 3,633 (4.72 percent).
- Cercis: 3,573 (4.64 percent).

The tracker records 216 species spellings in corr_species_name. The largest are Magnolia virginiana (5,569, 7.23 percent), Magnolia grandiflora (4,277, 5.55 percent), Malus spp. (4,087, 5.31 percent), Liriodendron tulipifera (3,927, 5.10 percent), Taxodium distichum (3,628, 4.71 percent), and Cercis canadensis (3,555, 4.62 percent). By tree type, 69,290 records (89.99 percent, derived) are recorded Broad leaf and 7,709 (10.01 percent, derived) are recorded Needles.

## Size at planting

Size is the tracker's dbh_size field. A value of 0 is treated as unknown: 634 records record 0, no record records a null or a negative value, and size statistics use the remaining 76,365 size-known records only. Among size-known records:

- Median dbh_size: 1.0. Mean: 1.4528.
- dbh_size 1.0: 47,384 records (62.05 percent of size-known).
- dbh_size 2.0: 26,181 records (34.28 percent of size-known).
- dbh_size 3.0: 1,748 records (2.29 percent); dbh_size 4.0: 746 (0.98 percent); all other recorded values together: 306 records (0.40 percent, derived), including a recorded maximum of 72.0 on 2 records.

Sizes of 1.0 and 2.0 together account for 73,565 of 76,365 size-known records (96.33 percent, derived). The tracker does not state a unit for dbh_size in the layer fields pulled for this brief, so this brief reports the recorded values without naming a unit. The size-unknown records differ by season (351 of the 634 fall in Season 7), which is recorded in the audit; no size figure in this brief uses them in a denominator.

## Where: point locations exist, planning area does not

Every record carries a point location, so the planting population has a recorded geography at point level. The Comm_Plan_Area field, however, is recorded on only 210 of 76,999 records (0.27 percent, derived); 76,789 records (99.73 percent) record no planning area. Among the 210 area-known records only, the largest counts are Green Hills - Midtown (53), East Nashville (36), Madison (30), and North Nashville (30). Those counts describe the 210 area-known records only; they are not shares of Nashville plantings by area, and this brief makes no area ranking for the full population. No join to any crash, sidewalk, or other layer is performed in this brief: the tracker carries no shared join key with those layers beyond point location, and no spatial join result is claimed.

## What this might mean

One reading of the pattern is that recorded planting in Nashville since 2018 is concentrated in delivery: one program records 46.0 percent of plantings, two programs record 64.44 percent, the recorded volume rose in Seasons 6 to 8, and the trees recorded are mostly small at planting (median dbh_size 1.0, with 96.33 percent of size-known records at 1.0 or 2.0), so the recorded canopy effect of these seasons depends on survival and growth after planting, which this tracker does not record.

The strongest alternative explanation is reporting coverage: the tracker records plantings reported to or delivered through Root Nashville partners, so season-to-season change can reflect which programs reported, when records were entered, or how completely a season was logged, as well as how many trees were planted. A second alternative is recording practice: genus spellings carry whitespace variants, the corrected program field differs from the program field on some records, and the planning area field is populated on only 210 records, so part of any pattern could be how plantings were recorded rather than where or what was planted. The dataset alone cannot separate these readings, and this brief does not.

## Who can act

- **Root Nashville / Cumberland River Compact**, which operates the tracker: the lever is populating the Comm_Plan_Area field (or publishing a point-to-area assignment) for the recorded population, so plantings can be reported by planning area from the tracker itself. Cost class: low-cost operational change. Outcome measure: the share of records carrying a planning area in this same layer on a later pull (baseline 210 of 76,999).
- **Metro Nashville open data program (data.nashville.gov / NashvilleOpenData)**, which publishes this service: the lever is documenting the dbh_size unit and the 0 value, and the genus spelling variants, in the layer metadata. Cost class: low-cost operational change. Outcome measure: the metadata for this layer on a later pull, and the size-unknown count recomputed on the same rules.
- **Metro Council and Metro Urban Forestry / Water Services tree programs**, which set planting budgets: the lever is requesting survival or follow-up status reporting for the Seasons 6 to 8 plantings alongside planting counts, so volume can be read against trees still present. Cost class: budget decision. Outcome measure: a survival or status field or report for this tracker population, and the Season 6 count (16,171) recomputed on the next pull.

## Methods

- Snapshot: Root Nashville Tree Tracker public viewer (Root_Nashville_Tree_Tracker_Feature_Layer_Public_Viewer_(View_Only), ArcGIS FeatureServer layer 0), Metropolitan Government of Nashville and Davidson County, pulled December 7, 2026; server count 76,999, pulled rows 76,999. Seasons recorded: Season 1 (Oct 2018 - Sept 2019) through Season 8 (Oct 2025 - Sept 2026).
- Unit: one row is one recorded tree planting. All shares use the full stated population as denominator; category shares include a not-recorded category where present, so shares sum to the whole.
- Size: dbh_size 0 is unknown (634 records); size statistics use 76,365 size-known records. No unit for dbh_size is stated in the pulled layer fields, and none is named in this brief.
- Genus is grouped after stripping trailing whitespace and line-break variants; the raw Counter, including the two Quercus spellings (10,960 and 1,155), is in the audit. Programs are ranked on program_name as recorded; species are corr_species_name as recorded.
- Geography: point geometry is present on all 76,999 records. Comm_Plan_Area is present on 210 records only and is reported on that basis only. No dataset join is performed.
- Causality: no causal claim is made. The brief describes recorded plantings; it does not attribute season changes to funding, policy, or demand, because the tracker records none of those.
- Full audit, join-hygiene, and verification records: verification.md and sources.md in this package; every figure reproduces from data/trees_raw.csv.
