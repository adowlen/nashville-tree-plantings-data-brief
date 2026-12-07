import requests, json, pandas as pd
BASE="https://services2.arcgis.com/HdTo6HJqh92wn4D8/ArcGIS/rest/services/Root_Nashville_Tree_Tracker_Feature_Layer_Public_Viewer_(View_Only)/FeatureServer/0"
cnt=requests.get(BASE+"/query", params={"where":"1=1","returnCountOnly":"true","f":"json"}, timeout=60).json()["count"]
rows=[]; offset=0; geom_present=0
while True:
    r=requests.get(BASE+"/query", params={"where":"1=1","outFields":"*","orderByFields":"objectid","resultOffset":offset,"resultRecordCount":1000,"f":"json","returnGeometry":"true"}, timeout=60).json()
    feats=r.get("features",[])
    if not feats: break
    for f in feats:
        a=dict(f["attributes"])
        g=f.get("geometry") or {}
        a["lon"]=g.get("x"); a["lat"]=g.get("y")
        if g.get("x") is not None: geom_present+=1
        rows.append(a)
    offset+=len(feats)
    if len(feats)<1000: break
pd.DataFrame(rows).to_csv("data/trees_raw.csv", index=False)
json.dump({"server_count":cnt,"pulled":len(rows),"source":BASE,"geometry_present":geom_present,"geometry_type":"esriGeometryPoint"}, open("data/pull_log.json","w"), indent=1)
print("server",cnt,"pulled",len(rows),"geom",geom_present)
