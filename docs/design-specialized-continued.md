# 数据域、专用系统与验证（续）

[设计精选总览](design-figures.md) · [按问题扫图](design-browse.md#browse-design) · [第一册](design-specialized.md)

<a id="case-duet"></a>
## 140. Duet：算子需求、内块流水线到阵列切分

[arXiv v1](https://arxiv.org/pdf/2612.35933v1) 的硬件与调度图沿 F3→F7 逐层展开。F1 同时有示意和 TPOT 数值图，保留[原文 p2](https://arxiv.org/pdf/2612.35933v1#page=2)而不将混合整图并入两个图库；F2 是 H100 NVL 实测利用率，F8 是模型中的边界搜索。F9–14 含端到端、能耗、消融、trace、灵敏度及异构对照，均已收录。

### F3：异构双设备与共享阵列资源分配

[![左图small PE/high BW与large PE array/low BW两设备，右图单PE阵列与共享内存的FC/KV分配](../gallery/assets/arxiv-2026-duet-F3-b914b4e677ad0e31.png)](../gallery/papers/arxiv-2026-duet.md#f3)

*样本外原图 · Duet · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-duet.md#f3) · [原文](https://arxiv.org/pdf/2612.35933v1#page=3)*

**先看图：** 为什么右侧FC与KV之间用斜虚线，而不是把两个加速器首尾接起来？

<details><summary>核对答案与画法</summary>

F3 对比的是资源归属：异构两设备分别按峰值计算或带宽配置；Duet 在同一 array 中适应分配 PE rows 和 memory bandwidth，KV占用较少PE却高带宽，FC反之。斜虚线是分配边界示意，不表示实测 share 比例、传输坡度或固定时序。§II-D 的理想重叠下限接近max(TFC,TKV)，不是两设备无法并行，也不是保证普遍2×。

**选图建议：** 用相同颜色区分资源和算子，在一张对比图中突出共有边界；另画内部依赖以说明并行可行性。

</details>

### F4：块间流水线到块内微批调度

[![(a)batch跨core/transformer block；(b)S0–S3阶段与FC/KV区域；(c)T0–T9蛇形微批时序](../gallery/assets/arxiv-2026-duet-F4-0109be49fb89f692.png)](../gallery/papers/arxiv-2026-duet.md#f4)

*样本外原图 · Duet · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-duet.md#f4) · [原文](https://arxiv.org/pdf/2612.35933v1#page=5)*

**先看图：** 在T3与T4中，为什么同一微批不是同时执行FC与KV？T0–T9箭头是否代表等长周期？

<details><summary>核对答案与画法</summary>

§III 四阶段 S0 QKV projection、S1 KV attention、S2 output projection、S3 FFN 保持单微批 RAW 依赖。图4(c)的时间索引沿上排向右再下排向左，MB0先 S0、连续展示S1后才S2/S3；例如T3的MB0:S1与MB1:S0重叠。灰格表示该区域空闲；不同微批并发，完成S3才到next block。§III-C 明确各阶段不等长，KV随context增长；编号是排程步骤不是周期数或实测持续时间。

**选图建议：** 把块/阶段映射与时间图分面，持续任务重复标签避免误读；蛇形布局须明显标序号箭头，时间不等长应说明。

</details>

### F5：可分裂output-stationary阵列与mask

[![PE四乘四局部阵列、weight/input/output和fission lines，右侧完整与分割后fragment](../gallery/assets/arxiv-2026-duet-F5-39042daad3dbb6f3.png)](../gallery/papers/arxiv-2026-duet.md#f5)

*样本外原图 · Duet · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-duet.md#f5) · [原文](https://arxiv.org/pdf/2612.35933v1#page=5)*

**先看图：** Weight Active? 标了0/1，这些位表示活动PE比例还是分裂线？切分是否每次重接线？

<details><summary>核对答案与画法</summary>

§IV-A/B：weight自上、activation自左、output在tile内累加后送VPU；fission线设位使相邻row分开，各fragment有独立weight流与output路径。右图(b)完整4×4、(c)1×4+2×4+1×4；示例mask1101按图标次序说明。物理fission line位置在设计时确定，runtime mask仅切换预构连接，在无在途work的block同步点生效。数字不是PE数、时钟或测量利用率。

**选图建议：** 局部电路与两个配置并列，用位标记表达可编程控制；标明示意规模与资源公共/独占关系。

</details>

### F6：矩阵shape到fragment的映射

[![1110 mask的两个1×4和一个2×4片段，以及两个attention head的GEMV和batch=2的FC GEMM](../gallery/assets/arxiv-2026-duet-F6-55c412ad1e7929d4.png)](../gallery/papers/arxiv-2026-duet.md#f6)

*样本外原图 · Duet · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-duet.md#f6) · [原文](https://arxiv.org/pdf/2612.35933v1#page=6)*

**先看图：** 为什么KV两个head各用1×4，而FC把两行activation放到2×4？这个形状是否能直接套用到GQA？

<details><summary>核对答案与画法</summary>

§IV-C 的MHA示例，输入Q长度128，K为128×S；KV cache每request私有，增加batch只增加独立GEMV，不提高同一个head的M。FC共享weight矩阵，B=2的activation叠为GEMM、能用高度2片段；图中4列只是阵列局部示意，并不等价于128×S一次装入。§V-B GQA的G个query共享同一个KV head，GEMM M=G，所以不能把1-row固定推及所有注意力。

**选图建议：** 左边给硬件fragment、右边给逻辑矩阵维度并用连线对齐；把共享对象与可复用维度画出来。

</details>

### F7：固定可分裂边界及不同attention布局的并集

[![128行阵列的全灵活、均匀8行、不同MHA/GQA非均匀布局与边界并集](../gallery/assets/arxiv-2026-duet-F7-7306e1841319c559.png)](../gallery/papers/arxiv-2026-duet.md#f7)

*样本外原图 · Duet · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-duet.md#f7) · [原文](https://arxiv.org/pdf/2612.35933v1#page=6)*

**先看图：** 右侧蓝/绿数字是吞吐量还是KV/FC片段数？Union表示三种模型同时执行吗？

<details><summary>核对答案与画法</summary>

§V 的布局绘图：a 每行可切，b 十六个8-row片段，c 每种注意力的未约束布局及物理切分边界并集，d power-of-two granularity约束后的布局及最终 Duet-O。右侧蓝/绿数字是KV/FC fragment计数，内部数字是row数；Union是可实现这些配置的设计时硬件边界集合，不是各模型同时运行或额外加了128行。作者报告Duet-O 24个fission lines vs Duet-128 128，属于其计数约定；F8才给各row边界速度比和近灵活性能的证据。

**选图建议：** 将方案以同一row轴对齐，把可重用边界的union独立表示；布局图与性能/成本图分开。

</details>
