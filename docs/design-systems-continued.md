# 系统边界、协议与资源表示（续）

[设计精选总览](design-figures.md) · [按问题扫图](design-browse.md#browse-design) · [第一册](design-systems.md)

<a id="case-rill"></a>
## 141. Rill：用一个4 KiB页贯穿多个粒度与控制边界

[arXiv v1](https://arxiv.org/pdf/2612.40713v1) 全文仅两幅图，F1是实机部署的轨迹结果，F2是核心主机架构示意；大量其他量化对照放在 [Table 1–2（p2）](https://arxiv.org/pdf/2612.40713v1#page=2)、[Table 4（p5）](https://arxiv.org/pdf/2612.40713v1#page=5) 与 [Table 5（p6）](https://arxiv.org/pdf/2612.40713v1#page=6)，而非重复图。这是短系统论文中“核心机制图+一个动机结果图+精确表格”的范例。

### F2：跨层页回收与不对称搬运粒度

[![三列控制信号、host memory/ZRAM/SSD、page fault路径，红色p追踪单4 KiB页](../gallery/assets/arxiv-2026-rill-F2-45c20ba62724acf4.png)](../gallery/papers/arxiv-2026-rill.md#f2)

*样本外原图 · Rill · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-rill.md#f2) · [原文](https://arxiv.org/pdf/2612.40713v1#page=3)*

**先看图：** 为什么中间是2 MiB bulk eviction、512×4 KiB slots、up to 256 KiB CLW，但最右只恢复一个4 KiB页？红色路径是否每次都读SSD？

<details><summary>核对答案与画法</summary>

§3.1–3.3：agent活动与MGLRU页龄用于选择候选，NUMA deficit推动回收，spill/watermark控制写回。完整2 MiB huge page可批量逐页压缩为独立4 KiB索引的ZRAM对象，CLW把冷压缩对象打包成最多256 KiB顺序写；fault按p查其位置，若仍在ZRAM则解压该对象，若已写回则读含p的单4 KiB SSD block。红线追踪同一个逻辑页，不表示512页全部恢复、每次必经SSD或固定时间；控制虚线不是数据搬运。guest已验证的free pages handoff另见§3.4，F2没有画完整guest路径。

**选图建议：** 用三列将控制与数据分离，标同一对象及不同操作粒度；画清条件恢复分支并注明省略的guest协议，避免把箭头当成时序。

</details>

<a id="case-nexkv"></a>
## 142. NexKV：先给出远端存储硬件，再展开控制与数据布局

精确预印本 v1 共14幅编号图：F1、F2、F5–F7为非实验原图，F3、F4、F9–F14为定量证据；[F8 原文 p7](https://arxiv.org/pdf/2612.33383v1#page=7) 为接口签名，保留原文链接而非图库图卡。F1是拟采用的 S-JBOF 形态，§4.1测试台 BF2 的SSD却经 NVMe-oF RDMA 访问，并非直接挂接；F14的BF4一侧为投影，不是实测。

### F1：目标硬件系统抽象图

[![计算节点与 SmartNIC 管理 JBOF 的连接图](../gallery/assets/arxiv-2026-nexkv-F1-88432aab0c4ed9aa.png)](../gallery/papers/arxiv-2026-nexkv.md#f1)

*样本外原图 · NexKV · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-nexkv.md#f1) · [原文](https://arxiv.org/pdf/2612.33383v1#page=3)*

**先看图：** 绿色和橙色两个框的边界分别是什么？谁负责存储侧管理？

<details><summary>核对答案与画法</summary>

F1的绿色框含宿主CPU/DRAM、GPU及NIC，橙色框将SmartNIC与存储画在同一JBOF边界内；两侧通过RDMA连接。§2.2强调S-JBOF用嵌入式SmartNIC替代传统存储节点的主机CPU和DRAM，并非计算节点不再需要CPU/DRAM。§4.1实验台的SSD实际上不直接接BF2，而通过NVMe-oF over RDMA访问，因此不能把此示意当作实测物理连线。

**选图建议：** 硬件抽象首图先划节点边界、保留跨边界协议，之后单独交代实验配置差异。

</details>

### F2：SmartNIC内部资源框图

[![ARM、DRAM、加速器与PCIe和RDMA接口](../gallery/assets/arxiv-2026-nexkv-F2-7a2d609fcb244a46.png)](../gallery/papers/arxiv-2026-nexkv.md#f2)

*样本外原图 · NexKV · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-nexkv.md#f2) · [原文](https://arxiv.org/pdf/2612.33383v1#page=3)*

**先看图：** 图中哪些资源承担上下文选择，哪些提供数据移动路径？

<details><summary>核对答案与画法</summary>

§2.2说明嵌入式ARM和16–128 GB DRAM用于管理存储；F2中计算子系统内有ARM、DRAM和DMA/NVMe-oF等加速器，经PCIe根复合体和RDMA网络接口连接。图没有给出各模块比例、带宽或并发请求数。评分与索引实际分工需读F5及§3。

**选图建议：** 节点放大图保持硬件资源、控制接口和数据接口之间的关系，避免把方框面积误认作芯片面积。

</details>

### F5：系统方案与控制／数据流图

[![宿主调度及双带宽需求追踪器、SmartNIC上下文管理](../gallery/assets/arxiv-2026-nexkv-F5-ed96556399222822.png)](../gallery/papers/arxiv-2026-nexkv.md#f5)

*样本外原图 · NexKV · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-nexkv.md#f5) · [原文](https://arxiv.org/pdf/2612.33383v1#page=5)*

**先看图：** 主机的带宽预算与存储端的选择如何接起来？

<details><summary>核对答案与画法</summary>

§3.1、3.3及附录D：Host与JBOF两个需求追踪器分别考虑共享链路，取两侧份额较小者与需求之比形成预算；SmartNIC的Context Selector用索引及摘要选择KV页，向GPU流式取回。Context Store保存被驱逐上下文及评分元数据。F5不是每一步固定发生的时间线，具体的调用及完成条件见F8与附录D。

**选图建议：** 把控制决策和大数据路径分开表达，并标出两个争用域，而非只画一个远端KV方框。

</details>

### F6：分层数据布局图

[![上下文段内摘要区、KV区及两种页结构](../gallery/assets/arxiv-2026-nexkv-F6-8641d87eb7fe98d4.png)](../gallery/papers/arxiv-2026-nexkv.md#f6)

*样本外原图 · NexKV · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-nexkv.md#f6) · [原文](https://arxiv.org/pdf/2612.33383v1#page=5)*

**先看图：** 同一段为何同时画两种区域？摘要为何只出现0、6、42等层？

<details><summary>核对答案与画法</summary>

§3.2.1与3.3.2：512-token段为分配、索引及共享单位；每页16-token，故每层有32个KV页。摘要记每页key向量逐元素最小/最大值；默认每6层评分一次，复用接下来的5层选择，所以摘要区域与所有48层KV区域不是等量排列。段按1 MB块轮转跨SSD放置，但F6表示逻辑布局，不是每块SSD的物理位置。

**选图建议：** 用同一层号建立摘要与原数据的对应，局部页放大说明字段；若布局图不画物理条带，不把箭头当传输顺序。

</details>

### F7：混合索引结构图

[![路径压缩树、内联或哈希子项和段地址](../gallery/assets/arxiv-2026-nexkv-F7-ea60d5bd461effdc.png)](../gallery/papers/arxiv-2026-nexkv.md#f7)

*样本外原图 · NexKV · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-nexkv.md#f7) · [原文](https://arxiv.org/pdf/2612.33383v1#page=5)*

**先看图：** 为什么有的边只有一个段，有的压缩边包含多个段？

<details><summary>核对答案与画法</summary>

§3.2.2：共同前缀共享从根开始的路径，无分支链压缩成一条边；边内段的链式哈希和JBOF地址仍保留。低扇出节点在64字节节点中内联最多2个子项，高扇出用哈希表；图中颜色分别编码节点、哈希项及内联项，箭头表示结构指向，不是查找延迟或物理SSD连线。

**选图建议：** 索引论文可在同一局部例子中同时展示高扇出与长链，说明两种结构针对不同访问形状。

</details>
