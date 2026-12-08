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
tags:
- real-estate
- saudi-arabia
- glossary
- terminology
- bilingual
- arabic
configs:
- config_name: default
  data_files: glossary.jsonl
---

# Saudi Real Estate Glossary (Arabic-English)

167 terms from the Saudi property market, each with the Arabic term, its usual English
rendering, a Latin transliteration and a one-line definition in both languages. Use it to
read Arabic deeds, contracts, permits and government portals, to map Arabic column names
in a dataset to English, or as a reference list for translation.

| English | Arabic | Transliteration | Category | Definition |
|---|---|---|---|---|
| Title transfer | إفراغ | ifragh | transactions | The formal step that moves the deed from seller to buyer. |
| Title deed | صك | sakk | registry | The official document proving ownership of a property. |
| Escrow account | حساب ضمان | hisab daman | off-plan | A bank account holding buyers' payments, released to the developer by stage of works. |
| Real Estate Transaction Tax (RETT) | ضريبة التصرفات العقارية | dareebat at-tasarrufat al-'aqariyya | taxes | A tax levied on the value of a property when it changes hands. |
| Building permit | رخصة بناء | rukhsat bina' | planning and permits | Municipal approval required before construction starts. |

Every row also has an Arabic definition (`definition_ar`). The full table is in
`glossary.csv` and `glossary.jsonl`, same content, UTF-8.

## Load it

With the Hugging Face `datasets` library:

```python
from datasets import load_dataset

ds = load_dataset("omran-intelligence/saudi-real-estate-glossary", split="train")
print(ds.num_rows)
print(ds[83])
```

```text
167
{'id': 'sre-084', 'term_ar': 'ضريبة التصرفات العقارية', 'term_en': 'Real Estate Transaction Tax (RETT)', 'transliteration': "dareebat at-tasarrufat al-'aqariyya", 'category': 'taxes', 'definition_en': 'A tax levied on the value of a property when it changes hands.', 'definition_ar': 'ضريبة تفرض على قيمة العقار عند انتقال ملكيته.', 'official_body': 'ZATCA', 'source_url': 'https://www.zatca.gov.sa'}
```

With pandas, straight from GitHub, looking up an Arabic term:

```python
import pandas as pd

url = "https://raw.githubusercontent.com/omran-intelligence/saudi-real-estate-glossary/master/glossary.csv"
df = pd.read_csv(url, keep_default_na=False)

row = df[df.term_ar == "إفراغ"].iloc[0]
print(row.term_en, "|", row.definition_en)
```

```text
Title transfer | The formal step that moves the deed from seller to buyer.
```

`keep_default_na=False` keeps empty `official_body` and `source_url` cells as empty
strings instead of NaN.

In Excel, open the CSV through Data > From Text/CSV and pick UTF-8 as the file origin.
Double-clicking the file can show the Arabic as garbled characters.

## Fields

| Field | Description |
|---|---|
| `id` | Stable identifier, `sre-001` to `sre-167` |
| `term_ar` | Term in Arabic |
| `term_en` | Usual English rendering |
| `transliteration` | Simplified Latin transliteration |
| `category` | One of the nine categories below |
| `definition_en` | One-line definition in English |
| `definition_ar` | One-line definition in Arabic |
| `official_body` | Government body responsible for the concept, when there is a clear one (often empty) |
| `source_url` | Home page of that body, set only where the link was checked to resolve (often empty) |

| Category | Terms |
|---|---|
| property types | 26 |
| transactions | 23 |
| planning and permits | 22 |
| leasing | 20 |
| registry | 19 |
| finance | 19 |
| off-plan | 14 |
| professions | 14 |
| taxes | 10 |

## Limits

- Definitions are plain-language explanations written by Omran Intelligence, not legal
  text. For anything with legal weight, read the regulation itself.
- The glossary was written in December 2026. Saudi real estate rules change often; a
  definition of a fee, licence or programme can go out of date.
- `official_body` is filled for 28 of the 167 terms and `source_url` for 23 of them. An
  empty `official_body` does not mean no authority is involved. `source_url` is the
  body's home page, not the page of a specific rule.
- Transliterations follow no formal scheme (not ISO 233, not ALA-LC) and are not fully
  consistent: the same long vowel can be written `ee` in one term and `i` in another.
- Each term sits in one category, even where it could fit two (`Real estate broker` is
  filed under leasing, `Municipal fees` under taxes).
- `term_en` is the rendering most used in the market. The English name on a government
  website can differ.

## Rebuild and check

The data lives in `build_glossary.py`. These scripts are in the
[GitHub repository](https://github.com/omran-intelligence/saudi-real-estate-glossary)
and need only the Python standard library.

```bash
python3 build_glossary.py   # regenerate glossary.csv and glossary.jsonl
python3 validate.py         # required fields, duplicates, categories, CSV and JSONL agree
python3 verify_urls.py      # every source_url answers with HTTP < 400
```

## Citation

```bibtex
@misc{omran_saudi_real_estate_glossary_2026,
  title        = {Saudi Real Estate Glossary (Arabic-English)},
  author       = {{Omran Intelligence}},
  year         = {2026},
  howpublished = {\url{https://huggingface.co/datasets/omran-intelligence/saudi-real-estate-glossary}},
  note         = {CC BY 4.0}
}
```

## Licence

Creative Commons Attribution 4.0 International (CC BY 4.0), full text in `LICENSE`. You
may share and adapt the glossary for any purpose, with attribution to Omran Intelligence.

## Related reading

Omran Intelligence publishes longer explainers on some of these terms:

- [How the Wafi licence protects off-plan buyers](https://omranintelligence.com/insights/off-plan-sales-saudi-arabia/)
- [Real Estate Transaction Tax](https://omranintelligence.com/insights/real-estate-transaction-tax-saudi-arabia/)
- [The white land fee](https://omranintelligence.com/insights/saudi-white-land-tax/)
- [The FAL brokerage licence](https://omranintelligence.com/insights/saudi-real-estate-brokerage-license/)
- [Saudi real estate data: a guide to public sources](https://omranintelligence.com/insights/saudi-real-estate-data-sources/)

Built by [Omran Intelligence](https://omranintelligence.com), Saudi real estate data.
