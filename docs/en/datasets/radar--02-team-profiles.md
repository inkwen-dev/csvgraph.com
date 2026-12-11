# Team profiles

[简体中文](../../zh-CN/datasets/radar--02-team-profiles.md)

Use this example to explore radar charts. Read the chart guide before changing settings.

**Rows:** 4. **Sheet:** `Team profiles`.

[CSV](../../../datasets/practice/radar/02-team-profiles.csv) | [TSV](../../../datasets/practice/radar/02-team-profiles.tsv) | [Excel](../../../datasets/practice/radar/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Measure`, `Team East`, `Team West`, `Team Central`

One row per shared metric and one numeric column per compared object. Use comparable scales and explain normalization.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/radar.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Labels | `["Planning", "Delivery", "Quality", "Support"]` |
| Datasets | `[[4.5, 4, 3.5, 4.5], [3, 4.5, 4, 4], [4, 3, 4.5, 3.5]]` |

[Back to examples](../datasets.md#radar)
