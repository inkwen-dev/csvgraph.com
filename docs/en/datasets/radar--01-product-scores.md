# Product rating profiles

[简体中文](../../zh-CN/datasets/radar--01-product-scores.md)

Use this example to explore radar charts. Read the chart guide before changing settings.

**Rows:** 5. **Sheet:** `Product scores`.

[CSV](../../../datasets/practice/radar/01-product-scores.csv) | [TSV](../../../datasets/practice/radar/01-product-scores.tsv) | [Excel](../../../datasets/practice/radar/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Metric`, `Product A`, `Product B`

One row per shared metric and one numeric column per compared object. Use comparable scales and explain normalization.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/radar.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Labels | `["Quality", "Speed", "Support", "Value", "Ease of use"]` |
| Datasets | `[[85, 74, 92, 80, 88], [72, 90, 70, 88, 82]]` |

[Back to examples](../datasets.md#radar)
