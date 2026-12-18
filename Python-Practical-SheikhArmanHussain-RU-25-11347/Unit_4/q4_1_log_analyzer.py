from collections import Counter
from datetime import datetime
import os

base = os.path.dirname(__file__)
log_path = os.path.join(base, "server.log")
report_path = os.path.join(base, "report.txt")
audit_path = os.path.join(base, "audit.txt")

with open(log_path, "r") as f:
    lines = f.readlines()

text = "".join(lines)
words = text.lower().split()
total_lines = len(lines)
total_words = len(words)
total_chars = len(text)

info_count = sum(1 for line in lines if "INFO" in line)
warn_count = sum(1 for line in lines if "WARNING" in line)
error_count = sum(1 for line in lines if "ERROR" in line)

top_words = Counter(words).most_common(5)

report = [
    "=== Log Analysis Report ===",
    f"Total Lines: {total_lines}",
    f"Total Words: {total_words}",
    f"Total Characters: {total_chars}",
    f"INFO: {info_count}, WARNING: {warn_count}, ERROR: {error_count}",
    "Top 5 Words:",
]
for word, count in top_words:
    report.append(f"  {word}: {count}")

with open(report_path, "w") as f:
    f.write("\n".join(report) + "\n")

with open(audit_path, "a") as f:
    f.write(f"Report generated at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

print("\n".join(report))
