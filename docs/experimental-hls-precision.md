# HLS定制精度：数值正确性与综合QoR

[实验图鉴总览](experimental-figures.md) · [GPU内存分配](experimental-gpu-memalloc.md)

先筛选数值结果，再比较不同格式的仿真周期、布局布线后计算延迟以及FPGA资源数量。

<a id="truefloat-ode-f2"></a>
## 原图卡：TrueFloat-ODE F2：正确输出与低精度失真轨迹

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![双精度正确轨迹与极低精度不准确轨迹，两个行星位置](../experimental/assets/parma-ditam-2025-truefloat-ode-F2.png)](../experimental/assets/parma-ditam-2025-truefloat-ode-F2.png)

**F2，物理 p8，PARMA-DITAM 2025, OASIcs 127, article 2, exact 13-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2025-truefloat-ode.md#truefloat-ode-f2) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.2/OASIcs.PARMA-DITAM.2025.2.pdf#page=8)。

**先看图：** a看起来更平滑，是否能由此计算误差上限？两个面板使用相同坐标范围吗？

<details><summary>核对答案与选图建议</summary>

§4.1/F2：可视比较两个行星的n-body数值轨迹，紫色为初始有非零速度的轻行星，绿色为较大行星；a双精度输出被用作参考，b极低精度设置未给具体位宽，不能读出允许误差阈值。两面板x/y范围不同且轴无单位或时间标注，不可直接比较像素位移或计算逐时刻相对误差。作者用不收敛/超时或与a对照筛选配置，六种保留配置均称正确，但无统一量化精度容限；代理应用验证不能推广到完整目标。

**数据 → 画法：** 定性轨迹图用同坐标比例和单位，配时间对齐误差指标及失败判据；不把视觉相似当全域精度证明。

</details>

<a id="truefloat-ode-f4"></a>
## 原图卡：TrueFloat-ODE F4：六面板对比定制精度的周期、计算延迟及资源

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![配置0至6的cycles、latency秒、DSP、slice、LUT、register六面板柱](../experimental/assets/parma-ditam-2025-truefloat-ode-F4.png)](../experimental/assets/parma-ditam-2025-truefloat-ode-F4.png)

**F4，物理 p10，PARMA-DITAM 2025, OASIcs 127, article 2, exact 13-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2025-truefloat-ode.md#truefloat-ode-f4) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.2/OASIcs.PARMA-DITAM.2025.2.pdf#page=10)。

**先看图：** 削减85% DSP是否意味着总面积、能耗和延迟都下降85%？为什么配置4周期更长？

<details><summary>核对答案与选图建议</summary>

§4.1–4.2/Table1/F4：0绿色双精度64位，1–6紫色不同格式（2指数7/尾数22位，3/4对子函数另设格式，5/6改变舍入与subnormal）。横轴是离散配置编号，不是单一位宽扫描。a RTL仿真周期，b post-P&R达到频率推导延迟；所有配置达到5ns请求，4约400万周期高于0约375万，b非常接近（正文称4慢于基线，图无精确标注，不量化差）。DSP由约126降至约18–19，约85%减少仅指DSP数量，其他资源各自单位，不能加总或推出芯片功耗。配置5/6相对2/3同时改变舍入和subnormal，不能隔离单因素。作者称生成硬件约7倍慢于软件执行、未利用并行性，并未展示板上端到端速度。

**数据 → 画法：** 同一配置轴多面板分别展示周期、频率折算延迟和资源；列实际格式与精度筛选条件，不把离散配置按连续参数解释。

</details>
