# Zero and missing cells

[简体中文](../../zh-CN/datasets/heatmap--heatmap-01.md)

Use this example to explore heatmaps. Read the chart guide before changing settings.

**Rows:** 2. **Sheet:** `heatmap-01`.

[CSV](../../../datasets/practice/heatmap/heatmap-01.csv) | [TSV](../../../datasets/practice/heatmap/heatmap-01.tsv) | [Excel](../../../datasets/practice/heatmap/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Store`, `M1`, `M2`

Matrix mode: first column contains unique row names, remaining selected columns numeric cells. Long table mode: choose X, Y and Value columns.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/heatmap.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Numeric | `3` |
| Missing | `1` |
| Actual range | `[-1, 2]` |
| Auto diverging domain | `[-2, 2]` |

[Back to examples](../datasets.md#heatmap)
