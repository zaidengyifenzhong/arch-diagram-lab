# ObNoCs: Protecting Network-on-Chip Fabrics Against Reverse-Engineering Attacks

[返回图集](../README.md) · ObNoCs · arXiv v1 · 样本外补充

研究对象：NoC拓扑保护与可编程互连结构（样本外）。精确来源：arXiv:2307.05815v1, 11 July 2023, 21-page preprint。

[固定 PDF](https://arxiv.org/pdf/2307.05815v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2307.05815v1) · [DOI](https://doi.org/10.48550/arXiv.2307.05815)。PDF 2,114,147 字节，SHA-256 `319119e7a0dd235c67c4c3a608b1b39aa8017e734e2027e29f31fcfc61c5bed4`；PDF 不随库发布。

[图号导航 F1](#f1) · [F2](#f2) · [F4](#f4) · [F5](#f5) · [F9](#f9)

## F1

**非实验图 · 全局NoC拓扑与局部可编程连接对照**

![ObNoCs F1：五路由器树拓扑、红框标局部，右图展开可编程连接。](../assets/arxiv-2023-obnocs-F1-4925e7fb9b2c9643.png)

[原文物理 p2](https://arxiv.org/pdf/2307.05815v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#obnocs-topology-switch)

图注及§1.1：左图是五个路由器组成的示例树形NoC，右图只展开R1的出边变换。红框标示讨论区域，彩色线用于跟踪候选连接。图中标MUX，正文解释为1×4 DEMUX switch抽象；保留两者措辞。右图的四个候选目的地不是四条同时启用的物理通信，也不能从颜色或线长推断带宽、延迟或安全性。

署名：Dipal Halder, Maneesh Merugu, Sandip Ray. ObNoCs: Protecting Network-on-Chip Fabrics Against Reverse-Engineering Attacks. Version: arXiv:2307.05815v1, 11 July 2023, 21-page preprint. DOI: https://doi.org/10.48550/arXiv.2307.05815. Source: https://arxiv.org/pdf/2307.05815v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows, colors and panel markers retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[69, 83, 417, 209]` PDF点；432 dpi；2088×756；PNG SHA-256 `4925e7fb9b2c9643945958b869425f06bf11b38d50a35d9a3876b7f08ae46e64`。

## F2

**非实验图 · 抽象交换模块到两级逻辑实现的局部放大**

![ObNoCs F2：R1输出、两列MUX、Select_Line和四个候选连接端点。](../assets/arxiv-2023-obnocs-F2-8b8454b2eadca0f3.png)

[原文物理 p2](https://arxiv.org/pdf/2307.05815v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#obnocs-topology-switch)

§1.1：F2把F1(b)的抽象切换进一步展开为两级MUX逻辑。彩线区分连接，黑色向上箭头为选择信号，右侧黑色箭头仍只为接口示意。两组图说明逻辑层与实现层的关联，不能由线数、模块数推断有效面积、频率、固定流水线周期或实际保护程度；这些需独立的实现与验证证据。

署名：Dipal Halder, Maneesh Merugu, Sandip Ray. ObNoCs: Protecting Network-on-Chip Fabrics Against Reverse-Engineering Attacks. Version: arXiv:2307.05815v1, 11 July 2023, 21-page preprint. DOI: https://doi.org/10.48550/arXiv.2307.05815. Source: https://arxiv.org/pdf/2307.05815v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows, colors and panel markers retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[91, 266, 396, 445]` PDF点；432 dpi；1830×1074；PNG SHA-256 `8b8454b2eadca0f31205ed82b8a2a4273d0d9f5d02d0f96af7264eaa62754d4d`。

## F4

**非实验图 · 配置控制模块的局部与整片SoC集成示意**

![ObNoCs F4：左侧AP LOAD REG与控制线，右侧SoC互连区中的模块位置。](../assets/arxiv-2023-obnocs-F4-23963d26da98884f.png)

[原文物理 p7](https://arxiv.org/pdf/2307.05815v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#obnocs-topology-switch)

F4(a)展开互连区域中的配置加载寄存器及选择信号；(b)把同一配置模块放入SoC系统边界，左侧输入与互连区的连接并非业务数据通路。正文p8称加载机制为串入并出寄存器，图未给全部位数或完成所需时长。两张图粒度不同，模块位置、选择信号、业务IP连接应分别解读；不能用图中箭头数推断开销或安全性。

署名：Dipal Halder, Maneesh Merugu, Sandip Ray. ObNoCs: Protecting Network-on-Chip Fabrics Against Reverse-Engineering Attacks. Version: arXiv:2307.05815v1, 11 July 2023, 21-page preprint. DOI: https://doi.org/10.48550/arXiv.2307.05815. Source: https://arxiv.org/pdf/2307.05815v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows, colors and panel markers retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[57, 82, 432, 224]` PDF点；432 dpi；2250×852；PNG SHA-256 `23963d26da98884ff38e94ac68411737597d210ce16ab389d69f75a41b08e3c7`。

## F5

**非实验图 · 同一互连背景下七种配置的拓扑小多图对照**

![ObNoCs F5：(a)全局树形互连及R1局部放大，(b)–(g)六种替代配置，保留节点及彩色连接。](../assets/arxiv-2023-obnocs-F5-c179dd019bf7d879.png)

[原文物理 p9](https://arxiv.org/pdf/2307.05815v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-data-paths.md#obnocs-topology-small-multiples)

图注将(a)标作原始拓扑，(b)–(g)为六种替代合法功能拓扑；p10正文称全图展示24种合法拓扑中的七种（含原始），因此不是七个按时序串行阶段，也不是穷举。原图p9底部文字同时提到非功能拓扑，与图注“其余六种合法功能”存在表述张力；p10说明及图注支持六个替代合法例子，不据此判定其余17种或每种功能。局部放大文字列R6，图中节点标R5，p10正文也列R5，保留差异。彩色箭头是连接身份，用相同节点位置隔离变化部分，不是实测带宽或安全性证明。

署名：Dipal Halder, Maneesh Merugu, Sandip Ray. ObNoCs: Protecting Network-on-Chip Fabrics Against Reverse-Engineering Attacks. Version: arXiv:2307.05815v1, 11 July 2023, 21-page preprint. DOI: https://doi.org/10.48550/arXiv.2307.05815. Source: https://arxiv.org/pdf/2307.05815v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 5 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows, colors and panel markers retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[46, 82, 441, 405]` PDF点；432 dpi；2370×1938；PNG SHA-256 `c179dd019bf7d87912344e755156b10428caa176f1cfe56694da64c4b853e7da`。

## F9

**非实验图 · 三套评估目标SoC的硬件组织对照**

![ObNoCs F9：MultiSoC、LUTSoC、FlashSoC三套子系统、路由器与IP节点拓扑。](../assets/arxiv-2023-obnocs-F9-0a4a17b7de1dbc24.png)

[原文物理 p13](https://arxiv.org/pdf/2307.05815v1#page=13) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#obnocs-topology-switch)

图注及评估章节：三套设计均由作者在Quartus Prime/Platform Designer实现的评估对象，正文分别给12、15、16个路由器。颜色/边界把通信、DSP、CPU、调试、内存等子系统分组，粉色圆柱是路由器而非数据库。每套布局和IP配置不同，不能从块形状与占用面积直接推断面积或吞吐，也不是同一SoC的三个连续阶段。对读F12/F13资源图，比较的是相应SoC基线上不同保护级别开销；图F9本身不含测量值。

署名：Dipal Halder, Maneesh Merugu, Sandip Ray. ObNoCs: Protecting Network-on-Chip Fabrics Against Reverse-Engineering Attacks. Version: arXiv:2307.05815v1, 11 July 2023, 21-page preprint. DOI: https://doi.org/10.48550/arXiv.2307.05815. Source: https://arxiv.org/pdf/2307.05815v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 9 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows, colors and panel markers retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[44, 83, 442, 473]` PDF点；432 dpi；2388×2340；PNG SHA-256 `0a4a17b7de1dbc2468502f5d1fe8e6213062a245f15e8eaede566f1b51bacb90`。
