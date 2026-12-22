"""Reads a filled-in QUESTION-REVIEW.xlsx and saves the changes to src/tier-overrides.json.
Usage: python3 apply_review.py [file]. Then run build_questions.py, build.py, test.js."""
import json, pathlib, sys
from openpyxl import load_workbook
R = pathlib.Path(__file__).parent; out = R/"src/tier-overrides.json"
T = {n: i for i, n in enumerate(["Common","Too Clever","Uncommon","Rare","Deep Cut","One in a Krillion"])}; T["Remove"] = -1
wb = load_workbook(sys.argv[1] if len(sys.argv) > 1 else R/"QUESTION-REVIEW.xlsx", data_only=True)
over = json.loads(out.read_text()) if out.exists() else {}; ids = {}; n = 0
for row in wb["Answers"].iter_rows(min_row=2, values_only=True):
    ids[row[2]] = row[8]
    if row[5]: over.setdefault(row[8], {})[row[3]] = T[row[5].strip()]; n += 1
for prompt, answer, tier, *_ in wb["Missing answers"].iter_rows(min_row=3, max_col=4, values_only=True):
    if prompt and answer: over.setdefault(ids[prompt], {})[str(answer).strip()] = T[tier or "Rare"]; n += 1
out.write_text(json.dumps(over, ensure_ascii=False, indent=1)); print(n, "changes saved")
