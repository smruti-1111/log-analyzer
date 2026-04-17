from parser import parse_line
from sanitizer import sanitize
from detector import detect
from llm import ask_llm, build_prompt

def run():
    with open("../logs/sample.log") as f:
        lines = f.readlines()

    parsed = [parse_line(l) for l in lines]
    parsed = [p for p in parsed if p]

    sanitized = [sanitize(p) for p in parsed]

    issues = detect(sanitized)

    prompt = build_prompt(issues)
    result = ask_llm(prompt)

    print("\n=== AI ANALYSIS ===\n")
    print(result)

if __name__ == "__main__":
    run()
