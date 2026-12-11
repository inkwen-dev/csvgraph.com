# Marketing shares

[简体中文](../../zh-CN/datasets/doughnut--01-marketing.md)

Use this example to explore doughnut charts. Read the chart guide before changing settings.

**Rows:** 3. **Sheet:** `01-marketing`.

[CSV](../../../datasets/practice/doughnut/01-marketing.csv) | [TSV](../../../datasets/practice/doughnut/01-marketing.tsv) | [Excel](../../../datasets/practice/doughnut/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Label`, `Value`

A label and non-negative amount per row. At least one amount must be positive.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/doughnut.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Expected values | `[50, 30, 20]` |

[Back to examples](../datasets.md#doughnut)
