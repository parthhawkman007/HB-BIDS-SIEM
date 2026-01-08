import pandas as pd

def detect_insider_threats():
    df = pd.read_csv("data/user_activity.csv")

    df["file_trend"] = df.groupby("user_id")["files_accessed"].rolling(
        window=5, min_periods=3
    ).mean().reset_index(0, drop=True)

    suspicious = df[df["file_trend"] > df["files_accessed"].mean() * 1.5]

    suspicious.to_csv("data/insider_threats.csv", index=False)

    if not suspicious.empty:
        print("🚨 Insider threat behavior detected.")
    else:
        print("✅ No insider threat patterns.")

if __name__ == "__main__":
    detect_insider_threats()
