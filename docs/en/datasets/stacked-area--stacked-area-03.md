# Repeated continuous X

[简体中文](../../zh-CN/datasets/stacked-area--stacked-area-03.md)

Use this example to explore stacked area charts. Read the chart guide before changing settings.

**Rows:** 3. **Sheet:** `stacked-area-03`.

[CSV](../../../datasets/practice/stacked-area/stacked-area-03.csv) | [TSV](../../../datasets/practice/stacked-area/stacked-area-03.tsv) | [Excel](../../../datasets/practice/stacked-area/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Date`, `Online`, `Store`

One ordered X column and at least two same-unit non-negative series. Category mode preserves row order and equal spacing. Time/Number mode uses actual spacing.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/stacked-area.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

In Time mode Keep rejects duplicate X. Choose Sum explicitly to aggregate, or switch to Category to preserve separate rows.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Time keep error | `"duplicate-x"` |
| Sum first | `[30, 15]` |
| Category rows | `3` |

[Back to examples](../datasets.md#stacked-area)
