import requests

def ask_llm(prompt):
    res = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "phi3",
            "prompt": prompt,
            "stream": False
        }
    )

    data = res.json()

    if "response" not in data:
        print("FULL RESPONSE:", data)   # debug
        raise Exception("Missing 'response' field")

    return data["response"]


def build_prompt(issues):
    if not issues:
        return "No issues found."

    text = ""
    for i, issue in enumerate(issues, 1):
        text += f"{i}. {issue['type']} - {issue['detail']['message']}\n"

    return f"""
You are a network engineer.

Analyze:
{text}

Give:
- Root cause
- Severity
- Fix

Be precise. No generic answers.
"""
