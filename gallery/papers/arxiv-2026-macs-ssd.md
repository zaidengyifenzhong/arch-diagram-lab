# MACS: One SSD, Many Places to Compute

[返回图集](../README.md) · MACS

研究对象：可编程计算存储SSD、多site I/O数据流与内带宽（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.35765v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.35765v1) · [DOI](https://doi.org/10.48550/arXiv.2612.35765)。10页，2,162,015 字节，SHA-256 `25ad602347cbff8b10628abc8576219991a5d2d493a77c226f80ef6a3fab83ae`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3)。

精确版本页及PDF首页明确CC BY 4.0，正文标CIDR 2027（会议尚未召开），本库按2026预印本版本。F1–F3非实验原图，F4照片仅链接。F3带宽相对设计目标，非已完成整机性能测量，论文表述site原型集成仍属未来工作。

## F1

**非实验图 · 同Parquet-to-Arrow查询的传统计算SSD与MACS比较**

![host/device/flash 双图、f1/f2/f3位置、原始与处理数据、虚线控制流](../assets/arxiv-2026-macs-ssd-F1-e759659cfbf645fc.png)

[原文物理 p1](https://arxiv.org/pdf/2612.35765v1#page=1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-macs-ssd)。

§1：同一查询f2读取Parquet metadata并协调，标准设备由host控制读取和卸载，f1/f3离线/firmware运行；MACS把f2移到Aggregation site，并让f1（过滤）靠近flash、f3（格式转换）靠近DMA沿数据路径处理。颜色区分raw/processed data、虚线是control；数字步骤是查询示例，不是每箭头一次实际DMA或测量字节。

署名：Alberto Lerner、Philippe Bonnet、Kibin Park、Sangjin Lee. MACS: One SSD, Many Places to Compute. arXiv 2612.35765v1. DOI: https://doi.org/10.48550/arXiv.2612.35765. Source: https://arxiv.org/pdf/2612.35765v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.35765v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · Parquet筛选与Arrow生成的逻辑依赖**

![f2读footer与选择page，f1过滤值，f3向host写array；右Parquet row group及metadata](../assets/arxiv-2026-macs-ssd-F2-2722078be436db08.png)

[原文物理 p2](https://arxiv.org/pdf/2612.35765v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-macs-ssd)。

§2.1：f2读footer/page index判断哪些row group可能命中，f1读取/解码/过滤列a并识别匹配行，f3读取列b保留匹配行并写host Arrow buffers。紫色数据箭头与虚控制分开，图以逻辑依赖说明为何协调者也应靠近数据；F3才给硬件site映射。方框大小和连线不意味着必然一次内存读取或物理存储容量。

署名：Alberto Lerner、Philippe Bonnet、Kibin Park、Sangjin Lee. MACS: One SSD, Many Places to Compute. arXiv 2612.35765v1. DOI: https://doi.org/10.48550/arXiv.2612.35765. Source: https://arxiv.org/pdf/2612.35765v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.35765v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · MACS多site硬件抽象与相对带宽配置**

![DMA、Aggregation、Interconnect、Flash、Device memory及PCIe；可编程core、configurable和fixed-function单元](../assets/arxiv-2026-macs-ssd-F3-d4a8f2afc9fa8f48.png)

[原文物理 p4](https://arxiv.org/pdf/2612.35765v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-macs-ssd)。

§3：PCIe前端设为1×，后端flash总能力n×，各site到device memory至少n×，连接Flash/Aggregation/memory的NoC cross-bandwidth至少3n×（设计尺寸关系）。DMA/Aggregation/Flash采用按site角色定制RISC-V控制及辅助固定/可配单元；Interconnect无这类core，为NoC路由。默认NVMe可沿存储路径转发，offload可在内部经过Aggregation或循环而不达host。§7仍需集成各site原型，不把这张结构图及标称比率说成完整可用SSD测得带宽。

署名：Alberto Lerner、Philippe Bonnet、Kibin Park、Sangjin Lee. MACS: One SSD, Many Places to Compute. arXiv 2612.35765v1. DOI: https://doi.org/10.48550/arXiv.2612.35765. Source: https://arxiv.org/pdf/2612.35765v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.35765v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
