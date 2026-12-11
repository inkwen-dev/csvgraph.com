# Reject negative values

[简体中文](../../zh-CN/datasets/pareto--pareto-05.md)

Use this example to explore pareto charts. Read the chart guide before changing settings.

**Rows:** 2. **Sheet:** `pareto-05`.

[CSV](../../../datasets/practice/pareto/pareto-05.csv) | [TSV](../../../datasets/practice/pareto/pareto-05.tsv) | [Excel](../../../datasets/practice/pareto/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Cause`, `Count`

A cause label and same-unit non-negative value per row. Total must be positive.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/pareto.md)

This input is deliberately invalid. Expect a clear error and disabled export until corrected. Replace it with the first valid dataset to check recovery.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Error | `"negative-value"` |
| Export | `false` |

[Back to examples](../datasets.md#pareto)
