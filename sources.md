# Sources - Nashville Schedule of Federal Grant Awards brief, 2026-12-10

Single primary source for every figure: **Schedule of Federal Grant Awards 2015-Present (Schedule_of_Federal_Grant_Awards_2015_Present_view, ArcGIS FeatureServer layer 0, table Schedule_of_Federal_Grant_Awards_2015_Present_tbl)**, Metropolitan Government of Nashville and Davidson County, https://services2.arcgis.com/HdTo6HJqh92wn4D8/ArcGIS/rest/services/Schedule_of_Federal_Grant_Awards_2015_Present_view/FeatureServer/0 - pulled 2026-12-10, server count 1,964, pulled rows 1,964 (data/federal_grants_raw.csv, data/pull_log.json). All shares are derived from this service and labeled derived in the brief.

| Figure in brief | Fields | Basis |
|---|---|---|
| 1,964 rows; fiscal years FY 16 - FY 25; 780 program titles; 77 grantor strings; 68 department strings; 535 grant-period strings | All fields | All rows |
| Total expenditures $2,920,004,908; median line $110,681; mean $1,486,764.21; max $183,522,872; min -$2,156,651; 254 zero lines; 31 negative lines (-$4,170,135) | Expenditures_Distributions | All rows (per-line amount, integer dollars as recorded) |
| By fiscal year (FY 24 largest: $478,697,066, 16.39%, 178 lines; FY 16-FY 20: $869,290,650; FY 21-FY 25: $2,050,714,258, 70.23%, avg $410,142,851.60/yr, 2.36x earlier avg) | Fiscal_Year, Expenditures_Distributions | All rows, grouped by Fiscal_Year as recorded; five-year groups derived |
| Top programs (ESSER 3.0 spelling 1: $207,694,680, 7.11%, 2 lines; top 10 titles: 43.07%) | Program_Title, Expenditures_Distributions | All rows, grouped by program title as recorded (no merging of title spellings) |
| Top grantor strings ("U.S. DEPARTMENT OF EDUCATION": $573,601,287, 19.64%, 147 lines; top 10 strings: 84.73%) | Grantor, Expenditures_Distributions | All rows, grouped by Grantor string exactly as recorded (77 distinct strings; variants not merged) |
| Top department strings ("Metro Nashville Public Schools": $761,140,829, 26.07%, 391 lines; three school-system spellings together: 58.49%, derived sum of the three recorded strings) | Department_Name, Expenditures_Distributions | All rows, grouped by Department_Name string exactly as recorded (68 distinct strings; variants not merged) |
| CFDA: value 0 on 126 lines, $618,737,336 (21.19%, treated as no code recorded, excluded from ranking); largest coded groups 10.555 ($320,518,954), 84.01 ($312,065,281), 21.027 ($297,706,692) | Federal_CFDA_Number, Expenditures_Distributions | All rows; CFDA is a decimal field, trailing zeros not preserved in printed values |
| Pass-through: parsed total $47,545,701.03 (1.63% of total); 1,963 parsed, 1 blank, 0 unparseable; 1,916 zero, 47 above zero; max $18,717,210; 35 lines where parsed pass-through exceeds same-line expenditures | Amounts_Passed_Through_to_Subre (string; parsed by stripping commas and dollar signs), Expenditures_Distributions | Audit, code/audit.py; parsed rows only for the parsed total |
| Pass-through by top grantor strings (Treasury string: 7.47%; Defense string: 5.94%; HHS string: 2.20%; Education and Agriculture strings in top 10: 0) | Grantor, Amounts_Passed_Through_to_Subre, Expenditures_Distributions | Parsed pass-through dollars over that grantor string's expenditures |
| Human scale: $292,000,490.80 per fiscal year; $800,001.34 per day over the 10-year span | Total and fiscal-year count derived from Fiscal_Year | Derived, labeled derived |

No second dataset is used. No figure is taken from any other publication. No grantor or department ranking merges recorded name variants.
