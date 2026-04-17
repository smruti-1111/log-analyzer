import re

pattern = r'(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (\w+) (\w+) (.+)'

def parse_line(line):
    match = re.match(pattern, line)
    if not match:
        return None
    
    return {
        "timestamp": match.group(1),
        "level": match.group(2),
        "device": match.group(3),
        "message": match.group(4)
    }
