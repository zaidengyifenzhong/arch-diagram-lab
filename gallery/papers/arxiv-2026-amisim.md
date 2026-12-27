# AMISim: A Circuit-to-System Modeling Framework for Precise and Scalable Analog Matrix Inversion Architectures

[返回图集](../README.md) · AMISim

研究对象：模拟矩阵求逆电路与跨层建模框架（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.22502v1) · [版本及 CC BY-NC-SA 4.0 声明](https://arxiv.org/abs/2612.22502v1) · [DOI](https://doi.org/10.48550/arXiv.2612.22502)。7页，1,426,343 字节，SHA-256 `4d3d25c02dd136a136b1c71a1f6b084614cb73114270372664a5918a9e4ce24f`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4) · [F5](#f5) · [实验轨](../../experimental/credits-arxiv-2026-amisim.md)。

本精确预印本 F1–F5 收入非实验轨，F6–F8 收入实验轨；仅限非商业用途，裁切图及改编须保持 CC BY-NC-SA 4.0。文中 HP-INV、BlockAMC 和 kj-shift 引用先前算法；图示与各自文献引用不等于本项目验证电路功能。

## F1

**非实验图 · 目标求逆电路结构**

![正值全局反馈 INV 与 kj-shift 扩展实值求逆电路](../assets/arxiv-2026-amisim-F1-d7c3c78d108c18d0.png)

[原文物理 p2](https://arxiv.org/pdf/2612.22502v1#page=2) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [精选读法](../../docs/design-simulators.md#case-amisim)。

F1(a) 中阵列和 OPA 形成全局反馈；(b) 用 X=A+kJ 加偏置并扩展一行一列容纳实值矩阵。§II-A 明确不同于双阵列方案。图中红框是电路组织，不给出物理尺寸、闭环建立时间或精度。

署名：Junbin Long、Saitao Zhang、Zhong Sun. AMISim: A Circuit-to-System Modeling Framework for Precise and Scalable Analog Matrix Inversion Architectures. arXiv:2612.22502v1 (2026), 7 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.22502. Source: https://arxiv.org/pdf/2612.22502v1. CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/; exact version page https://arxiv.org/abs/2612.22502v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-NC-SA 4.0; noncommercial only, share-alike. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-NC-SA 4.0; noncommercial only, share-alike.

## F2

**非实验图 · 非理想性在目标电路中的位置**

![阵列及OPA电路中IR-drop、OPA偏置、器件/热噪声和量化误差](../assets/arxiv-2026-amisim-F2-23fcee59b1dcc2d2.png)

[原文物理 p3](https://arxiv.org/pdf/2612.22502v1#page=3) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [精选读法](../../docs/design-simulators.md#case-amisim)。

§III-A 将器件电导采样、热噪声、行列电阻、DAC/ADC 量化与 OPA 偏置加入节点方程。蓝色虚线框是机制标注和示意分布，并非五次测量。模型采用线性电导近似；F6 才是对 SPICE 的数值对照。

署名：Junbin Long、Saitao Zhang、Zhong Sun. AMISim: A Circuit-to-System Modeling Framework for Precise and Scalable Analog Matrix Inversion Architectures. arXiv:2612.22502v1 (2026), 7 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.22502. Source: https://arxiv.org/pdf/2612.22502v1. CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/; exact version page https://arxiv.org/abs/2612.22502v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-NC-SA 4.0; noncommercial only, share-alike. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-NC-SA 4.0; noncommercial only, share-alike.

## F3

**非实验图 · 数值迭代与递归分块流程**

![HP-INV残差迭代与BlockAMC矩阵分块算法两面板](../assets/arxiv-2026-amisim-F3-79b91ada6ab3db96.png)

[原文物理 p3](https://arxiv.org/pdf/2612.22502v1#page=3) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [精选读法](../../docs/design-simulators.md#case-amisim)。

§III-B，HP-INV 用 LP-INV 和 HP-MVM 更新解与残差，满足精度 P 或最大迭代 M 时退出；BlockAMC 由三个 INV、两个 MVM 顺序求解分块并递归至最小块，A11 在两个求逆步骤复用。流程节点不代表硬件数量或固定周期。

署名：Junbin Long、Saitao Zhang、Zhong Sun. AMISim: A Circuit-to-System Modeling Framework for Precise and Scalable Analog Matrix Inversion Architectures. arXiv:2612.22502v1 (2026), 7 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.22502. Source: https://arxiv.org/pdf/2612.22502v1. CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/; exact version page https://arxiv.org/abs/2612.22502v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-NC-SA 4.0; noncommercial only, share-alike. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-NC-SA 4.0; noncommercial only, share-alike.

## F4

**非实验图 · 算法与共享电路的系统组织**

![AMISim控制器、ALU、LP-INV/HP-MVM、BlockAMC逐层分块与复用电路阵列](../assets/arxiv-2026-amisim-F4-2b0b8a52fddc4d9a.png)

[原文物理 p4](https://arxiv.org/pdf/2612.22502v1#page=4) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [精选读法](../../docs/design-simulators.md#case-amisim)。

F4(a) 黑箭头数据、蓝箭头控制，红虚线迭代区域；(b) 表示逻辑分块数量和大小；(c) 是 N_slices 个共享阵列、DAC/OPA/ADC 与移位累加。§III-B 说明按顺序执行的最小块复用同组电路，HP-MVM 位切片并行，不能按(b)逻辑块数乘出物理阵列面积。

署名：Junbin Long、Saitao Zhang、Zhong Sun. AMISim: A Circuit-to-System Modeling Framework for Precise and Scalable Analog Matrix Inversion Architectures. arXiv:2612.22502v1 (2026), 7 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.22502. Source: https://arxiv.org/pdf/2612.22502v1. CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/; exact version page https://arxiv.org/abs/2612.22502v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-NC-SA 4.0; noncommercial only, share-alike. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-NC-SA 4.0; noncommercial only, share-alike.

## F5

**非实验图 · 跨层性能模型聚合图**

![MVM/INV电路面积延迟能量模型及系统级数字模块树](../assets/arxiv-2026-amisim-F5-5ffbdcc4ac947b6b.png)

[原文物理 p4](https://arxiv.org/pdf/2612.22502v1#page=4) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [精选读法](../../docs/design-simulators.md#case-amisim)。

§IV-A：MVM 开环，按组件模型聚合；INV 闭环，收敛时间依赖矩阵和 OPA 参数，再加 ADC 时间，而面积按组件求和。§IV-B 共享阵列面积与所有逻辑操作的延迟/能量汇总不同；F5 是模型依赖树，不是数值测量或硬件流水线。

署名：Junbin Long、Saitao Zhang、Zhong Sun. AMISim: A Circuit-to-System Modeling Framework for Precise and Scalable Analog Matrix Inversion Architectures. arXiv:2612.22502v1 (2026), 7 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.22502. Source: https://arxiv.org/pdf/2612.22502v1. CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/; exact version page https://arxiv.org/abs/2612.22502v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-NC-SA 4.0; noncommercial only, share-alike. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-NC-SA 4.0; noncommercial only, share-alike.
