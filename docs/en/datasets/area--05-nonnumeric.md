# Non-numeric measurements

[简体中文](../../zh-CN/datasets/area--05-nonnumeric.md)

Use this example to explore area charts. Read the chart guide before changing settings.

**Rows:** 2. **Sheet:** `05-nonnumeric`.

[CSV](../../../datasets/practice/area/05-nonnumeric.csv) | [TSV](../../../datasets/practice/area/05-nonnumeric.tsv) | [Excel](../../../datasets/practice/area/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Label`, `Value`

Ordered labels and one or more numeric series. Keep rows in the intended time order.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/area.md)

This input is deliberately invalid. Expect a clear error and disabled export until corrected. Replace it with the first valid dataset to check recovery.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Error | `"mapping"` |

[Back to examples](../datasets.md#area)
