# Issue Triage Assistant

**Start here if you are completely new to AI engineering.** This small Python project helps a QA team organize bug reports. A bug is a problem in software, such as a login button not working. Triage means deciding which kind of problem it is and how urgent it is.

This is an AI-assisted learning project, not professional work experience.

## 1. Run the beginner version

Install Python 3.10 or newer, open the downloaded project folder in VS Code, then open the **Terminal**.

```powershell
python beginner.py
```

Press Enter to try the fictional sample, or type a report like `The dashboard is slow.` No package installation, API key, internet connection or payment is needed. The beginner version uses simple Python rules; **it does not call an AI model**.

Example output:

```json
{
  "title": "Users cannot log in with valid credentials.",
  "severity": "high",
  "category": "authentication"
}
```

## 2. Understand the code

The file [beginner.py](beginner.py) is less than 35 lines. Read and run it in this order:

| Code | What it means |
|---|---|
| `import json` | Load Python's built-in tool for writing structured JSON. |
| `input(...).strip()` | Read a report from the keyboard and remove extra spaces. |
| `if not report:` | Use the sample when nothing is entered. |
| `report.lower()` | Make all letters lowercase so matching works regardless of capitalization. |
| `if "cannot log in" in lower_report:` | Check whether that phrase exists in the report. If yes, choose high urgency. |
| `elif` / `else` | Try the next condition, or use a default when none match. |
| `issue = {...}` | Put the result into a dictionary: one named value per field. |
| `report[:100]` | Use at most 100 characters for the title. |
| `json.dumps(issue, indent=2)` | Convert the dictionary to nicely formatted JSON. |

**Practice yourself:** add a rule for `"data loss"` that sets the severity to critical. Try a new report and explain how the result changes. The rules have no knowledge beyond the phrases you write.

## 3. Learn how a real LLM API works (optional)

An LLM (large language model) can interpret text, rather than only checking exact keywords. An API sends your request from Python to a model service and returns its reply. JSON is a convenient format for structured information, and a prompt is the instruction you send to the model.

When you're ready, open [llm_beginner.py](llm_beginner.py). It is a small **real LLM API integration** using the requests library. It never runs automatically. It requires an OpenRouter API key and a currently available free model that supports JSON mode. Free availability and quotas can change; check the [model catalog](https://openrouter.ai/models) and account credit limit before trying. Use only fictional reports because live calls send your text outside your computer.

```powershell
python -m pip install requests
$env:OPENROUTER_API_KEY = Read-Host "Your own API key"
$env:OPENROUTER_MODEL = Read-Host "Free model ID, ending in :free"
python llm_beginner.py
Remove-Item Env:OPENROUTER_API_KEY
Remove-Item Env:OPENROUTER_MODEL
```

Never paste keys into the code, GitHub, shared screenshots or chat. The script rejects models other than `:free` identifiers or `openrouter/free`, and does not fall back to a paid model. No real credentials or live calls were used in preparing this exercise; the advanced version contains mocked API tests.

| Code | Simple meaning |
|---|---|
| `import os`, `import requests` | Access environment variables and send an HTTP request. |
| `os.getenv(...)` | Read your key and chosen model from your terminal environment, not the source code. |
| `messages = [...]` | The system message tells the model what to do; the user message contains the report. |
| `requests.post(...)` | Send an HTTP POST request to the model service. |
| `headers={"Authorization": ...}` | Prove that the call is authorized using your key. |
| `json={...}` | Send the chosen model, prompt and JSON-output option. |
| `timeout=30` | Stop waiting if no response arrives within 30 seconds. |
| `response.raise_for_status()` | Report a failed request rather than pretending it succeeded. |
| `response.json()["choices"][0]["message"]["content"]` | Read the model's answer from the API response. |
| `json.loads(answer)` | Convert the model's JSON text back into a Python object so it can be used. |

This example parses JSON but does not validate each field or check if the model is right. Learn reliable validation in the advanced version afterward. A real model can misclassify reports, so severity suggestions need human review.

Official reference: [Chat Completions API](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion).

## 4. Your next step

Only after you understand the beginner files, explore the [advanced guide](ADVANCED.md). The original [app.py](app.py) and [test_app.py](test_app.py) are preserved as the next lesson: CLI arguments, reproduction steps, schema validation, unit tests and a mocked API.

```powershell
python app.py
python -m unittest -v
```

**For an interview:** run the sample, change a condition yourself, explain the dictionary, then describe the difference between rule-based offline output and real LLM API output. Be honest that you are learning and that this project was AI-assisted.
