# Case, Unicode and long labels

[简体中文](../../zh-CN/datasets/frequency--frequency-03-long-labels.md)

Use this example to explore frequency charts. Read the chart guide before changing settings.

**Rows:** 75. **Sheet:** `03-long-labels`.

[CSV](../../../datasets/practice/frequency/03-long-labels.csv) | [TSV](../../../datasets/practice/frequency/03-long-labels.tsv) | [Excel](../../../datasets/practice/frequency/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Event`

One raw response per row in the selected column. Keep repeated answers; do not supply a Count column as though it were raw observations.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/frequency.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Rows | `75` |
| Parsed rows | `75` |
| Columns | `1` |
| Counts | `{"Search": 15, "search": 15, "Email, newsletter": 15, "社区活动 — long campaign name": 15, "Direct\nreturn": 15}` |

[Back to examples](../datasets.md#frequency)
