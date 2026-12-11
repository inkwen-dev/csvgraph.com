# Repeated stages and zero

[简体中文](../../zh-CN/datasets/funnel--03-repeat-zero.md)

Use this example to explore funnel charts. Read the chart guide before changing settings.

**Rows:** 3. **Sheet:** `03-repeat-zero`.

[CSV](../../../datasets/practice/funnel/03-repeat-zero.csv) | [TSV](../../../datasets/practice/funnel/03-repeat-zero.tsv) | [Excel](../../../datasets/practice/funnel/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Label`, `Value`

One stage and non-negative value per row, in process order and with the same population/time scope.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/funnel.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Expected values | `[10, 0, 20]` |

[Back to examples](../datasets.md#funnel)
