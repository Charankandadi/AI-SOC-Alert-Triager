# AI SOC Alert Triager

An AI-assisted SOC L1 triage tool that ingests raw security alert JSON logs, analyzes them with the **Gemini API**, maps findings to **MITRE ATT&CK**, and generates structured JSON incident summaries with containment recommendations.

## Features
- Structured JSON output (`severity`, `mitre_technique`, `summary`, `recommended_action`, `likely_false_positive`).
- Zero hardcoded credentials—reads `GEMINI_API_KEY` from environment variables.
- Ships with realistic sample alerts (`sample_alerts.json`) for instant testing.

## Usage
```bash
export GEMINI_API_KEY="your_api_key_here"
python triager.py sample_alerts.json
