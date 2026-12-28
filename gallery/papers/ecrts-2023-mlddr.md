# Memory Latency Distribution-Driven Regulation for Temporal Isolation in MPSoCs

[返回图集](../README.md) · MLDD-Regulator

研究对象：MPSoC访存延迟分布与实时任务隔离（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=1) · [DOI](https://doi.org/10.4230/LIPIcs.ECRTS.2023.4)。23页，1,268,185 字节，SHA-256 `412fa7103fab636e7ad46e072f2551b29b8c68c182bbff0ed63e7e9e21276e55`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4)。

出版PDF物理p1明确CC BY 4.0，©八位作者。F1为§1定性目标示意，F2–F3为数学抽象，F4是系统架构；不是实验结果。§6实际平台Xilinx ZCU102：四核Cortex-A53、1.2 GHz，私有L1、共享L2，Jailhouse-RT，APM 533.5 MHz；FPGA仅用于§7.2独立性假设验证。F5–F11为实验图，F8精确PDF渲染报告损坏颜色空间对象，暂仅[原文入口](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=17)，不裁入图库、不修复或改绘。

## F1

**非实验图 · 程序运行时间的允许分布偏移示意**

![蓝色隔离运行、红色争用、绿色允许退化目标的定性概率图](../assets/ecrts-2023-mlddr-F1-fc093575a839aa7d.png)

[原文物理 p2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-mlddr)。

§1明确称F1是定性情境：蓝隔离、红争用、绿允许退化目标；横轴Runtime(ms)为整应用，不是逐请求延迟或实际测量证据。允许在隔离与争用之间设置目标执行时间Ē及越过目标的可接受概率α，从而给非实时任务保留资源。不能把示意柱高当实测概率或将目标分布当已实现的结果。

署名：Ahsan Saeed、Denis Hoornaert、Dakshina Dasari、Dirk Ziegenbein、Daniel Mueller-Gritschneder、Ulf Schlichtmann、Andreas Gerstlauer、Renato Mancuso. Memory Latency Distribution-Driven Regulation for Temporal Isolation in MPSoCs. ECRTS 2023, LIPIcs 262, article 4, exact 23-page publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2023.4. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 离散读延迟PMF的分箱示意**

![读请求延迟b宽度分箱及各箱概率，示意横轴时钟周期](../assets/ecrts-2023-mlddr-F2-0ba1b0e7c3db051f.png)

[原文物理 p9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-mlddr)。

§4.1、F2：PMU累计各延迟bin内的读事务数，除以快照全部读事务数得到PMF，各柱是区间内概率，不表示时钟周期长短或请求速率。Eq.9将前k箱概率相加得到CDF；图中边界符号与正文不等号端点写法不一致，实际§6.1设置的是0–40、41–80等离散整周期箱，末箱281–2000更宽。F2不是实际观测直方图。

署名：Ahsan Saeed、Denis Hoornaert、Dakshina Dasari、Dirk Ziegenbein、Daniel Mueller-Gritschneder、Ulf Schlichtmann、Andreas Gerstlauer、Renato Mancuso. Memory Latency Distribution-Driven Regulation for Temporal Isolation in MPSoCs. ECRTS 2023, LIPIcs 262, article 4, exact 23-page publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2023.4. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 参考CDF和合规条件阈值示意**

![黑色参考CDF、红色离线阈值点、蓝合规与橙不合规阶梯曲线](../assets/ecrts-2023-mlddr-F3-f3b62391a38832fa.png)

[原文物理 p9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-mlddr)。

§4.1/Eq.10：对每个bin k，观测CDF F(k)必须至少达到参考CDF在该箱上界的值；蓝线达标意味着更高比例读请求在阈值前完成，橙线任一k不足则暂停NRT核。红点可离线计算存成查表。不是平均延迟比较，逐请求随机变量到总运行时间的推导依赖§3独立同分布等假设；并非逐请求绝对最大延迟保证。

署名：Ahsan Saeed、Denis Hoornaert、Dakshina Dasari、Dirk Ziegenbein、Daniel Mueller-Gritschneder、Ulf Schlichtmann、Andreas Gerstlauer、Renato Mancuso. Memory Latency Distribution-Driven Regulation for Temporal Isolation in MPSoCs. ECRTS 2023, LIPIcs 262, article 4, exact 23-page publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2023.4. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 监测总线和软件控制的MPSoC架构**

![OS/Hypervisor中的Regulator、1 RT与3 NRT核心、Interconnect、PMU、Memory Controller与DRAM之间的测量和控制](../assets/ecrts-2023-mlddr-F4-1d6c9edf60e26a9d.png)

[原文物理 p9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-mlddr)。

§5/F4：黑色连接表示核心、互连、控制器和DRAM的访存关系；蓝色PMU读RT核发出的事务延迟分布，软件Regulator周期读取计数，红色控制路径暂停/恢复三个NRT核。§6 APM配置为监测核心与控制器间AXI通信并以AXI ID筛选，并不意味着PMU是每请求必经的数据处理级。实际Jailhouse-RT实现在ZCU102；缓存层在图中略去，§3假定私有或分区共享，不能由总览推出无缓存。

署名：Ahsan Saeed、Denis Hoornaert、Dakshina Dasari、Dirk Ziegenbein、Daniel Mueller-Gritschneder、Ulf Schlichtmann、Andreas Gerstlauer、Renato Mancuso. Memory Latency Distribution-Driven Regulation for Temporal Isolation in MPSoCs. ECRTS 2023, LIPIcs 262, article 4, exact 23-page publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2023.4. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
