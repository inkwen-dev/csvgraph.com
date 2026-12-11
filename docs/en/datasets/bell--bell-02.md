# First observation without a header

[简体中文](../../zh-CN/datasets/bell--bell-02.md)

Use this example to explore bell curves. Read the chart guide before changing settings.

**Rows:** 5. **Sheet:** `bell-02`.

[CSV](../../../datasets/practice/bell/bell-02.csv) | [TSV](../../../datasets/practice/bell/bell-02.tsv) | [Excel](../../../datasets/practice/bell/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Measurement`

Raw mode requires at least two valid numeric observations with positive standard deviation. Mean and SD mode uses a finite mean and positive SD without inventing observations.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/bell.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

Turn **First row has headers** off; the first 9 is an observation.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Headers | `false` |
| N | `5` |
| Mean | `10` |
| Header on first numeric warning | `true` |

[Back to examples](../datasets.md#bell)
