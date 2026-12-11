def calculate_risk_score(alerts):
    """calculate a risk score based on detected login anomalies."""

    risk_points = {
        "Unusual login time": 30,
        "Multiple failed attempts": 40,
        "New location": 20,
        "New device": 10
    }


    score = 0


    for alert in alerts:
        score += risk_points.get(alert, 0)

    return min(score, 100)


def classify_risk(score):
    """Convert a numerical score into a risk classification."""

    if score >= 40:
        return "HIGH"

    elif score >= 20:
        return "MEDIUM"

    else:
        return "LOW"

if __name__ == "__main__":


    example_alerts = [
        "Unusual login time",
        "Multiple failed attempts"
    ]


    score = calculate_risk_score(example_alerts)
    risk_level = classify_risk(score)

    print("CyberShield Risk Scoring Engine")
    print("==================================")
    print(f"Alerts: {example_alerts}")
    print(f"Risk score: {score}/100")
    print(f"Risk level: {risk_level}")
