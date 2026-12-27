# Matrix Multiplier Unit Based on LUTRAM Memory-Distributed Systolic Arrays on FPGAs

[返回图集](../README.md) · LUTRAM

研究对象：FPGA脉动阵列的矩阵分块、LUTRAM移位寄存器供给与HLS资源配置（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.33878v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.33878v1) · [DOI](https://doi.org/10.48550/arXiv.2612.33878)。5页，223,496 字节，SHA-256 `d59122d1653b1e9574cf72eb7de28b11b7039dc79db091706c82c84ac119880d`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4) · [实验轨](../../experimental/credits-arxiv-2026-lutram.md)。

精确版本5张编号图：F1–F4为架构机制，F5为HLS估算及资源/延迟实验轨。F5(b)图中baseline标16.48 cycles/output，而正文和Table I的279/64≈4.36不一致；图注称有throughput折线/右轴，原图未见。忠实保留两处不一致；未擅改或复现实验。

## F1

**非实验图 · 矩阵分块与输入行列选择示意图**

![4×4 A/B矩阵与两种A行tile、B列tile的示例配对](../assets/arxiv-2026-lutram-F1-3798523763f46c19.png)

[原文物理 p2](https://arxiv.org/pdf/2612.33878v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-lutram)。

§IV-A：4×4输入，TILE SIZE=2。A按行取2×4，B按列取4×2，每对产生2×2输出块；图只演示两种配对，其他交叉配对未展开（图注TILE FACTOR=2但未画）。编号表示数据元素，颜色区分原矩阵行，不是PE阵列位置或搬运时序。

署名：Jhon Gaitán Aguilar、Paulo C. Cordero Villalobos、Fabián A. Picado García、Luis G. León-Vega、Jorge Castro-Godínez. Matrix Multiplier Unit Based on LUTRAM Memory-Distributed Systolic Arrays on FPGAs. arXiv 2612.33878v1. DOI: https://doi.org/10.48550/arXiv.2612.33878. Source: https://arxiv.org/pdf/2612.33878v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33878v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 集中BRAM与分布式LUTRAM供给结构对照**

![上中央BRAM供给四PE、stall示意，下串联移位寄存器LUTRAM各供PE](../assets/arxiv-2026-lutram-F2-d9db33c274b79270.png)

[原文物理 p2](https://arxiv.org/pdf/2612.33878v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-lutram)。

§IV-B 映射局部input channels至SRL及distributed LUTRAM，文字为零或单周期访问，图中Zero-Lat指PE本地供给路径，非全部计算零延迟。Table I的shift-register阶段BRAM36%→2%，但总cycles5405→6041，说明存储结构改善与全设计延迟须分开读。

署名：Jhon Gaitán Aguilar、Paulo C. Cordero Villalobos、Fabián A. Picado García、Luis G. León-Vega、Jorge Castro-Godínez. Matrix Multiplier Unit Based on LUTRAM Memory-Distributed Systolic Arrays on FPGAs. arXiv 2612.33878v1. DOI: https://doi.org/10.48550/arXiv.2612.33878. Source: https://arxiv.org/pdf/2612.33878v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33878v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 分块BRAM至处理元件的存储层次简图**

![共享BRAM包含四个chunks，各箭头指向PE集合](../assets/arxiv-2026-lutram-F3-e4fc7ba870f9b6e7.png)

[原文物理 p2](https://arxiv.org/pdf/2612.33878v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-lutram)。

§IV-C 用array partition将非活动片段保留BRAM，减轻全数组寄存器压力；示例仅四个逻辑chunk到PE集合，未指明4物理端口、bank数量或同时访问周期。Table I partition后FF23→17%、LUT70→45%、BRAM0→36%，并非资源总量都下降。

署名：Jhon Gaitán Aguilar、Paulo C. Cordero Villalobos、Fabián A. Picado García、Luis G. León-Vega、Jorge Castro-Godínez. Matrix Multiplier Unit Based on LUTRAM Memory-Distributed Systolic Arrays on FPGAs. arXiv 2612.33878v1. DOI: https://doi.org/10.48550/arXiv.2612.33878. Source: https://arxiv.org/pdf/2612.33878v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33878v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · AXI与局部矩阵缓冲及并行脉动乘法器系统图**

![AXI连接两条输入burst read、A/B local memory、tile并行脉动阵列、C缓冲及burst write](../assets/arxiv-2026-lutram-F4-3706518c7afd689a.png)

[原文物理 p3](https://arxiv.org/pdf/2612.33878v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-lutram)。

§IV末：AXI及burst read/write连接处理系统和可编程逻辑；A/B读入局部存储，乘法块按tile执行并行，C经局部存储写回；叠层表示TILE FACTOR次并行执行的计算块，不是3D物理堆叠，顶底色格说明线性/二维表示转换而非测得带宽。图未展示精确PE数、端口数量或管理时序。

署名：Jhon Gaitán Aguilar、Paulo C. Cordero Villalobos、Fabián A. Picado García、Luis G. León-Vega、Jorge Castro-Godínez. Matrix Multiplier Unit Based on LUTRAM Memory-Distributed Systolic Arrays on FPGAs. arXiv 2612.33878v1. DOI: https://doi.org/10.48550/arXiv.2612.33878. Source: https://arxiv.org/pdf/2612.33878v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33878v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
