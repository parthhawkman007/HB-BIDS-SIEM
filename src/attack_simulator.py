import pandas as pd
import random

def inject_attack(count=5):
    df = pd.read_csv("data/user_activity.csv")

    attacker = "user_1"  # force same user

    attacks = []
    for _ in range(count):
        attacks.append({
            "user_id": attacker,
            "login_hour": random.randint(1, 3),
            "session_duration": random.randint(400, 700),
            "files_accessed": random.randint(600, 1200),
            "commands_run": random.randint(300, 700),
            "access_interval": random.uniform(0.05, 0.3)
        })

    df = pd.concat([df, pd.DataFrame(attacks)], ignore_index=True)
    df.to_csv("data/user_activity.csv", index=False)

    print("🚨 Targeted attack injected for", attacker)

if __name__ == "__main__":
    inject_attack()
