import pandas as pd

def generate_alerts():
    df = pd.read_csv("data/risk_scored_activity.csv")

    critical = df[df["risk_score"] > 60]
    suspicious = df[(df["risk_score"] > 40) & (df["risk_score"] <= 60)]

    if not critical.empty:
        print("🚨 CRITICAL SECURITY ALERT 🚨")
        print(critical)

    elif not suspicious.empty:
        print("⚠️ Suspicious activity detected.")
        print(suspicious)

    else:
        print("✅ No threats detected.")

if __name__ == "__main__":
    generate_alerts()
