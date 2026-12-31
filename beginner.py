"""Practice turning a bug report into a small JSON object (offline rules)."""
import json

# Press Enter to use the sample, or type your own fictional bug report.
report = input("Describe a bug (or press Enter for a sample): ").strip()
if not report:
    report = "Users cannot log in with valid credentials."

# Make matching case-insensitive.
lower_report = report.lower()

# Pick a severity and category using simple if/elif rules.
if "cannot log in" in lower_report:
    severity = "high"
    category = "authentication"
elif "slow" in lower_report:
    severity = "medium"
    category = "performance"
elif "button" in lower_report or "typo" in lower_report:
    severity = "low"
    category = "UI"
else:
    severity = "medium"
    category = "other"

# A dictionary organizes the information into named fields.
issue = {"title": report[:100], "severity": severity, "category": category}

# Print human-readable JSON. This is not a real AI model.
print("Offline demo (keyword rules, not an LLM)")
print(json.dumps(issue, indent=2))
