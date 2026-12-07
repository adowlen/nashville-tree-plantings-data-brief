import csv, json, collections, statistics
rows=list(csv.DictReader(open("data/trees_raw.csv")))
N=len(rows)
s=json.load(open("stats.json"))
checks={}
checks["rows"]= (N==s["rows"]==s["server_count"])
def cnt(field):
    c=collections.Counter((r.get(field) or "(not recorded)").strip() or "(not recorded)" for r in rows)
    return c
for field,key in [("planting_season","by_season"),("corr_genus_name","by_genus"),("program_name","by_program"),("Comm_Plan_Area","by_comm_plan_area")]:
    c=cnt(field)
    top=c.most_common(1)[0]
    checks[f"top_{key}"]= (s[key][0]["value"]==top[0] and s[key][0]["count"]==top[1])
    checks[f"sum_{key}"]= (sum(x["count"] for x in s[key])==N)
dbh=[float(r["dbh_size"]) for r in rows if r.get("dbh_size") not in ("",None) and float(r["dbh_size"])>0]
checks["dbh_known"]= (len(dbh)==s["dbh"]["known_rows"])
checks["dbh_median"]= (statistics.median(dbh)==s["dbh"]["median"])
checks["human_scale"]= (round(N/2922,2)==s["human_scale_derived"]["total_per_day_over_8_seasons"])
out={"checks":checks,"pass":all(checks.values()),"N":N,"dbh_known":len(dbh),"dbh_median":statistics.median(dbh)}
json.dump(out, open("data/verify_independent_output.json","w"), indent=1)
print(out)
