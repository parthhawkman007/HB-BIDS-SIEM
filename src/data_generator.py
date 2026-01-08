import pandas as pd
import random

def generate_data(rows=500):
    data = []

    for _ in range(rows):
        data.append({
            "user_id": f"user_{random.randint(1,5)}",
            "login_hour": random.randint(8, 23),
            "session_duration": random.randint(10, 180),
            "files_accessed": random.randint(1, 20),
            "commands_run": random.randint(5, 50),
            "access_interval": random.uniform(1, 15)
        })

    df = pd.DataFrame(data)
    df.to_csv("data/user_activity.csv", index=False)
    print("✅ User behavior data generated.")

if __name__ == "__main__":
    generate_data()
