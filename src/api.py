from fastapi import FastAPI
import pandas as pd

app = FastAPI(title="HB-BIDS SIEM API")

@app.get("/alerts")
def get_alerts():
    df = pd.read_csv("data/mitre_enriched_alerts.csv")
    return df.to_dict(orient="records")

@app.get("/summary")
def summary():
    df = pd.read_csv("data/mitre_enriched_alerts.csv")
    return {
        "total_alerts": len(df),
        "high_severity": len(df[df["severity"] == "HIGH"])
    }
