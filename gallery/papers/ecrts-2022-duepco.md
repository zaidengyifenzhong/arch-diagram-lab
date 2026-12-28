# Parallelism-Aware High-Performance Cache Coherence with Tight Latency Bounds

[返回图集](../README.md) · DUEPCO

研究对象：实时多核缓存一致性与分离请求/响应总线的协调仲裁（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=1) · [DOI](https://doi.org/10.4230/LIPIcs.ECRTS.2022.16)。27页，2,495,315 字节，SHA-256 `3cc43b014d034152a8c9a638a04d5e1a1c5aa55f11b89279f017308e2c246134`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F5](#f5) · [F6](#f6)。

出版PDF物理p1明确CC BY 4.0，©三位作者。F1–F3、F5–F6为作者目标架构、理论请求时序和依赖图，未见独立第三方图署名。F4正文明确示例借自文献[25]，仅[链接原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=8)而不转载；F7–F11为实验图，另归实验轨。本文只建模L1–LLC范围的干扰，不含LLC miss引起的片外竞争。

## F1

**非实验图 · 分离总线与banked LLC硬件拓扑**

![私有L1、多核、分离REQ/RESP总线、独立LLC bank及Global Request Queue](../assets/ecrts-2022-duepco-F1-e3e83ffa0f58958d.png)

[原文物理 p4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-duepco)。

§3.1/§4：请求总线广播一致性消息、响应总线传数据；共享LLC各bank均有独立仲裁器，与两条总线并行。全局请求队列记录未完成请求及下一资源，各局部仲裁器遵从全局RR及每核最旧优先；同一缓存行依赖还影响动态优先级。图不含片外DRAM，本文明确不建模LLC miss引起的片外干扰。采用MSI为示例，不代表此图已实现所有协议。

署名：Reza Mirosanlou、Mohamed Hassan、Rodolfo Pellizzoni. Parallelism-Aware High-Performance Cache Coherence with Tight Latency Bounds. ECRTS 2022, LIPIcs 231, article 16, exact 27-page publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2022.16. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 四种一致性场景与资源服务顺序**

![四面板展示缓存行A分别由P0或LLC持有，load/store/replace的REQ、BANK、RESP时序](../assets/ecrts-2022-duepco-F2-fe7b1b1a56aaeb9e.png)

[原文物理 p6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-duepco)。

§3.2：四面板是备选场景而非连续阶段。(a) P1读P0持有的M态A，P0向P1和LLC发送数据，LLC随后处理，REQ:RESP:BANK；(b) LLC持有A，先bank再响应，REQ:BANK:RESP；(c) P1替换A，先回写数据再bank处理，REQ:RESP:BANK；(d) P1写P0持有A，cache-to-cache传给P1，按MSI无需LLC确认，REQ:RESP。横轴是示意时间，没有数值刻度；服务顺序由模型及状态决定。

署名：Reza Mirosanlou、Mohamed Hassan、Rodolfo Pellizzoni. Parallelism-Aware High-Performance Cache Coherence with Tight Latency Bounds. ECRTS 2022, LIPIcs 231, article 16, exact 27-page publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2022.16. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 同缓存行请求的时序依赖**

![P0 store A与P1 load A的两行时间线，P1在响应前有网纹等待](../assets/ecrts-2022-duepco-F3-16a032d81ea6b94b.png)

[原文物理 p7](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-duepco)。

§3.2/F3：P0请求为REQ:BANK:RESP，P1为REQ:RESP:BANK，二者针对同一A且P0先在请求总线上发出。P1完成REQ仍须等P0响应完成，才能使后续RESP ready，以保持缓存一致性顺序。网纹表达依赖等待，不是测量值、也没有固定周期标尺；同资源/同缓存行依赖与单请求内的资源顺序是两类条件。

署名：Reza Mirosanlou、Mohamed Hassan、Rodolfo Pellizzoni. Parallelism-Aware High-Performance Cache Coherence with Tight Latency Bounds. ECRTS 2022, LIPIcs 231, article 16, exact 27-page publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2022.16. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · 从缓存行依赖到请求-资源DAG**

![三请求的剩余资源节点及有向边，REQ、BANK和RESP标签](../assets/ecrts-2022-duepco-F5-9c75a2a71d48663c.png)

[原文物理 p12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=12) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-duepco)。

§5.1/F5：节点是请求与资源的组合，代表尚未完成的服务阶段。示例rp,q已经完成BANK而尚余RESP；ri,j完成REQ还需BANK和RESP；rua尚未pending，类型REQ:RESP:BANK。边既表示同一请求内先后，也表示依赖链上相邻请求的同类资源顺序；全部前驱完成才ready。三条入口可形成不同临界路径，实际等待依赖资源仲裁，不能把节点数当周期。正文后续例的第三路径末节点下标与图及定义不一致，以图示结构和定义为准。

署名：Reza Mirosanlou、Mohamed Hassan、Rodolfo Pellizzoni. Parallelism-Aware High-Performance Cache Coherence with Tight Latency Bounds. ECRTS 2022, LIPIcs 231, article 16, exact 27-page publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2022.16. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F6

**非实验图 · 跨RESP与BANK边的极值路径示意**

![r4、r3、r2、rua路径，红绿箭头区分候选路径](../assets/ecrts-2022-duepco-F6-d1960cde08e08131.png)

[原文物理 p14](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=14) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-duepco)。

§5.1/F6：这是构造依赖DAG路径的例子，红绿标注两种候选路径，用于界定从RESP切换到BANK以及反向切换的最多次数。图中的阶段数量和依赖链受请求类型、已完成资源及同一缓存行条件限制。路径的跨资源边数进入保守界的推导，不等于缓存系统持续时间、测量轨迹或额外硬件。

署名：Reza Mirosanlou、Mohamed Hassan、Rodolfo Pellizzoni. Parallelism-Aware High-Performance Cache Coherence with Tight Latency Bounds. ECRTS 2022, LIPIcs 231, article 16, exact 27-page publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2022.16. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=1. Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
