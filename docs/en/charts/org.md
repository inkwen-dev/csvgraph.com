# Organization charts

[简体中文](../../zh-CN/charts/org.md)

## When to use it

Explain who reports to whom in a team.

## What each row means

Name and Reports to, optional Title and Employee ID. One root has a blank manager. When names repeat, choose IDs and use IDs consistently for managers.

## Try the table

<!-- data:table:org:start -->
| Name | Reports to | Title | Employee ID |
| --- | --- | --- | --- |
| Alex Morgan |  | Director | E01 |
| Sam Taylor | E01 | Engineering Manager | E02 |
| Jordan Lee | E01 | Operations Lead | E03 |
| Riley Chen | E02 | Software Engineer | E04 |
| Avery Patel | E03 | Project Coordinator | E05 |
| Casey Ross | E03 | Support Specialist | E06 |
<!-- data:table:org:end -->

[CSV](../../../datasets/quick-start/org.csv) | [CSVGraph](https://csvgraph.com/org-chart-maker/)

Copy the complete table including the header into the editor, or download/open the CSV. Check the selected columns in Data Source. The image shows the matching page example; all values are synthetic.

![Organization charts](../../../examples/guides/org.png)

## How the chart treats it

References form a single rooted tree and can point to a later row. Each person has at most one manager. Exact trimmed references are matched, not guessed from row order.

## Useful controls

Choose Name, Reports to, optional Title/ID; keep title column distinct from chart title. Fit/Full size affect preview only; exports contain the complete chart.

[Common settings and export](../settings.md)

## Mistakes and alternatives

Maximum 80 people, 15 leaves and 16 levels. Missing/duplicate IDs, missing manager, self-reporting, cycles or multiple roots require correction. No multiple-manager, avatar or drag/drop editing is implied.

## More examples

[Browse every scenario for this chart](../datasets.md#org)

[All available controls and current defaults](../controls/org.md)
