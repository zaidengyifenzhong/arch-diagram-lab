# 系统性能、通信与硬件开销

[实验图鉴入口](experimental-figures.md) · [选图矩阵](experimental-selection.md#choose-by-data) · [按问题浏览](experimental-browse.md#browse-experiments)

重点区分目标硬件运行时间、仿真器宿主耗时、资源配置以及对照基线。

<a id="occamy-offload-f7"></a>
## 原图卡：Occamy：随加速器簇数增长的绝对offload开销

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F7 六种应用在1/2/4/8/16/32簇配置的offloading overhead纳秒及平均。](../experimental/assets/arxiv-2025-occamy-offload-F7.png)](../experimental/assets/arxiv-2025-occamy-offload-F7.png)

**F7，物理 p8，arXiv:2505.05911v1，样本外多核SoC offload开销评估实验轨。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2025-occamy-offload.md#occamy-offload-f7) · [原文](https://arxiv.org/pdf/2505.05911v1#page=8)。

**先看图：** 柱高是各阶段耗时直接相加得到的吗？不同应用的平均可视为固定硬件开销吗？

<details><summary>核对答案与选图建议</summary>

§5.1/5.2：QuestaSim RTL周期级模拟，目标系统时钟1GHz，1ns对应1目标周期，不是宿主模拟耗时或硅片实测。开销通过baseline offload完整运行时间减去同一任务直接在加速器执行的ideal运行时间估计；阶段重叠意味着不能简单相加所有阶段延迟。单簇平均242ns、标准差65；随簇数增加开销和应用差异增大，例如32簇Matmul约1146周期。

**数据 → 画法：** 不同任务和资源配置的绝对开销用分组柱；明确差值的两端和统计量，平均旁给出任务差异。 对读同版[目标硬件层级F2](../gallery/papers/arxiv-2025-occamy-offload.md#f2)和[九个offload阶段F3](../gallery/papers/arxiv-2025-occamy-offload.md#f3)（原图、署名及物理页）。

</details>

<a id="occamy-offload-f8"></a>
## 原图卡：Occamy：理想加速比与实现加速比的套叠柱

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F8 六种应用多簇设置，白色柱为消除offload开销的理想speedup，彩色填充值为扩展后实得speedup。](../experimental/assets/arxiv-2025-occamy-offload-F8.png)](../experimental/assets/arxiv-2025-occamy-offload-F8.png)

**F8，物理 p8，arXiv:2505.05911v1，样本外多核SoC offload开销评估实验轨。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2025-occamy-offload.md#occamy-offload-f8) · [原文](https://arxiv.org/pdf/2505.05911v1#page=8)。

**先看图：** 白色未填部分是不是所占运行时间百分比？为何同样的开销在不同应用有不同理想收益？

<details><summary>核对答案与选图建议</summary>

§5.3/5.4：白色柱为baseline runtime/ideal runtime（假设移除整个offload开销）；彩色填充为baseline runtime/扩展后runtime。比例的两个分母不同，不能把白色留白直接读作开销占原runtime的百分比。Matmul的32簇理想speedup约3.02，而BFS在16簇理想约1.31；任务运行时间长短会改变开销的相对影响。

**数据 → 画法：** 同一基线下实际/理想指标可用轮廓柱和内填，明确这是两个独立比值，不是可加的时间分解。 对读同版[目标硬件层级F2](../gallery/papers/arxiv-2025-occamy-offload.md#f2)和[九个offload阶段F3](../gallery/papers/arxiv-2025-occamy-offload.md#f3)（原图、署名及物理页）。

</details>

<a id="occamy-offload-f9"></a>
## 原图卡：Occamy：固定问题规模的基线、理想与扩展运行时

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F9 AXPY及ATAX固定问题规模，base/mcast/ideal绝对目标运行时间与簇数。](../experimental/assets/arxiv-2025-occamy-offload-F9.png)](../experimental/assets/arxiv-2025-occamy-offload-F9.png)

**F9，物理 p9，arXiv:2505.05911v1，样本外多核SoC offload开销评估实验轨。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2025-occamy-offload.md#occamy-offload-f9) · [原文](https://arxiv.org/pdf/2505.05911v1#page=9)。

**先看图：** 理想曲线为何对AXPY下降，而ATAX增加到许多簇时反而上升？

<details><summary>核对答案与选图建议</summary>

§5.3/5.4：问题固定、簇数变化为强扩展设置；AXPY去除offload开销的理想曲线下降后趋缓，ATAX因输入矩阵和向量需要向更多簇顺序广播而在较大簇数升高。扩展版曲线与ideal之间的差不能等同某个单独机制，因为完整目标执行还保留物理传输及同步开销。左右纵轴范围不同，不用斜率像素比较跨任务。

**数据 → 画法：** 固定规模扫描用多算法/基准折线，单位固定且注明每组问题规模；理想曲线不当作真实测量部署。 对读同版[目标硬件层级F2](../gallery/papers/arxiv-2025-occamy-offload.md#f2)和[九个offload阶段F3](../gallery/papers/arxiv-2025-occamy-offload.md#f3)（原图、署名及物理页）。

</details>

<a id="occamy-offload-f10"></a>
## 原图卡：Occamy：问题大小与并行配置的优化收益

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F10 AXPY及ATAX多个簇数下，扩展版本相对baseline的速度比随问题大小变化。](../experimental/assets/arxiv-2025-occamy-offload-F10.png)](../experimental/assets/arxiv-2025-occamy-offload-F10.png)

**F10，物理 p9，arXiv:2505.05911v1，样本外多核SoC offload开销评估实验轨。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2025-occamy-offload.md#occamy-offload-f10) · [原文](https://arxiv.org/pdf/2505.05911v1#page=9)。

**先看图：** F10和F9都是扩展曲线，是否应使用相同的横轴分母？

<details><summary>核对答案与选图建议</summary>

§5.4：F10变化问题大小及选用的4/8/16/32簇，并让不同配置中相应问题的每簇工作量相同（weak scaling），曲线横轴覆盖的实际问题大小因此不同。纵轴为同一问题大小及簇配置的baseline/扩展runtime，不是多簇相对单簇的加速。各配置随问题变大收益下降，说明offload开销相对任务规模减小；ATAX大簇数并非一定更有效。

**数据 → 画法：** 对工作量变化的速度比要同时标簇配置及完整基线；分开强扩展、弱扩展和同配置优化收益三类。 对读同版[目标硬件层级F2](../gallery/papers/arxiv-2025-occamy-offload.md#f2)和[九个offload阶段F3](../gallery/papers/arxiv-2025-occamy-offload.md#f3)（原图、署名及物理页）。

</details>

<a id="occamy-offload-f11"></a>
## 原图卡：Occamy：各阶段簇间极值带与平均曲线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F11 A–I九个阶段运行时间随簇数变化，蓝/橙为baseline/扩展，阴影为跨簇最小至最大。](../experimental/assets/arxiv-2025-occamy-offload-F11.png)](../experimental/assets/arxiv-2025-occamy-offload-F11.png)

**F11，物理 p10，arXiv:2505.05911v1，样本外多核SoC offload开销评估实验轨。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2025-occamy-offload.md#occamy-offload-f11) · [原文](https://arxiv.org/pdf/2505.05911v1#page=10)。

**先看图：** 蓝色阴影是统计置信区间吗？可直接把九个面板的平均值相加得到job完成时间吗？

<details><summary>核对答案与选图建议</summary>

§5.5：每个阶段按簇统计，实线为跨簇平均、带上下界分别为最大/最小runtime，非标准差、置信区间或重复实验误差。部分阶段由host单独执行。阶段间在不同簇存在偏移与重叠，图中B/C/D/H等缩短但E取操作数的扩展版可能更慢；严格完整job运行时间不能从各阶段平均直接相加。§5.6只在较规则的扩展版中利用阶段近同步建立max的近似总和。

**数据 → 画法：** 分解复杂并行任务用同名阶段小倍图，min/max带注明观测对象；均值、路径极值和端到端合成公式单列。 对读同版[目标硬件层级F2](../gallery/papers/arxiv-2025-occamy-offload.md#f2)和[九个offload阶段F3](../gallery/papers/arxiv-2025-occamy-offload.md#f3)（原图、署名及物理页）。

</details>

<a id="occamy-offload-f12"></a>
## 原图卡：Occamy：解析模型与RTL模拟参考的二维误差矩阵

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F12 AXPY/ATAX在问题大小和簇数变化下的相对误差热图。](../experimental/assets/arxiv-2025-occamy-offload-F12.png)](../experimental/assets/arxiv-2025-occamy-offload-F12.png)

**F12，物理 p11，arXiv:2505.05911v1，样本外多核SoC offload开销评估实验轨。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2025-occamy-offload.md#occamy-offload-f12) · [原文](https://arxiv.org/pdf/2505.05911v1#page=11)。

**先看图：** 13.9%的颜色表示运行时慢了13.9%吗？AXPY/ATAX的横轴数字能直接对应任务大小吗？

<details><summary>核对答案与选图建议</summary>

§5.6以QuestaSim测得目标runtime t与解析模型估计值 t_hat计算 |t−t_hat|/t。热图只显示绝对相对误差，不能判断高估或低估；AXPY横轴N，ATAX横轴M（维持另一问题维度设定），含义不同。最大标注AXPY10.5%、ATAX13.9%，支持所测规模的目标周期估计，并不证明真实芯片时钟或所有工作负载的准确性。

**数据 → 画法：** 两维参数格点上的误差用热图并在格内给精确值；写清参考、分母及误差是否带方向，跨面板保持颜色含义一致。 对读同版[目标硬件层级F2](../gallery/papers/arxiv-2025-occamy-offload.md#f2)和[九个offload阶段F3](../gallery/papers/arxiv-2025-occamy-offload.md#f3)（原图、署名及物理页）。

</details>
