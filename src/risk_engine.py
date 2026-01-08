import pandas as pd

def calculate_risk():
    df = pd.read_csv("data/analyzed_activity.csv")

    df["risk_score"] = df["anomaly_score"].apply(
        lambda x: int(abs(x) * 100)
    )

    df.to_csv("data/risk_scored_activity.csv", index=False)
    print("📊 Risk scoring done.")

if __name__ == "__main__":
    calculate_risk()
