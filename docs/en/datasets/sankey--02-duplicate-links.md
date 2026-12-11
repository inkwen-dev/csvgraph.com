# Repeated links

[简体中文](../../zh-CN/datasets/sankey--02-duplicate-links.md)

Use this example to explore sankey diagrams. Read the chart guide before changing settings.

**Rows:** 3. **Sheet:** `02-duplicate-links`.

[CSV](../../../datasets/practice/sankey/02-duplicate-links.csv) | [TSV](../../../datasets/practice/sankey/02-duplicate-links.tsv) | [Excel](../../../datasets/practice/sankey/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Source`, `Target`, `Flow`

Source, Target and non-negative Flow per row. Each row is an aggregated connection, not a full person journey.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/sankey.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Expected links | `2` |
| First flow | `15` |

[Back to examples](../datasets.md#sankey)
