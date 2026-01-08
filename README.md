# HB-BIDS SIEM (v1.0)

HB-BIDS is an AI-powered Human Behavior–Based Intrusion Detection and SIEM system.
It detects abnormal user behavior, correlates security events, maps them to MITRE ATT&CK techniques, and visualizes alerts on a SOC dashboard.

## Key Features
- Human behavior anomaly detection using unsupervised ML
- Risk-based alerting (Low / Medium / High)
- Explainable security alerts
- SIEM-style event correlation
- MITRE ATT&CK technique mapping
- REST API for alerts
- Web-based SOC dashboard

## Architecture
User Activity → Anomaly Detection → Risk Scoring → Explainability → SIEM Correlation → MITRE Mapping → API → Dashboard

## Tech Stack
- Python
- Scikit-learn
- Pandas / NumPy
- FastAPI
- Streamlit

## How to Run

### 1. Generate Data & Simulate Attack
```bash
python -m src.data_generator
python -m src.attack_simulator
