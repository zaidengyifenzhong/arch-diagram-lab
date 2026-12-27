# Credit-Based vs. Windowed Bulk-Commit Flow Control: A Hardware Microarchitecture and Buffer-Sizing Guide

[返回图集](../README.md) · BulkCommit

研究对象：信贷流控与窗口提交接口、四指针循环SRAM和tile缓冲容量（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.27735v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.27735v1) · [DOI](https://doi.org/10.48550/arXiv.2612.27735)。11页，2,414,567 字节，SHA-256 `b96613f0e734217b85d700e72718be564d8acf1e898edc3063d0a03791de2917`；PDF不随库发布。

[F1](#f1) · [F4](#f4) · [F5](#f5) · [F6](#f6) · [F7](#f7) · [F8](#f8) · [F9](#f9)。

精确版本9张编号图，收录F1、F4–F9共7张非实验机制图。F2明确改编自Dally & Towles；F3属同系列pipeline timing且图内引用该书，未核查底层图的独立再分发许可，二者保留[原文F2（p4）](https://arxiv.org/pdf/2612.27735v1#page=4)与[原文F3（p5）](https://arxiv.org/pdf/2612.27735v1#page=5)，不计原图。时序图、100%/50%和4-bucket数值均为参数化例示，非实机实验或RTL仿真波形；不进入实验图库。

## F1

**非实验图 · 传统信贷FIFO接口与往返延迟分解**

![Sender credit counter/TX gate、前向retimer、接收FIFO、返回retimer的闭环路径](../assets/arxiv-2026-bulkcommit-F1-1a716bfe3db7a1a6.png)

[原文物理 p2](https://arxiv.org/pdf/2612.27735v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-bulkcommit)。

§II-A Valid与data前向经过LSR retimer，FIFO pop触发返回Credit经LRS retimer；Sender处理延迟LS和Receiver处理延迟LR一起构成L=LS+LSR+LR+LRS。初始C≤FIFO Depth防溢出、C≥ceil(LB)才可持续目标吞吐（一个credit对应一个payload）。图例区分模块与连接；没有按比例尺画周期。

署名：Suraj Rao. Credit-Based vs. Windowed Bulk-Commit Flow Control: A Hardware Microarchitecture and Buffer-Sizing Guide. arXiv 2612.27735v1. DOI: https://doi.org/10.48550/arXiv.2612.27735. Source: https://arxiv.org/pdf/2612.27735v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.27735v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 信贷数不足与充分的周期级时序对照**

![L=4、B=1时C=4和C=2两张同一周期轴的payload阶段表](../assets/arxiv-2026-bulkcommit-F4-dd5d1599eaa15849.png)

[原文物理 p6](https://arxiv.org/pdf/2612.27735v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-bulkcommit)。

§II-B/Table II：C=4时连续发送，D0 credit在cycle4可再用；C=2发送D0和D1后cycles2、3无credit停顿，随后重复。图示假设Receiver每周期pop一份，4段延迟各1；Sender额度不足造成underflow bubbles，不代表接收FIFO实测溢出。100%与50%是构造时序的长期速率。

署名：Suraj Rao. Credit-Based vs. Windowed Bulk-Commit Flow Control: A Hardware Microarchitecture and Buffer-Sizing Guide. arXiv 2612.27735v1. DOI: https://doi.org/10.48550/arXiv.2612.27735. Source: https://arxiv.org/pdf/2612.27735v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.27735v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · 四指针窗口提交循环SRAM硬件接口图**

![无ROB Sender、带offset写入和批量commit前向总线、Tile Done返回、64-entry四tile SRAM与四指针](../assets/arxiv-2026-bulkcommit-F5-a72cd4a73f2f4b5e.png)

[原文物理 p7](https://arxiv.org/pdf/2612.27735v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-bulkcommit)。

§III A–C：AWP=(CWP+write offset) mod N用于随机写，ARP=(CRP+read offset) mod N用于读；CWP/CRP是提交和回收边界。Sender先预分配tile再发HBM请求，整批到达才推进CWP，compute可重复读[CRP,CWP)；tile处理完成推进CRP并返回Tile Done恢复额度。图中4×16 slots是例示，不是所有流的固定配置。

署名：Suraj Rao. Credit-Based vs. Windowed Bulk-Commit Flow Control: A Hardware Microarchitecture and Buffer-Sizing Guide. arXiv 2612.27735v1. DOI: https://doi.org/10.48550/arXiv.2612.27735. Source: https://arxiv.org/pdf/2612.27735v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.27735v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F6

**非实验图 · 提交边界HoL与四类同时占用容量图**

![Panel A offset0慢请求阻塞其余15条已到数据可见性，Panel B 64与48条目四桶占用和12 payload flight需求](../assets/arxiv-2026-bulkcommit-F6-a52717fe8689351f.png)

[原文物理 p8](https://arxiv.org/pdf/2612.27735v1#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-bulkcommit)。

§IV-B/C：当同一批offset0迟到、其他1–15写入后，连续批尚未commit，未进入可见窗口。四桶示例Ntile=16、Kcommit=16、Δskew=8、ceil(12×1)=12，共52；容量按16-entry tile向上取整为64。48只留8 flight位置，与12需求差4。这里是一个给定参数的最忙状态容量下界，非实际占用曲线。

署名：Suraj Rao. Credit-Based vs. Windowed Bulk-Commit Flow Control: A Hardware Microarchitecture and Buffer-Sizing Guide. arXiv 2612.27735v1. DOI: https://doi.org/10.48550/arXiv.2612.27735. Source: https://arxiv.org/pdf/2612.27735v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.27735v1. Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F7

**非实验图 · 快计算情形双缓冲与三缓冲时序图**

![相同时间轴上两tile漏供12周期、三tile无straggler连续compute的时间线](../assets/arxiv-2026-bulkcommit-F7-608c4a78ca164a93.png)

[原文物理 p9](https://arxiv.org/pdf/2612.27735v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-bulkcommit)。

§IV-B link为1 payload/cycle，tile16，往返flight12，无straggler refill需28cycle。2-tile时T0释放后T1只算16cycle，T0重填还差12，导致starved段；3-tile 48例示用第三tile桥接此等待。8-cycle straggler时四桶下界52、需4 tile；不能据无straggler面板推任意延迟都不饿死。

署名：Suraj Rao. Credit-Based vs. Windowed Bulk-Commit Flow Control: A Hardware Microarchitecture and Buffer-Sizing Guide. arXiv 2612.27735v1. DOI: https://doi.org/10.48550/arXiv.2612.27735. Source: https://arxiv.org/pdf/2612.27735v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.27735v1. Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F8

**非实验图 · 慢计算双缓冲与straggler时间线对照**

![相同48-cycle compute下28与36 cycle refill，剩余ready余量20与12周期](../assets/arxiv-2026-bulkcommit-F8-19c25b80bee77bcd.png)

[原文物理 p9](https://arxiv.org/pdf/2612.27735v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-bulkcommit)。

§IV-B compute每tile48cycle，refill在无straggler28、有8-cycle straggler时36cycle，两者均≤48。下一tile能在当前计算结束前ready，Sender在余下20或12 cycle停新请求但compute继续运行，Beff=min(1,16/48)≈0.33 payload/cycle。100%是该理想周期例示的compute利用率，不是link利用率或性能实测。

署名：Suraj Rao. Credit-Based vs. Windowed Bulk-Commit Flow Control: A Hardware Microarchitecture and Buffer-Sizing Guide. arXiv 2612.27735v1. DOI: https://doi.org/10.48550/arXiv.2612.27735. Source: https://arxiv.org/pdf/2612.27735v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.27735v1. Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F9

**非实验图 · RTL失败模式与不变量反例图**

![上Panel A丢credit脉冲造成额度泄漏与断言，下Panel B同周期写/commit顺序及未读区域被覆盖](../assets/arxiv-2026-bulkcommit-F9-57422fb44cf9faf3.png)

[原文物理 p11](https://arxiv.org/pdf/2612.27735v1#page=11) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-bulkcommit)。

§VI：前者违反守恒，停止流量且全部在途清空时credit应复原为C；后者是写地址取old/new CWP的优先级歧义，需明确定义并验证。循环窗口另须区分空满、保护未释放区，wrap bit用于区分指针圈次。图为反例教学与检查清单，不是已经执行的断言或测得故障率。

署名：Suraj Rao. Credit-Based vs. Windowed Bulk-Commit Flow Control: A Hardware Microarchitecture and Buffer-Sizing Guide. arXiv 2612.27735v1. DOI: https://doi.org/10.48550/arXiv.2612.27735. Source: https://arxiv.org/pdf/2612.27735v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.27735v1. Complete Figure 9 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 9 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
