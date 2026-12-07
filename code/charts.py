import json, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
s=json.load(open("stats.json"))
plt.rcParams.update({"font.size":9,"axes.titlesize":11})
# 1 season
seasons=s["season_counts_ordered"]
labels=[x["value"].replace(" (Oct ","\n(Oct ") for x in seasons]
fig,ax=plt.subplots(figsize=(9,4.4))
ax.bar([x["value"].split(" (")[0] for x in seasons],[x["count"] for x in seasons],color="#0F766E")
ax.set_ylabel("Recorded plantings"); ax.set_title("Recorded plantings by planting season (all 76,999 records)")
for i,x in enumerate(seasons): ax.text(i,x["count"]+300,f"{x['count']:,}",ha="center",fontsize=7)
fig.tight_layout(); fig.savefig("charts/chart_plantings_by_season.png",dpi=150); plt.close(fig)
# 2 genus top 10
top=list(reversed(s["by_genus"][:10]))
fig,ax=plt.subplots(figsize=(9,4.6))
ax.barh([x["value"] for x in top],[x["count"] for x in top],color="#374151")
ax.set_xlabel("Recorded plantings"); ax.set_title("Top 10 genera as recorded (corr_genus_name)")
for i,x in enumerate(top): ax.text(x["count"]+150,i,f"{x['count']:,} ({x['pct']}%)",va="center",fontsize=7)
ax.set_xlim(0, max(x["count"] for x in top)*1.22)
fig.tight_layout(); fig.savefig("charts/chart_top_genera.png",dpi=150); plt.close(fig)
# 3 program top 10
top=list(reversed(s["by_program"][:10]))
fig,ax=plt.subplots(figsize=(9,4.8))
ax.barh([x["value"].replace("Metro Government of Nashville & Davidson Co.","Metro Govt of Nashville & Davidson Co.")[:42] for x in top],[x["count"] for x in top],color="#F59E0B")
ax.set_xlabel("Recorded plantings"); ax.set_title("Top 10 programs as recorded (program_name)")
for i,x in enumerate(top): ax.text(x["count"]+150,i,f"{x['count']:,} ({x['pct']}%)",va="center",fontsize=7)
ax.set_xlim(0, max(x["count"] for x in top)*1.25)
fig.tight_layout(); fig.savefig("charts/chart_top_programs.png",dpi=150); plt.close(fig)
# 4 comm plan area top 12
top=list(reversed([x for x in s["by_comm_plan_area"] if x["value"]!="(not recorded)"][:12]))
fig,ax=plt.subplots(figsize=(9,5.0))
ax.barh([x["value"].replace("Donelson - Hermitage - Old Hickory","Donelson - Hermitage -\nOld Hickory")[:40] for x in top],[x["count"] for x in top],color="#0F766E")
ax.set_xlabel("Recorded plantings (210 area-known records only)"); ax.set_title("Community planning area: only 210 of 76,999 records carry a value", fontsize=10)
for i,x in enumerate(top): ax.text(x["count"]+120,i,f"{x['count']:,} ({x['pct']}%)",va="center",fontsize=7)
ax.set_xlim(0, max(x["count"] for x in top)*1.25)
fig.subplots_adjust(left=0.34,right=0.97,top=0.88,bottom=0.12); fig.savefig("charts/chart_top_areas.png",dpi=150); plt.close(fig)
# 5 dbh distribution
vc=[x for x in s["dbh"]["value_counts"] if x["value"]<=6]
fig,ax=plt.subplots(figsize=(9,4.2))
ax.bar([str(x["value"]) for x in vc],[x["count"] for x in vc],color="#374151")
ax.set_xlabel("dbh_size as recorded (size-known rows only)"); ax.set_ylabel("Recorded plantings")
ax.set_title(f"Size at planting, dbh_size 6 or less ({s['dbh']['known_rows']:,} size-known records; 105 records above 6 in stats.json)")
fig.tight_layout(); fig.savefig("charts/chart_dbh_size.png",dpi=150); plt.close(fig)
print("charts done")
