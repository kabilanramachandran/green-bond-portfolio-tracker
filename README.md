# Green Bond Portfolio Impact Tracker

**CO2-avoided intensity per AED million by holding, with allocation ratio for impact reporting.**

By **Kabilan Ramachandran** — FP&A Analyst / Senior Accountant · MSc Business Analysis · CIMA in progress (Management Case Study level) · 7+ years UAE & Sri Lanka finance
Category: ESG & Sustainable Finance · Tools: Python, pandas

> Trend first, then the numbers behind it.

![Green Bond Portfolio Impact Tracker — dashboard summary from sample data](outputs/dashboard.png)
*Trend view computed from synthetic sample data by running the code.*

![Green Bond Portfolio Impact Tracker — chart from sample data](outputs/chart.png)
*Chart computed from this project's synthetic sample data by running the code — not real company results.*

## Results at a glance (synthetic sample)

| Metric | Sample value |
|---|---:|
| Segments compared | 6 |
| Weighted-average CO2 avoided (t per AED m) | 11.392 |
| Best segment | Water project bond |
| Highest CO2 avoided (t per AED m) | 17.7696 |
| Weakest segment | Wind project bond |
| Lowest CO2 avoided (t per AED m) | 4.2132 |

> **Insight:** Water project bond leads at 17.77 vs a weighted average of 11.39; Wind project bond trails at 4.21.

## Why this matters
Green bond reporting must connect proceeds allocated to measurable environmental impact per dirham invested.

## Method
1. Compute the headline ratio from two auditable totals — numerator and denominator are both in `outputs/summary.csv`.
2. Rank segments and compare with the weighted average.
3. Quantify the highest-to-lowest gap for follow-up.

## What this proves — work with me on
This project demonstrates green-bond impact tracking — and climate-disclosure analysis linked to cost of debt. The method transfers directly to live ERP/reporting data; the sample dataset is only there so you can verify the logic yourself.

I build tools like this for finance teams and founders — start here: **[https://kabilanramachandran.github.io/](https://kabilanramachandran.github.io/)**

## Run it yourself
```bash
pip install -r requirements.txt
python green_bond_portfolio_tracker.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data & honesty note
> **Sample / synthetic portfolio project.** `data/sample_data.csv` (6 rows) is invented and labelled in `data/SAMPLE-DATA-NOTICE.txt`; every number above was produced by actually running this code on that dataset. No real clients, employers or results are claimed. Amounts are in AED where stated, reflecting a UAE finance context.

## Files
- `green_bond_portfolio_tracker.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `outputs/chart.png` — chart rendered from the computed sample outputs

## Skills shown
ESG analysis, Sustainable finance, Panel data · Python, pandas

## Limitations
This is a method demonstration on invented data. Production use needs your chart of accounts, policies and controls wired in — that adaptation is exactly the consulting work.

---
Related projects: [esg-climate-disclosure-scoring](https://github.com/kabilanramachandran/esg-climate-disclosure-scoring) · [cse-climate-disclosure-cost-of-debt](https://github.com/kabilanramachandran/cse-climate-disclosure-cost-of-debt)
