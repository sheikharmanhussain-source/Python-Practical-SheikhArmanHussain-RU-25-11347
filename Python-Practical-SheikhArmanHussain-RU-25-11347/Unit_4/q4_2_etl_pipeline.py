import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict
import os

base = os.path.dirname(__file__)
csv_path = os.path.join(base, "records.csv")
json_path = os.path.join(base, "output.json")
xml_path = os.path.join(base, "output.xml")
html_path = os.path.join(base, "output.html")

records = []
with open(csv_path, "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        row["Score"] = float(row["Score"])
        records.append(row)

groups = defaultdict(list)
for r in records:
    groups[r["Branch"]].append(r["Score"])

summary = {}
for branch, scores in groups.items():
    summary[branch] = {
        "count": len(scores),
        "mean": round(sum(scores) / len(scores), 2),
        "min": min(scores),
        "max": max(scores),
    }

threshold = 70
filtered = [r for r in records if r["Score"] >= threshold]

with open(json_path, "w") as f:
    json.dump({"summary": summary, "filtered_records": filtered}, f, indent=4)

root = ET.Element("Report")
records_el = ET.SubElement(root, "FilteredRecords")
for r in filtered:
    item = ET.SubElement(records_el, "Record")
    for k, v in r.items():
        child = ET.SubElement(item, k)
        child.text = str(v)
tree = ET.ElementTree(root)
tree.write(xml_path, encoding="utf-8", xml_declaration=True)

rows_html = "".join(
    f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td><td>{r['Score']}</td><td>{r['Status']}</td></tr>"
    for r in filtered
)
html = f"""<html>
<head><style>
table {{ border-collapse: collapse; width: 60%; font-family: Arial; }}
th, td {{ border: 1px solid #333; padding: 8px; text-align: left; }}
th {{ background-color: #4CAF50; color: white; }}
</style></head>
<body>
<h2>Filtered Records (Score >= {threshold})</h2>
<table>
<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
{rows_html}
</table>
</body>
</html>"""

with open(html_path, "w") as f:
    f.write(html)

print("ETL completed. Files saved: output.json, output.xml, output.html")
