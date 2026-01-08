import pandas as pd

MITRE_MAP = {
    "files_accessed unusually high": {
        "technique": "T1041",
        "name": "Exfiltration Over C2 Channel"
    },
    "commands_run unusually high": {
        "technique": "T1059",
        "name": "Command and Scripting Interpreter"
    },
    "login_hour unusually low": {
        "technique": "T1078",
        "name": "Valid Accounts"
    }
}

def map_to_mitre():
    df = pd.read_csv("data/siem_alerts.csv")

    mitre_tags = []

    for _, row in df.iterrows():
        techniques = []
        for reason in eval(row["explanation"]):
            if reason in MITRE_MAP:
                techniques.append(MITRE_MAP[reason])
        mitre_tags.append(techniques)

    df["mitre_attack"] = mitre_tags

    # ✅ DO NOT DROP severity
    df.to_csv("data/mitre_enriched_alerts.csv", index=False)

    print("🎯 MITRE ATT&CK mapping complete.")

if __name__ == "__main__":
    map_to_mitre()
