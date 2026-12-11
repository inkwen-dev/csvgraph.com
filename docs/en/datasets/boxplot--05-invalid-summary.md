# Invalid summary ordering

[简体中文](../../zh-CN/datasets/boxplot--05-invalid-summary.md)

Use this example to explore box plots. Read the chart guide before changing settings.

**Rows:** 1. **Sheet:** `Invalid summary`.

[CSV](../../../datasets/practice/boxplot/05-invalid-summary.csv) | [TSV](../../../datasets/practice/boxplot/05-invalid-summary.tsv) | [Excel](../../../datasets/practice/boxplot/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Group`, `Min`, `Q1`, `Median`, `Q3`, `Max`

Raw mode takes group and numeric observation columns. Summary mode takes Group, Min, Q1, Median, Q3 and Max; choose the mode explicitly.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/boxplot.md)

This input is deliberately invalid. Expect a clear error and disabled export until corrected. Replace it with the first valid dataset to check recovery.

Choose Summary input and map Min/Q1/Median/Q3/Max.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Error | `"box_order"` |

[Back to examples](../datasets.md#boxplot)
