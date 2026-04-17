import re

def sanitize(log):
    log["message"] = re.sub(r'\b\d{1,3}(\.\d{1,3}){3}\b', '[IP]', log["message"])
    return log
