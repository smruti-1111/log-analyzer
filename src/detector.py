def detect(logs):
    issues = []

    for log in logs:
        if log["level"] == "ERROR":
            issues.append({"type": "ERROR", "detail": log})

        if "CPU" in log["message"]:
            issues.append({"type": "HIGH_CPU", "detail": log})

    return issues
