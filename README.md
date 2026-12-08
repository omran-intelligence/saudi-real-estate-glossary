---
license: cc-by-4.0
language:
- ar
- en
pretty_name: Saudi Real Estate Glossary (Arabic-English)
size_categories:
- n<1K
task_categories:
- translation
- text-classification
tags:
- real-estate
- saudi-arabia
- glossary
- arabic
configs:
- config_name: default
  data_files: glossary.jsonl
---

# Saudi Real Estate Glossary (Arabic-English)

A bilingual glossary of terms used in the Saudi real estate market: property types,
transactions, leasing (Ejar), off-plan sales (Wafi), taxes (RETT, white land fee),
planning and permits (Balady), the property registry and title deeds, home finance
(REDF, Islamic finance) and the professions of the sector.

Every definition is written in our own words, in English and Arabic. Definitions are
plain-language explanations, not legal texts: for any legal purpose, refer to the
official regulations.

## Fields

| Field | Description |
|---|---|
| `id` | Stable identifier (`sre-001` ...) |
| `term_ar` | Term in Arabic |
| `term_en` | Usual English rendering |
| `transliteration` | Simplified Latin transliteration |
| `category` | One of: property types, transactions, leasing, off-plan, taxes, planning and permits, registry, finance, professions |
| `definition_en` | Short definition in English |
| `definition_ar` | Short definition in Arabic |
| `official_body` | Government body responsible for the concept, when relevant (may be empty) |
| `source_url` | Public website of that body, when it was checked to resolve (may be empty) |

## Files

- `glossary.csv` and `glossary.jsonl`: the same data in two formats (UTF-8).
- `build_glossary.py`: regenerates both files from the entries in the script.
- `validate.py`: checks required fields, duplicates, categories and that both files agree.
- `verify_urls.py`: checks that every `source_url` resolves.

## Usage

```bash
python3 build_glossary.py
python3 validate.py
python3 verify_urls.py
```

```python
from datasets import load_dataset
ds = load_dataset("json", data_files="glossary.jsonl")
```

No third-party Python packages are required.

## Licence

Creative Commons Attribution 4.0 International (CC BY 4.0). You may share and adapt
the glossary for any purpose, with attribution.

## Credits

Built by Omran Intelligence (https://omranintelligence.com), Saudi real-estate data.
