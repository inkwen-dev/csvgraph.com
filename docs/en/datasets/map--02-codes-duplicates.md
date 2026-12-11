# Country codes and duplicates

[简体中文](../../zh-CN/datasets/map--02-codes-duplicates.md)

Use this example to explore world maps. Read the chart guide before changing settings.

**Rows:** 4. **Sheet:** `02-codes-duplicates`.

[CSV](../../../datasets/practice/map/02-codes-duplicates.csv) | [TSV](../../../datasets/practice/map/02-codes-duplicates.tsv) | [Excel](../../../datasets/practice/map/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Country`, `Value`

Country names or supported two/three-letter codes and one numeric measure per row. This is not a latitude/longitude point map.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/map.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

Select a supported country-code format, then compare Sum, Mean and Last for repeated countries. Unmatched codes must be reported.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Expected map | `[["United States of America", 60], ["Canada", 0]]` |

[Back to examples](../datasets.md#map)
