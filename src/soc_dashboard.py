import pandas as pd

def soc_dashboard():
    df = pd.read_csv("data/explained_activity.csv")

    print("\n🛡️ SOC DASHBOARD")
    print("-" * 50)
    print("Total Events:", len(df))
    print("High Risk Events:", len(df[df["risk_score"] > 60]))
    print("Suspicious Events:", len(df[(df["risk_score"] > 40) & (df["risk_score"] <= 60)]))

    print("\n🚨 Top Alerts:")
    print(df[df["risk_score"] > 60][
        ["user_id", "risk_score", "explanation"]
    ])

if __name__ == "__main__":
    soc_dashboard()
