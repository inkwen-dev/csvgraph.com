# Reject negative values

[简体中文](../../zh-CN/datasets/polar--05-negative.md)

Use this example to explore polar area charts. Read the chart guide before changing settings.

**Rows:** 2. **Sheet:** `05-negative`.

[CSV](../../../datasets/practice/polar/05-negative.csv) | [TSV](../../../datasets/practice/polar/05-negative.tsv) | [Excel](../../../datasets/practice/polar/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Label`, `Value`

A category and non-negative numeric value per row.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/polar.md)

This input is deliberately invalid. Expect a clear error and disabled export until corrected. Replace it with the first valid dataset to check recovery.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Error | `"category_value"` |

[Back to examples](../datasets.md#polar)
