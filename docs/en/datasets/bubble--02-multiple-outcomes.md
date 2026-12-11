# Multiple outcome columns

[简体中文](../../zh-CN/datasets/bubble--02-multiple-outcomes.md)

Use this example to explore bubble charts. Read the chart guide before changing settings.

**Rows:** 3. **Sheet:** `Multiple outcomes`.

[CSV](../../../datasets/practice/bubble/02-multiple-outcomes.csv) | [TSV](../../../datasets/practice/bubble/02-multiple-outcomes.tsv) | [Excel](../../../datasets/practice/bubble/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`X`, `Y1`, `Y2`, `Radius`

Numeric X, numeric Y and a third non-negative size value on each row; an optional label identifies the observation.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/bubble.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Values | `[[[1, 2, 2], [2, 3, 4], [3, 4, 3]], [[1, 5, 2], [2, 7, 4], [3, 9, 3]]]` |

[Back to examples](../datasets.md#bubble)
