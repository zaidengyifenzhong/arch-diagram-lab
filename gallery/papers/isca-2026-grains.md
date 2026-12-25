# GRAINS: Storage-Aware Algorithm-Architecture Co-Design Enabling High-Performance and Low-Cost Graph-Based Genome Analysis

[返回图集](../README.md) · GRAINS · arXiv v1 · 10个非实验图示条目

研究对象：专用加速器与可重构/存内计算平台 / 基因图查询计算型SSD

若贡献涉及跨设备分工，可用总览图明确系统边界、数据路径与工作分配；部件或流水图用于展开关键机制。这是本篇示例，不是必备图模板。

F1/F2 图数据与查询任务 → F3 普通SSD背景硬件 → F6 新部件放置与编号数据流 → F7/F8 图结构查找与分类表示 → F9 主机端查询变换 → F10/F11/F12 SSD内部三类查询；对应F15阶段计时、F16累积消融及F19/F20任务评价。

GRAINS · ISCA 2026正式发表记录已核实（DOI 10.1109/ISCA66397.2026.00066；正式题名语序与预印本不同）；本站图号、物理页、署名和许可仍以arXiv v1为准，未核对出版商版逐图一致性。非实验轨收录F1/F2/F3/F6/F7/F8/F9/F10/F11/F12。

正式题名：*GRAINS: Enabling High-Performance and Low-Cost Graph-Based Genome Analysis via Storage-Aware Algorithm-Architecture Co-Design*；ISCA 2026，pp.785–809。[DOI](https://doi.org/10.1109/ISCA66397.2026.00066) · [会议日程](https://www.iscaconf.org/isca2026/program/) · [ETH 出版记录](https://www.research-collection.ethz.ch/entities/publication/5422dba2-a0db-40d4-8ee4-7f20d55e78ee)。这是书目记录，不是原图来源替换。

同版独立实验轨：[F4 输入规模与存储 I/O](../../docs/experimental-sensitivity-continued.md#grains-f4) · [F5 数据规模与存储 I/O](../../docs/experimental-sensitivity-continued.md#grains-f5) · [F13/F14 查询规模和成本配置](../../docs/experimental-cost-continued.md#grains-f13) · [F15/F16 阶段计时及累积消融](../../docs/experimental-components-continued.md#grains-f15) · [F17 SSD 扩展](../../docs/experimental-sensitivity-reliability.md#grains-f17) · [F18 理想内存](../../docs/experimental-cost-continued.md#grains-f18) · [F19/F20 映射任务对照](../../docs/experimental-cost-continued.md#grains-f19)。同版F1–F20全部收录为10张非实验图、10张实验图，图页审核不代表论文实验复现。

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

## F10

### 图 10

**非实验图 · Offsets局部读取与页内选择路径**

![GRAINS F10：Host、双chunk内部DRAM、控制器、通道、die内Page Buffer与Select。](../assets/arxiv-2606.26468v1-grains-F10-b469e4be58a09af6.png)

[原文物理页 8](https://arxiv.org/pdf/2606.26468v1#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [读图与选图](../../docs/design-data-paths.md#grains-three-lookup-paths)

§7.1：主机批次送入DRAM，一份chunk接收输入、另一份处理Offsets查找；控制器请求相应die，die内对读入页完成轻量处理并选取相关Offsets项，返回目标值而非整页。虚线放大显示die内部Page Buffer和局部逻辑，不表示跨封装网络；编号1–4是正文定位处理动作，不是周期或绝对耗时。双chunk所表达的缓冲关系需正文核实，不能仅由这张结构图断定无限重叠。

署名：Nika Mansouri Ghiasi, Harun Mustafa, Talu Güloglu, Rakesh Nadig, Konstantina Koliogeorgi, Susana Rebolledo Ruiz, Marc Rautmann, Furkan Eris, Mohammad Sadrosadati, Jisung Park, and Onur Mutlu. GRAINS: Storage-Aware Algorithm-Architecture Co-Design Enabling High-Performance and Low-Cost Graph-Based Genome Analysis. arXiv:2606.26468v1, 25 June 2026. Source: https://arxiv.org/abs/2606.26468v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 10 cropped from exact arXiv v1 PDF at 432 dpi; labels and arrows retained; main caption excluded; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 10 cropped from exact arXiv v1 PDF at 432 dpi; labels and arrows retained; main caption excluded; no redraw or recoloring.

## F11

### 图 11

**非实验图 · Strings查询的按die调度与比较机制**

![GRAINS F11：各channel/die对应GST、Light Scheduler、die内shift register与比较单元。](../assets/arxiv-2606.26468v1-grains-F11-9c4f21534ab4c946.png)

[原文物理页 9](https://arxiv.org/pdf/2606.26468v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [读图与选图](../../docs/design-data-paths.md#grains-three-lookup-paths)

§7.2：内部DRAM的GRAINS Scheduler Table按die组织查找记录，调度器按记录发出Strings访问；右侧die内加入用于比较查询和读入Strings窗口的局部逻辑。GST是调度元数据结构，不是die内Page Buffer；两者在不同层级。编号1–4仍是该图的局部动作编号，不应和F10相同数字强行对应，更不能通过框宽推算调度开销。

署名：Nika Mansouri Ghiasi, Harun Mustafa, Talu Güloglu, Rakesh Nadig, Konstantina Koliogeorgi, Susana Rebolledo Ruiz, Marc Rautmann, Furkan Eris, Mohammad Sadrosadati, Jisung Park, and Onur Mutlu. GRAINS: Storage-Aware Algorithm-Architecture Co-Design Enabling High-Performance and Low-Cost Graph-Based Genome Analysis. arXiv:2606.26468v1, 25 June 2026. Source: https://arxiv.org/abs/2606.26468v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 11 cropped from exact arXiv v1 PDF at 432 dpi; labels and arrows retained; main caption excluded; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 11 cropped from exact arXiv v1 PDF at 432 dpi; labels and arrows retained; main caption excluded; no redraw or recoloring.

## F12

### 图 12

**非实验图 · Colors查询的位图、索引和局部选择**

![GRAINS F12：控制器颜色索引及寄存器、各通道Color Bitmap流和die内Select。](../assets/arxiv-2606.26468v1-grains-F12-2ea39e5487755c9e.png)

[原文物理页 9](https://arxiv.org/pdf/2606.26468v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [读图与选图](../../docs/design-data-paths.md#grains-three-lookup-paths)

§7.3：Unitig ID串行送入控制端，Color Bitmap的流式访问帮助形成Color Index，后续Colors查询在die内选取相关部分。虚线标的是位图数据流，非具体PCB走线；Color Index是逻辑查找状态，不是F11中按die保存查询记录的GST。F12中两处编号2对应示意中的多通道位图路径，非独立两个阶段。图本身不提供带宽、错误率下降或三类查询的性能比较。

署名：Nika Mansouri Ghiasi, Harun Mustafa, Talu Güloglu, Rakesh Nadig, Konstantina Koliogeorgi, Susana Rebolledo Ruiz, Marc Rautmann, Furkan Eris, Mohammad Sadrosadati, Jisung Park, and Onur Mutlu. GRAINS: Storage-Aware Algorithm-Architecture Co-Design Enabling High-Performance and Low-Cost Graph-Based Genome Analysis. arXiv:2606.26468v1, 25 June 2026. Source: https://arxiv.org/abs/2606.26468v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 12 cropped from exact arXiv v1 PDF at 432 dpi; labels and arrows retained; main caption excluded; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 12 cropped from exact arXiv v1 PDF at 432 dpi; labels and arrows retained; main caption excluded; no redraw or recoloring.

## F1

### 图 1

**非实验图 · 输入序列与图压缩前后表示**

![GRAINS F1：三条输入序列、重叠k-mer、de Bruijn图及紧凑图。](../assets/arxiv-2606.26468v1-grains-F1-e416c8aee01077cd.png)

[原文物理页 4](https://arxiv.org/pdf/2606.26468v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [读图与选图](../../docs/design-data-paths.md#grains-data-semantics)

§2.2：输入序列按滑动窗口得到k-mer；本例用节点中心de Bruijn图，边由相邻k-mer的k−1重叠表达；紧凑图把非分支路径归为unitig。相同颜色帮助追踪分支来自哪类序列。省略号表示示例未完全枚举，而不是缺测数据。框数减少表达逻辑表示的紧凑化，不等价于实际字节比例、SSD访问次数或吞吐提升。

署名：Nika Mansouri Ghiasi, Harun Mustafa, Talu Güloglu, Rakesh Nadig, Konstantina Koliogeorgi, Susana Rebolledo Ruiz, Marc Rautmann, Furkan Eris, Mohammad Sadrosadati, Jisung Park, and Onur Mutlu. GRAINS: Storage-Aware Algorithm-Architecture Co-Design Enabling High-Performance and Low-Cost Graph-Based Genome Analysis. arXiv:2606.26468v1, 25 June 2026. Source: https://arxiv.org/abs/2606.26468v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from exact arXiv v1 PDF at 432 dpi; labels and arrows retained; main caption excluded; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact arXiv v1 PDF at 432 dpi; labels and arrows retained; main caption excluded; no redraw or recoloring.

## F2

### 图 2

**非实验图 · 图查询任务分类及输入输出关系**

![GRAINS F2：Read Set、K-mers、图数据库和k-mer lookup、两类read mapping。](../assets/arxiv-2606.26468v1-grains-F2-49a71a2e875da080.png)

[原文物理页 4](https://arxiv.org/pdf/2606.26468v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [读图与选图](../../docs/design-data-paths.md#grains-data-semantics)

§2.2：任务包括k-mer集合查找与逐读段映射；映射又分无比对与带比对，后者对候选区域进行进一步序列匹配。图中圆柱表示逻辑图数据库，1/2/3对应任务类别，虽然映射可以复用查询结果，却不是对所有请求规定三个串行阶段。右侧剪贴板为示意输出，没有独立第三方来源标注；此图不提供具体SSD放置或物理传输时间。

署名：Nika Mansouri Ghiasi, Harun Mustafa, Talu Güloglu, Rakesh Nadig, Konstantina Koliogeorgi, Susana Rebolledo Ruiz, Marc Rautmann, Furkan Eris, Mohammad Sadrosadati, Jisung Park, and Onur Mutlu. GRAINS: Storage-Aware Algorithm-Architecture Co-Design Enabling High-Performance and Low-Cost Graph-Based Genome Analysis. arXiv:2606.26468v1, 25 June 2026. Source: https://arxiv.org/abs/2606.26468v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from exact arXiv v1 PDF at 432 dpi; labels and arrows retained; main caption excluded; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact arXiv v1 PDF at 432 dpi; labels and arrows retained; main caption excluded; no redraw or recoloring.

## F8

### 图 8

**非实验图 · 图颜色ID、位图与元数据共享表示**

![GRAINS F8：Strings按颜色排列，位图标记颜色边界，C1/C2/C3指向元数据。](../assets/arxiv-2606.26468v1-grains-F8-d22b7c18cc26d5c5.png)

[原文物理页 7](https://arxiv.org/pdf/2606.26468v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [读图与选图](../../docs/design-data-paths.md#grains-data-semantics)

§5：图颜色指关联的数据库元数据类别，unitig按颜色整理到Strings；Color Bitmap标记新颜色的起始位置，使相邻同色对象共享一次颜色记录。颜色不是数值大小、压力或热度；位图中的1表示类别切换位置而非访问事件次数。图中的彩色块和C1/C2/C3帮助把对象分组，不能仅凭显示的范围推断压缩比。与F12配合看逻辑字段如何参与硬件侧查找。

署名：Nika Mansouri Ghiasi, Harun Mustafa, Talu Güloglu, Rakesh Nadig, Konstantina Koliogeorgi, Susana Rebolledo Ruiz, Marc Rautmann, Furkan Eris, Mohammad Sadrosadati, Jisung Park, and Onur Mutlu. GRAINS: Storage-Aware Algorithm-Architecture Co-Design Enabling High-Performance and Low-Cost Graph-Based Genome Analysis. arXiv:2606.26468v1, 25 June 2026. Source: https://arxiv.org/abs/2606.26468v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 8 cropped from exact arXiv v1 PDF at 432 dpi; labels and arrows retained; main caption excluded; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 8 cropped from exact arXiv v1 PDF at 432 dpi; labels and arrows retained; main caption excluded; no redraw or recoloring.
