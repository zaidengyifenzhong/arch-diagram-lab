# Chiplet-Gym: Optimizing Chiplet-based AI Accelerator Design with Reinforcement Learning

[返回图集](../README.md) · Chiplet-Gym · arXiv v1 · 样本外补充

研究对象：面向芯粒AI加速器架构、封装和资源配置的联合设计空间优化（样本外）。精确来源：arXiv:2406.00858v1, 2 June 2024, 14-page preprint。

[固定 PDF](https://arxiv.org/pdf/2406.00858v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2406.00858v1) · [DOI](https://doi.org/10.48550/arXiv.2406.00858)。PDF 4,785,595 字节，SHA-256 `e7c8a4e4336e6e3b5395f11c4d49ab33431506035e9470d71605ba11f0d4e58b`；PDF 不随库发布。

[图号导航 F1](#f1) · [F2](#f2) · [F4](#f4) · [F5](#f5) · [F6](#f6)

## F4

**非实验图 · 不同HBM布置的二维网格最远跳数示意**

![Chiplet-Gym F4：四种AI芯粒与HBM布置，标出示例最远路径7、7、6、3 hops。](../assets/arxiv-2024-chiplet-gym-F4-642707cba2ef3d58.png)

[原文物理 p5](https://arxiv.org/pdf/2406.00858v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#chiplet-gym-hardware-tool-boundary)

§3.3.2：每块蓝灰矩形是AI芯粒，黑线是2D mesh可连边；红色虚线描画给定最远路径，蓝虚线与(2)是到就近HBM的两跳示例。F4(a)为5列4行的AI阵列：最远角点 m+n−2=7 hops；(b) 单HBM位于侧边，(c) 单HBM叠于芯粒，分别标7与6；(d)五个HBM改布置，标最远3。作者式(11)另包含每跳线延时、router延时、拥塞和序列化；不同2.5D/3D连接的每跳代价也未必相同，不能直接把7→3 hops写成延迟降低57%或实测加速。

署名：Kaniz Mishty, Mehdi Sadi. Chiplet-Gym: Optimizing Chiplet-based AI Accelerator Design with Reinforcement Learning. Version: arXiv:2406.00858v1, 2 June 2024, 14-page preprint. DOI: https://doi.org/10.48550/arXiv.2406.00858. Source: https://arxiv.org/pdf/2406.00858v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from exact arXiv v1 PDF at 432 dpi; original labels, blocks, arrows and colors retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[317, 241, 558, 458]` PDF点；432 dpi；1446×1302；PNG SHA-256 `642707cba2ef3d585015e473c2507b2cb4a2d1487137c06f2629f1fddec0e472`。

## F6

**非实验图 · 设计空间优化器与解析评估器的迭代流程**

![Chiplet-Gym F6：设计空间与约束进入RL/SA优化器，解析模拟器调用吞吐、能耗、成本模型，判断收敛后输出配置。](../assets/arxiv-2024-chiplet-gym-F6-d99e389194ec010d.png)

[原文物理 p8](https://arxiv.org/pdf/2406.00858v1#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#chiplet-gym-hardware-tool-boundary)

§4和式(17)：上方两个输入框分别是设计空间与约束／目标；Optimizer由RL+SA组成，下方 Analytical Simulator 接收后综合面积/功耗并分解为Throughput/Energy/Cost三个模型，返回结果供收敛判断。No返回优化器重选候选，Yes输出优化参数。这里箭头表达工具的候选生成与评估反馈，不是运行时 chiplet 之间的物理通信；输出是 system prototype 的参数而非制造出的芯片。论文奖励由吞吐、封装成本、通信能耗加权构成；综合后局部模块面积/功率是输入，不等于完成实物系统验证。多次种子搜索到的最佳值不保证全局最优。

署名：Kaniz Mishty, Mehdi Sadi. Chiplet-Gym: Optimizing Chiplet-based AI Accelerator Design with Reinforcement Learning. Version: arXiv:2406.00858v1, 2 June 2024, 14-page preprint. DOI: https://doi.org/10.48550/arXiv.2406.00858. Source: https://arxiv.org/pdf/2406.00858v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 6 cropped from exact arXiv v1 PDF at 432 dpi; original labels, blocks, arrows and colors retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[60, 241, 551, 447]` PDF点；432 dpi；2946×1236；PNG SHA-256 `d99e389194ec010daea1abf3f8d27b01efbd23799664034e79830bd4c83541bb`。

## F2

**非实验图 · 2.5D与5.5D封装及堆叠连接的分层示意**

![Chiplet-Gym F2：CPU、AI芯粒、HBM三种布置及CoWoS/EMIB、F2F/F2B连接局部。](../assets/arxiv-2024-chiplet-gym-F2-9e2a8bc77d932c6a.png)

[原文物理 p3](https://arxiv.org/pdf/2406.00858v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#chiplet-gym-package-mapping)

§2.2与§3.1：(a) CPU、AI、HBM横向排布，蓝色虚线指向2.5D互连的CoWoS中介层与EMIB桥两个示例；(b) HBM叠在CPU及AI逻辑上；(c) AI逻辑叠置，绿色虚线引向F2F/F2B键合局部。后两者是2.5D与3D组合。红色线是物理连接示意，蓝/绿虚线是放大引线，不当作流量方向。正文§3.3说明CPU负责派发，但模型重点是AI芯粒与HBM；图中画了CPU不意味着对CPU微架构进行了详细仿真。产品名表示作者示意的技术类别，不是各产品真实比例剖面。

署名：Kaniz Mishty, Mehdi Sadi. Chiplet-Gym: Optimizing Chiplet-based AI Accelerator Design with Reinforcement Learning. Version: arXiv:2406.00858v1, 2 June 2024, 14-page preprint. DOI: https://doi.org/10.48550/arXiv.2406.00858. Source: https://arxiv.org/pdf/2406.00858v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from exact arXiv v1 PDF at 432 dpi; original labels, blocks, arrows and colors retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[48, 44, 564, 241]` PDF点；432 dpi；3096×1182；PNG SHA-256 `9e2a8bc77d932c6af945b37fea2db8daebc82e5e6881630e5873129d3a83da41`。

## F5

**非实验图 · 矩阵分块与芯粒数据供给／输出回收的分面图**

![Chiplet-Gym F5：矩阵按行列分块，蓝色输入、红色输出、灰色空闲与绿色部分和图例。](../assets/arxiv-2024-chiplet-gym-F5-a8f5004516dd2bfe.png)

[原文物理 p7](https://arxiv.org/pdf/2406.00858v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#chiplet-gym-package-mapping)

§3.4.1：左面输入按行A–D、权重按列E–H，右两面分别画向8个AI芯粒供给数据和将结果送回DRAM；蓝线与红线分隔阶段，灰色为闲置，绿色图例列出部分和流却未在这个映射中出现。左面矩阵块符号与中间A.E等计算配对能够对应；图中DRAM直接连Ch1/3/5/7，正文初始化列举1/3/5/4，与图略有出入，保留原图和原文，不擅改编号。作者强调该映射无需跨芯粒部分和累加，却需要更高的AI-HBM带宽；这不是所有映射皆无计算期通信，也不表示每条箭头同周期或相同数据量。式(13)按近邻数量估计供给需求，属于分析模型。

署名：Kaniz Mishty, Mehdi Sadi. Chiplet-Gym: Optimizing Chiplet-based AI Accelerator Design with Reinforcement Learning. Version: arXiv:2406.00858v1, 2 June 2024, 14-page preprint. DOI: https://doi.org/10.48550/arXiv.2406.00858. Source: https://arxiv.org/pdf/2406.00858v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 5 cropped from exact arXiv v1 PDF at 432 dpi; original labels, blocks, arrows and colors retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[54, 44, 562, 148]` PDF点；432 dpi；3048×624；PNG SHA-256 `a8f5004516dd2bfedc03ee0fa60d5160d0ff02422d3c9131d1ce2cc1fd2632de`。

## F1

**非实验图 · 单AI芯粒内部PE阵列与存储／计算层级**

![Chiplet-Gym F1：Global Buffer、SFU、PE Core、SRAM Buffer与PE Unit（寄存器和MAC）。](../assets/arxiv-2024-chiplet-gym-F1-7e73b0aaee86451c.png)

[原文物理 p2](https://arxiv.org/pdf/2406.00858v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-organization.md#chiplet-gym-pe-array-abstraction)

§2.1.2：目标AI加速器局部结构由Global Buffer、SFU、PE Core构成；PE Core包含局部SRAM与PE阵列，PE Unit用灰色Reg file和浅蓝MAC图例辨认，W_A与H_A为阵列维度。省略号表示重复资源，不是实物PE数量统计；双向箭头表示示意互连而非逐周期传输轨迹。是背景中的典型加速器抽象，不是最后选中的制造方案或优化器流程。正文引用PE设计背景[20]，图注未另署图源。

署名：Kaniz Mishty, Mehdi Sadi. Chiplet-Gym: Optimizing Chiplet-based AI Accelerator Design with Reinforcement Learning. Version: arXiv:2406.00858v1, 2 June 2024, 14-page preprint. DOI: https://doi.org/10.48550/arXiv.2406.00858. Source: https://arxiv.org/pdf/2406.00858v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and legend retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[325, 428, 553, 542]` PDF点；432 dpi；1368×684；PNG SHA-256 `7e73b0aaee86451cf65f0548e2c1c1a07c4fcba77f8f5988b538e39c06278bec`。
