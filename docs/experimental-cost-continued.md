# 性能、成本与多指标（续）

[实验图鉴总览](experimental-figures.md) · [第一册](experimental-cost.md) · [成本缩略图](experimental-browse-analysis.md#browse-cost-cards)

<a id="nugget-f2"></a>
## 原图卡：分析开销跨数量级时，如何比较两组不同纵轴？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Nugget F2：Arm/x86的NPB程序区间分析开销，两排分别为Nugget与LoopPoint。](../experimental/assets/hpca-2026-nugget-F2.png)](../experimental/assets/hpca-2026-nugget-F2.png)

**F2，物理 p7，arXiv:2509.02873v2，固定样本论文的独立实验轨。** [署名与 CC BY 4.0](../experimental/README.md#nugget-f2) · [原文](https://arxiv.org/pdf/2509.02873v2#page=7)。

**先看图：** 同一个cg的蓝色118与橙色55497，是否能直接按柱子高度比？

<details><summary>核对答案与选图建议</summary>

§IV-A1：NPB Class A、4线程，slowdown＝区间分析耗时/完整未插桩程序执行耗时；Nugget使用LLVM IR记录，LoopPoint经gem5功能模拟。两排独立纵轴，上限120与60000；cg-x86标118与55497，可按归一化值计算该组分析开销比约470倍，而非通过柱子高度估计。正文报告平均开销分别54×、31343×，以及平均577.65×降低；摘要统计口径不等同于每组比值。测量是采样准备成本，不是目标模拟硬件IPC、模拟精度或完整模拟时间。

**数据 → 画法：** 差异数量级过大时分面画完整刻度并保留数值，标明相同工作负载、输入、线程与各自基线时间。 对读 [F1采样工作流（仅原文链接）](../catalog/README.md#reading-guide-hpca-2026-nugget)。

</details>

<a id="nugget-f3"></a>
## 原图卡：超过纵轴的柱子怎样保留真实数值和输入条件？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Nugget F3：不同工作负载区间分析slowdown，单线程和多线程分面，is-0标97.2。](../experimental/assets/hpca-2026-nugget-F3.png)](../experimental/assets/hpca-2026-nugget-F3.png)

**F3，物理 p7，arXiv:2509.02873v2，固定样本论文的独立实验轨。** [署名与 CC BY 4.0](../experimental/README.md#nugget-f3) · [原文](https://arxiv.org/pdf/2509.02873v2#page=7)。

**先看图：** 下排is-0柱截在50，真实开销是50倍吗？F2中is为何标95？

<details><summary>核对答案与选图建议</summary>

§IV-A2：上排SPEC CPU2017单线程工作负载ref输入与LSMS Fe，下排NPB Class C；F2采用Class A，因此不可把F2的95与F3的97.2当作同一输入重复实验。两排纵轴0–50，is-0柱超范围，在顶部保留97.2标注，不能以轴上限替代。slowdown仍是分析阶段耗时比；非目标硬件延迟。较短的多线程基线、同步需求可影响比值，不能由图中柱高直接判断绝对秒数或证明采样代表性。

**数据 → 画法：** 分面区分负载类别与输入规模；超轴值必须明确标注实际数值，或用对数轴避免截断。不把较高分析开销等同于较低预测精度。 对读 [F1采样工作流（仅原文链接）](../catalog/README.md#reading-guide-hpca-2026-nugget)。

</details>
