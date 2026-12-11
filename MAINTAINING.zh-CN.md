# 维护作图指南与数据

[English](MAINTAINING.md)

用户正文在`docs/en`与`docs/zh-CN`维护，对应主题使用相同路径。术语在`i18n/glossary.json`维护，不把教程再复制回产品源码项目。

本仓README中的项目介绍要与线上产品首页Hero、SEO标题/描述和About页面保持一致。修改功能或隐私承诺前，先对照产品当前实现核实；关键词应自然融入句子，不另堆关键词清单，也不承诺产品没有的能力。README还要说清楚：本仓是配套学习资料库，不包含生产应用源码。产品网站链接到本README或具体指南时，要在资料仓发布后检查目标页面确实可访问。

137个图表场景的数据值只改25个`datasets/practice/*/业务场景.xlsx`工作簿，每个命名工作表对应一个场景。`datasets/expectations.json`单独维护独立核对的答案和元数据，不重复存数据行；不能用图表输出反算预期答案。小型入门表格只改`datasets/starters.json`。

安装Python 3.10及以上，执行`python -m pip install -r tools/requirements.txt`，再执行`python tools/build_resources.py`，从工作簿生成CSV、TSV与目录。`python tools/build_resources.py --check`检查生成文件是否过期。这些命令不重写工作簿、不登录账号、不发布。工作簿是纯值数据，不作为公式模型；改动后用电子表格软件检查，并重新核对已知答案。

维护本仓不需要生产源码仓库。产品项目通过自己的版本/哈希锁采用核对过的数据，不再负责生成公开目录。只改FAQ等正文不影响产品的数据依赖。

原文更新后对照修改另一种语言，核图、数字、字段和步骤。用`python tools/check_content.py --update-ledger`刷新语言对应表，再执行`python tools/check_content.py`。对应表只能证明文件和修订一致，不代表人工翻译审校通过。新增语言需有真实正文。

结果图应从CSVGraph实际导出PNG/SVG，在案例里记录输入和设置。数据或步骤变化时重导。构建与检查都不会发布，发布另行确认。

补充材料逐字节保留不同编码、Excel真实格式、错误输入和容量边界，只改公开仓库中的规范源并核对应预期，不自动规范化错误CSV。页面示例图和控件表是产品只读生成快照，由产品维护者从同一注册表/绘图源导出，复核后更新资料版本，不手填第二套默认值。
