# GPU内存分配：API、kernel与数据移动

[实验图鉴总览](experimental-figures.md) · [GPU调度](experimental-gpu-scheduling.md)

这组3D柱图提供如何识别不同指标时间分母、非适用项及透视图阅读障碍的反例，而不是推荐照搬。

<a id="gpu-memalloc-f3"></a>
## 原图卡：GPU-MemAlloc F3：三维柱图中不同API自己的时间分母

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五种分配方法及AllocAPI、COPY API、TOTAL EXEC、KERNEL LAUNCH API的归一化时间因子](../experimental/assets/parma-ditam-2025-gpu-memalloc-F3.png)](../experimental/assets/parma-ditam-2025-gpu-memalloc-F3.png)

**F3，物理 p11，PARMA-DITAM 2025, OASIcs 127, article 1, exact 15-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2025-gpu-memalloc.md#gpu-memalloc-f3) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.1/OASIcs.PARMA-DITAM.2025.1.pdf#page=11)。

**先看图：** ZC的KERNEL LAUNCH API=12.59而TOTAL EXEC=1.02矛盾吗？能把四行柱相加吗？

<details><summary>核对答案与选图建议</summary>

§6.2/F3：Hotspot 64×64，以每种指标的传统分配时间为1.00（越低越短）；ZC/UM kernel launch API分别12.59/11.73，TOTAL EXEC为1.02/0.97，并不矛盾，各行的实际基准耗时不同，且API活动时间可能与执行时间重叠。不能将各归一化比值相加为总时长，0.00仅图示两位小数，不证明耗时绝对零。F3没有误差条，500次样本的均值/标准差与histogram应回原数据，不能从柱宣布时延上界。

**数据 → 画法：** 三维柱图是可改进实例：把指标分面、共享分配方法类别轴，标每个基准实际秒数和误差；避免深度透视遮挡标签，别用堆叠表达异分母。

</details>

<a id="gpu-memalloc-f4"></a>
## 原图卡：GPU-MemAlloc F4：Memcpy不可比项与kernel执行时间

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五种分配方法的calculate_temp和显式HtoD/DtoH memcpy时间因子](../experimental/assets/parma-ditam-2025-gpu-memalloc-F4.png)](../experimental/assets/parma-ditam-2025-gpu-memalloc-F4.png)

**F4，物理 p11，PARMA-DITAM 2025, OASIcs 127, article 1, exact 15-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2025-gpu-memalloc.md#gpu-memalloc-f4) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.1/OASIcs.PARMA-DITAM.2025.1.pdf#page=11)。

**先看图：** ZC/UM显示0.00，是内存没有数据移动吗？F3的KERNEL LAUNCH API与F4的kernel是否同一量？

<details><summary>核对答案与选图建议</summary>

§6.2/F4：UM/ZC的显式copy时间不纳入，因为其数据移动语义不同；图以0.00呈现不可比项，非硬件传输或访问零时延。kernel实际执行calculate_temp与F3 host侧launch API耗时不同；F4 kernel因子1.00/1.04/1.09/1.02/0.97恰与F3总运行图示数字相同，也不建立定义相同或普遍由kernel完全决定的结论。时间归一化每项传统=1；只限该输入与平台。图的类别标签省略且有透视，F3/F4共同说明解释图层与测量语义不可混淆。

**数据 → 画法：** 用NA或空白配图注明非适用/未纳入，避免假零。按指标二维分组或分面，配基准时间和实际数据移动机制；不把API时延当kernel时延。

</details>
