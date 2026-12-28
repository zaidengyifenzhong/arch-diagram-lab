# A Tight Holistic Memory Latency Bound Through Coordinated Management of Memory Resources

[返回图集](../README.md) · GRROF

研究对象：实时多核的多层存储访问延迟界、全局Round-Robin Oldest First协调仲裁（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf#page=1) · [DOI](https://doi.org/10.4230/LIPIcs.ECRTS.2023.17)。25页，1,568,791 字节，SHA-256 `95935a4992cb87f077d699ff95d10b8b8bf8d843ccadfcbb6b5f13076ffcc6d9`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4)。

出版社PDF物理p1明确CC BY 4.0，©五位作者。F1–F4为系统模型、请求类型、协调控制和理论时序举例，未见独立第三方图署名；F5–F8为仿真及分析界对照，另归实验轨。本文论证特定仲裁/存储系统假设下的延迟界，非对所有真实多核平台的实测保证。

## F1

**非实验图 · 多级共享内存拓扑与七种请求路径**

![(a)多核私有L1、分立请求/响应总线、banked LLC、MC、DRAM，(b)–(h)七种读与回写路径](../assets/ecrts-2023-grrof-F1-da1f2dfb1a9115e6.png)

[原文物理 p6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-grrof)。

§3：F1(a)为目标系统，私有L1、共享且按集合分区的LLC、不同仲裁资源；(b–e)是L1 miss需求请求，分别LLC hit、LLC写回buffer hit、MC buffer hit及DRAM访问；(f–h)是脏行回写，区分L1驱逐、LLC驱逐且L1 clean、LLC驱逐且L1 dirty。T2–T4利用miss forwarding，在BANK与RESP可并行；(g)失效通知专用总线不参与仲裁，无独立阶段。图中A编号标仲裁位置，并非所有请求统一相同阶段或精确延迟。DRAM延迟界按关闭行等最坏条件分析。

署名：Shorouk Abdelhalim、Danesh Germchi、Mohamed Hossam、Rodolfo Pellizzoni、Mohamed Hassan. A Tight Holistic Memory Latency Bound Through Coordinated Management of Memory Resources. ECRTS 2023, LIPIcs 262, article 17, exact 25-page publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2023.17. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf#page=1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 共享全局状态协调局部仲裁器**

![多核系统中GRROF Engine队列、各仲裁位置及LLC/DRAM总线](../assets/ecrts-2023-grrof-F2-dec798f30e681a08.png)

[原文物理 p10](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf#page=10) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-grrof)。

§4.1/F2：每个共享资源保留独立仲裁器（REQ、RESP、LLC各bank、SBUS及MC/DRAM相关仲裁），以保留不同资源之间并行性；GRROF Engine共享跨核RR顺序及每核请求FIFO相对顺序，所有仲裁器依照它们协调选择。调度规则优先各核最旧ready请求；若无可服务的最旧请求，则可选年轻ready请求。核心保留RR首位直至其最旧请求退休。图未量化共享状态传递费用及频率；目的是维持相对顺序，不等于全局串行化。

署名：Shorouk Abdelhalim、Danesh Germchi、Mohamed Hossam、Rodolfo Pellizzoni、Mohamed Hassan. A Tight Holistic Memory Latency Bound Through Coordinated Management of Memory Resources. ECRTS 2023, LIPIcs 262, article 17, exact 25-page publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2023.17. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf#page=1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 独立RR与全局协调的同请求序列时序举例**

![两幅REQ、七个BANK、RESP的例示时间线，按核颜色及每核FIFO和跨核RR状态](../assets/ecrts-2023-grrof-F3-a89a83873af391d5.png)

[原文物理 p12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf#page=12) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-grrof)。

§4.1/F3：固定3核、每核3个请求，REQ/BANK/RESP服务2/10/5周期是假定例子。上图每资源独立RR，r1,1经过BANK后再被其他请求甚至更晚的r1,3阻塞，到58退休；下图维持全局跨核/每核年龄优先，r1,1到39退休。P3虽年轻r3,2在24退休，但其最旧r3,1仍未完成，故保留优先位置。此为说明可能阻塞路径的构造时序，不是实际SPEC负载统计或保证每请求都从58缩至39。

署名：Shorouk Abdelhalim、Danesh Germchi、Mohamed Hossam、Rodolfo Pellizzoni、Mohamed Hassan. A Tight Holistic Memory Latency Bound Through Coordinated Management of Memory Resources. ECRTS 2023, LIPIcs 262, article 17, exact 25-page publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2023.17. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf#page=1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · DRAM请求的命令就绪与延迟组成符号图**

![目标请求到达A、PRE(P)、ACT(A)、CAS(C)、DATA传输及D_PRE/D_ACT/D_CAS与t约束](../assets/ecrts-2023-grrof-F4-4c86b8e0adcfc19c.png)

[原文物理 p14](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf#page=14) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-grrof)。

§5.1/F4：最坏情况假定目标请求与干扰请求均需PRE/ACT/CAS；同一bank及命令/数据之间的intra-bank固定约束用t项标记，其他bank同类型命令产生的仲裁等待用D_PRE、D_ACT、D_CAS表示。私有bank假设下，同bank约束来自本核命令，其他核造成跨bank约束。图只表达分析分解，箭头长度未量化，推导全局界须用§5的delay composition条件、干扰请求数量与资源竞争，不可简单把各阶段最坏值相加后当紧界。

署名：Shorouk Abdelhalim、Danesh Germchi、Mohamed Hossam、Rodolfo Pellizzoni、Mohamed Hassan. A Tight Holistic Memory Latency Bound Through Coordinated Management of Memory Resources. ECRTS 2023, LIPIcs 262, article 17, exact 25-page publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2023.17. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf#page=1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
