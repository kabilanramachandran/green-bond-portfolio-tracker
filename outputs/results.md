# Results — Green Bond Portfolio Impact Tracker

> SAMPLE / SYNTHETIC DATA — computed by running the code on the
> invented dataset in `data/sample_data.csv`. Not real company results.

## Headline metrics

- **Segments compared:** 6
- **Weighted-average CO2 avoided (t per AED m):** 11.392
- **Best segment:** Water project bond
- **Highest CO2 avoided (t per AED m):** 17.7696
- **Weakest segment:** Wind project bond
- **Lowest CO2 avoided (t per AED m):** 4.2132
- **CO2 avoided (t per AED m) range:** 13.5565
- **Segments above weighted average:** 4
- **Total co2_avoided_tonnes:** 3989.36
- **Total invested_aed_m:** 350.19

## Interpretation

- Water project bond leads at 17.77 vs a weighted average of 11.39; Wind project bond trails at 4.21.
- Weighted average (totals ratio) is used instead of a simple mean so large segments carry their proper weight.
- Next step in practice: split the gap into price/rate, volume/mix and cost effects before setting targets.

Full detail: `outputs/summary.csv`.
