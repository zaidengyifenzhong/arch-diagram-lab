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

<a id="terapool-f3"></a>
## 原图卡：TeraPool：物理布线复杂度与拥塞热图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F3 八种复杂度的logarithmic crossbar布线overflow热图，统一颜色刻度。](../experimental/assets/arxiv-2026-terapool-F3.png)](../experimental/assets/arxiv-2026-terapool-F3.png)

**F3，物理 p5，arXiv:2603.01629v1，样本外千核共享L1架构物理设计与系统性能实验轨。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-terapool.md#terapool-f3) · [原文](https://arxiv.org/pdf/2603.01629v1#page=5)。

**先看图：** 颜色红的面积是否等同于访存时的网络拥塞几率？

<details><summary>核对答案与选图建议</summary>

§3.2与Table 3：GF12nm、13M工艺约束下评估不同规模logarithmic-staged crossbar的物理布线；色条为routing tracks overflow，最高标50+为饱和区，大于2048后布线资源溢出显著。不是运行时包队列拥塞、平均访存延迟或可直接测出的硅片功耗；Table3量化设计复杂度、overflow及临界路径等指标。

**数据 → 画法：** 物理布局结果用共用热图色条比较空间热点；注明色条上界饱和及EDA条件，不把空间像素当性能样本。 对读同版[分层Cluster F6](../gallery/papers/arxiv-2026-terapool.md#f6)与[高带宽内存接口 F7](../gallery/papers/arxiv-2026-terapool.md#f7)（原图、署名及物理页）。

</details>

<a id="terapool-f9"></a>
## 原图卡：TeraPool：L1与HBM2E传输时间和带宽利用率

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F9 不同目标时钟与HBM2E数据率配置的4MiB读写时间、L2带宽利用率。](../experimental/assets/arxiv-2026-terapool-F9.png)](../experimental/assets/arxiv-2026-terapool-F9.png)

**F9，物理 p8，arXiv:2603.01629v1，样本外千核共享L1架构物理设计与系统性能实验轨。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-terapool.md#terapool-f9) · [原文](https://arxiv.org/pdf/2603.01629v1#page=8)。

**先看图：** 红色百分比为同一绝对带宽分母吗？绿色柱越短说明什么？

<details><summary>核对答案与选图建议</summary>

§5.3/5.4：采用cycle-accurate DRAMSys5.0与RTL模块联合仿真，图为4MiB数据经HBML从/到16个HBM2E通道。读/写绿色和蓝色柱为传输时间μs，红色点用右轴表示各HBM2E配置的带宽利用率并标绝对GBps。500MHz时受cluster频率限制；700–900MHz接近对应理论峰值97%，900MHz最高896GB/s。相同利用率不代表相同GB/s；这是模型结果而非实际HBM芯片测量。

**数据 → 画法：** 时间与利用率同图需分轴、标绝对峰值及输入数据量；测试不同配置不要用不同峰值的百分数直接排序绝对速度。 对读同版[分层Cluster F6](../gallery/papers/arxiv-2026-terapool.md#f6)与[高带宽内存接口 F7](../gallery/papers/arxiv-2026-terapool.md#f7)（原图、署名及物理页）。

</details>

<a id="terapool-f10"></a>
## 原图卡：TeraPool：布局布线后的物理层级放大图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F10 Tile／SubGroup／Cluster层级的placed-and-routed layout视图与模块标注。](../experimental/assets/arxiv-2026-terapool-F10.png)](../experimental/assets/arxiv-2026-terapool-F10.png)

**F10，物理 p9，arXiv:2603.01629v1，样本外千核共享L1架构物理设计与系统性能实验轨。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-terapool.md#terapool-f10) · [原文](https://arxiv.org/pdf/2603.01629v1#page=9)。

**先看图：** 这些颜色和边框是逻辑数据流图，还是EDA物理实现的输出？

<details><summary>核对答案与选图建议</summary>

§6.1明确为physical layout snapshot：SubGroup实现面积3.03mm²，8个Tiles的SPM macros按U-shape分布；完整cluster视图标9.04×4.18mm并显示Group/SubGroup、跨层通路布局。该图为布局布线软件的输出而非真实芯片显微照片；层级放大可追踪模块定位，但彩色区域没有给出各模块功能耗时或实际功耗。

**数据 → 画法：** 布局结果使用同名模块标注、物理尺度和逐级放大；逻辑拓扑与实际floorplan的配对让物理限制清晰可见。 对读同版[分层Cluster F6](../gallery/papers/arxiv-2026-terapool.md#f6)与[高带宽内存接口 F7](../gallery/papers/arxiv-2026-terapool.md#f7)（原图、署名及物理页）。

</details>

<a id="terapool-f11"></a>
## 原图卡：TeraPool：不同分层配置的EDA流程时间分解

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F11 不同Group配置下synthesis/place-opt/CTS/route/route-opt堆叠相对EDA运行时间。](../experimental/assets/arxiv-2026-terapool-F11.png)](../experimental/assets/arxiv-2026-terapool-F11.png)

**F11，物理 p9，arXiv:2603.01629v1，样本外千核共享L1架构物理设计与系统性能实验轨。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-terapool.md#terapool-f11) · [原文](https://arxiv.org/pdf/2603.01629v1#page=9)。

**先看图：** 3.5×是芯片运行慢3.5倍，还是设计工具运行时间更多？

<details><summary>核对答案与选图建议</summary>

§6.1：EDA Group实现时间相对参考配置归一化，五段代表物理实现工具阶段。16C-8T-8G整体约3.5倍且route阶段约慢5.5倍，不能达到500MHz目标；8C-8T-4SG-4G系列分别标1.2、1.0、1.0。柱代表设计流程时间，不是目标周期、软件应用延迟或能耗；单个阶段不能从总柱比直接推断。

**数据 → 画法：** 耗时绝对分解可用堆叠柱；当纵轴归一化时明确总分母，各色段不要解读为单独归一化阶段比值。 对读同版[分层Cluster F6](../gallery/papers/arxiv-2026-terapool.md#f6)与[高带宽内存接口 F7](../gallery/papers/arxiv-2026-terapool.md#f7)（原图、署名及物理页）。

</details>

<a id="terapool-f12"></a>
## 原图卡：TeraPool：多层面积分解与父级分母

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F12 cluster至Group/SubGroup及组件的分层面积条，右侧标MGE。](../experimental/assets/arxiv-2026-terapool-F12.png)](../experimental/assets/arxiv-2026-terapool-F12.png)

**F12，物理 p9，arXiv:2603.01629v1，样本外千核共享L1架构物理设计与系统性能实验轨。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-terapool.md#terapool-f12) · [原文](https://arxiv.org/pdf/2603.01629v1#page=9)。

**先看图：** 不同层的百分比能否直接相加得到整芯片面积分配？

<details><summary>核对答案与选图建议</summary>

§6.2与图注：面板面积单位MGE（million gate equivalents），Cluster总226.0MGE；下一层为225.9MGE Group总和，进一步拆为221.0MGE的16个SubGroups、分层互连及HBML等。百分比是各自立即父级component的分母，不是全部cluster。比如SPM与FP-SS在子层的份额不能直接与上层互连份额相加；需要乘父级占比并注意四舍五入。

**数据 → 画法：** 分层构成图用明确父子关系和绝对面积标签；如需整系统占比，逐级换算到同一总面积分母。 对读同版[分层Cluster F6](../gallery/papers/arxiv-2026-terapool.md#f6)与[高带宽内存接口 F7](../gallery/papers/arxiv-2026-terapool.md#f7)（原图、署名及物理页）。

</details>

<a id="terapool-f13"></a>
## 原图卡：TeraPool：每指令能源构成与延迟相关EDP

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F13 不同remote Group访问周期配置、操作及指令类型的能量分解；红点为EDP。](../experimental/assets/arxiv-2026-terapool-F13.png)](../experimental/assets/arxiv-2026-terapool-F13.png)

**F13，物理 p10，arXiv:2603.01629v1，样本外千核共享L1架构物理设计与系统性能实验轨。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-terapool.md#terapool-f13) · [原文](https://arxiv.org/pdf/2603.01629v1#page=10)。

**先看图：** 右轴红色EDP点是否可以作为整应用的总能耗？

<details><summary>核对答案与选图建议</summary>

§6.3：典型0.80V/25°C，配置远端Group路径7/9/11周期分别对应不同频率目标，堆叠能量单位pJ/Inst./Core（DIVSQRT按unit），红菱为EDP pJ·ns。访存指令区分local Tile/SubGroup/Group/remote Group；运算区分整数、半/单精度等。不同频率/延迟会影响EDP，优化单操作EDP不保证所有应用的能量或处理时间最优。分析来自实现设计和活动估计，非实测芯片电能。

**数据 → 画法：** 能量与EDP分别标轴，并注明评价单位、工况和操作类别；不要将单位指令指标当整任务指标。 对读同版[分层Cluster F6](../gallery/papers/arxiv-2026-terapool.md#f6)与[高带宽内存接口 F7](../gallery/papers/arxiv-2026-terapool.md#f7)（原图、署名及物理页）。

</details>

<a id="terapool-f14"></a>
## 原图卡：TeraPool：核周期构成与双缓冲计算/传输重叠

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F14(a)各kernel的instruction/stall per cycle构成，(b)双缓冲计算与HBM2E读写timing。](../experimental/assets/arxiv-2026-terapool-F14.png)](../experimental/assets/arxiv-2026-terapool-F14.png)

**F14，物理 p11，arXiv:2603.01629v1，样本外千核共享L1架构物理设计与系统性能实验轨。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-terapool.md#terapool-f14) · [原文](https://arxiv.org/pdf/2603.01629v1#page=11)。

**先看图：** 左半图的IPC分数与下方绿色计算占比能直接相乘推出端到端速度吗？

<details><summary>核对答案与选图建议</summary>

§7：上半图按benchmark及精度列出指令与stall所占总周期的比例，绿色IPC部分同时标AMAT，左侧另给size、功耗和energy efficiency。下半图示双缓冲时连续两批T(N)/T(N+1)中计算和主存传输相对时间，单位和分母不同；重叠用于掩盖传输，不可将两色简单相加或由IPC比例推得端到端吞吐。文中AXPY/DOTP偏本地且高IPC，FFT/SpMMadd非顺序访问有不同stall来源。

**数据 → 画法：** 上栏周期构成用100%堆叠条，下栏重叠关系用阶段时间轴；明确分母、批次与是否有重叠。 对读同版[分层Cluster F6](../gallery/papers/arxiv-2026-terapool.md#f6)与[高带宽内存接口 F7](../gallery/papers/arxiv-2026-terapool.md#f7)（原图、署名及物理页）。

</details>

<a id="acalsim-f3"></a>
## 原图卡：ACALSim：固定流量与目标组件数量的调度耗时

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F3 PE数量扫描下thread pooling与simple thread manager的宿主仿真总时间。](../experimental/assets/arxiv-2026-acalsim-F3.png)](../experimental/assets/arxiv-2026-acalsim-F3.png)

**F3，物理 p8，arXiv:2605.22936v1，样本外并行系统仿真框架实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-acalsim.md#acalsim-f3) · [原文](https://arxiv.org/pdf/2605.22936v1#page=8)。

**先看图：** PE数量增加是否同时增大了总模拟业务量？误差条是什么统计量？

<details><summary>核对答案与选图建议</summary>

§2.8：mesh NoC的PE网格与共享cache/内存，固定注入总流量而增加PE数量，使工作分散到更多simulator。纵轴宿主执行模拟的总秒数，不是目标PE的运行周期。两种方式均只在Phase1运行活跃simulator；pool方式以宿主线程池减小频繁切换开销，简单方式每simulator一个线程。误差条显示但图注未定义统计量或重复数，不能擅称95%置信区间。

**数据 → 画法：** 组件规模扫描应明确固定业务量与资源数；若比较误差条，必须给重复次数和统计含义。 对读同版[框架组件F1](../gallery/papers/arxiv-2026-acalsim.md#f1)、[两阶段仿真F2](../gallery/papers/arxiv-2026-acalsim.md#f2)和[系统/设备级模型F6](../gallery/papers/arxiv-2026-acalsim.md#f6)（完整原图，附许可与物理页）。

</details>

<a id="acalsim-f10"></a>
## 原图卡：ACALSim：逐层展开两阶段与调度开销的profiling

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F10四面板逐迭代执行时间、Phase1全部线程汇总、Phase2逐迭代、Phase1每线程调度开销。](../experimental/assets/arxiv-2026-acalsim-F10.png)](../experimental/assets/arxiv-2026-acalsim-F10.png)

**F10，物理 p19，arXiv:2605.22936v1，样本外并行系统仿真框架实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-acalsim.md#acalsim-f10) · [原文](https://arxiv.org/pdf/2605.22936v1#page=19)。

**先看图：** 四幅图的时间都标μs，能否将它们相加作为一个迭代的运行时间？

<details><summary>核对答案与选图建议</summary>

§5.3/5.4：F10(a)按iteration给总体Phase1/Phase2；(b)为Phase1 all threads汇总执行/空闲/调度开销；(c)按iteration给Phase2内部更新；(d)每线程Phase1调度费用。层级与统计对象不同，(b)线程间重叠部分不能当作wall-clock、(d)是(a)中部分原因而非额外总时长。图中16线程一些版本存在非单调扩展，特别Phase2 V3达到较高值，不能把正文“consistent overhead”当所有配置完全不变。

**数据 → 画法：** 多级profiling图保留每张子图的统计对象（每迭代/每线程/线程求和），使用标注解释何者是整体及子分解。 对读同版[框架组件F1](../gallery/papers/arxiv-2026-acalsim.md#f1)、[两阶段仿真F2](../gallery/papers/arxiv-2026-acalsim.md#f2)和[系统/设备级模型F6](../gallery/papers/arxiv-2026-acalsim.md#f6)（完整原图，附许可与物理页）。

</details>

<a id="acalsim-f11"></a>
## 原图卡：ACALSim：本地任务队列与mutex开销的线程扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F11 V1/V6在1–8宿主线程下Task Queue Mutex Overhead折线。](../experimental/assets/arxiv-2026-acalsim-F11.png)](../experimental/assets/arxiv-2026-acalsim-F11.png)

**F11，物理 p20，arXiv:2605.22936v1，样本外并行系统仿真框架实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-acalsim.md#acalsim-f11) · [原文](https://arxiv.org/pdf/2605.22936v1#page=20)。

**先看图：** 纵轴数字8和6.5能否直接用8/6.5算开销倍数？

<details><summary>核对答案与选图建议</summary>

§5.4：V6将过期任务队列本地化以减少lock contention，V1为原对照。图纵轴明确Execution Time (log10(us) / thread)，对数及每线程归一化的具体计算先后未进一步给出；不能直接用显示的纵轴数值求线性加速，也不应声称图等同完整模拟耗时。正文将此局部 profiling与F10(d)、F7/F8整体比较联合支持设计。

**数据 → 画法：** 对数指标显式写变换公式、单位和每线程归一化顺序；若希望读者得到速度比，同时给原始单位或报告比值。 对读同版[框架组件F1](../gallery/papers/arxiv-2026-acalsim.md#f1)、[两阶段仿真F2](../gallery/papers/arxiv-2026-acalsim.md#f2)和[系统/设备级模型F6](../gallery/papers/arxiv-2026-acalsim.md#f6)（完整原图，附许可与物理页）。

</details>

<a id="vr-pipe-f1"></a>
## 原图卡：VR-Pipe · 归一化规格比较与绝对数

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四代 GPU 着色单元与光栅输出单元的归一化柱状图](../experimental/assets/hpca-2025-vrpipe-F1.png)](../experimental/assets/hpca-2025-vrpipe-F1.png)

**F1，物理 p1，arXiv:2502.17078v1，固定样本，独立预印本数据图轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2025-vrpipe.md#vr-pipe-f1) · [原文](https://arxiv.org/pdf/2502.17078v1#page=1)。

**先看图：** 两类柱子都以 GTX 1080 Ti 为 1，为什么不能直接对比两类柱高来获得单元数量比？

<details><summary>核对答案与选图建议</summary>

F1 的轴是相对 GTX 1080 Ti 的单元数，柱上数字才是各代绝对数量：着色单元 3584→16384，ROP 88→176。两系列各自基线不同，柱高比不是着色单元与 ROP 的数量比；规格趋势不是实测吞吐、也未证明 ROP 是所有负载的瓶颈。

**数据 → 画法：** 跨代规格对比可同时标注绝对数与相对基线；明确不是实验数据。 对照同源 [F12 微架构原图](../gallery/papers/hpca-2025-vrpipe.md#f12)，区分设计假设和性能证据。

</details>

<a id="vr-pipe-f5"></a>
## 原图卡：VR-Pipe · 双平台分阶段绝对开销

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两种 GPU 的 CUDA 与 OpenGL 渲染时间分解](../experimental/assets/hpca-2025-vrpipe-F5.png)](../experimental/assets/hpca-2025-vrpipe-F5.png)

**F5，物理 p4，arXiv:2502.17078v1，固定样本，独立预印本数据图轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2025-vrpipe.md#vr-pipe-f5) · [原文](https://arxiv.org/pdf/2502.17078v1#page=4)。

**先看图：** 同一深色段在两面板中的像素高度可以直接比较吗？

<details><summary>核对答案与选图建议</summary>

F5 两个面板是 Jetson AGX Orin 和 RTX 3090，纵轴分别到 120ms 与 6ms；每场景并排 CUDA/OpenGL、堆叠预处理、Gaussian 排序、光栅化。§III-A 说明软硬件路径的排序方式和光栅化粒度不一样，OpenGL 并非在每一项场景都更快。不同面板的柱高不可直接比较；不能把阶段差异一概归于新 VR-Pipe 硬件。

**数据 → 画法：** 双平台阶段开销使用并列堆叠柱与明确单位；跨分面量程不同时直接读数值。 对照同源 [F12 微架构原图](../gallery/papers/hpca-2025-vrpipe.md#f12)，区分设计假设和性能证据。

</details>

<a id="vr-pipe-f6"></a>
## 原图卡：VR-Pipe · 多硬件单元利用率

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![OpenGL 渲染期间 PROP CROP Raster Engine SM 吞吐利用率](../experimental/assets/hpca-2025-vrpipe-F6.png)](../experimental/assets/hpca-2025-vrpipe-F6.png)

**F6，物理 p5，arXiv:2502.17078v1，固定样本，独立预印本数据图轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2025-vrpipe.md#vr-pipe-f6) · [原文](https://arxiv.org/pdf/2502.17078v1#page=5)。

**先看图：** PROP 和 SM 的百分比相加可以得到 GPU 总利用率吗？

<details><summary>核对答案与选图建议</summary>

F6 图注将利用率定义为各单元实测吞吐除以其最大吞吐；§III-B 说明 ROP 压力与背压、着色器工作较简单。不同类型单元分母不相同，不可将柱高相加，也不是 SM occupancy 或 GPU 总利用率。图只覆盖所测场景与 pipeline。

**数据 → 画法：** 对多资源压力使用分组柱，分别声明各资源的峰值分母，不堆叠百分比。 对照同源 [F12 微架构原图](../gallery/papers/hpca-2025-vrpipe.md#f12)，区分设计假设和性能证据。

</details>

<a id="vr-pipe-f7"></a>
## 原图卡：VR-Pipe · 空间片段数量对照热图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Bonsai 场景开启与关闭提前终止的逐像素片段数热图](../experimental/assets/hpca-2025-vrpipe-F7.png)](../experimental/assets/hpca-2025-vrpipe-F7.png)

**F7，物理 p5，arXiv:2502.17078v1，固定样本，独立预印本数据图轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2025-vrpipe.md#vr-pipe-f7) · [原文](https://arxiv.org/pdf/2502.17078v1#page=5)。

**先看图：** 颜色变深意味着画质变差吗？

<details><summary>核对答案与选图建议</summary>

F7 为 Bonsai 场景逐像素片段数量，左右为不开启/开启提前终止；颜色条刻画片段数（不是 RGB 或图像质量）。§III-B 的提前终止在累积 alpha 达阈值后跳过后续片段；共享颜色尺度揭示空间压力差异，不独立证明 FPS 提升或误差不可见。

**数据 → 画法：** 空间数据对照保留共同色标、位置和条件；另用质量或时间图验证相关结论。 对照同源 [F12 微架构原图](../gallery/papers/hpca-2025-vrpipe.md#f12)，区分设计假设和性能证据。

</details>

<a id="vr-pipe-f8"></a>
## 原图卡：VR-Pipe · 工作量减少与时间收益

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![提前终止的 CUDA 加速比和片段数减少倍数](../experimental/assets/hpca-2025-vrpipe-F8.png)](../experimental/assets/hpca-2025-vrpipe-F8.png)

**F8，物理 p5，arXiv:2502.17078v1，固定样本，独立预印本数据图轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2025-vrpipe.md#vr-pipe-f8) · [原文](https://arxiv.org/pdf/2502.17078v1#page=5)。

**先看图：** 片段数减少约 4 倍，是否一定对应 4 倍加速？

<details><summary>核对答案与选图建议</summary>

F8 同图对比 CUDA 加速与片段数量缩减倍数，两者无单位但分子分母不是同一量。§III-B 说明 warp 锁步使部分已终止线程不能立即节省全部 shader 工作；Train 的收益明显高于多场景，但工作量缩减与加速不等价，且图注未给出额外统计细节。

**数据 → 画法：** 工作量倍数与时间倍数可成对画出，但以不同图例区分，不将数量差直接解释为时间。 对照同源 [F12 微架构原图](../gallery/papers/hpca-2025-vrpipe.md#f12)，区分设计假设和性能证据。

</details>

<a id="vr-pipe-f9"></a>
## 原图卡：VR-Pipe · Warp 内有效线程比例

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![各场景 warp 内执行混合的平均线程百分比](../experimental/assets/hpca-2025-vrpipe-F9.png)](../experimental/assets/hpca-2025-vrpipe-F9.png)

**F9，物理 p5，arXiv:2502.17078v1，固定样本，独立预印本数据图轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2025-vrpipe.md#vr-pipe-f9) · [原文](https://arxiv.org/pdf/2502.17078v1#page=5)。

**先看图：** 40% 以下是 SM 利用率、warp 占用率，还是线程工作比例？

<details><summary>核对答案与选图建议</summary>

F9 表示 CUDA 软件渲染中一个 warp 内平均参与 blending 的线程比例。§III-B 同时提到 alpha pruning 和提前终止，所有场景不到 40% 线程做有效 blending；这不是每时钟 SM utilization、驻留 warp occupancy 或完全空闲的时间比例，不能直接预测加速比。

**数据 → 画法：** 类别之间比较同一口径比例，用零起点百分比轴并写清分母。 对照同源 [F12 微架构原图](../gallery/papers/hpca-2025-vrpipe.md#f12)，区分设计假设和性能证据。

</details>

<a id="vr-pipe-f10"></a>
## 原图卡：VR-Pipe · 带正确性约束的对数时间比较

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ROP 与有无交错互斥扩展的 shader 混合归一化时间](../experimental/assets/hpca-2025-vrpipe-F10.png)](../experimental/assets/hpca-2025-vrpipe-F10.png)

**F10，物理 p6，arXiv:2502.17078v1，固定样本，独立预印本数据图轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2025-vrpipe.md#vr-pipe-f10) · [原文](https://arxiv.org/pdf/2502.17078v1#page=6)。

**先看图：** 不加锁曲线接近或低于 1，为什么不能视为正确且最优的方案？

<details><summary>核对答案与选图建议</summary>

F10 的时间以 ROP blending 为基线 1，纵轴为对数刻度，越低越好。§IV-A 说明 fragment shader interlock 保证像素 blending 的顺序和原子性，有锁代价显著；无锁不保证精确混合结果。若不注明正确性约束，归一化时间图会把不同语义的比较误读成可互换实现。

**数据 → 画法：** 数量级不同用对数轴，基线为 1；在图注强调所比较实现是否满足相同正确性要求。 对照同源 [F12 微架构原图](../gallery/papers/hpca-2025-vrpipe.md#f12)，区分设计假设和性能证据。

</details>

<a id="vr-pipe-f11"></a>
## 原图卡：VR-Pipe · 渲染 pass 数量敏感性

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六个场景随多 pass 渲染次数变化的加速比](../experimental/assets/hpca-2025-vrpipe-F11.png)](../experimental/assets/hpca-2025-vrpipe-F11.png)

**F11，物理 p7，arXiv:2502.17078v1，固定样本，独立预印本数据图轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2025-vrpipe.md#vr-pipe-f11) · [原文](https://arxiv.org/pdf/2502.17078v1#page=7)。

**先看图：** 更多 pass 是否单调提高性能？

<details><summary>核对答案与选图建议</summary>

F11 纵轴为相对于单 pass 原始 OpenGL 方案的 speedup，范围 0.7–1.2，不从零开始。§IV-B 两个相反因素为提前终止减少片段、额外 draw call 增加开销。Train/Truck 有较宽峰值，其他场景后期可低于 1。曲线反映这六场景的软件 multi-pass 方案，不等于硬件方案的加速。

**数据 → 画法：** 有序参数扫描用折线并明确 1 倍基线，保留每个场景，不用单一均值掩盖非单调趋势。 对照同源 [F12 微架构原图](../gallery/papers/hpca-2025-vrpipe.md#f12)，区分设计假设和性能证据。

</details>

<a id="vr-pipe-f16"></a>
## 原图卡：VR-Pipe · 两项硬件扩展独立与联合消融

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![各场景 Baseline QM HET HET+QM 加速比及几何均值](../experimental/assets/hpca-2025-vrpipe-F16.png)](../experimental/assets/hpca-2025-vrpipe-F16.png)

**F16，物理 p10，arXiv:2502.17078v1，固定样本，同源预印本实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2025-vrpipe.md#vr-pipe-f16) · [原文](https://arxiv.org/pdf/2502.17078v1#page=10)。

**先看图：** HET+QM 的加速能否用 HET 和 QM 的单独加速相乘来预测？

<details><summary>核对答案与选图建议</summary>

§VI-B 在基线 GPU 模拟配置上比较四个变体：QM 卸载部分混合，HET 在着色前丢弃片段。文中报告 HET 平均1.80倍、联合2.07倍，QM最高1.49倍；末组标 Geomean，四个变体各自相对相同 baseline 测得的模拟渲染性能，不必满足乘法独立性。F17 的端到端比值不是同一测量范围。

**数据 → 画法：** 两个组件可用四变体并列柱进行消融，明确共同基线与几何均值，避免暗示组件收益可加或可乘。 对读同源 [F12 整体微架构](../gallery/papers/hpca-2025-vrpipe.md#f12)、[F13 提前终止](../gallery/papers/hpca-2025-vrpipe.md#f13) 与 [F14 合并](../gallery/papers/hpca-2025-vrpipe.md#f14)。

</details>

<a id="vr-pipe-f17"></a>
## 原图卡：VR-Pipe · 端到端加速与 FPS 双轴

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![软件和硬件路径端到端归一化时间收益及帧率双轴图](../experimental/assets/hpca-2025-vrpipe-F17.png)](../experimental/assets/hpca-2025-vrpipe-F17.png)

**F17，物理 p10，arXiv:2502.17078v1，固定样本，同源预印本实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2025-vrpipe.md#vr-pipe-f17) · [原文](https://arxiv.org/pdf/2502.17078v1#page=10)。

**先看图：** 菱形标记和柱的高度能直接比较吗？端到端值是整套硬件实测吗？

<details><summary>核对答案与选图建议</summary>

§VI-B 给出包含预处理和排序的估计：VR-Pipe 对 CUDA、OpenGL 的平均加速分别2.05倍和1.60倍，图中柱读左轴 speedup（SW-based 为1），菱形读右轴 FPS。脚注6说明预处理与排序使用 AGX Orin 执行时间，排序模拟相关性受 Emerald 限制；不是新芯片整套实测，也不要与 F16 的基线直接混分母。

**数据 → 画法：** 归一化收益与绝对服务能力可放同图双轴，采用不同符号并清楚声明真实测量/仿真混合估计。 对读同源 [F12 整体微架构](../gallery/papers/hpca-2025-vrpipe.md#f12)、[F13 提前终止](../gallery/papers/hpca-2025-vrpipe.md#f13) 与 [F14 合并](../gallery/papers/hpca-2025-vrpipe.md#f14)。

</details>

<a id="vr-pipe-parallel-gpu-clock"></a>
**跨论文练习（[Parallel GPU F5](experimental-tradeoffs.md#parallel-gpu-f5) ↔ [VR-Pipe F16](#vr-pipe-f16) ↔ [F17](#vr-pipe-f17)）：** 两张图纵轴都写 Speedup。Parallel GPU 的 5.83×（16 线程）与 VR-Pipe 的 2.07×（Geomean），分别是谁变快？F17 为什么不能直接用 F16 换算？

<details><summary>展开：先写评价对象、时钟、测量区间、基线</summary>

- Parallel GPU §4.2（[arXiv:2502.14691v1，物理 p4–5](https://arxiv.org/pdf/2502.14691v1#page=4)）：改变执行仿真的**宿主**线程数量；同一 workload 的单线程模拟器执行时间除以多线程模拟执行时间。目标 GPU 参数对应 RTX 3080 Ti，作者报告16宿主线程平均5.83倍；不意味着目标 GPU 真实应用加速。
- VR-Pipe §VI-A/B（[arXiv:2502.17078v1，物理 p9–10](https://arxiv.org/pdf/2502.17078v1#page=9)）：改变**目标** GPU 的硬件机制；Emerald 中从 draw call 开始到 raster operations 结束的模拟周期，分母为相应设计变体执行周期、参照为基线GPU。F16 的 HET+QM 几何均值2.07倍不是宿主仿真速度，也不是已流片硬件实测。
- F17 的端到端估计纳入预处理与排序。原文[物理 p10 脚注6](https://arxiv.org/pdf/2502.17078v1#page=10)明确用 AGX Orin 的两项 kernel 执行时间，因为排序 kernel 的模拟相关性受限；其余目标流水线结果来自模拟。左轴柱以 CUDA 路径为1（§VI-B 另报告 VR-Pipe 对 OpenGL 的1.60倍），右轴菱形为 FPS，不是仅将 F16 变换单位。

**画法建议：** 类似的 Speedup 轴应注明 host simulator speed-up、simulated draw-call speed-up 或 end-to-end estimate，并注明基准及测量/仿真阶段。两篇论文的加速数字不可相乘或用于排序其“模拟器性能”。

</details>

<a id="vr-pipe-f18"></a>
## 原图卡：VR-Pipe · 工作量减少比与消融归因

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六场景四变体的 ROP 混合片段数和 quad 数缩减比](../experimental/assets/hpca-2025-vrpipe-F18.png)](../experimental/assets/hpca-2025-vrpipe-F18.png)

**F18，物理 p10，arXiv:2502.17078v1，固定样本，同源预印本实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2025-vrpipe.md#vr-pipe-f18) · [原文](https://arxiv.org/pdf/2502.17078v1#page=10)。

**先看图：** 两类柱都大于1，是否意味着省掉相同数量的工作？

<details><summary>核对答案与选图建议</summary>

§VI-C：HET 平均减少 fragments 2.52倍、quads 1.90倍，QM 在 HET 上再减少1.30和1.32倍；完整 quad 仅在所有片段终止后才能排除。图中每类数量各自以基线变体为参照，不是速度比也不是减少百分比。对同一类型，若基线/当前=2，当前数量为基线一半；两个数量层次不能相加。

**数据 → 画法：** 层级减少量如 packet/message、fragment/quad 使用相邻柱和同一倍率定义，不能把互相包含的量堆叠。 对读同源 [F12 整体微架构](../gallery/papers/hpca-2025-vrpipe.md#f12)、[F13 提前终止](../gallery/papers/hpca-2025-vrpipe.md#f13) 与 [F14 合并](../gallery/papers/hpca-2025-vrpipe.md#f14)。

</details>

<a id="vr-pipe-f19"></a>
## 原图卡：VR-Pipe · 原型近似的能效估计

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六场景相对基线能效与几何均值](../experimental/assets/hpca-2025-vrpipe-F19.png)](../experimental/assets/hpca-2025-vrpipe-F19.png)

**F19，物理 p11，arXiv:2502.17078v1，固定样本，同源预印本实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2025-vrpipe.md#vr-pipe-f19) · [原文](https://arxiv.org/pdf/2502.17078v1#page=11)。

**先看图：** 这是 VR-Pipe 芯片流片功耗或仿真能耗吗？

<details><summary>核对答案与选图建议</summary>

§VI-D 在 AGX Orin 上模拟 HET 和 QM 的工作量效果：预先计数并使用 stencil buffer，手动加入 warp shuffling/blending/discard，QM 使用模拟器给出的减少比。文中报告平均1.65倍、最高2.15倍能效；是基于现有平台模拟拟议机制效果的估计，不是拟议芯片实测，也不是单纯功率比。原图纵轴未列具体能效单位或充分展开计算口径。

**数据 → 画法：** 用基线归一化柱比较能效，也要写清工作量、测量窗口及原型近似，不能用能效标签代替能耗或功率定义。 对读同源 [F12 整体微架构](../gallery/papers/hpca-2025-vrpipe.md#f12)、[F13 提前终止](../gallery/papers/hpca-2025-vrpipe.md#f13) 与 [F14 合并](../gallery/papers/hpca-2025-vrpipe.md#f14)。

</details>

<a id="vr-pipe-f20"></a>
## 原图卡：VR-Pipe · 微基准的容量推断、格式吞吐与粒度

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三种微基准：矩形缓存容纳量散点、格式吞吐柱、quad 密度归一化时间](../experimental/assets/hpca-2025-vrpipe-F20.png)](../experimental/assets/hpca-2025-vrpipe-F20.png)

**F20，物理 p11，arXiv:2502.17078v1，固定样本，同源预印本实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2025-vrpipe.md#vr-pipe-f20) · [原文](https://arxiv.org/pdf/2502.17078v1#page=11)。

**先看图：** (a) 16KB 虚线是已知规格、测量上限还是推断容量？(b)(c)能直接相乘吗？

<details><summary>核对答案与选图建议</summary>

§VII-A 使用 OpenGL microbenchmarks 与 Nsight Graphics，限制单 GPC；(a) 随机位置试验产生散点，未观察到容纳量超过16KB，因此推断 CROP cache 可能为16KB，不是独立厂商规格；(b) RGBA8、RGBA16F 分别约16、8 pixels/cycle，格式位数不同；(c) 部分 quad 片段丢弃下的归一化时间支持 quad 粒度解释。三面板分母不同，散点不是置信区间，曲线关联也不是三项可相乘的性能模型。

**数据 → 画法：** 微基准拆成容量、吞吐、访问粒度三个面板，共同服务模型参数辨识；在图例标推断阈值，保留重复试验散点。 对读同源 [F12 整体微架构](../gallery/papers/hpca-2025-vrpipe.md#f12)、[F13 提前终止](../gallery/papers/hpca-2025-vrpipe.md#f13) 与 [F14 合并](../gallery/papers/hpca-2025-vrpipe.md#f14)。

</details>

<a id="vr-pipe-f21"></a>
## 原图卡：VR-Pipe · 多场景视点扫描与不同轴范围

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六个场景在数据集各视点的提前终止比](../experimental/assets/hpca-2025-vrpipe-F21.png)](../experimental/assets/hpca-2025-vrpipe-F21.png)

**F21，物理 p12，arXiv:2502.17078v1，固定样本，同源预印本实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2025-vrpipe.md#vr-pipe-f21) · [原文](https://arxiv.org/pdf/2502.17078v1#page=12)。

**先看图：** Train 的曲线比 Bonsai 高，是否意味着所有帧耗时也更高？

<details><summary>核对答案与选图建议</summary>

§VII-B 对所给视点扫描，early termination ratio 是无提前终止处理的片段数与有提前终止处理片段数之比。不同场景采样点数及纵轴范围不同，横轴是场景视点序号的可见索引而非时间或帧率；作者报告各场景平均比值>1.5，Train 可近4.4倍，说明工作量减少潜力，不是实测加速曲线。

**数据 → 画法：** 多场景重复扫描可用 small multiples；共同分母应明确，轴范围不同需读刻度而非直接比像素高度。 对读同源 [F12 整体微架构](../gallery/papers/hpca-2025-vrpipe.md#f12)、[F13 提前终止](../gallery/papers/hpca-2025-vrpipe.md#f13) 与 [F14 合并](../gallery/papers/hpca-2025-vrpipe.md#f14)。

</details>

<a id="vr-pipe-f22"></a>
## 原图卡：VR-Pipe · 专用加速器对比的反向比值

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![各场景相对专用 GSCore 加速器的 slowdown](../experimental/assets/hpca-2025-vrpipe-F22.png)](../experimental/assets/hpca-2025-vrpipe-F22.png)

**F22，物理 p12，arXiv:2502.17078v1，固定样本，同源预印本实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2025-vrpipe.md#vr-pipe-f22) · [原文](https://arxiv.org/pdf/2502.17078v1#page=12)。

**先看图：** 柱子约2， 代表 VR-Pipe 比 GSCore 快两倍还是慢两倍？

<details><summary>核对答案与选图建议</summary>

§VII-C 图纵轴为 slowdown；文中明确 GSCore 更快，而 VR-Pipe 支持现有标准图形 API 及传统 rasterization。约2的柱表示相对 GSCore 速度劣势，而不是加速；图未同时量化通用性、等面积或等功耗条件，不能仅凭柱判定哪一种硬件普遍更好。

**数据 → 画法：** 比较更专用与更通用设计时，如采用 slowdown 需注明越低越好，并解释功能范围差异，避免偷换性能指标。 对读同源 [F12 整体微架构](../gallery/papers/hpca-2025-vrpipe.md#f12)、[F13 提前终止](../gallery/papers/hpca-2025-vrpipe.md#f13) 与 [F14 合并](../gallery/papers/hpca-2025-vrpipe.md#f14)。

</details>

<a id="vr-pipe-f23"></a>
## 原图卡：VR-Pipe · 大场景资源压力与扩展收益

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Building Rubble 的四单元利用率及速度比](../experimental/assets/hpca-2025-vrpipe-F23.png)](../experimental/assets/hpca-2025-vrpipe-F23.png)

**F23，物理 p12，arXiv:2502.17078v1，固定样本，同源预印本实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2025-vrpipe.md#vr-pipe-f23) · [原文](https://arxiv.org/pdf/2502.17078v1#page=12)。

**先看图：** 为何右图柱从1开始？两个大场景能证明任意场景可扩展吗？

<details><summary>核对答案与选图建议</summary>

§VII-C：Building 9.06M、Rubble 5.21M Gaussians，左图资源利用率显示 ROP 压力仍较突出，右图 VR-Pipe 加速量程从1.0起。正文限定几何数据能够放入 GPU 内存；仅两个大场景，不能推定超出内存时泛化，也不是往固定负载连续增加硬件资源的强/弱扩展试验。

**数据 → 画法：** 跨规模场景的挑战与收益并排图要标各场景规模和保持条件；右轴截断时明确1倍基线，不能通过柱像素高度比绝对速度比。 对读同源 [F12 整体微架构](../gallery/papers/hpca-2025-vrpipe.md#f12)、[F13 提前终止](../gallery/papers/hpca-2025-vrpipe.md#f13) 与 [F14 合并](../gallery/papers/hpca-2025-vrpipe.md#f14)。

</details>

<a id="xtask-f1"></a>
## 原图卡：XTask · OpenMP 实现的对数绝对执行时间

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![九个 BOTS 工作负载的 GOMP LOMP XLOMP 绝对秒数](../experimental/assets/ipdps2025-xtask-F1.png)](../experimental/assets/ipdps2025-xtask-F1.png)

**F1，物理 p2，arXiv:2502.05293v2，固定样本，独立预印本实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2025-xtask.md#xtask-f1) · [原文](https://arxiv.org/pdf/2502.05293v2#page=2)。

**先看图：** FIB 的 GOMP 柱很高，这是否意味着 GOMP 在所有应用中都慢同样倍数？

<details><summary>核对答案与选图建议</summary>

§II 以192线程运行九个 BOTS workload。FIB GOMP 标9670s，LOMP 10s、XLOMP 2s；SORT 则分别标202、66、62s，差距明显不同。纵轴为对数秒，越低越好；同图标注数值有四舍五入。当前图比较运行时实现，不是相同任务数的每任务延迟，也不是所有场景的平均 speedup。

**数据 → 画法：** 跨数量级绝对时间用 log y 并标出真实单位和线程数，结合各 workload 不要只挑最大差距。 对读 [同源 F2 队列组织原图](../gallery/papers/ipdps2025-xtask.md#f2)，区分软件任务队列和实机计时。

</details>

<a id="xtask-f3"></a>
## 原图卡：XTask · 每线程状态时间与任务计数对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Fib Sort 每个线程的堆叠状态时长和生成、执行任务计数](../experimental/assets/ipdps2025-xtask-F3.png)](../experimental/assets/ipdps2025-xtask-F3.png)

**F3，物理 p5，arXiv:2502.05293v2，固定样本，独立预印本实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2025-xtask.md#xtask-f3) · [原文](https://arxiv.org/pdf/2502.05293v2#page=5)。

**先看图：** 左图标时间，彩色块真的代表按时间先后执行吗？右图红线又表示什么？

<details><summary>核对答案与选图建议</summary>

§IV-A 说明左侧每个横条汇总192线程之一在 TASK、GOMP_TASK（创建）、TASKWAIT、BARRIER、STALL 的状态累积时长，颜色从左向右排布并非逐事件 trace；右侧蓝/绿分别是生成/执行任务数量，标 Max/Min。Fib 任务数约867M、Sort约13.7M，不同分母；正文导入 XGOMPTB，F3 图注明确 XGOMP，此处保留版本表述差异。对同一状态和同一任务量解释负载不均，不把计数差直接等同耗时差。

**数据 → 画法：** 想对照时间构成与工作量分布时可对齐线程顺序并列两组横条，明确累计统计还是实际事件时序，避免用“Timeline”误导。 对读 [同源 F2 队列组织原图](../gallery/papers/ipdps2025-xtask.md#f2)，区分软件任务队列和实机计时。

</details>

<a id="xtask-f4"></a>
## 原图卡：XTask · 五个运行时与两个新增变体的绝对时间

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BOTS 九负载五种 OpenMP 实现执行时间](../experimental/assets/ipdps2025-xtask-F4.png)](../experimental/assets/ipdps2025-xtask-F4.png)

**F4，物理 p7，arXiv:2502.05293v2，固定样本，独立预印本实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2025-xtask.md#xtask-f4) · [原文](https://arxiv.org/pdf/2502.05293v2#page=7)。

**先看图：** 为什么看 F4 的短柱时仍要同时保留 F1 的原基线？

<details><summary>核对答案与选图建议</summary>

§VI-A 明确每柱是5次192线程运行的平均，按任务大小从小到大排列负载。图中包含 GOMP、XGOMP（改队列）、XGOMPTB（加分布式 tree barrier）、LOMP、XLOMP 五种实现。F1 和 F4 的原基线显示相近/相同标签，但仅由显示舍入值不能证明两图取自同一次运行。F4 的绝对秒分母可用于对照 F5 的 speedup，不把 XLOMP 当成在 XGOMP 上进一步搭建的新变体。

**数据 → 画法：** 消融与外部基线可放同一分组图；如果复用前图的原基线，保留 workload 顺序、图例与计量单位。 对读 [同源 F2 队列组织原图](../gallery/papers/ipdps2025-xtask.md#f2)，区分软件任务队列和实机计时。

</details>

<a id="xtask-f5"></a>
## 原图卡：XTask · 大数量级基线加速与配对消融

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![XGOMP 及 XGOMPTB 相对 GOMP 的加速倍数](../experimental/assets/ipdps2025-xtask-F5.png)](../experimental/assets/ipdps2025-xtask-F5.png)

**F5，物理 p8，arXiv:2502.05293v2，固定样本，独立预印本实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2025-xtask.md#xtask-f5) · [原文](https://arxiv.org/pdf/2502.05293v2#page=8)。

**先看图：** 1522.8× 是相对于 XGOMP 还是 GOMP？从柱高怎样读出 barrier 的边际收益？

<details><summary>核对答案与选图建议</summary>

§VI-A 和图注明确两柱共同参照 GOMP（192线程），报告 XGOMP 最大96.5倍、XGOMPTB 最大1522.8倍。对同一 workload 若要估计加入 barrier 的进一步收益，应对两条共同基线加速比取商，而不是作差，也不是将两值再相乘。对数纵轴下较短柱仍可能超过1；不能把峰值当成所有 workload 的加速。

**数据 → 画法：** 基线一致的消融 speedup 可使用对数柱与数值标签；明确共同分母和增量收益的计算方法。 对读 [同源 F2 队列组织原图](../gallery/papers/ipdps2025-xtask.md#f2)，区分软件任务队列和实机计时。

</details>

<a id="xtask-f6"></a>
## 原图卡：XTask · 多负载跨 socket 线程扩展

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![九个工作负载随24、64、96、128、192线程的绝对时间扫描](../experimental/assets/ipdps2025-xtask-F6.png)](../experimental/assets/ipdps2025-xtask-F6.png)

**F6，物理 p9，arXiv:2502.05293v2，固定样本，独立预印本实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2025-xtask.md#xtask-f6) · [原文](https://arxiv.org/pdf/2502.05293v2#page=9)。

**先看图：** 线程越多，绝对时间是否必然下降？上行与下行各小图可按像素高度直接比较吗？

<details><summary>核对答案与选图建议</summary>

§VI-A 由24线程（一 socket）扩展至192线程（八 socket），比较 GOMP、XGOMP、XGOMPTB，纵轴是对数绝对秒。多数负载改进后比 GOMP 快，但同一实现线程扩展仍可能停滞或变慢。作者将非线性扩展与 work inflation、数据/任务迁移和远端访问等联系，图本身不是因果隔离实验。F4 为192线程横向比较，F6 在各负载内改变线程数和 socket 范围。

**数据 → 画法：** 固定 workload 的资源扫描可用一致纵轴的小倍数折线；保留绝对耗时，不能只对所有 workload 求均值掩盖非单调。 对读 [同源 F2 队列组织原图](../gallery/papers/ipdps2025-xtask.md#f2)，区分软件任务队列和实机计时。

</details>

<a id="xtask-f7"></a>
## 原图卡：XTask · 调参后最优平均值比较与误差棒

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![静态调度与两种动态负载均衡策略各 workload 最优配置执行时间](../experimental/assets/ipdps2025-xtask-F7.png)](../experimental/assets/ipdps2025-xtask-F7.png)

**F7，物理 p9，arXiv:2502.05293v2，固定样本，独立预印本实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2025-xtask.md#xtask-f7) · [原文](https://arxiv.org/pdf/2502.05293v2#page=9)。

**先看图：** BEST 是预先固定的一套参数，还是每个应用分别扫描后挑出的结果？

<details><summary>核对答案与选图建议</summary>

§VI-B 控制四个参数，在192线程八 NUMA zone 上每个配置运行10次，选各应用各策略最优平均，与 XGOMPTB 静态负载均衡比较（Table I 给配置）。F7 显示最优结果而非同一默认配置；Fib 的 NA-RP 11.6s 相较静态8.56s 更慢，NA-WS 8.45s 接近基线，作者称除 Fib 外普遍受益。NQueens 有较明显误差棒，正文未给清楚统一的统计区间口径，因此不自行称其为某种 CI。

**数据 → 画法：** 最优调参比较必须公开搜索空间、每工作负载参数与重复次数，保留异常；误差棒类型不明则明确未标注。 对读 [同源 F2 队列组织原图](../gallery/papers/ipdps2025-xtask.md#f2)，区分软件任务队列和实机计时。

</details>

<a id="xtask-f8"></a>
## 原图卡：XTask · 批大小对实机吞吐的非单调影响

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![192核上 PoSp 吞吐随 batch size 改变，GOMP 与 XGOMPTB 两条实现](../experimental/assets/ipdps2025-xtask-F8.png)](../experimental/assets/ipdps2025-xtask-F8.png)

**F8，物理 p11，arXiv:2502.05293v2，固定样本，同源预印本实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2025-xtask.md#xtask-f8) · [原文](https://arxiv.org/pdf/2502.05293v2#page=11)。

**先看图：** 7.8与0.04给出的195×和217与164的约1.32×是在相同条件下的比较吗？

<details><summary>核对答案与选图建议</summary>

§VII：batch=1 时 XGOMPTB 7.8 MH/s、GOMP 0.04 MH/s，同批大小约195倍；各自最高值分别在1024与8192，217与164 MH/s 比较约32%改善，是分别调优后的峰值比较，不是相同 batch 的速度比。大 batch 后出现下降，作者指出负载不均；MH/s 是哈希吞吐，在 batch=1 时才可按每任务一个 hash 理解为任务/秒。横轴采样点按类别等距摆放而非线性批大小间隔。

**数据 → 画法：** 调优参数扫描须区分相同参数条件、各自最佳配置；数据成倍变化时说明横轴采样与每任务操作数。 对读同源 [F2 队列组织原图](../gallery/papers/ipdps2025-xtask.md#f2)，区分队列机制与计时/吞吐证据。

</details>

<a id="xtask-f9"></a>
## 原图卡：XTask · 任务规模与综合 steal size 的三维响应面

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![NA-RP redirect-push 在双对数参数平面上的三角化性能响应面](../experimental/assets/ipdps2025-xtask-F9.png)](../experimental/assets/ipdps2025-xtask-F9.png)

**F9，物理 p11，arXiv:2502.05293v2，固定样本，同源预印本实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2025-xtask.md#xtask-f9) · [原文](https://arxiv.org/pdf/2502.05293v2#page=11)。

**先看图：** 图中 Steal Size 是一个简单的“本次偷取多少个任务”的计数吗？

<details><summary>核对答案与选图建议</summary>

§VIII Eq.(1) 定义综合尺度 Ssteal=Nsteal×Nvictim/log10(Tinterval)，横轴两变量均按 log 尺度显示；Task Size 是每 task 的 rdtscp cycles，Z轴为相对于静态负载均衡 XGOMPTB 的 performance improvement。作者观察 NA-RP 对 <10² cycles 小任务反而不利，>10⁴ cycles 的大任务与较大 steal size 才通常呈收益。三角响应面是离散实验点的表面组织，不保证每个连续表面位置均有实测值；1为性能不变而非0。

**数据 → 画法：** 两因素交互可用响应面或热图，明确综合参数公式、log尺度、基线等值线与离散/插值边界。 对读同源 [F2 队列组织原图](../gallery/papers/ipdps2025-xtask.md#f2)，区分队列机制与计时/吞吐证据。

</details>

<a id="xtask-f10"></a>
## 原图卡：XTask · NA-WS 响应面与 NA-RP 的颜色范围差异

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![NA-WS 工作窃取策略的 task size × steal size 三维响应面](../experimental/assets/ipdps2025-xtask-F10.png)](../experimental/assets/ipdps2025-xtask-F10.png)

**F10，物理 p11，arXiv:2502.05293v2，固定样本，同源预印本实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2025-xtask.md#xtask-f10) · [原文](https://arxiv.org/pdf/2502.05293v2#page=11)。

**先看图：** F9和F10同样用黄绿色，黄色是否对应相同改善倍数？

<details><summary>核对答案与选图建议</summary>

§VIII：正文称 NA-WS，F10 图注写 A-WS，保留此差异；同 F9 两个轴是 task size (rdtscp cycles) 与综合 Ssteal，改善以 XGOMPTB 为分母。作者观察小任务(<10³ cycles)大 steal size 可能退化，其他组合较不敏感。F9 Z轴刻度到4而 F10 刻度约到1.5，色条刻度也不同；同颜色不等于同倍数，不能靠跨图曲面像素高度选策略。

**数据 → 画法：** 比较不同策略的响应面宜统一颜色尺度及 z 轴，并展示1倍等值面；若缩放不同，则保留各图清晰的色标，先对数值再对外观。 对读同源 [F2 队列组织原图](../gallery/papers/ipdps2025-xtask.md#f2)，区分队列机制与计时/吞吐证据。

</details>

<a id="xtask-f11"></a>
## 原图卡：XTask · 参数指南与最优扫参结果的独立比较

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![九负载按 Table IV 指南运行的静态 NA-RP NA-WS 绝对时间](../experimental/assets/ipdps2025-xtask-F11.png)](../experimental/assets/ipdps2025-xtask-F11.png)

**F11，物理 p12，arXiv:2502.05293v2，固定样本，同源预印本实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2025-xtask.md#xtask-f11) · [原文](https://arxiv.org/pdf/2502.05293v2#page=12)。

**先看图：** 可以把 F11 和 F7 的柱差直接解释为 Table IV 指南的性能损失吗？

<details><summary>核对答案与选图建议</summary>

§VIII 按 Table IV 指南设置参数，F11 实际显示9个 workload（正文说五个应用，保留原文与图面差异）。输入参数与 §VI-B 扫参不同：例如 Fib 42 对40、FFT 536M 对268M、Sort 1B 对268M、UTS small 对tiny。故两图不是同规模同参照的可控制差值。F11 内部静态与两 DLB 可按同 workload 比较绝对秒数；Fib 的 NA-RP 更慢。图中误差棒的具体统计定义不自作推断。

**数据 → 画法：** 区分每负载最优搜索结果与按通用指南的独立应用验证，明确工作负载输入大小，不能把不同规模的绝对时间作差。 对读同源 [F2 队列组织原图](../gallery/papers/ipdps2025-xtask.md#f2)，区分队列机制与计时/吞吐证据。

</details>

<a id="chipsim-f6"></a>
## 原图卡：CHIPSIM · 评估模型误差随每实例推理次数变化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两个基线对照图，四种 CNN 的端到端延迟差异与每实例推理次数](../experimental/assets/arxiv-2025-chipsim-F6.png)](../experimental/assets/arxiv-2025-chipsim-F6.png)

**F6，物理 p7，arXiv:2510.25958v1，样本外芯粒系统联合仿真。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-chipsim.md#chipsim-f6) · [原文](https://arxiv.org/pdf/2510.25958v1#page=7)。

**先看图：** 横轴是同时运行的模型数吗？纵轴340% 是仿真对实测的误差吗？

<details><summary>核对答案与选图建议</summary>

§V-B：两图基线分别为 Comm. Only（仅网络）、Comm. + Compute（计算与通信分离、单模型仿真），数据对照为 CHIPSIM 联合仿真，同质100芯粒 mesh 设置。横轴每 DNN 模型实例完成的推理次数，1次近似无 pipeline，增加推理次数增加利用率和重叠。本文强调相对基线延迟的差异（Table V 同类统计明确以基线为参照），F6 未单独写百分比公式；340% 不是硬件实测 MAPE，也不能解释为“准确率提升340%”。 直接用 [F7（同为10次推理）](#chipsim-f7) 作反查：AlexNet 柱顶约710µs（联合）和240µs（Comm. Only），差值/基线约196%，差值/联合约66%；但 F6 左图同名 AlexNet 在10次处约258%，并不匹配196%。原文未交代足以复原两图聚合换算的细节；不要据此认定F6使用某个分母或两图完全相同的观测。

**数据 → 画法：** 比较不同抽象级的结果宜分面、保持同一 workload 与基线定义；误差百分比应明确参照及分母，区分模型相互差异与硬件误差。 对读同源 [F1 目标芯粒硬件](../gallery/papers/arxiv-2025-chipsim.md#f1)、[F3 联合仿真器](../gallery/papers/arxiv-2025-chipsim.md#f3)、[F4 全局时间协调](../gallery/papers/arxiv-2025-chipsim.md#f4)。

</details>

<a id="chipsim-f7"></a>
## 原图卡：CHIPSIM · 绝对延迟按计算与通信分解

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![每模型10次推理时三种建模方法的平均模型延迟堆叠柱](../experimental/assets/arxiv-2025-chipsim-F7.png)](../experimental/assets/arxiv-2025-chipsim-F7.png)

**F7，物理 p8，arXiv:2510.25958v1，样本外芯粒系统联合仿真。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-chipsim.md#chipsim-f7) · [原文](https://arxiv.org/pdf/2510.25958v1#page=8)。

**先看图：** 白色柱不是只有计算，为什么 Comm. Only 蓝色柱没有斜线？

<details><summary>核对答案与选图建议</summary>

§V-B：三种颜色/填充区分 cocimulation、仅网络、分离 compute+comm 三种模拟；斜线表示 compute，实心表示 communication，Comm. Only 不计算 compute 时间。每模型10次推理，纵轴微秒、平均模型延迟。该快速 IMC 芯粒设置通信占主导，联合仿真显示网络争用；不是一条链上所有工作负载的真实临界路径或芯片实测。对照 F6 的百分比要注意基线及统计范围。

**数据 → 画法：** 组成比较可用不同颜色编码方法、纹理编码组件，共同的计量单位，明确缺失阶段不是零耗时。 对读同源 [F1 目标芯粒硬件](../gallery/papers/arxiv-2025-chipsim.md#f1)、[F3 联合仿真器](../gallery/papers/arxiv-2025-chipsim.md#f3)、[F4 全局时间协调](../gallery/papers/arxiv-2025-chipsim.md#f4)。

</details>

<a id="chipsim-f8"></a>
## 原图卡：CHIPSIM · 选定芯粒与全系统瞬态功率

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三个芯粒的功率时间序列以及全系统功率](../experimental/assets/arxiv-2025-chipsim-F8.png)](../experimental/assets/arxiv-2025-chipsim-F8.png)

**F8，物理 p9，arXiv:2510.25958v1，样本外芯粒系统联合仿真。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-chipsim.md#chipsim-f8) · [原文](https://arxiv.org/pdf/2510.25958v1#page=9)。

**先看图：** 下图全系统功率是否等于上面三条曲线的和？图中尖峰是实机采样吗？

<details><summary>核对答案与选图建议</summary>

§V-D：每次仿真生成各芯粒功率序列，作者展示3个代表性芯粒1/10/51及整个系统；全系统包含其余芯粒及系统功率口径，不能把三个展示序列相加当成下图；上下纵轴尺度不同（W），横轴为目标模拟时间（µs），实现记录粒度1µs。此图为模拟功率而非真实探头采样，也不是模拟器宿主功耗。

**数据 → 画法：** 时间序列分面明确局部和整体、共同时间轴及分辨率；不同 y 轴须单独读数，报告仿真/测量来源。 对读同源 [F1 目标芯粒硬件](../gallery/papers/arxiv-2025-chipsim.md#f1)、[F3 联合仿真器](../gallery/papers/arxiv-2025-chipsim.md#f3)、[F4 全局时间协调](../gallery/papers/arxiv-2025-chipsim.md#f4)。

</details>

<a id="chipsim-f9"></a>
## 原图卡：CHIPSIM · 模拟结束时的空间热分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![芯粒排列的二维温度热图（坐标毫米）](../experimental/assets/arxiv-2025-chipsim-F9.png)](../experimental/assets/arxiv-2025-chipsim-F9.png)

**F9，物理 p9，arXiv:2510.25958v1，样本外芯粒系统联合仿真。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-chipsim.md#chipsim-f9) · [原文](https://arxiv.org/pdf/2510.25958v1#page=9)。

**先看图：** 红色位置是全程温度最高的位置，还是某一时刻？

<details><summary>核对答案与选图建议</summary>

§V-D 与图注：F9 是仿真结束时的热图，使用 F8 类型的时序功率输入热模型；x/y 是物理毫米坐标，颜色为摄氏温度。非温度实测或全时间峰值地图；热点位置不直接等于单芯粒峰值功率最高者，热扩散、时序与边界条件均相关。

**数据 → 画法：** 空间物理量图须保留长度单位、温度色标、时间截面及仿真来源；若需要最大温度另画全程峰值或时间曲线。 对读同源 [F1 目标芯粒硬件](../gallery/papers/arxiv-2025-chipsim.md#f1)、[F3 联合仿真器](../gallery/papers/arxiv-2025-chipsim.md#f3)、[F4 全局时间协调](../gallery/papers/arxiv-2025-chipsim.md#f4)。

</details>

**跨论文对读（只链接原文）：** 温度末帧与平均误差都很小，能证明短暂超温被检测出来吗？

<details><summary>核对热模型自己的验证</summary>

[CHIPSIM F5/§IV-C p6](https://arxiv.org/pdf/2510.25958v1#page=6) 明确把每个芯粒的时序功率送入其引用的 MFIT 热模型（活跃层每芯粒2×2格）。F9 末帧只能定位结束时的热点。看 [MFIT v1 F10(b), p11](https://arxiv.org/pdf/2410.09188v1#page=11)：36芯粒/WL1 的代表芯粒温度历史与 FEM 参考对照，早期峰值超过120°C，结束低于40°C；末帧会漏掉这一历史。另一个工作负载 [Table VII, p12](https://arxiv.org/pdf/2410.09188v1#page=12) 的36芯粒/WL3 中，RC和DSS均只有1.28°C MAE，却仅检测到77.2%的 FEM 超85°C时间步。分母是参考中超阈值的时间步，模型在阈值1°C内保守报警（[§V-D p10](https://arxiv.org/pdf/2410.09188v1#page=10)）；这不是所有采样点准确率，也不衡量误报。F10是WL1，不是WL3曲线；这些结果不验证CHIPSIM 100芯粒案例的功率输入、短时事件或真实温度。

**画法建议：** 若声称能检测短暂超温，需展示同位置、同时间轴的温度与参考、阈值线，并给参考超温时间步/漏报数；声称告警准确性还需给误报数。MFIT仅原文链接，不新增原图或运行模型。

</details>

<a id="chipsim-f10"></a>
## 原图卡：CHIPSIM · 单实例 ViT-B 的两种模型差异

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ViT-B/16 每实例推理次数与两种基线百分比差异](../experimental/assets/arxiv-2025-chipsim-F10.png)](../experimental/assets/arxiv-2025-chipsim-F10.png)

**F10，物理 p9，arXiv:2510.25958v1，样本外芯粒系统联合仿真。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-chipsim.md#chipsim-f10) · [原文](https://arxiv.org/pdf/2510.25958v1#page=9)。

**先看图：** 为何 F10 的最大差异远低于 F6 的数百个百分点？是否说明 ViT 必然更易仿真？

<details><summary>核对答案与选图建议</summary>

§V-E：因权重内存占用只模拟一个 ViT-B/16 模型实例，输入仍 pipelined，无多个模型实例并发。模型权重初始加载一次，计算主要为 IMC；1次推理时未见差异，20次左右两种基线分别约25%、24%。作者将较小差别联系到仅单模型和计算占比等，不能用不同工作负载/内存/并发设置直接宣称某类模型普遍更准确。纵轴仍是与联合仿真结果的百分比差异而非实机 MAPE。

**数据 → 画法：** 同一任务以独立基线分面，跨任务比较误差时必须同时声明并发程度、硬件、模型与参照。 对读同源 [F1 目标芯粒硬件](../gallery/papers/arxiv-2025-chipsim.md#f1)、[F3 联合仿真器](../gallery/papers/arxiv-2025-chipsim.md#f3)、[F4 全局时间协调](../gallery/papers/arxiv-2025-chipsim.md#f4)。

</details>

<a id="chipsim-f11"></a>
## 原图卡：CHIPSIM · 实机带宽标定：单CCD与多CCD

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![AMD Threadripper PRO 7985WX 单CCD线程扫描和多CCD聚合读写带宽](../experimental/assets/arxiv-2025-chipsim-F11.png)](../experimental/assets/arxiv-2025-chipsim-F11.png)

**F11，物理 p10，arXiv:2510.25958v1，样本外芯粒系统联合仿真。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-chipsim.md#chipsim-f11) · [原文](https://arxiv.org/pdf/2510.25958v1#page=10)。

**先看图：** 上排增加线程，下排增加 CCD，它们可以视作同一横轴吗？这是仿真预测曲线还是实机输入？

<details><summary>核对答案与选图建议</summary>

§V-F：LIKWID 实机 load/store 排除计算，单 CCD 读/写饱和约49/27 GB/s；多 CCD 每个8线程开启，聚合读约270 GB/s、写约115 GB/s；单 CCD 的 GMI3 每方向峰值不同，多 CCD 受 IOD/DDR 共享瓶颈。F11 是用于配置 HeteroGarnet 实机带宽标定，不是与模型预测的独立对照；Table VII 才在相同宏内核场景报告模拟与实机延迟差异（四CCD平均2.51%），不代表所有真实 DNN 的误差。四面板 y 轴范围不同。

**数据 → 画法：** 微基准资源层级不同宜分面，不统一横轴语义；把标定输入和独立验证结果分别画出/列出。 对读同源 [F1 目标芯粒硬件](../gallery/papers/arxiv-2025-chipsim.md#f1)、[F3 联合仿真器](../gallery/papers/arxiv-2025-chipsim.md#f3)、[F4 全局时间协调](../gallery/papers/arxiv-2025-chipsim.md#f4)。

</details>

<a id="memory-integration-f2"></a>
## 原图卡：Memory Integration · 实机与三层仿真视角的带宽—延迟曲线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四个面板分别是实际 Intel Skylake、内存模拟器、CPU内存接口、应用视角](../experimental/assets/iiswc-2026-memory-integration-F2.png)](../experimental/assets/iiswc-2026-memory-integration-F2.png)

**F2，物理 p4，arXiv:2610.15873v1，样本外内存仿真集成与准确性研究。** [署名与 CC0 1.0](../experimental/credits-iiswc-2026-memory-integration.md#memory-integration-f2) · [原文](https://arxiv.org/pdf/2610.15873v1#page=4)。

**先看图：** 哪一个面板的延迟直接决定模拟应用性能？为什么内存模拟器统计在正常范围并不足以证明系统模拟可信？

<details><summary>核对答案与选图建议</summary>

§II-C/III：Mess 的 pointer-chase 测量应用 load-to-use，背景流量改变使用带宽及读写组成；(a)真实 Xeon Platinum8160 6×DDR4-2666，(b)Ramulator 内部 controller round-trip，(c)接口，(d)ZSim应用视角。空载分别约89、43、28、25ns，内部和 load-to-use 的观测边界不一样。接口/应用超过128GB/s理论上限，应用延迟几乎平坦，不能只凭(b)大致跟随趋势判定集成正确。颜色从50:50到100:0为读写比例，不是四种系统资源。

**数据 → 画法：** 多层诊断采用共享负载轴和读写色标的并列图，标每层测量起止点、硬件参考与物理上限；不把内部统计当最终应用性能。 对读同源 [F1 三层观察边界](../gallery/papers/iiswc-2026-memory-integration.md#f1) 和 [F6 异常模型](../gallery/papers/iiswc-2026-memory-integration.md#f6)、[F7 修正机制](../gallery/papers/iiswc-2026-memory-integration.md#f7)。

</details>

<a id="memory-integration-f3"></a>
## 原图卡：Memory Integration · 启用时钟比例后的残余误差

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![启用跨模拟器时钟比例后的接口与应用带宽—延迟曲线](../experimental/assets/iiswc-2026-memory-integration-F3.png)](../experimental/assets/iiswc-2026-memory-integration-F3.png)

**F3，物理 p4，arXiv:2610.15873v1，样本外内存仿真集成与准确性研究。** [署名与 CC0 1.0](../experimental/credits-iiswc-2026-memory-integration.md#memory-integration-f3) · [原文](https://arxiv.org/pdf/2610.15873v1#page=4)。

**先看图：** 带宽不再超过理论上限，能否宣布模拟已经校准？

<details><summary>核对答案与选图建议</summary>

§IV-A：原接口禁用了跨模拟器时钟比例，CPU 2.1GHz、DRAM 1.333GHz（周期比例约1.57）。启用比例后(F3)接口与应用不再出现之前的超大带宽，但接口空载约56ns，比 F2b 的43ns高；应用仍约27ns，说明时钟错误不是全部原因。因原 freqRatio 取整到2，内存节拍出现偏差。

**数据 → 画法：** 诊断过程按修正步骤保持同一坐标和负载构成，既展示消失的异常也保留尚未消失的异常；不以单一物理上限通过宣布正确。 对读同源 [F1 三层观察边界](../gallery/papers/iiswc-2026-memory-integration.md#f1) 和 [F6 异常模型](../gallery/papers/iiswc-2026-memory-integration.md#f6)、[F7 修正机制](../gallery/papers/iiswc-2026-memory-integration.md#f7)。

</details>

<a id="memory-integration-f4"></a>
## 原图卡：Memory Integration · 消除时钟取整误差后的残余解耦

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![更新时钟接口后的内存接口与应用视角曲线](../experimental/assets/iiswc-2026-memory-integration-F4.png)](../experimental/assets/iiswc-2026-memory-integration-F4.png)

**F4，物理 p4，arXiv:2610.15873v1，样本外内存仿真集成与准确性研究。** [署名与 CC0 1.0](../experimental/credits-iiswc-2026-memory-integration.md#memory-integration-f4) · [原文](https://arxiv.org/pdf/2610.15873v1#page=4)。

**先看图：** F4 中接口带宽与 F2b 相近，为什么应用延迟仍不能信？

<details><summary>核对答案与选图建议</summary>

§IV-A：更新显式追踪 CPU 与内存时间，分别按476ps和750ps的周期推进，不再将真实1.57比值取整成2。F4a 接口空载约44ns、最大带宽接近 Ramulator F2b；F4b 应用空载仍约25ns且相对平坦。此时接口时钟修复并未解决应用与详细内存模拟的模型不匹配，需看 F6/F7。

**数据 → 画法：** 画修正后对照时将仍不满足的条件写出来：接口正确与应用正确是两项不同判据。 对读同源 [F1 三层观察边界](../gallery/papers/iiswc-2026-memory-integration.md#f1) 和 [F6 异常模型](../gallery/papers/iiswc-2026-memory-integration.md#f6)、[F7 修正机制](../gallery/papers/iiswc-2026-memory-integration.md#f7)。

</details>

<a id="memory-integration-f8"></a>
## 原图卡：Memory Integration · 应用视角与接口视角重新耦合

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![修正模型不匹配后接口和应用曲线，标出24ns增量](../experimental/assets/iiswc-2026-memory-integration-F8.png)](../experimental/assets/iiswc-2026-memory-integration-F8.png)

**F8，物理 p7，arXiv:2610.15873v1，样本外内存仿真集成与准确性研究。** [署名与 CC0 1.0](../experimental/credits-iiswc-2026-memory-integration.md#memory-integration-f8) · [原文](https://arxiv.org/pdf/2610.15873v1#page=7)。

**先看图：** 红蓝曲线的24ns差距是误差还是预期额外路径？

<details><summary>核对答案与选图建议</summary>

§IV-B：作者修正 Bound/Weave 的依赖发射时序后，应用视角（红）开始跟随接口（蓝）；可见空载约67ns与43ns，相差24ns。图注解释增量来自模拟 core、cache hierarchy、NoC 的访问路径，不能认作纯DRAM模型误差；尚低于 F2a 实际空载89ns，因此“重新耦合”不等于所有硬件性能已验证。

**数据 → 画法：** 同一图重叠两层统计并明确观察边界的预期差值，区分模型之间的耦合验证与外部实机准确性验证。 对读同源 [F1 三层观察边界](../gallery/papers/iiswc-2026-memory-integration.md#f1) 和 [F6 异常模型](../gallery/papers/iiswc-2026-memory-integration.md#f6)、[F7 修正机制](../gallery/papers/iiswc-2026-memory-integration.md#f7)。

</details>

<a id="memory-integration-f9"></a>
## 原图卡：Memory Integration · 按模型组件逐步改善应用视角

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![地址映射、片上网络、预取器三阶段的应用带宽延迟趋势](../experimental/assets/iiswc-2026-memory-integration-F9.png)](../experimental/assets/iiswc-2026-memory-integration-F9.png)

**F9，物理 p8，arXiv:2610.15873v1，样本外内存仿真集成与准确性研究。** [署名与 CC0 1.0](../experimental/credits-iiswc-2026-memory-integration.md#memory-integration-f9) · [原文](https://arxiv.org/pdf/2610.15873v1#page=8)。

**先看图：** 三面板分别修正了什么？可以把图中10ns与37ns相加当每次访问的固定额外延迟吗？

<details><summary>核对答案与选图建议</summary>

§V：(a)纠正物理地址到内存层级映射，修复读写组合排序；(b)真实感更好的 NoC 将空载延迟从67提高到77ns，标10ns；(c)加入L1/L2预取器提高饱和时最大延迟，标最高约37ns。最后一项是饱和区域最大变化，不能与空载增量相加成所有 traffic 的固定延迟，也不等于直接验证终态硬件。

**数据 → 画法：** 逐步修正图应保持负载、图例、坐标口径，并区分绝对变化作用于空载、饱和或曲线形状的哪些部分。 对读同源 [F1 三层观察边界](../gallery/papers/iiswc-2026-memory-integration.md#f1) 和 [F6 异常模型](../gallery/papers/iiswc-2026-memory-integration.md#f6)、[F7 修正机制](../gallery/papers/iiswc-2026-memory-integration.md#f7)。

</details>

<a id="memory-integration-f10"></a>
## 原图卡：Memory Integration · 分阶段的基准签名误差

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![STREAM四内核带宽及pointer-chase时延在七个修正阶段相对实机的有符号偏差](../experimental/assets/iiswc-2026-memory-integration-F10.png)](../experimental/assets/iiswc-2026-memory-integration-F10.png)

**F10，物理 p9，arXiv:2610.15873v1，样本外内存仿真集成与准确性研究。** [署名与 CC0 1.0](../experimental/credits-iiswc-2026-memory-integration.md#memory-integration-f10) · [原文](https://arxiv.org/pdf/2610.15873v1#page=9)。

**先看图：** 为什么正的 STREAM 偏差与负的 pointer-chase 偏差可能都意味着同一种“模拟过于乐观”？

<details><summary>核对答案与选图建议</summary>

§VI-A：F10 同图报告不同指标相对硬件的有符号偏差，上方表示模拟的带宽或延迟较高，下方表示较低。初始 STREAM 高估约66%–77%，pointer-chase低估约72%；时钟修正后带宽误差大幅收敛但时延仍偏低，依赖模型修正将 pointer-chase 从−72%改善到−28%。地址映射修正使不同读写组合排序更真实，但 STREAM 平均误差可变差，说明趋势正确与单benchmark误差是不同目标。最终四内核与 pointer-chase 仍需分别判断，无论正负均不是应用实际性能提升。

**数据 → 画法：** 跨修正阶段用零轴双向柱表示高估与低估，明确各指标的硬件分母；在轴上标实际量是吞吐还是延迟，不以同一方向当统一“更好”。 对读同源 [F1 三层观测](../gallery/papers/iiswc-2026-memory-integration.md#f1)、[F7 依赖修正](../gallery/papers/iiswc-2026-memory-integration.md#f7)。

</details>

<details><summary>补充练习：两项基本检查通过，是否够了？</summary>

先想：无负载依赖访问延迟（pointer-chase）和持续带宽（STREAM）都接近实机，是否能保证读写混合、饱和区间的带宽—延迟关系也准确？不能。两类检查约束的是不同端点/负载签名，仍可能漏掉中间曲线、不同读写配比或拥塞行为。作者在 [§VII/Finding 9（物理 pp10–11）](https://arxiv.org/pdf/2610.15873v1#page=10) 建议将二者作为基础健全性检查；误差较大或需要更高置信度时，再以 Mess 曲线补充。其报告的仿真耗时：11条曲线×40点约7小时、5条×15点约1小时。是该研究的运行时间，不含通用配置保证，也不是任何机器上的承诺。若论文结论本身依赖饱和或读写混合，就应直接采样覆盖相关条件，而非只检查端点。未运行新实验。

</details>

<a id="memory-integration-f11"></a>
## 原图卡：Memory Integration · 后端可移植性验证及应用误差

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![实际Skylake、ZSim+Ramulator2、DRAMsim3、DRAMSys4延迟曲线及四种后端基准误差](../experimental/assets/iiswc-2026-memory-integration-F11.png)](../experimental/assets/iiswc-2026-memory-integration-F11.png)

**F11，物理 p9，arXiv:2610.15873v1，样本外内存仿真集成与准确性研究。** [署名与 CC0 1.0](../experimental/credits-iiswc-2026-memory-integration.md#memory-integration-f11) · [原文](https://arxiv.org/pdf/2610.15873v1#page=9)。

**先看图：** 三个替换后端都贴近实机带宽趋势，能否说它们在每个工作负载上误差都小于5%？

<details><summary>核对答案与选图建议</summary>

§VI-B：前三个模拟面板展示修正后的 Ramulator2、DRAMsim3、DRAMSys4 与实际89ns参考，模拟初始延迟约76、78、78ns。最后面板还包括原 Ramulator 的四种 STREAM 内核及 pointer-chase，后者约−15%至−18%，STREAM 多数误差低于5%但并非全部。相同ZSim前端/配置与不同内存后端结果接近，不说明所有研究配置均同样准确；尤其满带宽下仍有差异。

**数据 → 画法：** 可移植性证据同时展示曲线形状与跨实现的数值误差，保留真实硬件作为共同参照，避免用“接近”隐藏最差指标。 对读同源 [F1 三层观测](../gallery/papers/iiswc-2026-memory-integration.md#f1)、[F7 依赖修正](../gallery/papers/iiswc-2026-memory-integration.md#f7)。

</details>

<a id="memory-integration-f12"></a>
## 原图卡：Memory Integration · 实机预取器对照与饱和行为

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![实际 Intel Xeon Platinum 8160 有无预取器的带宽—延迟曲线族](../experimental/assets/iiswc-2026-memory-integration-F12.png)](../experimental/assets/iiswc-2026-memory-integration-F12.png)

**F12，物理 p10，arXiv:2610.15873v1，样本外内存仿真集成与准确性研究。** [署名与 CC0 1.0](../experimental/credits-iiswc-2026-memory-integration.md#memory-integration-f12) · [原文](https://arxiv.org/pdf/2610.15873v1#page=10)。

**先看图：** 关预取器后最大延迟降了，是否必然意味着新设置运行真实应用更好？

<details><summary>核对答案与选图建议</summary>

§VI-C：实际硬件关闭预取器后，最大带宽降低6–14GB/s，同时最大延迟降低74–164ns（各读写组合范围）；红为无预取器、蓝为有预取器。低饱和延迟可能源于更少的内存流量和较低吞吐；数据不单独支持应用更快。这是实机控制设置对照，用于解释模型缺少激进预取时饱和区域差异，不是模拟器的预测误差百分比。

**数据 → 画法：** 对照开关配置用同单位的曲线族与统一读写条件，标最大带宽与延迟变化所在区域，不将两项方向合成单一速度排名。 对读同源 [F1 三层观测](../gallery/papers/iiswc-2026-memory-integration.md#f1)、[F7 依赖修正](../gallery/papers/iiswc-2026-memory-integration.md#f7)。

</details>

<a id="memory-integration-f13"></a>
## 原图卡：Memory Integration · 原 DAMOV 默认设置的独立复评

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![原 DAMOV 框架三观察视角的带宽—延迟曲线](../experimental/assets/iiswc-2026-memory-integration-F13.png)](../experimental/assets/iiswc-2026-memory-integration-F13.png)

**F13，物理 p12，arXiv:2610.15873v1，样本外内存仿真集成与准确性研究。** [署名与 CC0 1.0](../experimental/credits-iiswc-2026-memory-integration.md#memory-integration-f13) · [原文](https://arxiv.org/pdf/2610.15873v1#page=12)。

**先看图：** F13的77GB/s参考线能直接与F2的128GB/s作差，说明修正改变了物理带宽吗？

<details><summary>核对答案与选图建议</summary>

附录A：原DAMOV默认 CPU/cache 模板及DDR4-2400R设置与主文Intel6×DDR4-2666配置不同，理论上限77GB/s。F13内部模拟器空载约42ns，接口与应用仅21、16ns，接口和应用最大带宽超过理论36%。原设置复评支持同类解耦问题并非只由本文集成配置引发；跨F2/F13不能混用128与77GB/s上限或将频宽差归因某个代码改动。

**数据 → 画法：** 复评需带上原配置及其物理上限，单独列图；用相同异常模式而非绝对数字比较不同目标硬件。 对读同源 [F1 三层观测](../gallery/papers/iiswc-2026-memory-integration.md#f1)、[F7 依赖修正](../gallery/papers/iiswc-2026-memory-integration.md#f7)。

</details>

<a id="mqns-f4"></a>
## 原图卡：MQNS · 单链路原语三项统计交叉验证

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两种链路长度与两模拟器在memory pairs扫描下的尝试数、成功率及纠缠生成率](../experimental/assets/arxiv-2025-mqns-F4.png)](../experimental/assets/arxiv-2025-mqns-F4.png)

**F4，物理 p6，arXiv:2512.22937v1，样本外量子网络离散事件模拟器。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-mqns.md#mqns-f4) · [原文](https://arxiv.org/pdf/2512.22937v1#page=6)。

**先看图：** 为什么成功概率基本不变，但单位时间生成的纠缠对数随 memory pairs 增加？

<details><summary>核对答案与选图建议</summary>

§6.1：18km、32km两种独立链路，每条1–5 memory pairs，每配置模拟1s；与 SeQUeNCe 对齐尝试历时。尝试数/秒、每次尝试成功概率和产生pair/秒为三个不同的统计口径；在所测高容量机制下尝试数随存储对数增加而成功概率近似恒定，较长链路速率更低。文中指出 MQNS 的尝试数和生成率略高估。§6 说明各图平均1000次运行，误差棒是标准差；这是模拟器互证不是物理装置实测。

**数据 → 画法：** 原语验证可同时画输入工作量、单位试验成功比例与总产出率，保持参数和图例一致，不能把成功率与每秒吞吐混为同一量。 对读同版 [F1 时间调度示意](../gallery/papers/arxiv-2025-mqns.md#f1)、[F3 模拟器软件模块](../gallery/papers/arxiv-2025-mqns.md#f3)，区分目标网络传输与宿主仿真。

</details>

<a id="mqns-f5"></a>
## 原图卡：MQNS · 三节点端到端模拟与理论参考

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三节点路径 E2E纠缠生成率随相干时间变化的模型与两模拟器对照](../experimental/assets/arxiv-2025-mqns-F5.png)](../experimental/assets/arxiv-2025-mqns-F5.png)

**F5，物理 p6，arXiv:2512.22937v1，样本外量子网络离散事件模拟器。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-mqns.md#mqns-f5) · [原文](https://arxiv.org/pdf/2512.22937v1#page=6)。

**先看图：** 短相干时间处曲线偏离能够证明 MQNS 整体错误吗？理论模型和比较模拟器是实测真值吗？

<details><summary>核对答案与选图建议</summary>

§6.1：两段先前链路、每段一个 memory pair、中间一次 swap，coherence time 2–100ms；理论模型［14］与 SeQUeNCe 作对照。长相干时间趋于一致，2ms 时 MQNS 结果偏高，作者认为可能与 swapping signaling 差异有关，非严格证实。理论假设及仿真器互证不能替代实机验证；作者明确把验证限制在小拓扑与单次 swap。轴为对数秒，误差棒标准差（1000次运行）。

**数据 → 画法：** 模拟器验证应说明参考来源、参数与可比较范围；对数量级跨度用对数横轴，保留极端区域差异和重复试验离散度。 对读同版 [F1 时间调度示意](../gallery/papers/arxiv-2025-mqns.md#f1)、[F3 模拟器软件模块](../gallery/papers/arxiv-2025-mqns.md#f3)，区分目标网络传输与宿主仿真。

</details>

<a id="mqns-f6"></a>
## 原图卡：MQNS · 总存储固定下的两维性能权衡

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两个相干时间下吞吐和fidelity随左右链路存储分配变化的四面板图](../experimental/assets/arxiv-2025-mqns-F6.png)](../experimental/assets/arxiv-2025-mqns-F6.png)

**F6，物理 p7，arXiv:2512.22937v1，样本外量子网络离散事件模拟器。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-mqns.md#mqns-f6) · [原文](https://arxiv.org/pdf/2512.22937v1#page=7)。

**先看图：** 横轴(1,5)→(5,1)是增加总资源吗？吞吐最高时 fidelity 也最高吗？

<details><summary>核对答案与选图建议</summary>

§6.2：两段30km，节点各六qubit；变的是中心节点向左右链路分配，总量为六，5/10ms两种相干时间；不同 link architecture 组合 SR-SR、SIM-DIM、DIM-SIM 的瓶颈不同。上面板为 E2E 纠缠数/秒，下面为 fidelity，纵轴范围不同且不能把二者平均成一个分数。作者解释向低成功率链路增加存储可减少等待，但此图不证明任意拓扑的全局最优配置；误差棒为标准差。

**数据 → 画法：** 固定预算的资源重分配用成对标签标总量，分别展示吞吐与质量，并使用共享分类顺序；避免把资源移位写成扩大总量。 对读同版 [F1 时间调度示意](../gallery/papers/arxiv-2025-mqns.md#f1)、[F3 模拟器软件模块](../gallery/papers/arxiv-2025-mqns.md#f3)，区分目标网络传输与宿主仿真。

</details>

<a id="mqns-f7"></a>
## 原图卡：MQNS · 五种交换策略与两组内存分配的交互

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五种swap策略在5、10、20ms相干时间及两种链路分配模式下的吞吐](../experimental/assets/arxiv-2025-mqns-F7.png)](../experimental/assets/arxiv-2025-mqns-F7.png)

**F7，物理 p8，arXiv:2512.22937v1，样本外量子网络离散事件模拟器。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-mqns.md#mqns-f7) · [原文](https://arxiv.org/pdf/2512.22937v1#page=8)。

**先看图：** baln2 局部占优是否表示它应在所有配置中取代 ASAP？

<details><summary>核对答案与选图建议</summary>

§6.3：六节点线性路径，五段长度32、18、35、16、24km，每节点6量子存储。两分配 [3,3,3,3,3] 和 [4,2,4,2,4]（每条 channel 的分配数；每个中间节点相邻两项之和仍为6，但五项之和分别为15和16，端点分配也不同；相同每节点安装容量不证明全网络分配总量相同），五策略为 ASAP、两种balanced order、顺/逆序。均匀配置 baln2 表现优，非均匀配置较长链路获更多资源，ASAP收益更大。该小拓扑展示策略与资源分配交互，不是任何网络的普遍最优策略。横轴是被模拟的相干时间 ms。20 ms 时 baln2 与 ASAP 的绘制均值排序跨面板翻转；标准差误差棒不能单独证明差异有统计显著性。

**数据 → 画法：** 两个控制因素的参数图可分配资源方案分面、策略颜色与图例反复保持一致；记录拓扑及受限总资源，避免推出全局最优。 对读同版 [F1 时间调度示意](../gallery/papers/arxiv-2025-mqns.md#f1)、[F3 模拟器软件模块](../gallery/papers/arxiv-2025-mqns.md#f3)，区分目标网络传输与宿主仿真。

</details>

<a id="mqns-f9"></a>
## 原图卡：MQNS · 静态缓冲区划分的逐流吞吐分解

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![静态缓冲区复用下各流端到端纠缠速率的堆叠柱图，含无竞争参照与四种竞争组合](../experimental/assets/arxiv-2025-mqns-F9.png)](../experimental/assets/arxiv-2025-mqns-F9.png)

**F9，物理 p11，arXiv:2512.22937v1，样本外量子网络仿真器研究。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-mqns.md#mqns-f9) · [原文](https://arxiv.org/pdf/2512.22937v1#page=11)。

**先看图：** 最左柱的五种颜色是不是五条流同时运行时的吞吐总量？

<details><summary>核对答案与选图建议</summary>

不是。附录 Use Case 3 的 Results 说明每种策略×场景100次不同种子；每条流单独运行的源端端到端生成速率求和，形成最左参照；其他柱是并发组合的逐流贡献（eps=每秒生成纠缠数）。静态策略按活跃流划分竞争链路两端的量子存储；非竞争链路可使用全容量。不同柱的活跃流数与竞争链路均有变化，不能将全部差异解释为某一个资源变量，也不是实机网络吞吐。

**数据 → 画法：** 若贡献有可加的同一单位，可用绝对堆叠柱；明确单独运行求和的参照性质，不把它标成并发满载实测。 对读同源 [F1 目标协议时序](../gallery/papers/arxiv-2025-mqns.md#f1) 与 [F3 仿真软件模块](../gallery/papers/arxiv-2025-mqns.md#f3)。

</details>

<a id="mqns-f10"></a>
## 原图卡：MQNS · 统计复用的逐流吞吐与参照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![统计复用下五种逐流吞吐堆叠柱对比无竞争单流求和参照](../experimental/assets/arxiv-2025-mqns-F10.png)](../experimental/assets/arxiv-2025-mqns-F10.png)

**F10，物理 p12，arXiv:2512.22937v1，样本外量子网络仿真器研究。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-mqns.md#mqns-f10) · [原文](https://arxiv.org/pdf/2512.22937v1#page=12)。

**先看图：** F10 最右的总量高于 F9，能否直接宣布该策略在任意真实协议下更快且更公平？

<details><summary>核对答案与选图建议</summary>

附录 Use Case 3 对两种策略的相同流组合进行每场景100种子模拟；F10 按最佳努力共享交换机会，而非事先分割内存。五流并发总吞吐高于F9；但最左是各流分别无竞争运行之和，不是实际并发观察。Discussion 特别指出同一共享链路可能出现互相冲突的交换决定，仿真可通过人为协调体现性能上限，现实分布式协议仍要考虑信令、延迟和开销。绝对堆叠也不能单凭柱高证明公平性，更不可将结果外推所有拓扑。

**数据 → 画法：** 成对比较策略时保留同色流、同组合与同一单位；并排或共享轴更利于判断总量，同时单独标识公平性与假设。 对读同源 [F1 目标协议时序](../gallery/papers/arxiv-2025-mqns.md#f1) 与 [F3 仿真软件模块](../gallery/papers/arxiv-2025-mqns.md#f3)。

</details>
