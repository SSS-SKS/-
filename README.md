# 动力电池回收研究与情景复算

[**回收率交互计算器**](https://sss-sks.github.io/-/explore.html) · [在线交互研究](https://sss-sks.github.io/-/) · [Python 开源工具](tools/) · [English guide](tools/README.md) · [离线网页](https://github.com/SSS-SKS/-/raw/refs/heads/main/index.html)

**如果想回收 70% 的目标元素，前端至少要收集多少？** 假设收集后有 95% 进入有效工序，工序回收率为 85%，那么前端进入率至少要达到约 **86.69%**。即使全部收集，这两个环节也会把全链条回收率限制在 80.75%。网页可调整假设，Python 工具可批量比较方案。

## 快速复算

下载 [recycle.py](tools/recycle.py)，用 Python 3.10 以上版本运行，无需安装第三方库。以下命令从仓库根目录执行。

```sh
python tools/recycle.py --target 0.70
python tools/recycle.py --csv tools/scenarios.csv > results.csv
```

| 参考情景 | 全链条回收率 | 企业排放强度（吨 CO₂/吨处理量） |
| --- | ---: | ---: |
| 前端进入率 80%，有效工序进入比例 95%，工序回收率 85% | 64.60% | 0.44 |
| 只把前端进入率提高到 90% | 72.675% | 0.44 |

输入比例统一用 0 到 1 的小数。收集、分流和工序回收均按同一目标元素的质量逐级计算。企业排放强度按每吨处理量的购电量乘电力排放因子，再加其他净排放。以上为假设情景。

[批量输入模板](tools/scenarios.csv) · [参数与测试](tools/README.md) · [工具目录的 MIT 许可](tools/LICENSE)

## 按研究问题进入

| 想了解什么 | 从这里开始 |
| --- | --- |
| 动力电池从退役到再利用经历哪些环节？ | [研究网页](index.html)中的概览与六章短读 |
| 运输、贮存、回收和碳排放如何估算？ | 网页的复算区可修改参数、恢复参考情景并下载结果 |
| 某个结论对应哪张图、哪条来源？ | [18 幅图表目录](research/figure_catalog.json) · [76 条引用映射](research/citation_map.json) · [84 条来源](research/evidence.json) |
| 如何核查离线文件？ | [校验程序](check_public.py) · [验证摘要](validation-summary.json) · [文件清单](file-manifest.sha256) |

点击“保存HTML”可离线使用；“复制HTML代码”可在浏览器允许时复制完整源代码，受限时自动保存文件。正文和附录分别提供打印入口。网页与正式报告独立保存，不提供Word下载。

## 文件入口

| 要找什么 | 仓库位置 |
| --- | --- |
| 单文件网页和离线发布 | [index.html](index.html) · [历史离线版本](https://github.com/SSS-SKS/-/releases/tag/offline-html) |
| 原始题录索引和来源工作簿 | [data/](data/) |
| 图表、模型复算材料和公开来源 | [research/](research/) |
| 复算程序与发布文件校验 | [check_core.py](check_core.py) · [check_public.py](check_public.py) · [file-manifest.sha256](file-manifest.sha256) |

## 输入计算

- 信息窗口：运输间隔、提前报送系数和观察阈值；显示均值、中位数、分位、零值概率及尾部概率。
- 贮存周转：分类期限、容量、日入库、预留量、准备时间及实际转运周期；同时检验期限和容量。
- 材料回收：进入率、有效工序进入率和目标元素工序率。
- 企业碳账：单位用电、电力因子、其他净排放，或燃烧、过程、运输及扣减分项。

全部输入即时更新，支持参考情景、重置、下载参数与结果。点击“保存单文件网页”后可以离线使用，当前计算参数随文件保存；重置会恢复研究参考值。

## 图表与资料

正文图1—8、专题图A1—A10与研究图号对应。图表目录见 [figure_catalog.json](research/figure_catalog.json)，完整来源见 [evidence.json](research/evidence.json)，76条编号见 [citation_map.json](research/citation_map.json)。

[基础Excel](data/evidence-database.xlsx)包含82条来源和22个工作表；[补充来源](data/source-supplement.csv)包含GS1及绿色转型政策；[文献编号对照](data/reference-map-v2.csv)列出76条题录与网址。完整84条来源JSON与模型CSV可从网页下载或在仓库中查阅。

## 复算与验证

Python 3.10或更新版本，无额外依赖：

```sh
python check_public.py
```

网页校验将内嵌来源、引文编号、图件及下载附件与归档逐项对照，并检查附录正文的字符编码。

在支持 `sha256sum` 的环境中运行 `sha256sum -c file-manifest.sha256`，核对公开归档文件的实际字节。

核心参考值为待匹配窗口10.31日、超过15日概率31.67%、周转上限4日及缩短准备后的4.5日、全链条回收64.60%、企业排放强度0.44吨CO₂/吨。全部为给定假设下的条件结果，不表示现实违规率、全国回收率或生命周期净减排。

绘图脚本和模型数据保存在 `research/`；网页插图PNG按图表目录提供。计算、桌面/手机交互及离线验证摘要见 [validation-summary.json](validation-summary.json)。

## 署名和许可

[tools/](tools/) 内的独立计算程序、测试、说明和示例采用 MIT 许可。研究网页、归档数据和第三方图件不在该许可范围内。


- IEA数据按CC BY 4.0署名，参见 [IEA图表](https://www.iea.org/data-and-statistics/charts/electric-vehicle-battery-sales-share-by-chemistry-and-region-2023-2025)。
- 图A1：Chacana-Olivares等（2025）Fig.1，完整文献原图，非商业学习用途；[原文](https://www.nature.com/articles/s44296-025-00083-7)，CC BY-NC-ND 4.0。
- 图A2：Tembo等（2024）Fig.7；[原文](https://doi.org/10.1038/s41427-024-00562-8)，CC BY 4.0。
- 图A3：Anticoi等（2025）Fig.9；[原文](https://doi.org/10.1007/s10163-025-02159-x)，CC BY 4.0。
- 图1为工信部官网原页面的条款截图，来源与截取日期随图保留。

公开目录不包含正式报告文件、学校信息或个人附录。第三方资料遵循各自署名和许可。
