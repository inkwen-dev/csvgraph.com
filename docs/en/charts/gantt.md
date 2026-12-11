# Gantt charts

[简体中文](../../zh-CN/charts/gantt.md)

## When to use it

See task start/end dates and overlapping work.

## What each row means

Task, start and end date per row; optional group. Use year-month-day dates or explicitly select MDY/DMY for slash dates.

## Try the table

<!-- data:table:gantt:start -->
| Task | Start date | End date | Group |
| --- | --- | --- | --- |
| Project kickoff | 2026-01-26 | 2026-01-30 | Planning |
| Requirements review | 2026-01-27 | 2026-02-02 | Planning |
| Build reporting dashboard | 2026-02-02 | 2026-02-10 | Delivery |
| Review and testing | 2026-02-09 | 2026-02-13 | Delivery |
| Launch | 2026-02-16 | 2026-02-20 | Delivery |
<!-- data:table:gantt:end -->

[CSV](../../../datasets/quick-start/gantt.csv) | [CSVGraph](https://csvgraph.com/gantt-chart-maker/)

Copy the complete table including the header into the editor, or download/open the CSV. Check the selected columns in Data Source. The image shows the matching page example; all values are synthetic.

![Gantt charts](../../../examples/guides/gantt.png)

## How the chart treats it

Both start and end days count; a same-day task lasts one day. Rows stay in input order unless sorted by start. Real Excel date cells are interpreted using workbook date formats, not arbitrary numbers.

## Useful controls

Map Task/Start/End/Group, choose date order and sorting. Fit shows the overview; Full size lets you scroll. Downloads include the full chart.

[Common settings and export](../settings.md)

## Mistakes and alternatives

Maximum 80 tasks. Missing/invalid dates or end before start block export until corrected. This static timeline does not schedule dependencies or manage resources/progress.

## More examples

[Browse every scenario for this chart](../datasets.md#gantt)

[All available controls and current defaults](../controls/gantt.md)
