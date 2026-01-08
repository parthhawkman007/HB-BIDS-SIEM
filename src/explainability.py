import pandas as pd

FEATURES = [
    "login_hour",
    "session_duration",
    "files_accessed",
    "commands_run",
    "access_interval"
]

def explain_alert(row, baseline):
    reasons = []

    for feature in FEATURES:
        if row[feature] > baseline[feature] * 2:
            reasons.append(f"{feature} unusually high")

        elif row[feature] < baseline[feature] * 0.5:
            reasons.append(f"{feature} unusually low")

    return reasons

def run_explainability():
    df = pd.read_csv("data/risk_scored_activity.csv")
    baseline = df[FEATURES].mean()

    df["explanation"] = df.apply(
        lambda row: explain_alert(row, baseline), axis=1
    )

    df.to_csv("data/explained_activity.csv", index=False)
    print("🧠 Explainability generated.")

if __name__ == "__main__":
    run_explainability()
