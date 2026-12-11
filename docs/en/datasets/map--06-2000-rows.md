# 2000 rows with repeated countries

[简体中文](../../zh-CN/datasets/map--06-2000-rows.md)

Use this example to explore world maps. Read the chart guide before changing settings.

**Rows:** 2000. **Sheet:** `06-2000-rows`.

[CSV](../../../datasets/practice/map/06-2000-rows.csv) | [TSV](../../../datasets/practice/map/06-2000-rows.tsv) | [Excel](../../../datasets/practice/map/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Country`, `Value`

Country names or supported two/three-letter codes and one numeric measure per row. This is not a latitude/longitude point map.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/map.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Expected map | `[["Canada", 1000], ["United States of America", 1000]]` |

[Back to examples](../datasets.md#map)
