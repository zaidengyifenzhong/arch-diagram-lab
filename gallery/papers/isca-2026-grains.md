# GRAINS: Storage-Aware Algorithm-Architecture Co-Design Enabling High-Performance and Low-Cost Graph-Based Genome Analysis

[返回图集](../README.md) · GRAINS · arXiv v1 · 4个非实验图示条目

研究对象：专用加速器与可重构/存内计算平台 / 基因图查询计算型SSD

若贡献涉及跨设备分工，可用总览图明确系统边界、数据路径与工作分配；部件或流水图用于展开关键机制。这是本篇示例，不是必备图模板。

F3 典型SSD背景硬件 → F6 新部件放置与编号数据流 → F7 图结构查找 → F9 主机端查询变换；对应F15阶段计时与F16累积消融。

GRAINS · ISCA 2026正式发表记录已核实（DOI 10.1109/ISCA66397.2026.00066；正式题名语序与预印本不同）；本站图号、物理页、署名和许可仍以arXiv v1为准，未核对出版商版逐图一致性。非实验轨当前收录F3/F6/F7/F9。

正式题名：*GRAINS: Enabling High-Performance and Low-Cost Graph-Based Genome Analysis via Storage-Aware Algorithm-Architecture Co-Design*；ISCA 2026，pp.785–809。[DOI](https://doi.org/10.1109/ISCA66397.2026.00066) · [会议日程](https://www.iscaconf.org/isca2026/program/) · [ETH 出版记录](https://www.research-collection.ethz.ch/entities/publication/5422dba2-a0db-40d4-8ee4-7f20d55e78ee)。这是书目记录，不是原图来源替换。

同版独立实验轨：[F4 输入规模与存储 I/O](../../docs/experimental-sensitivity-continued.md#grains-f4) · [F5 数据规模与存储 I/O](../../docs/experimental-sensitivity-continued.md#grains-f5) · [F13/F14 查询规模和成本配置](../../docs/experimental-cost-continued.md#grains-f13) · [F15/F16 阶段计时及累积消融](../../docs/experimental-components-continued.md#grains-f15) · [F17 SSD 扩展](../../docs/experimental-sensitivity-reliability.md#grains-f17) · [F18 理想内存](../../docs/experimental-cost-continued.md#grains-f18)。

## F6

### 图 6

**非实验图 · 计算型SSD系统总览与数据流图**

![图 6：计算型SSD系统总览与数据流图。GRAINS · arXiv v1，PDF 第 7 页。](../assets/arxiv-2606.26468v1-grains-F6-f5465aed3651a526.png)

[原文物理页 7](https://arxiv.org/pdf/2606.26468v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

[返回设计精选：主机—SSD 边界、元数据位置与编号数据流](../../docs/design-execution.md#grains-host-device)

主机输入查询连接包含 DRAM、FTL、调度器、ISP PE 和各 NAND die 内 PE 的 SSD。 编号箭头依次连接启动、元数据准备、查询传输、图查询、存内处理与结果返回，突出主机/控制器/闪存边界。 这是算法与架构协同的系统示意，不是实际 SSD 布线或实验结果。 固定arXiv版本，不声称与出版社版一致；仅收录本页指定图，不代表其余图已审核或可再分发。

署名：Nika Mansouri Ghiasi, Harun Mustafa, Talu Güloglu, Rakesh Nadig, Konstantina Koliogeorgi, Susana Rebolledo Ruiz, Marc Rautmann, Furkan Eris, Mohammad Sadrosadati, Jisung Park, and Onur Mutlu. GRAINS: Storage-Aware Algorithm-Architecture Co-Design Enabling High-Performance and Low-Cost Graph-Based Genome Analysis. arXiv:2606.26468v1, 25 June 2026. Source: https://arxiv.org/abs/2606.26468v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Cropped from the exact arXiv version PDF and rasterized at 240 dpi; main caption excluded, diagram content unchanged. No endorsement implied.

修改说明：Cropped from the exact arXiv version PDF and rasterized at 240 dpi; main caption excluded, diagram content unchanged.

## F3

### 图 3

**非实验图 · 背景硬件SSD层级及通道共享关系**

![GRAINS F3：DRAM、SSD控制器、通道、封装、Die、Plane与Block层次。](../assets/arxiv-2606.26468v1-grains-F3-c835be66ab4ae316.png)

[原文物理页 4](https://arxiv.org/pdf/2606.26468v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [读图与选图](../../docs/design-data-paths.md#grains-background-mapping)

§2.4：控制器含多个闪存控制器、FTL与核，NAND封装经通道连接；同一channel同时只有一个die与控制器通信，但die可独立操作。右侧是die内部planes和blocks的局部放大，不是额外外接模块或运行轨迹。编号1/2/3是正文的三类资源，非三个执行周期。图是典型SSD背景抽象，非GRAINS新硬件或一款实物SSD的全部配置。

署名：Nika Mansouri Ghiasi, Harun Mustafa, Talu Güloglu, Rakesh Nadig, Konstantina Koliogeorgi, Susana Rebolledo Ruiz, Marc Rautmann, Furkan Eris, Mohammad Sadrosadati, Jisung Park, and Onur Mutlu. GRAINS: Storage-Aware Algorithm-Architecture Co-Design Enabling High-Performance and Low-Cost Graph-Based Genome Analysis. arXiv:2606.26468v1, 25 June 2026. Source: https://arxiv.org/abs/2606.26468v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 3 cropped from exact arXiv v1 PDF at 432 dpi; labels and arrows retained; main caption excluded; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact arXiv v1 PDF at 432 dpi; labels and arrows retained; main caption excluded; no redraw or recoloring.

## F7

### 图 7

**非实验图 · 哈希索引与图结构查找示例**

![GRAINS F7：minimizer经Hash访问Sizes，再定位Offsets与Strings。](../assets/arxiv-2606.26468v1-grains-F7-b23d369e67437a91.png)

[原文物理页 7](https://arxiv.org/pdf/2606.26468v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [读图与选图](../../docs/design-data-paths.md#grains-background-mapping)

§5：示例minimizer经最小完美哈希得到索引h（图中5）；Sizes[h]和Sizes[h+1]给Offsets访问范围，7与9为边界索引，随后两个Offsets值9/118用于定位Strings中的候选位置。这里是在不同逻辑结构中查找地址及序列的示例，非实测访问时序或物理地址。本文借鉴SSHash作为字典，图注未注明第三方图源。

署名：Nika Mansouri Ghiasi, Harun Mustafa, Talu Güloglu, Rakesh Nadig, Konstantina Koliogeorgi, Susana Rebolledo Ruiz, Marc Rautmann, Furkan Eris, Mohammad Sadrosadati, Jisung Park, and Onur Mutlu. GRAINS: Storage-Aware Algorithm-Architecture Co-Design Enabling High-Performance and Low-Cost Graph-Based Genome Analysis. arXiv:2606.26468v1, 25 June 2026. Source: https://arxiv.org/abs/2606.26468v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 7 cropped from exact arXiv v1 PDF at 432 dpi; labels and arrows retained; main caption excluded; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 7 cropped from exact arXiv v1 PDF at 432 dpi; labels and arrows retained; main caption excluded; no redraw or recoloring.

## F9

### 图 9

**非实验图 · 查询划分、排序及紧凑表示流程**

![GRAINS F9：K-mer提取、Sizes lookup、等分范围批处理及排序紧凑。](../assets/arxiv-2606.26468v1-grains-F9-600233b4306ba0ed.png)

[原文物理页 8](https://arxiv.org/pdf/2606.26468v1#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [读图与选图](../../docs/design-data-paths.md#grains-background-mapping)

§6：批次是按Sizes值的不相交范围组织的查询，不是设备编号或时间；排序并紧凑表示共享minimizer的k-mer，减少传输冗余。正文说明前一批的Offsets查找与后一批排序可重叠，但F9四个框本身只画变换过程，没有周期或吞吐轴。硬件位置需回F6查证：输入查询准备在主机侧。

署名：Nika Mansouri Ghiasi, Harun Mustafa, Talu Güloglu, Rakesh Nadig, Konstantina Koliogeorgi, Susana Rebolledo Ruiz, Marc Rautmann, Furkan Eris, Mohammad Sadrosadati, Jisung Park, and Onur Mutlu. GRAINS: Storage-Aware Algorithm-Architecture Co-Design Enabling High-Performance and Low-Cost Graph-Based Genome Analysis. arXiv:2606.26468v1, 25 June 2026. Source: https://arxiv.org/abs/2606.26468v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 9 cropped from exact arXiv v1 PDF at 432 dpi; labels and arrows retained; main caption excluded; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 9 cropped from exact arXiv v1 PDF at 432 dpi; labels and arrows retained; main caption excluded; no redraw or recoloring.
