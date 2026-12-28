#!/usr/bin/env python3
"""Green Bond Portfolio Impact Tracker

SAMPLE / SYNTHETIC PORTFOLIO PROJECT — all data is invented for demonstration.
No real clients, employers, transactions or results are represented.

Author: Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
Run:    python green_bond_portfolio_tracker.py
Output: outputs/results.md and outputs/summary.csv
"""
import math
import re
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "sample_data.csv"


def load_data() -> pd.DataFrame:
    """Load the synthetic sample dataset shipped with this project."""
    return pd.read_csv(DATA_FILE)


def write_outputs(metrics: dict, summary: pd.DataFrame, notes: list) -> None:
    out = BASE / "outputs"
    out.mkdir(exist_ok=True)
    lines = ["# Results — Green Bond Portfolio Impact Tracker", "",
             "> SAMPLE / SYNTHETIC DATA — computed by running the code on the",
             "> invented dataset in `data/sample_data.csv`. Not real company results.", "",
             "## Headline metrics", ""]
    for key, value in metrics.items():
        lines.append(f"- **{key}:** {value}")
    lines += ["", "## Interpretation", ""] + [f"- {n}" if not n.startswith("-") else n for n in notes]
    lines += ["", "Full detail: `outputs/summary.csv`.", ""]
    (out / "results.md").write_text("\n".join(lines), encoding="utf-8")
    summary.to_csv(out / "summary.csv", index=False)
    for key, value in metrics.items():
        print(f"{key}: {value}")


def analyse_green_bond_portfolio_tracker():
    df = load_data()

    df["kpi"] = df["co2_avoided_tonnes"] / df["invested_aed_m"] * 1
    if "proceeds_allocated_aed_m" in df.columns:
        df["secondary_ratio"] = df["proceeds_allocated_aed_m"] / df["invested_aed_m"] * 100
    df = df.sort_values("kpi", ascending=False)
    weighted = df["co2_avoided_tonnes"].sum() / df["invested_aed_m"].sum() * 1
    best, worst = df.iloc[0], df.iloc[-1]
    metrics = {
        "Segments compared": int(len(df)),
        "Weighted-average KPI": round(float(weighted), 4),
        "Best segment": str(best["holding"]),
        "Best KPI": round(float(best["kpi"]), 4),
        "Weakest segment": str(worst["holding"]),
        "Weakest KPI": round(float(worst["kpi"]), 4),
        "Best-to-weakest gap": round(float(best["kpi"] - worst["kpi"]), 4),
        "Segments above weighted average": int((df["kpi"] > weighted).sum()),
        "Total co2_avoided_tonnes": round(float(df["co2_avoided_tonnes"].sum()), 2),
        "Total invested_aed_m": round(float(df["invested_aed_m"].sum()), 2),
    }
    cols = ["holding", "co2_avoided_tonnes", "invested_aed_m", "kpi"] + (["secondary_ratio"] if "secondary_ratio" in df.columns else [])
    summary = df[cols].round(4)
    notes = [
        f"{best['holding']} leads at {best['kpi']:.2f} vs a weighted average of {weighted:.2f}; {worst['holding']} trails at {worst['kpi']:.2f}.",
        "Weighted average (totals ratio) is used instead of a simple mean so large segments carry their proper weight.",
        "Next step in practice: split the gap into price/rate, volume/mix and cost effects before setting targets.",
    ]

    return metrics, summary, notes


if __name__ == "__main__":
    _metrics, _summary, _notes = analyse_green_bond_portfolio_tracker()
    write_outputs(_metrics, _summary, _notes)
