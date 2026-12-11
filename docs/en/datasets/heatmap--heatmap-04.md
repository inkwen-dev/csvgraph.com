# Constant matrix

[简体中文](../../zh-CN/datasets/heatmap--heatmap-04.md)

Use this example to explore heatmaps. Read the chart guide before changing settings.

**Rows:** 2. **Sheet:** `heatmap-04`.

[CSV](../../../datasets/practice/heatmap/heatmap-04.csv) | [TSV](../../../datasets/practice/heatmap/heatmap-04.tsv) | [Excel](../../../datasets/practice/heatmap/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Team`, `Q1`, `Q2`

Matrix mode: first column contains unique row names, remaining selected columns numeric cells. Long table mode: choose X, Y and Value columns.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/heatmap.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

Use Matrix with an automatic color domain. Every actual value remains 5 even when the color scale expands to 4–6.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Actual range | `[5, 5]` |
| Auto domain | `[4, 6]` |
| Numeric | `4` |

[Back to examples](../datasets.md#heatmap)
