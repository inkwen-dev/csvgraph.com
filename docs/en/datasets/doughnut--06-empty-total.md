# Empty or zero total

[简体中文](../../zh-CN/datasets/doughnut--06-empty-total.md)

Use this example to explore doughnut charts. Read the chart guide before changing settings.

**Rows:** 2. **Sheet:** `06-empty-total`.

[CSV](../../../datasets/practice/doughnut/06-empty-total.csv) | [TSV](../../../datasets/practice/doughnut/06-empty-total.tsv) | [Excel](../../../datasets/practice/doughnut/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Label`, `Value`

A label and non-negative amount per row. At least one amount must be positive.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/doughnut.md)

This input is deliberately invalid. Expect a clear error and disabled export until corrected. Replace it with the first valid dataset to check recovery.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Error | `"category_total"` |

[Back to examples](../datasets.md#doughnut)
