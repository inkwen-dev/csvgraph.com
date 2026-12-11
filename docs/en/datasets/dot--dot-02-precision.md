# Decimal signed errors

[简体中文](../../zh-CN/datasets/dot--dot-02-precision.md)

Use this example to explore dot plots. Read the chart guide before changing settings.

**Rows:** 48. **Sheet:** `02-precision`.

[CSV](../../../datasets/practice/dot/02-precision.csv) | [TSV](../../../datasets/practice/dot/02-precision.tsv) | [Excel](../../../datasets/practice/dot/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Batch`, `Error`

One numeric observation per row and an optional group column. Repeated values remain separate rows.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/dot.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Rows | `48` |
| Parsed rows | `48` |
| Columns | `2` |
| Valid points | `48` |
| Minimum | `-0.5` |
| Maximum | `0.5` |
| Stacks | `{"-0.5": 8, "-0.25": 8, "0": 8, "0.25": 8, "0.5": 16}` |

[Back to examples](../datasets.md#dot)
