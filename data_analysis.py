"""
Week 1 - Logistics Delivery Performance Analysis
Prepared by: Shrishti Pandey
Organization: Yuva Intern
Internship: Data Analytics Internship

This script performs basic data understanding, cleaning checks,
KPI calculation, feature engineering and visualization.
"""

from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "DataCoSupplyChainDataset.csv"
OUTPUT_DIR = ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

REQUIRED_COLUMNS = [
    "Days for shipping (real)",
    "Days for shipment (scheduled)",
    "Late_delivery_risk",
]

def load_data():
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found at {DATA_PATH}. "
            "Download DataCoSupplyChainDataset.csv from the official Mendeley Data source "
            "and place it in the data/ folder."
        )
    return pd.read_csv(DATA_PATH)

def validate_columns(df):
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"Required columns are missing: {missing}")

def main():
    print("=" * 60)
    print("LOGISTICS DELIVERY PERFORMANCE ANALYSIS - WEEK 1")
    print("=" * 60)

    df = load_data()
    validate_columns(df)

    print("\nDataset shape:", df.shape)
    print("\nFirst five rows:")
    print(df.head())

    print("\nMissing values (top 15):")
    print(df.isna().sum().sort_values(ascending=False).head(15))

    duplicate_count = int(df.duplicated().sum())
    print("\nDuplicate rows:", duplicate_count)

    # Numeric conversion
    actual = pd.to_numeric(df["Days for shipping (real)"], errors="coerce")
    scheduled = pd.to_numeric(
        df["Days for shipment (scheduled)"], errors="coerce"
    )
    risk = pd.to_numeric(df["Late_delivery_risk"], errors="coerce")

    # Feature engineering
    df["shipping_delay_gap"] = actual - scheduled

    # KPIs
    valid_risk = risk.dropna()
    late_rate = (valid_risk.mean() * 100) if len(valid_risk) else np.nan
    actual_avg = actual.mean()
    scheduled_avg = scheduled.mean()
    gap_avg = df["shipping_delay_gap"].mean()

    print("\n--- KPI SUMMARY ---")
    print(f"Late delivery risk rate: {late_rate:.2f}%")
    print(f"Not-late rate: {100 - late_rate:.2f}%")
    print(f"Average actual shipping time: {actual_avg:.3f} days")
    print(f"Average scheduled shipping time: {scheduled_avg:.3f} days")
    print(f"Average schedule gap: {gap_avg:.3f} days")

    # Save a compact KPI file
    kpi = pd.DataFrame({
        "KPI": [
            "Raw records",
            "Variables",
            "Late delivery risk rate (%)",
            "Not-late rate (%)",
            "Average actual shipping days",
            "Average scheduled shipping days",
            "Average schedule gap (days)",
        ],
        "Value": [
            len(df),
            len(df.columns),
            round(late_rate, 2),
            round(100 - late_rate, 2),
            round(actual_avg, 3),
            round(scheduled_avg, 3),
            round(gap_avg, 3),
        ],
    })
    kpi.to_csv(OUTPUT_DIR / "week1_kpi_summary.csv", index=False)

    # Figure 1: delivery risk
    counts = risk.value_counts(dropna=True).sort_index()
    labels = ["Not Late" if x == 0 else "Late" for x in counts.index]

    plt.figure(figsize=(7, 4.5))
    plt.bar(labels, counts.values)
    plt.title("Delivery Risk Distribution")
    plt.ylabel("Number of Records")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "delivery_risk_distribution.png", dpi=180)
    plt.close()

    # Figure 2: scheduled vs actual
    plt.figure(figsize=(7, 4.5))
    plt.bar(
        ["Scheduled", "Actual"],
        [scheduled_avg, actual_avg],
    )
    plt.title("Average Scheduled vs Actual Shipping Time")
    plt.ylabel("Average Shipping Days")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "scheduled_vs_actual_shipping.png", dpi=180)
    plt.close()

    # Figure 3: delay-gap distribution
    plt.figure(figsize=(7, 4.5))
    df["shipping_delay_gap"].dropna().plot(kind="hist", bins=15)
    plt.title("Shipping Delay Gap Distribution")
    plt.xlabel("Actual Days - Scheduled Days")
    plt.ylabel("Number of Records")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "shipping_delay_gap_distribution.png", dpi=180)
    plt.close()

    print("\nAnalysis completed.")
    print("Charts and KPI summary saved in:", OUTPUT_DIR)

if __name__ == "__main__":
    main()
