# Issue Triage Assistant

**A beginner Python portfolio learning project** | QA · LLM APIs · structured output

Turn a messy bug report into predictable JSON with a short title, a suggested severity, a category and the reproduction steps. A QA engineer could use the result as a starting point for a ticket and then review it before filing.

This is an AI-assisted learning prototype, not professional AI engineering experience. The offline demonstration uses deterministic keyword rules, **not a real LLM**. An optional live mode integrates an OpenRouter-compatible chat completion API. Examples are fictional and contain no private data.

## Quick start (Windows / PowerShell)

Install Python 3.10 or newer. Open this folder in VS Code or PowerShell. The project uses the Python standard library only, so no pip installs are required.

```powershell
python app.py
python app.py --report "The dashboard is slow."
python app.py --file sample_report.txt
python -m unittest -v
```

Default output for the sample:

```json
{
  "mode": "offline keyword demo",
  "issue": {
    "title": "Users cannot log in using valid credentials",
    "severity": "high",
    "category": "authentication",
    "steps_to_reproduce": [
      "Open the login page.",
      "Enter a valid username and password.",
      "Click the sign-in button."
    ]
  }
}
```

If the report has no numbered/bulleted steps, the assistant leaves the list empty. It should not invent reproduction instructions.

## Optional: use a real LLM with OpenRouter

No online API call is made by default. For live mode, create your own API key in your OpenRouter account if needed. Select a currently available free model with JSON mode support on the [model catalog](https://openrouter.ai/models). Free model availability and limits can change; verify the current cost and set a credit limit before sending requests. Never paste keys into GitHub, a Python file, a screenshot or a conversation. Keep only fictional inputs for this exercise, since live requests send the report to an external service.

PowerShell, in your own terminal:

```powershell
$env:OPENROUTER_API_KEY = Read-Host "Enter your API key"
$env:OPENROUTER_MODEL = Read-Host "Enter a compatible free model ID (ending in :free)"
python app.py --live
Remove-Item Env:OPENROUTER_API_KEY
Remove-Item Env:OPENROUTER_MODEL
```

The program accepts only a `:free` model ID or `openrouter/free`. If a model doesn't support JSON mode or a free quota is exhausted, the program reports an error rather than silently choosing a paid model or switching to the offline demo. The live request path was tested with mocked responses, not with real credentials or live inference.

Reference: [OpenRouter chat completions API](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion) and [structured output guide](https://openrouter.ai/docs/guides/features/structured-outputs).

## How the project works

```text
Bug report --> input validation --> keyword rules OR live LLM
                                      |
                                      v
                           schema validation --> JSON result
```

### Learn the code in order

1. **Imports**: `argparse` reads terminal options; `json` converts between Python objects and JSON; `os` gets credentials from environment variables; `re` matches patterns; `urllib.request` makes HTTP calls.
2. **Constants**: the allowed severity/category values and field names define what valid output looks like. `SYSTEM_PROMPT` describes the task and constraints.
3. **`validate_report(report)`**: `strip()` removes extra whitespace; the two checks stop empty or oversized reports.
4. **`contains(text, keywords)`**: `any()` returns true if at least one phrase is found. `\b` marks word boundaries.
5. **`extract_steps(report)`**: `splitlines()` separates lines; the regular expression selects numbered or bulleted lines, and `append()` adds the step text to a list.
6. **`demo_triage(report)`**: convert the input to lowercase, check keywords using `if/elif/else`, choose severity/category and form a dictionary. This baseline is easy to inspect and runs offline.
7. **`llm_triage(report)`**: read the key and model from environment variables, build the message list and request body, send an HTTP POST, parse the response into a Python dictionary, and validate it. The system message tells the model how to behave; the user message contains only the report.
8. **`validate_issue(issue)`**: verify all required fields, accepted categories and severities, string length, and the list item types. Invalid outputs raise a `ValueError` instead of being used as tickets.
9. **`main()`**: select typed text, the sample file or a user-provided file; choose live mode only on explicit request; print indented JSON. An error produces a nonzero exit code for automation.
10. **`test_app.py`**: run the offline checks, schema validation and simulated live responses. `patch()` replaces network calls for reliable tests. No model API is contacted.

## What to demonstrate during an interview

- Run the default sample and explain why it is classified high/authentication.
- Change the report to `"The button is misaligned."` and explain low/UI.
- Run `python -m unittest -v` and explain a test verifying missing reproduction steps.
- Show the JSON contract and describe how a QA dashboard could consume it.
- Explain the difference between offline keyword rules and a true LLM request; do not present the mock as an LLM.

## Interview questions

**What is an API?** A set of rules for one program to communicate with another. Here an HTTP POST sends text and receives an answer.

**What is structured output?** A predictable machine-readable dictionary instead of unpredictable prose; downstream software can read each field.

**Why validate the output?** Even when a service supports JSON, it can return the wrong values, omit fields or produce false claims. Validation stops malformed data.

**What is an evaluation?** A test for model or pipeline behavior, compared against expected outcomes. Unit tests here verify code and structure; they are not a measurement of actual LLM accuracy.

**What is a system prompt?** An instruction describing the assistant's role, output format and constraints.

**How could this be improved?** Add a labeled test set for severity and category, compare baseline versus live model, add human review, assess consistency, monitor latency, and expand input handling.

## Limitations

- Keyword rules have no contextual understanding and can misclassify negation or ambiguous reports.
- Live models can misclassify severity or invent details despite instructions.
- JSON validation checks structure, not factual accuracy. Human reviewers must check all classifications and steps.
- This local prototype doesn't file tickets, deploy software, or make production claims.
