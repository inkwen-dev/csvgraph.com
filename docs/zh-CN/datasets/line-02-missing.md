# 缺测访问、真实零与未排序日期

[English](../../en/datasets/line-02-missing.md)

选Date和Visits，需要时间顺序时整行排序。

## 下载文件

[CSV](../../../datasets/practice/line/02-missing.csv) | [TSV](../../../datasets/practice/line/02-missing.tsv) | [Excel](../../../datasets/practice/line/业务场景.xlsx)

在GitHub文件页点 **Download raw file（下载原文件）**。CSV/TSV也可点 **Raw** 后复制文本；Excel下载后打开并选择下方工作表。TSV用于文本粘贴，不用于文件选择器。

**工作表**: `02-missing`. **数据行数**: 6.

## 列与单位

Date：日期；Visits：访问次数；Conversions：转化次数。

## 作图与读图

按照 [折线图](../charts/line.md)选择对应列，只把可比较的单位放在一起。

## 应该核对什么

6行，已知访问78，转化15；1月8日访问缺测，1月15日是零。

这些是独立核对值，不是要添加到图里的新行。图中没有总量时，在电子表格里计数或求和检查。

[返回数据列表](../datasets.md)
