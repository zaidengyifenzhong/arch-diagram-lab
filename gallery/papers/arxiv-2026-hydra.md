# HyDRA: Deadline and Reuse-Aware Cacheability for Hardware Accelerators

[返回图集](../README.md) · HyDRA · arXiv v1 · 样本外补充

研究对象：异构SoC共享LLC、加速器重用预测与deadline约束旁路（样本外）。

[精确PDF](https://arxiv.org/pdf/2605.08908v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2605.08908v1) · [DOI](https://doi.org/10.48550/arXiv.2605.08908)。21页，4,220,784 字节，SHA-256 `459f7b79f64e275e9e4ca1f8e7179e26899f655249eae582e6c11c645bc30719`；PDF不随库发布。

[F1](#f1) · [F4](#f4) · [F7](#f7) · [F8](#f8) · [F9](#f9) · [实验轨](../../experimental/credits-arxiv-2026-hydra.md)。

F1/F4/F7/F8/F9 为非实验机制原图（F7含示意进度，F9为规则矩阵而非实测数据）；F2/F3/F5/F6/F10–F20 共15张实验原图已收录独立实验轨；该版本F1–F20均已分类。脚注说明是扩展稿，正式期刊版不与本文混用。

## F1

**非实验图 · 异构目标SoC的共享LLC、写请求与响应旁路**

![F1八个CPU核、加速器、共享LLC控制器和下一级内存；两条蓝色旁路。](../assets/arxiv-2026-hydra-F1-c967554e3fa5778c.png)

[原文物理 p1](https://arxiv.org/pdf/2605.08908v1#page=1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#hydra-llc-bypass)。

§I、VI-A：左侧CPU核及其私有L1/L2、加速器的请求队列接入共享LLC控制器；蓝色箭头区分写请求向下一级内存的旁路和从内存返回的响应旁路。请求队列仍有FIFO/ARP仲裁；蓝线并非所有请求必走的路径。作者增强gem5以模拟集成加速器的共享缓存及新增路径；图是目标系统抽象，不是gem5的程序组件图，未给具体周期。

署名：Ayushi Agarwal、Anannya Mathur、Preeti Ranjan Panda. HyDRA: Deadline and Reuse-Aware Cacheability for Hardware Accelerators. arXiv:2605.08908v1, 9 May 2026, 21-page preprint. DOI: https://doi.org/10.48550/arXiv.2605.08908. Source: https://arxiv.org/pdf/2605.08908v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2605.08908v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 从加速器trace到RC/RI两条离线聚类流程**

![F4网络拓扑、配置输入模拟器，DRAM读写trace转成两套特征并聚类。](../assets/arxiv-2026-hydra-F4-a3c19b99e1df153b.png)

[原文物理 p5](https://arxiv.org/pdf/2605.08908v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#hydra-llc-bypass)。

§IV-A–C：模型拓扑及加速器配置进入模拟器生成DRAM读写trace，形成地址级训练样本。在离线RC（重用次数）与RI（重用间隔）两条特征支路中分别聚类；RC单维计数，RI四个区间的频数特征，两支均聚成四类，单次出现者另标无重用。底部轮廓示意四种特征类别，不是F5实测散点；分类映射在在线predictor表中使用，不意味着运行时每次访问都执行K-means。

署名：Ayushi Agarwal、Anannya Mathur、Preeti Ranjan Panda. HyDRA: Deadline and Reuse-Aware Cacheability for Hardware Accelerators. arXiv:2605.08908v1, 9 May 2026, 21-page preprint. DOI: https://doi.org/10.48550/arXiv.2605.08908. Source: https://arxiv.org/pdf/2605.08908v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2605.08908v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F7

**非实验图 · 进度约束到LLC旁路判定的控制器结构**

![F7(a)三段示意epoch和访问分类；(b)进度监视、LERN表、旁路决策及四条路径。](../assets/arxiv-2026-hydra-F7-05fc930f786b1ace.png)

[原文物理 p8](https://arxiv.org/pdf/2605.08908v1#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#hydra-llc-bypass)。

§V：上半图表达三个示例epoch，实际进度相对需求从充足到临近再到不足，阈值改动使两个示例访问走不同的旁路/不旁路路径。这不是采集到的真实时间序列。下半图中APM输出阈值，LERN预测两类reuse类别，决策模块选择写请求路径1/2、响应路径3/4；编号分属两类访问路径，不是一个请求的四个连续周期。底部表为查表结构。

署名：Ayushi Agarwal、Anannya Mathur、Preeti Ranjan Panda. HyDRA: Deadline and Reuse-Aware Cacheability for Hardware Accelerators. arXiv:2605.08908v1, 9 May 2026, 21-page preprint. DOI: https://doi.org/10.48550/arXiv.2605.08908. Source: https://arxiv.org/pdf/2605.08908v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2605.08908v1. Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F8

**非实验图 · 安全裕量估计的条件分支与公式**

![F8在miss rate与进度条件、剩余时间阈值下选择不同的需求估计公式。](../assets/arxiv-2026-hydra-F8-086695f4bb575e22.png)

[原文物理 p9](https://arxiv.org/pdf/2605.08908v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#hydra-llc-bypass)。

§V-A1：树先判断LLC miss rate和历史进度，再在相应分支比较剩余时间与两个裕量，选定每epoch所需完成的访问数估计公式。输出1–4为互斥条件下的估计，不是依次执行，也不是测量的访问量分布；公式中的剩余时间与每epoch时长是时间量，而输出是访问数量估计。

署名：Ayushi Agarwal、Anannya Mathur、Preeti Ranjan Panda. HyDRA: Deadline and Reuse-Aware Cacheability for Hardware Accelerators. arXiv:2605.08908v1, 9 May 2026, 21-page preprint. DOI: https://doi.org/10.48550/arXiv.2605.08908. Source: https://arxiv.org/pdf/2605.08908v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2605.08908v1. Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F9

**非实验图 · 进度区间映射到两类重用阈值的规则矩阵**

![F9各进度区间、BYPASS/DON’T BYPASS类别组合及RI/RC阈值。](../assets/arxiv-2026-hydra-F9-76f60f9d872c3c25.png)

[原文物理 p10](https://arxiv.org/pdf/2605.08908v1#page=10) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#hydra-llc-bypass)。

§V-A3、V-C：表格形式的figure列出不同进度条件下两类簇的旁路选择及阈值；绿色数字对应RC类别，红色数字对应RI类别，-1标无重用。相同类别ID在不同进度行可能被划入不同处理路径；这是设计规则矩阵，色块不表示测量幅度或概率。表中的阈值是类别边界而非周期。

署名：Ayushi Agarwal、Anannya Mathur、Preeti Ranjan Panda. HyDRA: Deadline and Reuse-Aware Cacheability for Hardware Accelerators. arXiv:2605.08908v1, 9 May 2026, 21-page preprint. DOI: https://doi.org/10.48550/arXiv.2605.08908. Source: https://arxiv.org/pdf/2605.08908v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2605.08908v1. Complete Figure 9 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 9 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
