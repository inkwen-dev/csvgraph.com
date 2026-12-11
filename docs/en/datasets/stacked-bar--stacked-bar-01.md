# Channel totals and shares

[简体中文](../../zh-CN/datasets/stacked-bar--stacked-bar-01.md)

Use this example to explore stacked bars. Read the chart guide before changing settings.

**Rows:** 2. **Sheet:** `stacked-bar-01`.

[CSV](../../../datasets/practice/stacked-bar/stacked-bar-01.csv) | [TSV](../../../datasets/practice/stacked-bar/stacked-bar-01.tsv) | [Excel](../../../datasets/practice/stacked-bar/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Region`, `Online`, `Store`

One category and multiple numeric columns measured in the same unit. Adding them must have a business meaning.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/stacked-bar.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Totals | `[50, 55]` |
| Percent north | `[60, 40]` |
| Percent south | `[72.72727272727273, 27.272727272727273]` |

[Back to examples](../datasets.md#stacked-bar)
