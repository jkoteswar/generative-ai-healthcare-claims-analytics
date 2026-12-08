
"""Generative AI-style Data Analyst assistant for healthcare claims.

The assistant converts a natural-language business question into an analytics
operation, calculates the answer from data, and generates a plain-English
insight and recommendation. It runs locally without an API key. In an
enterprise version, the intent layer can be connected to Azure OpenAI and
Retrieval-Augmented Generation for policy/document context.
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "healthcare_claims.csv", parse_dates=["claim_date"])

def answer(question: str) -> str:
    q = question.lower()
    denied = df[df["claim_status"] == "Denied"]
    if "denial reason" in q or "why" in q:
        top = denied["denial_reason"].value_counts().idxmax()
        count = denied["denial_reason"].value_counts().max()
        share = count / len(denied) * 100
        return (f"Insight: {top} is the top denial reason with {count:,} claims "
                f"({share:.2f}% of denials). Recommendation: strengthen front-end "
                "validation and provider documentation checks for this reason.")
    if "denial rate" in q and "provider" not in q:
        rate = len(denied) / len(df) * 100
        return (f"Insight: The overall denial rate is {rate:.2f}% "
                f"({len(denied):,} denied out of {len(df):,} claims). "
                "Recommendation: track denial rate weekly by provider type and plan type.")
    if "state" in q and ("paid" in q or "highest" in q):
        state = df.groupby("state")["paid_amount"].sum().sort_values(ascending=False)
        return (f"Insight: {state.index[0]} has the highest paid amount at "
                f"${state.iloc[0]:,.2f}. Recommendation: review provider mix and "
                "high-cost procedure concentration in this state.")
    if "provider" in q:
        rate = df.assign(is_denied=df["claim_status"].eq("Denied")).groupby("provider_type")["is_denied"].mean().sort_values(ascending=False) * 100
        return (f"Insight: {rate.index[0]} providers have the highest denial rate at "
                f"{rate.iloc[0]:.2f}%. Recommendation: provide targeted claim-submission "
                "training and documentation audits for this provider group.")
    if "processing" in q or "days" in q:
        days = df["processing_days"].mean()
        return (f"Insight: Average processing time is {days:.2f} days. "
                "Recommendation: investigate claims pending beyond the service-level target.")
    if "monthly" in q or "trend" in q:
        monthly = df.assign(month=df["claim_date"].dt.to_period("M").astype(str)).groupby("month").size()
        return (f"Insight: Claim volume ranges from {monthly.min():,} to {monthly.max():,} "
                "claims per month. Recommendation: compare volume changes with denial-rate "
                "changes to separate demand growth from quality issues.")
    return ("Try asking: What is the denial rate? Which denial reason is highest? "
            "Which state has the highest paid amount? Which provider type has the highest denial rate?")

if __name__ == "__main__":
    examples = [
        "What is the denial rate?",
        "Which denial reason is highest?",
        "Which state has the highest paid amount?",
        "Which provider type has the highest denial rate?",
        "What is the average processing time?",
    ]
    for item in examples:
        print(f"Q: {item}\nA: {answer(item)}\n")
