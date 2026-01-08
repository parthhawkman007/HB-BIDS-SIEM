import pandas as pd

FEATURES = [
    "login_hour",
    "session_duration",
    "files_accessed",
    "commands_run",
    "access_interval"
]

def build_user_profiles():
    df = pd.read_csv("data/user_activity.csv")

    profiles = df.groupby("user_id")[FEATURES].mean()
    profiles.to_csv("data/user_baselines.csv")

    print("👤 User baselines created.")

if __name__ == "__main__":
    build_user_profiles()
