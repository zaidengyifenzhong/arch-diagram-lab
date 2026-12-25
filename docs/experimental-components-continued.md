# 分解、消融与内部指标（续）

[实验图鉴总览](experimental-figures.md) · [第一册](experimental-components.md) · [分解缩略图](experimental-browse-analysis.md#browse-components-cards)

<a id="vtc-f10"></a>
## 原图卡：绝对时间堆叠柱怎样同时说明构成百分比与总量？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![VTC F10：A100五组件、两种batch的计算与数据移动算子毫秒堆叠柱，柱内为各自占比。](../experimental/assets/osdi2026-vtc-F10.png)](../experimental/assets/osdi2026-vtc-F10.png)

**F10，物理 p13，arXiv:2604.09558v2 PDF，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/README.md#vtc-f10) · [原文](https://arxiv.org/pdf/2604.09558v2#page=13)。

**先看图：** Gemma batch 16 的VTC计算占97%，TensorRT仅28%，这能证明计算算子绝对耗时增加了97/28倍吗？

<details><summary>核对答案与选图建议</summary>

不能。F10纵轴为绝对ms，百分比在每根柱内部计算，分母是该方法的总耗时；Gemma batch 16中VTC的计算段绝对高度反而略高于TensorRT的计算段，但并非97/28倍。§7.4只比较A100上的两种实现，十组中七组消除了单独的数据移动算子，仍有计算核内的读写；100%计算不代表零访存或零搬运代价。正文解释计算核可能因非连续访问、Triton与TensorRT核库差异而变慢。对读F9总时间与表2峰值显存（不同指标），区分总体收益和分项退化。

**数据 → 画法：** 当需要展示总量和分项贡献时，用绝对量堆叠柱加每柱占比标签；保持同一组纵轴与单位，跨组注明范围，避免用100%堆叠隐藏总耗时。 对读 [VTC F9](experimental-cost-continued.md#vtc-f9) 与 [候选映射、冲突和策略原图](design-organization.md#vtc-candidate-points-to)。

</details>

<a id="balboa-f5"></a>
## 原图卡：流水线阶段耗时图怎样验证架构而不混淆端到端指标？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BALBOA F5：64B与4kB出站WRITE在五种硬件模块的ns分组柱。](../experimental/assets/osdi2026-balboa-F5.png)](../experimental/assets/osdi2026-balboa-F5.png)

**F5，物理 p9，arXiv:2507.20412v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/README.md#balboa-f5) · [原文](https://arxiv.org/pdf/2507.20412v1#page=9)。

**先看图：** 4kB比64B多出的延迟主要出现在哪里？能否用F5的ns直接替换F4的µs？

<details><summary>核对答案与选图建议</summary>

§6.2测量出站RDMA WRITE各数据与控制路径构件的first-byte-in至first-byte-out时间。Host Arbitration Logic在4kB时约420ns、64B约110ns；ICRC约20–25ns，Packet Processing Pipeline约120ns，解释了正文所说网络栈内部主要成本不是ICRC。Stack Arbitration在两组约145ns。F5不是整条跨网络请求完成时间，不能把模块量测直接作为F4的µs，也不宜未经说明将可重叠的模块简单相加。对读机制F2、F3：图上流水线和支撑模块职责是结构，F5才给特定输入的局部计时。

**数据 → 画法：** 按真实硬件构件或流水线阶段分组，用相同时间量纲比较两种输入；明确计时端点、模块重叠和系统边界。 对读 [F2/F3硬件收发流水线与配套模块](design-organization.md#balboa-rx-tx-state)。

</details>

<a id="balboa-f6"></a>
## 原图卡：多个队列对共享链路，如何同图呈现总吞吐与分配公平？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BALBOA F6：在1、2、4、8个QP下，每个QP的吞吐段及累计绝对MB/s。](../experimental/assets/osdi2026-balboa-F6.png)](../experimental/assets/osdi2026-balboa-F6.png)

**F6，物理 p9，arXiv:2507.20412v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/README.md#balboa-f6) · [原文](https://arxiv.org/pdf/2507.20412v1#page=9)。

**先看图：** 8个QP中每段约1421MB/s，是否说明单QP性能提升8倍？

<details><summary>核对答案与选图建议</summary>

F6/§6.3：32kB RDMA READ，64个批次执行，100次重复；横轴为累计吞吐MB/s，每段各队列对，单QP为10738MB/s，八QP每段约1420.6–1422.24MB/s，总量约11.37GB/s，说明这个实验设置下共享带宽近似均分。不是单QP提速、延迟公平性、租户隔离保证，也不证明任意负载下都一样。正文说明多个QP可进入同一或不同用户应用模块，图并未分别测量这两种路由。

**数据 → 画法：** 同时看总量和参与者分配时用横向绝对量堆叠条，标注每段数值、总量刻度和参与者数；不以100%归一化丢失总吞吐。 对读 [F2/F3硬件收发流水线与配套模块](design-organization.md#balboa-rx-tx-state)。

</details>
