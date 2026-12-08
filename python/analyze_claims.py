
"""Analyze synthetic healthcare claims and generate KPI outputs."""
import json
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "healthcare_claims.csv", parse_dates=["claim_date"])
denied = df[df["claim_status"] == "Denied"]
kpi = {
    "total_claims": len(df),
    "denied_claims": len(denied),
    "denial_rate_percent": round(len(denied) / len(df) * 100, 2),
    "total_paid_amount": round(df["paid_amount"].sum(), 2),
    "average_processing_days": round(df["processing_days"].mean(), 2),
}
print(json.dumps(kpi, indent=2))
print("\nTop denial reasons:")
print(denied["denial_reason"].value_counts().head())
