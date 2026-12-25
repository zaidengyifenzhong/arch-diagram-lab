# DCRA: A Distributed Chiplet-based Reconfigurable Architecture for Irregular Applications

[返回图集](../README.md) · DCRA · arXiv v1 · 样本外补充

研究对象：面向不规则稀疏工作负载的可重构芯粒网络与存储配置（样本外）。精确来源：arXiv:2311.15443v1, 26 November 2023, 15-page preprint。

[固定 PDF](https://arxiv.org/pdf/2311.15443v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2311.15443v1) · [DOI](https://doi.org/10.48550/arXiv.2311.15443)。PDF 2,103,231 字节，SHA-256 `90dd2e5d472280cd47554280d62c780f8276d921ab5122c62e9840cb8721f690`；PDF 不随库发布。

[图号导航 F2](#f2) · [F3](#f3)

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
