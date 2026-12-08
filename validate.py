"""Validate glossary.csv and glossary.jsonl: required fields filled, no duplicates, files agree."""
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
REQUIRED = ["id", "term_ar", "term_en", "transliteration", "category",
            "definition_en", "definition_ar"]
CATEGORIES = {"property types", "transactions", "leasing", "off-plan", "taxes",
              "planning and permits", "registry", "finance", "professions"}


def main():
    errors = []
    with open(HERE / "glossary.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    with open(HERE / "glossary.jsonl", encoding="utf-8") as f:
        jrows = [json.loads(line) for line in f if line.strip()]
    if rows != jrows:
        errors.append("CSV and JSONL differ")
    for key in ("id", "term_ar", "term_en", "definition_en", "definition_ar"):
        seen = {}
        for r in rows:
            v = r[key].strip().lower()
            if v in seen:
                errors.append(f"duplicate {key}: {r[key]!r} ({seen[v]}, {r['id']})")
            seen[v] = r["id"]
    for r in rows:
        for k in REQUIRED:
            if not r.get(k, "").strip():
                errors.append(f"{r.get('id')}: empty {k}")
        if r["category"] not in CATEGORIES:
            errors.append(f"{r['id']}: bad category {r['category']}")
        if r["source_url"] and not r["source_url"].startswith("https://"):
            errors.append(f"{r['id']}: source_url not https")
        if r["source_url"] and not r["official_body"]:
            errors.append(f"{r['id']}: source_url without official_body")
    for e in errors:
        print("ERROR", e)
    print(f"{len(rows)} entries, {len(errors)} errors")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
