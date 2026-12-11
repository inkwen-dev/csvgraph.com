# Classroom scores

[简体中文](../../zh-CN/datasets/dot--dot-01-classroom.md)

Use this example to explore dot plots. Read the chart guide before changing settings.

**Rows:** 90. **Sheet:** `01-classroom`.

[CSV](../../../datasets/practice/dot/01-classroom.csv) | [TSV](../../../datasets/practice/dot/01-classroom.tsv) | [Excel](../../../datasets/practice/dot/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Class`, `Score`

One numeric observation per row and an optional group column. Repeated values remain separate rows.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/dot.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Rows | `90` |
| Parsed rows | `90` |
| Columns | `2` |
| Valid points | `90` |
| Minimum | `60` |
| Maximum | `95` |
| Stacks | `{"60": 9, "65": 9, "70": 18, "75": 9, "80": 27, "90": 9, "95": 9}` |

[Back to examples](../datasets.md#dot)
