# Campaign outcomes

[简体中文](../../zh-CN/datasets/bubble--01-campaigns.md)

Use this example to explore bubble charts. Read the chart guide before changing settings.

**Rows:** 4. **Sheet:** `Campaigns`.

[CSV](../../../datasets/practice/bubble/01-campaigns.csv) | [TSV](../../../datasets/practice/bubble/01-campaigns.tsv) | [Excel](../../../datasets/practice/bubble/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Spend`, `Signups`, `Customers`, `Campaign`

Numeric X, numeric Y and a third non-negative size value on each row; an optional label identifies the observation.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/bubble.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Values | `[[[1200, 42, 10], [2500, 76, 25], [4200, 110, 45], [6500, 150, 70]]]` |

[Back to examples](../datasets.md#bubble)
