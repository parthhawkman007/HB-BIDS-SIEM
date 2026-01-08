import pandas as pd
from sklearn.ensemble import IsolationForest

def detect_anomalies():
    df = pd.read_csv("data/user_activity.csv")

    # ✅ Keep only feature columns
    feature_cols = [
        "login_hour",
        "session_duration",
        "files_accessed",
        "commands_run",
        "access_interval"
    ]

    X = df[feature_cols]

    model = IsolationForest(
        n_estimators=100,
        contamination=0.05,
        random_state=42
    )

    # Fit + predict ONLY on features
    df["anomaly"] = model.fit_predict(X)
    df["anomaly_score"] = model.decision_function(X)

    df.to_csv("data/analyzed_activity.csv", index=False)
    print("🚨 Anomaly detection complete.")

if __name__ == "__main__":
    detect_anomalies()
