import pandas as pd

def correlate_events():
    df = pd.read_csv("data/explained_activity.csv")

    if "user_id" not in df.columns:
        raise ValueError("❌ user_id missing. Regenerate data pipeline.")

    df["severity"] = "LOW"
    df.loc[df["risk_score"] > 40, "severity"] = "MEDIUM"
    df.loc[df["risk_score"] > 60, "severity"] = "HIGH"

    correlated = df.groupby("user_id").filter(
        lambda x: (x["severity"] == "HIGH").sum() >= 2
    )

    correlated.to_csv("data/siem_alerts.csv", index=False)
    print("🧠 SIEM correlation complete.")

if __name__ == "__main__":
    correlate_events()
