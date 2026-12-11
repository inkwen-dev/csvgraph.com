# Gaps and negative measurements

[简体中文](../../zh-CN/datasets/area--02-gaps-negative.md)

Use this example to explore area charts. Read the chart guide before changing settings.

**Rows:** 3. **Sheet:** `02-gaps-negative`.

[CSV](../../../datasets/practice/area/02-gaps-negative.csv) | [TSV](../../../datasets/practice/area/02-gaps-negative.tsv) | [Excel](../../../datasets/practice/area/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Month`, `Net`

Ordered labels and one or more numeric series. Keep rows in the intended time order.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/area.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Expected series | `[[3, null, -2]]` |

[Back to examples](../datasets.md#area)
