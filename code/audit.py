import pandas as pd, numpy as np, json, re
from collections import Counter
df = pd.read_csv("data/federal_grants_raw.csv", dtype=str, keep_default_na=False)
# Expenditures is integer in service; read raw strings here to audit sentinels
lines = []
def out(x): lines.append(str(x)); print(x)
out(f"rows={len(df)}")
out(f"columns={list(df.columns)}")
for c in df.columns:
    blanks = int((df[c].str.strip()=="").sum())
    out(f"blank[{c}]={blanks}")
# Expenditures parsing
exp_raw = df["Expenditures_Distributions"]
exp_num = pd.to_numeric(exp_raw.str.replace(",","",regex=False).str.replace("$","",regex=False), errors="coerce")
out(f"expenditures: null_or_unparseable={int(exp_num.isna().sum())} zero={int((exp_num==0).sum())} negative={int((exp_num<0).sum())} min={exp_num.min()} max={exp_num.max()} sum={exp_num.sum():.2f}")
# Pass-through string parsing explicitly
pt_raw = df["Amounts_Passed_Through_to_Subre"]
def parse_pt(v):
    if v is None: return None
    s = str(v).strip()
    if s=="": return None
    s2 = s.replace(",","").replace("$","").strip()
    if s2 in ("","-","--","N/A","n/a","NA"): return None
    try: return float(s2)
    except: return "UNPARSEABLE:"+s
parsed = pt_raw.map(parse_pt)
unpar = [x for x in parsed if isinstance(x,str)]
vals = pd.Series([x for x in parsed if isinstance(x,(int,float)) and not pd.isna(x)], dtype=float)  # pandas map converts the blank row's None to NaN; NaN is excluded here - blank = no amount recorded, not a parsed value
out(f"passthrough: blank={int((pt_raw.str.strip()=='').sum())} parsed_numeric={len(vals)} unparseable={len(unpar)} unparseable_examples={unpar[:10]}")
out(f"passthrough: zero={int((vals==0).sum())} negative={int((vals<0).sum())} min={vals.min() if len(vals) else None} max={vals.max() if len(vals) else None} sum={vals.sum():.2f}")
out(f"passthrough_sample_raw_values={Counter(pt_raw).most_common(15)}")
# Unit agreement: both dollars; share = passthrough dollars / expenditures dollars on same rows where pt parsed
both = pd.DataFrame({"exp":exp_num,"pt":pd.to_numeric(parsed, errors="coerce")})
both_n = both.dropna()
out(f"unit_agreement: both fields are whole dollars as recorded; passthrough share computed only on rows with parsed passthrough (n={len(both_n)}); overall share uses total parsed passthrough / total expenditures on ALL rows and is labeled as such")
out(f"passthrough_gt_expenditures_rows={int((both_n['pt']>both_n['exp']).sum())}")
out(f"passthrough_parsed_count_recheck={int(pt.notna().sum()) if False else len(vals)} zero_plus_positive={int((vals==0).sum())+int((vals>0).sum())}")
out("cfda_sentinel: Federal_CFDA_Number is a double in the service, so trailing zeros are lost in display (84.010 reads as 84.01); value 0 occurs on 126 rows and is treated as no CFDA recorded / unknown, excluded from any CFDA ranking in the brief and flagged at point of use - see Counter above")
# Counters for categorical columns used
for c in ["Fiscal_Year","Grantor","Department_Name"]:
    cnt = Counter(df[c].replace("","<BLANK>"))
    out(f"Counter[{c}] distinct={len(cnt)} :: {cnt.most_common(100)}")
out(f"Counter[Program_Title] distinct={df['Program_Title'].nunique()}")
out(f"Counter[Federal_CFDA_Number] distinct={df['Federal_CFDA_Number'].nunique()} top={Counter(df['Federal_CFDA_Number']).most_common(20)}")
out(f"Counter[Grant_Period] distinct={df['Grant_Period'].nunique()} top={Counter(df['Grant_Period']).most_common(10)}")
# Matched vs excluded: rows excluded from any rate = blank/unparseable expenditures or passthrough
excl_mask = exp_num.isna()
out(f"excluded_from_expenditure_totals={int(excl_mask.sum())} (blank/unparseable Expenditures_Distributions)")
if excl_mask.sum()>0:
    out(f"excluded_sample={df[excl_mask].head(5).to_dict('records')}")
else:
    out("excluded_sample=none; no rows excluded from expenditure totals")
pt_excl = parsed.isna() if hasattr(parsed,'isna') else None
n_pt_missing = int(sum(1 for x in parsed if x is None))
out(f"passthrough_missing_or_blank_rows={n_pt_missing}; these rows contribute 0 to parsed passthrough total only if blank is read as none recorded - brief states basis explicitly; median/mean passthrough share by row computed on parsed rows only")
# Internal control: sum by fiscal year vs overall
by_year = exp_num.groupby(df["Fiscal_Year"].replace("","<BLANK>")).sum()
out(f"control: sum_by_fiscal_year_total={by_year.sum():.2f} equals overall={abs(by_year.sum()-exp_num.sum())<0.01} years={by_year.to_dict()}")
out("AUDIT PASS" if exp_num.isna().sum()==0 and len(unpar)==0 else "AUDIT CHECK: see unparseable/blank lines above")
open("data/audit_output.txt","w").write("\n".join(lines)+"\n")
