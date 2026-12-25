# Towards Sustainable Computing: Assessing the Carbon Footprint of Heterogeneous Systems

[返回图集](../README.md) · HI carbon · arXiv v1 · 样本外补充

研究对象：异构芯粒封装与路由位置的隐含碳成本建模（样本外）。精确来源：arXiv:2306.09434v1, 15 June 2023, 9-page preprint; title and version as published on arXiv v1。

[固定 PDF](https://arxiv.org/pdf/2306.09434v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2306.09434v1) · [DOI](https://doi.org/10.48550/arXiv.2306.09434)。PDF 1,474,146 字节，SHA-256 `5df40ad5521edd757ec5a7005f2e77846fbe8e9df2b7a82ce034623fb39ce6f8`；PDF 不随库发布。

[图号导航 F2](#f2) · [F4](#f4) · [F6制造与封装](../../docs/experimental-components.md#hi-carbon-f6) · [F7封装与路由](../../docs/experimental-components.md#hi-carbon-f7)

## F2

**非实验图 · 四类芯粒封装结构的横截面对照**

![HI carbon F2：RDL Fan-out、局部 silicon bridge、2.5D interposer 与堆叠3D结构。](../assets/arxiv-2023-hi-carbon-F2-7b0d959b8f4e85d6.png)

[原文物理 p2](https://arxiv.org/pdf/2306.09434v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#hi-carbon-package-boundary)

§II-A：F2 四个面板使用绿色芯粒和 PCB、灰/黄封装及互连等重复视觉编码。左上 (a) RDL Fan-out 用再布线层 M1–M3 表示连接；(b) 局部 silicon bridge 置于封装基板区域；(c) 2.5D 将 chiplet 放在含 TSV 的 active/passive interposer 上；(d) 芯粒垂直堆叠并带 microbumps。图注举 EMIB、LSI 为技术例子，图为结构示意而非某产品的精确剖面。四种物理剖面不等同实验的四类封装成本标签：F7 把 (c) 的 active/passive 分列，未单列 (d) 3D 堆叠成本。材料厚度、互连数量与比例未给定；不能按框宽、颜色面积或 bump 数计算碳排。

署名：Vidya A. Chhabria, Chetan Choppali Sudarshan, Sarma Vrudhula, Sachin S. Sapatnekar. Towards Sustainable Computing: Assessing the Carbon Footprint of Heterogeneous Systems. Version: arXiv:2306.09434v1, 15 June 2023, 9-page preprint; title and version as published on arXiv v1. DOI: https://doi.org/10.48550/arXiv.2306.09434. Source: https://arxiv.org/pdf/2306.09434v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from exact arXiv v1 PDF at 432 dpi; original labels, blocks, arrows and colors retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[326, 49, 552, 204]` PDF点；432 dpi；1356×930；PNG SHA-256 `7b0d959b8f4e85d6c1225fbb7f53229b7c3b16c8dba8fae0c1dcb1f8a8ff63a9`。

## F4

**非实验图 · 主动与被动中介层的路由器位置对比**

![HI carbon F4：active interposer 路由在中介层，passive interposer 路由在芯粒内。](../assets/arxiv-2023-hi-carbon-F4-99a220567a5ee2ea.png)

[原文物理 p5](https://arxiv.org/pdf/2306.09434v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#hi-carbon-package-boundary)

§III-B(2)：左图 Core/NIC 在 chiplet 内、Router 在 active interposer；右图 Core/NIC/Router 均处于 chiplet 内，被动中介层提供互连。右侧两块芯粒原文均标 Chiplet 1，保留原标签，不据此推断芯粒相同或对称。正文说明 active router 可减小芯粒面积并影响良率，而 passive router 在芯粒工艺、面积/良率计算路径不同；F7 的特定情景采用65 nm interposer 与7 nm chiplet，因此不是仅迁移同一个等面积 router 的控制变量对照。图中连线与框内部数量是概念结构；没有实际面积、速度、端口带宽、碳排数值。

署名：Vidya A. Chhabria, Chetan Choppali Sudarshan, Sarma Vrudhula, Sachin S. Sapatnekar. Towards Sustainable Computing: Assessing the Carbon Footprint of Heterogeneous Systems. Version: arXiv:2306.09434v1, 15 June 2023, 9-page preprint; title and version as published on arXiv v1. DOI: https://doi.org/10.48550/arXiv.2306.09434. Source: https://arxiv.org/pdf/2306.09434v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from exact arXiv v1 PDF at 432 dpi; original labels, blocks, arrows and colors retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[310, 48, 565, 156]` PDF点；432 dpi；1530×648；PNG SHA-256 `99a220567a5ee2eaae77db81efc734d8e16ffcbb2f8ec95d1f514d0cca318bf2`。
