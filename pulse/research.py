import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

REPORT_PATH = (
    PROJECT_ROOT / "data" / "sankranthi_2027_report.json"
)

EXPECTED_STATES = [
    "Andhra Pradesh",
    "Telangana",
    "Tamil Nadu",
    "Kerala",
    "Karnataka"
]

SENTIMENT_LABELS = [
    "Positive",
    "Negative",
    "Neutral",
    "Mixed",
    "Insufficient Data"
]


def load_report():
    """Load the generated Sankranthi research report."""

    if not REPORT_PATH.exists():
        raise FileNotFoundError(
            f"Research report not found: {REPORT_PATH}"
        )

    with open(REPORT_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def validate_report(report):
    """Validate the five-state research report."""

    if not isinstance(report, dict):
        raise ValueError("Report must be a JSON object")

    states = report.get("states", [])

    if len(states) != 5:
        raise ValueError("Report must contain exactly five states")

    actual_states = [state.get("state") for state in states]

    if actual_states != EXPECTED_STATES:
        raise ValueError("State names or order are incorrect")

    categories = [
        "cultural_sentiment",
        "business_sentiment",
        "harvesting_sentiment"
    ]

    for state in states:
        for category in categories:
            sentiment = state.get(category, {})
            label = sentiment.get("label")

            if label not in SENTIMENT_LABELS:
                raise ValueError(
                    f"Invalid sentiment in {state['state']}: {category}"
                )

    return True


def get_state_summary(report):
    """Generate a sentiment summary for all five states."""

    summary = []

    for state in report["states"]:
        summary.append({
            "state": state["state"],
            "cultural": state["cultural_sentiment"]["label"],
            "business": state["business_sentiment"]["label"],
            "harvesting": state["harvesting_sentiment"]["label"]
        })

    return summary


def run_research():
    """Run report loading and validation."""

    report = load_report()
    validate_report(report)

    print("Research report loaded successfully!")
    print("Five-state validation completed!")

    summary = get_state_summary(report)

    for item in summary:
        print("\nState:", item["state"])
        print("Cultural:", item["cultural"])
        print("Business:", item["business"])
        print("Harvesting:", item["harvesting"])

    return report


if __name__ == "__main__":
    run_research()