# DICE: Detailed Inter-Chiplet End-to-End PHY Modeling for Accurate Chiplet Simulation

[返回图集](../README.md) · DICE PHY · ISCA 2026 / arXiv v2 · 5张非实验图

研究对象：模拟器与仿真平台 / 芯粒互连PHY运行时模型

本页仅显示以下非实验图，不包含原论文全部图组。混合图在子图分离复核完成前暂不收录。

图7的密集网表尚未通过完整可读性审核。 本图库当前收录5张非实验图：F1、F2、F4、F6、F11。

版本许可依据：[来源](https://arxiv.org/abs/2607.24221v2)。源PDF SHA256：`51b4500eacf8b0183f528ebd0ce3b18a1510472c892548f51944459883862992`。PDF不随库分发。

[独立读图练习：从 flit 追到封包，再辨认时间口径](../../docs/reading-dicephy-figures.md)

## 图号导航

[F1](#f1) · [F2](#f2) · [F4](#f4) · [F6](#f6) · [F11](#f11)

## F1

**非实验图 · 芯粒体系结构示例**

![图 1：芯粒体系结构示例。原论文 DICE: Detailed Inter-Chiplet End-to-End PHY Modeling for Accurate Chiplet Simulation，PDF 第 1 页。](../assets/isca-2026-dicephy-F1-d575c7e9879a13b4.png)

[原文物理页 1](https://arxiv.org/pdf/2607.24221v2#page=1) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Rashid Aligholipour, Stefanos Kaxiras, Yuan Yao. DICE: Detailed Inter-Chiplet End-to-End PHY Modeling for Accurate Chiplet Simulation. ISCA 2026 author manuscript. DOI: https://doi.org/10.48550/arXiv.2607.24221. Version: arXiv:2607.24221v2, 28 July 2026, 15 pages. Source: https://arxiv.org/pdf/2607.24221v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F2

[精选：数据变换与参数依赖](../../docs/design-systems.md#dice-model-parameters) · [F1：芯粒连接](#f1) · [F11：路由器内的数据与反馈](#f11)。

**非实验图 · 端到端PHY模型**

![图 2：端到端PHY模型。原论文 DICE: Detailed Inter-Chiplet End-to-End PHY Modeling for Accurate Chiplet Simulation，PDF 第 1 页。](../assets/isca-2026-dicephy-F2-c53bd0bbd36d3519.png)

[原文物理页 1](https://arxiv.org/pdf/2607.24221v2#page=1) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Rashid Aligholipour, Stefanos Kaxiras, Yuan Yao. DICE: Detailed Inter-Chiplet End-to-End PHY Modeling for Accurate Chiplet Simulation. ISCA 2026 author manuscript. DOI: https://doi.org/10.48550/arXiv.2607.24221. Version: arXiv:2607.24221v2, 28 July 2026, 15 pages. Source: https://arxiv.org/pdf/2607.24221v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F4

**非实验图 · PHY与路由器集成**

![图 4：PHY与路由器集成。原论文 DICE: Detailed Inter-Chiplet End-to-End PHY Modeling for Accurate Chiplet Simulation，PDF 第 4 页。](../assets/isca-2026-dicephy-F4-25eb5384717827f2.png)

[原文物理页 4](https://arxiv.org/pdf/2607.24221v2#page=4) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Rashid Aligholipour, Stefanos Kaxiras, Yuan Yao. DICE: Detailed Inter-Chiplet End-to-End PHY Modeling for Accurate Chiplet Simulation. ISCA 2026 author manuscript. DOI: https://doi.org/10.48550/arXiv.2607.24221. Version: arXiv:2607.24221v2, 28 July 2026, 15 pages. Source: https://arxiv.org/pdf/2607.24221v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F6

[精选对读：部件连接与矩阵／数据分段的表示不同](../../docs/design-systems.md#dice-encoding-layout)。

<!-- dice-reading-f6:start -->

只知道单个 flit，能否推出整个缓存行上链的字节数？结合 [F11 的路由器边界](#f11)及[同版 §III-H（p8）](https://arxiv.org/pdf/2607.24221v2#page=8)核对封包组成，再自行核算；不能只由部件连线推导字节数。

<!-- dice-reading-f6:end -->

**非实验图 · FEC编码示例**

![图 6：FEC编码示例。原论文 DICE: Detailed Inter-Chiplet End-to-End PHY Modeling for Accurate Chiplet Simulation，PDF 第 5 页。](../assets/isca-2026-dicephy-F6-ca588d40980f68f8.png)

[原文物理页 5](https://arxiv.org/pdf/2607.24221v2#page=5) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Rashid Aligholipour, Stefanos Kaxiras, Yuan Yao. DICE: Detailed Inter-Chiplet End-to-End PHY Modeling for Accurate Chiplet Simulation. ISCA 2026 author manuscript. DOI: https://doi.org/10.48550/arXiv.2607.24221. Version: arXiv:2607.24221v2, 28 July 2026, 15 pages. Source: https://arxiv.org/pdf/2607.24221v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F11

[精选对读：从 F4 的数据／反馈，到 F11 的缓冲与路由器边界](../../docs/design-systems.md#dice-router-feedback)。

<!-- dice-reading-f11:start -->

回到 [F6](#f6) 核对每个 flit 的组成，再做[封包字节与时间口径练习](../../docs/reading-dicephy-figures.md)。封包字节账不等于吞吐：还须区分反馈、空闲与重传等条件。

<!-- dice-reading-f11:end -->

**非实验图 · PHY路由器微架构**

![图 11：PHY路由器微架构。原论文 DICE: Detailed Inter-Chiplet End-to-End PHY Modeling for Accurate Chiplet Simulation，PDF 第 8 页。](../assets/isca-2026-dicephy-F11-22986ba083898424.png)

[原文物理页 8](https://arxiv.org/pdf/2607.24221v2#page=8) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Rashid Aligholipour, Stefanos Kaxiras, Yuan Yao. DICE: Detailed Inter-Chiplet End-to-End PHY Modeling for Accurate Chiplet Simulation. ISCA 2026 author manuscript. DOI: https://doi.org/10.48550/arXiv.2607.24221. Version: arXiv:2607.24221v2, 28 July 2026, 15 pages. Source: https://arxiv.org/pdf/2607.24221v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

