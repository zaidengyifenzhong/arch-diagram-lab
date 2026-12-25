# GRAINS: Storage-Aware Algorithm-Architecture Co-Design Enabling High-Performance and Low-Cost Graph-Based Genome Analysis

[返回图集](../README.md) · GRAINS · arXiv v1 · 1个非实验图示条目

研究对象：专用加速器与可重构/存内计算平台 / 基因图查询计算型SSD

若贡献涉及跨设备分工，可用总览图明确系统边界、数据路径与工作分配；部件或流水图用于展开关键机制。这是本篇示例，不是必备图模板。

F6 计算型SSD系统总览与编号数据流

GRAINS · ISCA 2026正式发表记录已核实（DOI 10.1109/ISCA66397.2026.00066；正式题名语序与预印本不同）；本站图号、物理页、署名和许可仍以arXiv v1为准，未核对出版商版逐图一致性。非实验轨当前仅收录F6。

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



