# World maps

[简体中文](../../zh-CN/charts/map.md)

## When to use it

Locate geographic patterns in a country-level measure.

## What each row means

Country names or supported two/three-letter codes and one numeric measure per row. This is not a latitude/longitude point map.

## Try the table

<!-- data:table:map:start -->
| Country | Visitors |
| --- | --- |
| USA | 1500 |
| GBR | 1250 |
| DEU | 1100 |
| FRA | 980 |
| CAN | 900 |
| AUS | 780 |
| NLD | 720 |
| CHN | 650 |
| IND | 560 |
| BRA | 430 |
<!-- data:table:map:end -->

[CSV](../../../datasets/quick-start/map.csv) | [CSVGraph](https://csvgraph.com/world-map-generator/)

Copy the complete table including the header into the editor, or download/open the CSV. Check the selected columns in Data Source. The image shows the matching page example; all values are synthetic.

![World maps](../../../examples/guides/map.png)

## How the chart treats it

Names match simplified country geometry. Unknown names and small territories without geometry are reported, not assigned elsewhere. Repeated countries can use sum, mean or last. Absolute totals do not become per-capita rates.

## Useful controls

Choose country/value, duplicate handling and continuous or diverging color scale. Check min/max, no-data color and borders. Negative changes can use a diverging scale.

[Common settings and export](../settings.md)

## Mistakes and alternatives

Borders are descriptive, not a position on disputed boundaries. Large countries have more visual area; use bars for precise rank comparisons.

## More examples

[Browse every scenario for this chart](../datasets.md#map)

[All available controls and current defaults](../controls/map.md)
