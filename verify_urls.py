"""Check that every distinct source_url in glossary.csv resolves (HTTP < 400)."""
import csv
import sys
import urllib.request
from pathlib import Path

urls = sorted({r["source_url"] for r in csv.DictReader(open(Path(__file__).parent / "glossary.csv", encoding="utf-8")) if r["source_url"]})
bad = 0
for u in urls:
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
        code = urllib.request.urlopen(req, timeout=20).status
    except Exception as e:  # noqa: BLE001
        code = str(e)
    ok = isinstance(code, int) and code < 400
    bad += not ok
    print("OK " if ok else "BAD", u, code)
sys.exit(1 if bad else 0)
