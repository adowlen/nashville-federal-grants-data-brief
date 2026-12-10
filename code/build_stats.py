import pandas as pd, numpy as np, json
from collections import Counter
df = pd.read_csv("data/federal_grants_raw.csv", dtype=str, keep_default_na=False)
exp = pd.to_numeric(df["Expenditures_Distributions"].str.replace(",","",regex=False), errors="coerce")
def parse_pt(v):
    s=str(v).strip()
    if s=="": return np.nan
    s2=s.replace(",","").replace("$","").strip()
    try: return float(s2)
    except: return np.nan
pt = df["Amounts_Passed_Through_to_Subre"].map(parse_pt)
df["_exp"]=exp; df["_pt"]=pt
total=float(exp.sum()); pt_total=float(pt.fillna(0).sum()); pt_parsed_total=float(pt.sum())
def grp(col, n=10):
    g=df.groupby(df[col].replace("","<BLANK>"))["_exp"].agg(["sum","count"]).sort_values("sum",ascending=False)
    return [{"name":str(k),"dollars":round(float(r["sum"]),2),"share_pct":round(float(r["sum"]/total*100),2),"rows":int(r["count"])} for k,r in g.head(n).iterrows()], len(g)
by_year_all = df.groupby(df["Fiscal_Year"].replace("","<BLANK>"))["_exp"].agg(["sum","count"])
years={str(k):{"rows":int(r["count"]),"dollars":round(float(r["sum"]),2),"share_pct":round(float(r["sum"]/total*100),2)} for k,r in sorted(by_year_all.iterrows(), key=lambda x: str(x[0]))}
grantors, n_grantor = grp("Grantor", 10)
depts, n_dept = grp("Department_Name", 10)
progs, n_prog = grp("Program_Title", 10)
# CFDA top
cf = df.groupby(df["Federal_CFDA_Number"].replace("","<BLANK>"))["_exp"].agg(["sum","count"]).sort_values("sum",ascending=False)
cfda_top=[{"cfda":str(k),"dollars":round(float(r["sum"]),2),"share_pct":round(float(r["sum"]/total*100),2),"rows":int(r["count"])} for k,r in cf.head(10).iterrows()]
def share_of(top_list): return round(sum(x["dollars"] for x in top_list)/total*100,2)
# pass-through by grantor (parsed rows)
pt_by_grantor=[]
for name, sub in df.groupby(df["Grantor"].replace("","<BLANK>")):
    e=float(sub["_exp"].sum()); p=float(sub["_pt"].fillna(0).sum())
    pt_by_grantor.append({"grantor":str(name),"expenditures":round(e,2),"passthrough_parsed_dollars":round(p,2),"passthrough_share_pct":round(p/e*100,2) if e else 0,"rows":int(len(sub))})
pt_by_grantor=sorted(pt_by_grantor, key=lambda x:-x["expenditures"])[:10]
stats={
 "dataset":"Schedule of Federal Grant Awards 2015-Present (Schedule_of_Federal_Grant_Awards_2015_Present_view, ArcGIS FeatureServer layer 0, table Schedule_of_Federal_Grant_Awards_2015_Present_tbl), Metropolitan Government of Nashville and Davidson County",
 "snapshot_date":"2026-12-10","rows":int(len(df)),"server_count":1964,
 "unit":"one row = one grant award line as published in the schedule, with its Fiscal_Year, Program_Title, Federal_CFDA_Number, Grant_Period, Expenditures_Distributions, Amounts_Passed_Through_to_Subre, Grantor and Department_Name as recorded.",
 "basis":"Expenditures_Distributions (integer dollars as recorded) is the basis for every expenditure total and share. Amounts_Passed_Through_to_Subre is a string field in the service; it is parsed by stripping commas and dollar signs, blanks are treated as no amount recorded (contributing no parsed dollars), and the parsed total and its share state that basis.",
 "total_expenditures_dollars":round(total,2),
 "expenditures":{"null_or_unparseable":int(exp.isna().sum()),"zero_rows":int((exp==0).sum()),"negative_rows":int((exp<0).sum()),"negative_dollars":round(float(exp[exp<0].sum()),2),"median":float(exp.median()),"mean":round(float(exp.mean()),2),"max":float(exp.max()),"min":float(exp.min())},
 "passthrough":{"raw_field_type":"string","blank_rows":int((df["Amounts_Passed_Through_to_Subre"].str.strip()=="").sum()),"parsed_rows":int(pt.notna().sum()),"unparseable_rows":int(len(df)-int(pt.notna().sum())-int((df["Amounts_Passed_Through_to_Subre"].str.strip()=="").sum())),"zero_rows":int((pt==0).sum()),"negative_rows":int((pt<0).sum()),"total_parsed_dollars":round(pt_parsed_total,2),"share_of_total_expenditures_pct":round(pt_parsed_total/total*100,2),"rows_with_passthrough_gt_zero":int((pt>0).sum()),"rows_passthrough_gt_expenditures":int(((pt>exp)&pt.notna()).sum()),"median_parsed":float(pt.median()) if pt.notna().any() else None,"mean_parsed":round(float(pt.mean()),2) if pt.notna().any() else None},
 "by_fiscal_year":years,
 "grantors":{"distinct":int(n_grantor),"top10":grantors,"top1_share_pct":share_of(grantors[:1]),"top3_share_pct":share_of(grantors[:3]),"top5_share_pct":share_of(grantors[:5]),"top10_share_pct":share_of(grantors)},
 "departments":{"distinct":int(n_dept),"top10":depts,"top1_share_pct":share_of(depts[:1]),"top3_share_pct":share_of(depts[:3]),"top5_share_pct":share_of(depts[:5]),"top10_share_pct":share_of(depts)},
 "programs":{"distinct":int(n_prog),"top10":progs,"top1_share_pct":share_of(progs[:1]),"top3_share_pct":share_of(progs[:3]),"top10_share_pct":share_of(progs)},
 "cfda_top10":cfda_top,
 "passthrough_by_top_grantors":pt_by_grantor,
 "human_scale_derived":{}
}
# human scale: years span
yr_vals=[k for k in years if k not in ("<BLANK>",)]
try:
    yrs_sorted=sorted(int(float(k)) for k in yr_vals); span=yrs_sorted[-1]-yrs_sorted[0]+1
except Exception:
    span=len(years); yrs_sorted=[]
stats["human_scale_derived"]={"fiscal_years_present":yr_vals,"n_fiscal_years":len(yr_vals),"total_per_fiscal_year_avg_derived":round(total/len(yr_vals),2) if yr_vals else None,"total_per_day_derived":round(total/(len(yr_vals)*365),2) if yr_vals else None,"note":"Derived: total divided by the number of distinct Fiscal_Year values present, and by that count x 365 for per-day."}

# Derived five-year halves (Fiscal_Year as recorded)
h1=sum(years[k]["dollars"] for k in ["FY 16","FY 17","FY 18","FY 19","FY 20"]); h2=sum(years[k]["dollars"] for k in ["FY 21","FY 22","FY 23","FY 24","FY 25"])
stats["five_year_halves_derived"]={"FY16_FY20_dollars":round(h1,2),"FY16_FY20_share_pct":round(h1/total*100,2),"FY21_FY25_dollars":round(h2,2),"FY21_FY25_share_pct":round(h2/total*100,2),"FY16_FY20_avg_per_year":round(h1/5,2),"FY21_FY25_avg_per_year":round(h2/5,2),"ratio_second_to_first":round(h2/h1,2)}
json.dump(stats, open("stats.json","w"), indent=1)
print(json.dumps({k:stats[k] for k in ["rows","total_expenditures_dollars","passthrough"]}, indent=1))
print("grantor top", grantors[:3]); print("dept top", depts[:3]); print("years", years)
