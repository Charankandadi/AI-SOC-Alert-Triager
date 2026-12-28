```python
"""AI-assisted SOC L1 alert triager using the Gemini REST API (stdlib only)."""
import json
import os
import sys
import urllib.request
import urllib.error

MODEL = "gemini-3.5-flash-lite"
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"


def triage_alert(alert: dict, api_key: str) -> str:
    prompt = f"""You are a Senior SOC L2 Analyst. Analyze this raw security alert and return ONLY valid JSON with these keys:
- severity (Low | Medium | High | Critical)
- mitre_technique (e.g., T1110 - Brute Force)
- summary (1-2 concise sentences)
- recommended_action (specific containment step)
- likely_false_positive (true | false)

Raw Alert:
{json.dumps(alert, indent=2)}
"""
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"responseMimeType": "application/json"},
    }
    req = urllib.request.Request(
        f"{API_URL}?key={api_key}",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        return data["candidates"][0]["content"]["parts"][0]["text"]


def main():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Error: Set GEMINI_API_KEY environment variable first.")
        sys.exit(1)
    if len(sys.argv) < 2:
        print("Usage: python triager.py <alerts.json>")
        sys.exit(1)

    with open(sys.argv[1], "r", encoding="utf-8") as f:
        alerts = json.load(f)

    for idx, alert in enumerate(alerts, start=1):
        print(f"\n=== Alert #{idx}: {alert.get('alert_name', 'Unknown')} ===")
        try:
            print(triage_alert(alert, api_key))
        except urllib.error.HTTPError as e:
            print(f"API error ({e.code}): {e.read().decode('utf-8', errors='ignore')}")


if __name__ == "__main__":
    main()
