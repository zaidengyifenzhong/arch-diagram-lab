# DCRA: A Distributed Chiplet-based Reconfigurable Architecture for Irregular Applications

[返回图集](../README.md) · DCRA · arXiv v1 · 样本外补充

研究对象：面向不规则稀疏工作负载的可重构芯粒网络与存储配置（样本外）。精确来源：arXiv:2311.15443v1, 26 November 2023, 15-page preprint。

[固定 PDF](https://arxiv.org/pdf/2311.15443v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2311.15443v1) · [DOI](https://doi.org/10.48550/arXiv.2311.15443)。PDF 2,103,231 字节，SHA-256 `90dd2e5d472280cd47554280d62c780f8276d921ab5122c62e9840cb8721f690`；PDF 不随库发布。

[图号导航 F1](#f1) · [F2](#f2) · [F3](#f3) · [F12](#f12)

## F1

**非实验图 · 同一计算Die的两种封装剖面与局部放大**

![DCRA F1：仅DCRA的多封装板与DCRA/HBM单封装，局部Die与HBM连接尺寸。](../assets/arxiv-2023-dcra-F1-cab833109ec8a90f.png)

[原文物理 p1](https://arxiv.org/pdf/2311.15443v1#page=1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#dcra-hierarchical-torus-package)

图注及§I、§III-C：上图使用相同32×32 tile DCRA die（尺寸按256KB SRAM/tile），多封装板侧重求解时间；下图加入HBM、被动中介层与有机基板，侧重每美元吞吐。局部放大显示微凸点位置、Die-to-Die PHY及控制器；灰色interposer连相邻DCRA/HBM，蓝色基板连接计算Die。虚线是放大区域，不是数据请求。图示设计目标不等于实测性能；F4每tile 512KB，不是图中尺寸配置。

署名：Marcelo Orenes-Vera, Esin Tureci, Margaret Martonosi, David Wentzlaff. DCRA: A Distributed Chiplet-based Reconfigurable Architecture for Irregular Applications. Version: arXiv:2311.15443v1, 26 November 2023, 15-page preprint. DOI: https://doi.org/10.48550/arXiv.2311.15443. Source: https://arxiv.org/pdf/2311.15443v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from exact arXiv v1 PDF at 432 dpi; original labels, blocks, arrows and colors retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[309, 171, 563, 433]` PDF点；432 dpi；1524×1572；PNG SHA-256 `cab833109ec8a90f63e4c8e3bc009f9970e614b4dcbf25d3a96327646910d92f`。

## F2

**非实验图 · 两级可配置NoC的Tile与Die横向连接示意**

![DCRA F2：红色tile-NoC、蓝色die-NoC、边缘可重构端口，16 tile/维度与4 die/维度示例。](../assets/arxiv-2023-dcra-F2-f33c633332063c69.png)

[原文物理 p5](https://arxiv.org/pdf/2311.15443v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#dcra-hierarchical-torus-package)

§III-A及图注：红色网络连接每个Tile，蓝色网络每Die跳一次，边缘蓝底端口可配置选择跨Die连接或回绕。Die边缘router radix-9，其余radix-5。Tile 0、63、7、56等顺序反映折叠Torus，不是执行时间顺序；线段长度也非测量延时。加载数据时两个NoC可为mesh配置以扩I/O；运行阶段可均成为Torus或保留die-NoC为mesh继续流式I/O。虚线与实线为图中可配置连接示意，具体配置需结合正文，不能认为所有可选边总同时有效。F2示例每维16 tiles、4 dies，跨封装扩展是作者设计能力，不是已测系统性能。

署名：Marcelo Orenes-Vera, Esin Tureci, Margaret Martonosi, David Wentzlaff. DCRA: A Distributed Chiplet-based Reconfigurable Architecture for Irregular Applications. Version: arXiv:2311.15443v1, 26 November 2023, 15-page preprint. DOI: https://doi.org/10.48550/arXiv.2311.15443. Source: https://arxiv.org/pdf/2311.15443v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from exact arXiv v1 PDF at 432 dpi; original labels, blocks, arrows and colors retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[48, 49, 564, 134]` PDF点；432 dpi；3096×510；PNG SHA-256 `f33c633332063c691f0a62fe5ae045a5cb4fbfc38b43ebdc1900bf0f0f23fa99`。

## F3

**非实验图 · 封装级DCRA与HBM横向交错、I/O分布示意**

![DCRA F3：128×128 Tile封装，16个32×32计算Die与HBM交错、绿色I/O及球栅区域。](../assets/arxiv-2023-dcra-F3-fa67f3eda675eec4.png)

[原文物理 p5](https://arxiv.org/pdf/2311.15443v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#dcra-hierarchical-torus-package)

§III-C：黄色DCRA与粉色HBM按列交错，外围绿色I/O、球栅点在图边。示例128×128 tiles=4×4个32×32 tile die，不是F2每维16 tile的同一个配置。作者将DCRA↔其专属HBM互连放在被动interposer，DCRA↔DCRA连接走有机基板；内存控制器在DCRA die。图展示集成位置和数量如何改变计算、容量和对外带宽比例，不给出实际HBM容量、布线长度、总Gb/s或面积，不可把16个计算Die加上16个HBM计为32个等价计算Die。

署名：Marcelo Orenes-Vera, Esin Tureci, Margaret Martonosi, David Wentzlaff. DCRA: A Distributed Chiplet-based Reconfigurable Architecture for Irregular Applications. Version: arXiv:2311.15443v1, 26 November 2023, 15-page preprint. DOI: https://doi.org/10.48550/arXiv.2311.15443. Source: https://arxiv.org/pdf/2311.15443v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 3 cropped from exact arXiv v1 PDF at 432 dpi; original labels, blocks, arrows and colors retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[310, 187, 565, 334]` PDF点；432 dpi；1530×882；PNG SHA-256 `fa67f3eda675eec49915df6026c0075be89b4215ceb7535d675d0f913652464a`。

## F12

**非实验图 · 按工作负载、部署与目标选择硬件配置的决策树**

![DCRA F12：稀疏性、偏斜、集群/边缘、数据规模与目标指标映射到SRAM/HBM等配置。](../assets/arxiv-2023-dcra-F12-9946a4e1a30a71b9.png)

[原文物理 p12](https://arxiv.org/pdf/2311.15443v1#page=12) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#dcra-hierarchical-torus-package)

图注、§V、§VI：这是作者将评价归纳为设计建议的决策树，不是硬件执行过程。上层以稀疏／稠密与偏斜选择PU数、频率、SRAM；下层区分集群和边缘，根据规模、功耗及性能／成本目标选择I/O、SRAM/HBM。边缘部署取舍是作者预期，不能当作已测结果。Huge/Mid未在树内给统一数值界限；16 chiplets是该分支方案，不是普遍最优。对读[F4的三目标对比](../../docs/experimental-cost.md#dcra-f4)与[F8的成本/能效](../../docs/experimental-components.md#dcra-f8)。

署名：Marcelo Orenes-Vera, Esin Tureci, Margaret Martonosi, David Wentzlaff. DCRA: A Distributed Chiplet-based Reconfigurable Architecture for Irregular Applications. Version: arXiv:2311.15443v1, 26 November 2023, 15-page preprint. DOI: https://doi.org/10.48550/arXiv.2311.15443. Source: https://arxiv.org/pdf/2311.15443v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 12 cropped from exact arXiv v1 PDF at 432 dpi; original labels, blocks, arrows and colors retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[46, 51, 302, 255]` PDF点；432 dpi；1536×1224；PNG SHA-256 `9946a4e1a30a71b96d2c764eb160b8d6253928cde786827d193350e720e30046`。
