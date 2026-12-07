import pandas as pd, numpy as np, collections, json
df=pd.read_csv("data/trees_raw.csv", low_memory=False)
out=[]
def log(s): out.append(str(s)); print(s)
log(f"rows={len(df)}")
log(f"server_count={json.load(open('data/pull_log.json'))['server_count']}")
log(f"columns={list(df.columns)}")
for c in df.columns:
    log(f"NULLS {c}={int(df[c].isna().sum())} unique={df[c].nunique()}")
for c in ["planting_season","corr_planting_season","program_name","corr_program_name","corr_genus_name","corr_species_name","Comm_Plan_Area","corr_tree_type","corr_family_name"]:
    if c in df.columns:
        log(f"COUNTER {c}: {collections.Counter(df[c].astype(str)).most_common(80)}")
# dbh sentinel
log(f"dbh_size: null={int(df['dbh_size'].isna().sum())} zero={int((df['dbh_size']==0).sum())} negative={int((df['dbh_size']<0).sum())} min={df['dbh_size'].min()} max={df['dbh_size'].max()} median_positive={df.loc[df['dbh_size']>0,'dbh_size'].median()}")
log(f"dbh values counter: {collections.Counter(df['dbh_size'].astype(str)).most_common(40)}")
# unknown excluded from size denominators: known = dbh>0
known=df[df['dbh_size']>0]
log(f"size-known rows (dbh>0)={len(known)} size-unknown rows (null/0/negative)={len(df)-len(known)}")
log(f"season vs corr_season match: {(df['planting_season']==df['corr_planting_season']).sum()} of {df['planting_season'].notna().sum()} non-null planting_season; corr null={int(df['corr_planting_season'].isna().sum())}")
log(f"program vs corr_program match: {(df['program_name']==df['corr_program_name']).sum()}; program null={int(df['program_name'].isna().sum())} corr null={int(df['corr_program_name'].isna().sum())}")
log(f"geometry: lat nonnull={int(df['lat'].notna().sum())} lon nonnull={int(df['lon'].notna().sum())} lat range {df['lat'].min()}..{df['lat'].max()} lon range {df['lon'].min()}..{df['lon'].max()}")
# matched vs excluded for size: compare season mix of known vs unknown
log(f"size-unknown by season: {collections.Counter(df.loc[df['dbh_size'].isna()|(df['dbh_size']<=0),'planting_season'].astype(str)).most_common(20)}")
log(f"size-known by season: {collections.Counter(known['planting_season'].astype(str)).most_common(20)}")
# nullable denominator: Comm_Plan_Area shares sum to whole incl unknown
cpa=df['Comm_Plan_Area']
log(f"Comm_Plan_Area null={int(cpa.isna().sum())} blank={int((cpa.astype(str).str.strip()=='').sum())} shares incl null sum check: {(cpa.value_counts(dropna=False)/len(df)).sum()}")
log("BASIS: every share denominator is the full stated population count; dbh 0/null/negative = unknown and excluded ONLY from size statistics, counted everywhere else; genus/program/season/area shares include an explicit unknown/null category where present so shares sum to 100%.")
log("AUDIT PASS" if len(df)==json.load(open('data/pull_log.json'))['server_count'] else "AUDIT CHECK count mismatch")
open("data/audit_output.txt","w").write("\n".join(out)+"\n")
