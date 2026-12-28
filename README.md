# Green Bond Portfolio Impact Tracker

> **SAMPLE / SYNTHETIC PORTFOLIO PROJECT** — built to demonstrate method and
> skills. All data is invented; no real clients, employers or results.

**Author:** Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
**Category:** ESG & Sustainable Finance · **Tools:** Python, pandas

## Problem
Green bond reporting must connect proceeds allocated to measurable environmental impact per dirham invested.

## What this project does
CO2-avoided intensity per AED million by holding, with allocation ratio for impact reporting.

## Method
1. Define the KPI as a ratio of two auditable totals.
2. Rank segments and compare with the weighted average.
3. Quantify the best-to-weakest gap for follow-up.

## How to run
```bash
pip install -r requirements.txt
python green_bond_portfolio_tracker.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data
`data/sample_data.csv` (6 rows) is fully synthetic and labelled as
such in `data/SAMPLE-DATA-NOTICE.txt`. Amounts are in AED where stated,
reflecting a UAE finance context; entities and counterparties are invented.

## Files
- `green_bond_portfolio_tracker.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail

## Skills shown
ESG analysis, Sustainable finance, Panel data · Python, pandas

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented
in the code and must be replaced with live policy/ERP data before any real
decision. Tax projects are estimators, not tax advice.

## Sample results (synthetic data, verified by running the code)

- Segments compared: 6
- Weighted-average KPI: 11.392
- Best segment: Water project bond
- Best KPI: 17.7696
- Weakest segment: Wind project bond
- Weakest KPI: 4.2132

Full results: `outputs/results.md`.
