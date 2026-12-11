# Supplied five-number summaries

[简体中文](../../zh-CN/datasets/boxplot--04-five-numbers.md)

Use this example to explore box plots. Read the chart guide before changing settings.

**Rows:** 3. **Sheet:** `Five numbers`.

[CSV](../../../datasets/practice/boxplot/04-five-numbers.csv) | [TSV](../../../datasets/practice/boxplot/04-five-numbers.tsv) | [Excel](../../../datasets/practice/boxplot/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Group`, `Min`, `Q1`, `Median`, `Q3`, `Max`

Raw mode takes group and numeric observation columns. Summary mode takes Group, Min, Q1, Median, Q3 and Max; choose the mode explicitly.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/boxplot.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

Choose Summary input and map Min/Q1/Median/Q3/Max.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Values | `[{"label": "North", "values": [1, 2, 3, 4, 100], "outliers": []}, {"label": "South", "values": [-5, 0, 3, 5, 9], "outliers": []}, {"label": "East", "values": [0, 0, 0, 0, 0], "outliers": []}]` |

[Back to examples](../datasets.md#boxplot)
