# Reviewer notes - Nashville Schedule of Federal Grant Awards brief, 2026-12-10

## Thesis (recorded BEFORE the full analysis, story gate section 13.1)
Federal grant expenditures in Nashville's Schedule of Federal Grant Awards are concentrated by grantor, program, and department, and the share passed through to subrecipients varies across the schedule.

## Claims most likely to be challenged
- Grantor and department rankings are rankings of recorded name strings, not organizations. The Grantor field carries 77 distinct strings and Department_Name 68, with spelling, punctuation, and capitalization variants of the same organization printed as separate strings (the U.S. Department of Education appears under at least six strings in the top counts; the school system under three large ones). The brief merges nothing, labels every ranking "as recorded," and states the limit before the first ranking. A challenger merging variants would get different (larger) agency shares; the brief's three-spelling school-system sum (58.49 percent) is printed as a derived sum of three named recorded strings, not as a department total.
- The CFDA zero group: 126 lines carrying $618,737,336 (21.19 percent) record CFDA 0, treated here as no code recorded. If a reader instead reads 0 as a real code, the CFDA ranking changes entirely; the brief states its treatment at the point of use. CFDA is also a decimal field, so printed values lose trailing zeros (84.01 for 84.010).
- The pass-through total ($47,545,701.03, 1.63 percent) rests on parsing a text field: 1,963 parsed, 1 blank, 0 unparseable. On 35 lines the parsed pass-through exceeds the same line's expenditures, so the two fields cannot share a period and basis on those lines; the brief reports the parsed total as recorded and adjusts neither field.
- The fiscal-year step up is an expenditure-year pattern in a compiled schedule, not an award-year pattern; the brief's alternative-explanations section states this.
- No causal claim is made about why concentration, the step up, or the pass-through share looks as it does.

## Surprises / incomplete checks
- Surprise 1: the name-variant pattern is the schedule's dominant data-quality feature - the top 10 grantor strings contain three separate Education strings and three separate Treasury strings, and the top 3 department strings are three spellings of the school system.
- Surprise 2: the CFDA field's largest group is its zero value, holding more dollars ($618,737,336) than any coded group.
- Surprise 3: only 47 of 1,963 parsed pass-through lines record an amount above zero, and 35 lines record more passed through than expended on the same line.
- Surprise 4: the fiscal-year step up is sharp and sustained - each of FY 21 through FY 25 is at least twice the largest of FY 16 through FY 20, on fewer lines (880 against 1,084).
- Surprise 5: an audit bug was caught during the build (pandas map converting the blank pass-through row's None to NaN, inflating the parsed count to 1,964); fixed and re-verified against the csv-only verifier at 1,963.
- Incomplete check: what any single name string or program title represents in award terms (award dates, award amounts, subrecipient identities) cannot be determined from this service, which records expenditure lines only. Flagged in the brief's alternative-explanations section and Who can act.
- First use of the Schedule of Federal Grant Awards in this series - flagged per section 11.3.

## Cold-reader gate
- Completed 2026-12-10 by a fresh re-read of the finished brief only. Return: (1) Point: Nashville's federal grant schedule totals $2.92 billion over FY 2016-2025, with about 70 percent in the last five years on fewer, larger lines, most dollars under the school system's name spellings and a few large pandemic-era education programs, and only 1.63 percent recorded as passed through to subrecipients, with rankings by recorded name strings, not merged organizations. (2) Most memorable number: 70.23 percent in FY 2021-2025. (3) Bored/lost: the CFDA section, judged necessary. Point matches the recorded thesis in substance. No structure fix was needed; no figure changed. Story gate PASS.
