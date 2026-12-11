# 练习缺失值与零

[English](../en/edge-cases.md)

使用[line/02-missing.csv](../../datasets/practice/line/02-missing.csv)，或[工作簿](../../datasets/practice/line/业务场景.xlsx)的`02-missing`表，只选择Date和Visits。日期故意未排序，需要时间顺序时整行排序。

共6行，Visits原顺序为20、10、空白、0、18、30，已知值合计78，不代表空白被测量为零。2026-01-15的零是真实零值，2026-01-08的Visits缺测应可区分；要检查断点和标签，不默认连续测量。

其他工作表还覆盖长标签、负坐标、极小扇区和恒定观测，预期答案见[数据说明列表](datasets.md)。边界练习与普通展示数据用途不同。
