# Sources - Nashville Root Nashville Tree Plantings brief, 2026-12-07

Single primary source for every figure: **Root Nashville Tree Tracker, public viewer layer 0 (Root_Nashville_Tree_Tracker_Feature_Layer_Public_Viewer_(View_Only), ArcGIS FeatureServer layer 0)**, Metropolitan Government of Nashville and Davidson County, https://services2.arcgis.com/HdTo6HJqh92wn4D8/ArcGIS/rest/services/Root_Nashville_Tree_Tracker_Feature_Layer_Public_Viewer_(View_Only)/FeatureServer/0 - service located 2026-12-07 via the ArcGIS services directory for org HdTo6HJqh92wn4D8 (searching the directory for Root Nashville services returned this public viewer service), pulled 2026-12-07, server count 76,999, pulled rows 76,999 (data/trees_raw.csv, data/pull_log.json). Geometry type is esriGeometryPoint; point geometry present on all 76,999 records. All shares are derived from this service and labeled derived in the brief where they are not printed directly by the source.

| Figure in brief | Fields | Basis |
|---|---|---|
| 76,999 rows; Seasons 1-8 counts (Season 6 highest at 16,171; Season 2 lowest at 5,510) | planting_season | All rows |
| Program counts (Cumberland River Compact 35,421, 46.0 percent; Metro Government 14,195) | program_name | All rows, as recorded; 151 records record no program |
| Genus counts (Quercus 12,115 grouped; Magnolia 10,548) | corr_genus_name | All rows, grouped after stripping trailing whitespace/line-break variants; raw spellings in audit |
| Species counts (Magnolia virginiana 5,569; Magnolia grandiflora 4,277; Malus spp. 4,087) | corr_species_name | All rows, as recorded |
| Tree type (Broad leaf 69,290; Needles 7,709) | corr_tree_type | All rows |
| Size (median 1.0; 1.0 on 47,384 and 2.0 on 26,181 of size-known) | dbh_size | 76,365 rows with dbh_size above 0; 634 rows recording 0 excluded as unknown |
| Planning area (210 area-known; Green Hills - Midtown 53) | Comm_Plan_Area | 210 rows recording a value; 76,789 record none |
| Point geography (lat 35.977 to 36.398; lon -87.030 to -86.524) | geometry x/y from the pull | All rows |
| Human scale: 26.35 per day | Total divided by 2,922 days, Oct 1, 2018 to Sept 30, 2026 | Derived, labeled derived |

No second dataset is used. No figure is taken from any other publication. No join to a crash, sidewalk, or other layer is performed: the tracker carries no shared join key with those layers beyond point location, and no spatial join result is claimed.
