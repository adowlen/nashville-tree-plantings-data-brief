import pandas as pd, numpy as np, json, collections
df=pd.read_csv("data/trees_raw.csv", low_memory=False)
N=len(df)
def shares(series):
    vc=series.fillna("(not recorded)").astype(str).str.strip().replace({"":"(not recorded)","nan":"(not recorded)"})
    c=vc.value_counts()
    return [{"value":str(k),"count":int(v),"pct":round(100*v/N,2)} for k,v in c.items()]
def block(series_name):
    return shares(df[series_name])
known=df[df['dbh_size']>0]
stats={
 "dataset":"Root Nashville Tree Tracker, public viewer layer 0 (Root_Nashville_Tree_Tracker_Feature_Layer_Public_Viewer_(View_Only), ArcGIS FeatureServer layer 0), Metropolitan Government of Nashville and Davidson County / Root Nashville",
 "snapshot_date":"2026-12-07",
 "rows":int(N),
 "server_count":int(json.load(open("data/pull_log.json"))["server_count"]),
 "unit":"one row = one recorded tree planting in the public tracker",
 "basis":"Every share denominator is the full row count of the stated population. dbh_size 0, null, or negative is treated as unknown and excluded only from size statistics; size-known rows are counted at the point of use. Categories are used as recorded (corr_ fields where stated).",
 "by_season": block("planting_season"),
 "by_program": block("program_name"),
 "by_corr_program": block("corr_program_name"),
 "by_genus": block("corr_genus_name"),
 "by_species": block("corr_species_name"),
 "by_family": block("corr_family_name"),
 "by_tree_type": block("corr_tree_type"),
 "by_comm_plan_area": block("Comm_Plan_Area"),
 "by_maturity_size": block("corr_maturity_size"),
 "dbh":{"known_rows":int(len(known)),"unknown_rows":int(N-len(known)),"unknown_pct":round(100*(N-len(known))/N,2),
        "median":float(known['dbh_size'].median()),"mean":round(float(known['dbh_size'].mean()),4),
        "min_positive":float(known['dbh_size'].min()),"max":float(known['dbh_size'].max()),
        "value_counts":[{"value":float(k),"count":int(v),"pct_of_known":round(100*v/len(known),2)} for k,v in known['dbh_size'].value_counts().sort_index().items()]},
 "geometry":{"lat_nonnull":int(df['lat'].notna().sum()),"lon_nonnull":int(df['lon'].notna().sum())},
}
# season ordered helper
stats["season_counts_ordered"]=sorted([x for x in stats["by_season"]], key=lambda x: x["value"])
# derived human scale: seasons span Oct 2018-Sep 2026 = 8 years = 2922 days (incl 2020,2024 leap)
stats["human_scale_derived"]={"total_per_day_over_8_seasons":round(N/2922,2),"days":2922,"note":"76,999 records over the 2,922 days from Oct 1, 2018 to Sep 30, 2026 (derived)"}
json.dump(stats, open("stats.json","w"), indent=1)
print(json.dumps({k:stats[k] for k in ["rows","by_season"]}, indent=1))
print("genus top", stats["by_genus"][:10])
print("program top", stats["by_program"][:10])
print("area top", stats["by_comm_plan_area"][:12])
print("dbh", stats["dbh"])
print("species top", stats["by_species"][:12])
