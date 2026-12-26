# TeraPool: A Physical Design Aware, 1024 RISC-V Cores Shared-L1-Memory Scaled-up Cluster Design with High Bandwidth Main Memory Link

[返回图集](../README.md) · TeraPool · arXiv v1 · 样本外补充

研究对象：1024核RISC-V共享L1存储集群、三级互连与高带宽主存接口（样本外）。

[精确PDF](https://arxiv.org/pdf/2603.01629v1) · [版本及 CC BY-NC-SA 4.0 声明](https://arxiv.org/abs/2603.01629v1) · [DOI](https://doi.org/10.48550/arXiv.2603.01629)。14页，19,109,272 字节，SHA-256 `2dd30d29e568120584df36965f25f185c77e167a71d62700c07a3695b894a260`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F4](#f4) · [F5](#f5) · [F6](#f6) · [F7](#f7) · [F8](#f8) · [实验轨](../../experimental/credits-arxiv-2026-terapool.md)。

F1/F2/F4–F8为非实验架构／机制原图；F8右侧为零负载层级访问周期的确定性示意，不是随机请求trace或测量分布。F3/F9–F14为独立实验轨，F10是EDA布局布线输出而非制造后芯片照片。14张均已分类。v1记录明确CC BY-NC-SA 4.0；仅非商业用途，改编须同许可。PDF首页有投稿后可能转让版权的提示，不声称与正式期刊PDF一致。

## F1

**非实验图 · 共享L1集群scale-up与多集群scale-out对比**

![F1(a)共享L1/core及本地NoC整体扩容；(b)增加多个集群并由global NoC连接。](../assets/arxiv-2026-terapool-F1-47a0f13e8da366d4.png)

[原文物理 p2](https://arxiv.org/pdf/2603.01629v1#page=2) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [精选读法](../../docs/design-data-paths.md#terapool-shared-l1-and-hbm)。

§2.1/2.2：scale-up扩大同一共享L1集群、核心与bank都增加；scale-out增加独立集群数，并通过全局NoC交换数据。图中块大小和格数为示意，不代表精确规模、面积比例或延迟。差别在数据共享范围和跨集群复制/同步需求，后续F3及分析比较才提供物理约束证据。

署名：Yichao Zhang、Marco Bertuletti、Chi Zhang、Samuel Riedel、Diyou Shen、Bowen Wang、Alessandro Vanelli-Coralli、Luca Benini. TeraPool: A Physical Design Aware, 1024 RISC-V Cores Shared-L1-Memory Scaled-up Cluster Design with High Bandwidth Main Memory Link. arXiv:2603.01629v1, 2 March 2026, 14-page author PDF with IEEE TC header; not asserted publisher-identical. DOI: https://doi.org/10.48550/arXiv.2603.01629. Source: https://arxiv.org/pdf/2603.01629v1. CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/; exact version page https://arxiv.org/abs/2603.01629v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Noncommercial use only; cropped raster and adaptations under CC BY-NC-SA 4.0. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Noncommercial use only; cropped raster and adaptations under CC BY-NC-SA 4.0.

## F2

**非实验图 · Tile Building Block与logarithmic-staged crossbar互连**

![F2 Tile含N计算核、K个L1 bank、O路out-tile端口，上方分级树状互连。](../assets/arxiv-2026-terapool-F2-4a766bd1a74da3ca.png)

[原文物理 p3](https://arxiv.org/pdf/2603.01629v1#page=3) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [精选读法](../../docs/design-data-paths.md#terapool-shared-l1-and-hbm)。

§3：每个Tile内部N个core及K个分布式bank通过本地crossbar连接，O个端口提供跨Tile互连。上方示意logarithmic-staged互连中routing/arbitration树交错，用组合复用/解复用实现；右侧Hier Interco连接M Tiles。符号是参数化模型，不是最终1024核布局图；端口乘积描述结构，不代表运行时功率/带宽。

署名：Yichao Zhang、Marco Bertuletti、Chi Zhang、Samuel Riedel、Diyou Shen、Bowen Wang、Alessandro Vanelli-Coralli、Luca Benini. TeraPool: A Physical Design Aware, 1024 RISC-V Cores Shared-L1-Memory Scaled-up Cluster Design with High Bandwidth Main Memory Link. arXiv:2603.01629v1, 2 March 2026, 14-page author PDF with IEEE TC header; not asserted publisher-identical. DOI: https://doi.org/10.48550/arXiv.2603.01629. Source: https://arxiv.org/pdf/2603.01629v1. CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/; exact version page https://arxiv.org/abs/2603.01629v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Noncommercial use only; cropped raster and adaptations under CC BY-NC-SA 4.0. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Noncommercial use only; cropped raster and adaptations under CC BY-NC-SA 4.0.

## F4

**非实验图 · Snitch Core-Complex中LSU与浮点单元的数据路径**

![F4 FP子系统与Snitch core、scoreboard、out-of-order LSU transaction table的连接。](../assets/arxiv-2026-terapool-F4-dabe145853cb693d.png)

[原文物理 p6](https://arxiv.org/pdf/2603.01629v1#page=6) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [精选读法](../../docs/design-data-paths.md#terapool-shared-l1-and-hbm)。

§4.1：PE为单发射、单级RISC-V Snitch；FP子系统与整数、取指/译码及LSU分别配合，图例区分data response、data request、instruction cache。事务表用于追踪未完成load/store，scoreboard处理数据相关；LSU可以乱序处理访存事务，不应把该特征扩张为核心支持通用乱序发射。

署名：Yichao Zhang、Marco Bertuletti、Chi Zhang、Samuel Riedel、Diyou Shen、Bowen Wang、Alessandro Vanelli-Coralli、Luca Benini. TeraPool: A Physical Design Aware, 1024 RISC-V Cores Shared-L1-Memory Scaled-up Cluster Design with High Bandwidth Main Memory Link. arXiv:2603.01629v1, 2 March 2026, 14-page author PDF with IEEE TC header; not asserted publisher-identical. DOI: https://doi.org/10.48550/arXiv.2603.01629. Source: https://arxiv.org/pdf/2603.01629v1. CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/; exact version page https://arxiv.org/abs/2603.01629v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Noncommercial use only; cropped raster and adaptations under CC BY-NC-SA 4.0. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Noncommercial use only; cropped raster and adaptations under CC BY-NC-SA 4.0.

## F5

**非实验图 · Tile内计算复合体、TCDM与local/remote互连**

![F5 八个core-complex、共享FP-DIVSQRT、L1 I$、32个TCDM bank及local/remote req-resp X-BAR。](../assets/arxiv-2026-terapool-F5-3197664f5a75e831.png)

[原文物理 p6](https://arxiv.org/pdf/2603.01629v1#page=6) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [精选读法](../../docs/design-data-paths.md#terapool-shared-l1-and-hbm)。

§4.2：每Tile八个CC，两个共享FP-DIVSQRT单元；共享L1 I$与32-bank TCDM。local crossbar提供1-cycle本地访问，远端request/response经第二crossbar与更高层互连连接，不能由局部一周期推论远端相同。remote arbiter与端口重复标记体现层级路由资源，非实测访问率。

署名：Yichao Zhang、Marco Bertuletti、Chi Zhang、Samuel Riedel、Diyou Shen、Bowen Wang、Alessandro Vanelli-Coralli、Luca Benini. TeraPool: A Physical Design Aware, 1024 RISC-V Cores Shared-L1-Memory Scaled-up Cluster Design with High Bandwidth Main Memory Link. arXiv:2603.01629v1, 2 March 2026, 14-page author PDF with IEEE TC header; not asserted publisher-identical. DOI: https://doi.org/10.48550/arXiv.2603.01629. Source: https://arxiv.org/pdf/2603.01629v1. CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/; exact version page https://arxiv.org/abs/2603.01629v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Noncommercial use only; cropped raster and adaptations under CC BY-NC-SA 4.0. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Noncommercial use only; cropped raster and adaptations under CC BY-NC-SA 4.0.

## F6

**非实验图 · 4 Group×4 SubGroup×8 Tile的千核互连层次**

![F6 Cluster层级示意，四Group、每Group四SG、每SG八Tile；8×8/32×32跨层互连及7/9/11周期。](../assets/arxiv-2026-terapool-F6-c7221211bf7770e7.png)

[原文物理 p6](https://arxiv.org/pdf/2603.01629v1#page=6) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [精选读法](../../docs/design-data-paths.md#terapool-shared-l1-and-hbm)。

§3.2及4.3：每Tile8 PE，8 Tile/SG、4 SG/Group、4 Group/Cluster，总数8×8×4×4=1024。数字表示层级路径的配置延迟；local tile1、同SG3、同Group5、remote Group7/9/11取决于spill registers及频率权衡。图注的layout view为层级连接抽象，不是F10 EDA工具实际PnR布局，也不能据此计算真实负载AMAT。

署名：Yichao Zhang、Marco Bertuletti、Chi Zhang、Samuel Riedel、Diyou Shen、Bowen Wang、Alessandro Vanelli-Coralli、Luca Benini. TeraPool: A Physical Design Aware, 1024 RISC-V Cores Shared-L1-Memory Scaled-up Cluster Design with High Bandwidth Main Memory Link. arXiv:2603.01629v1, 2 March 2026, 14-page author PDF with IEEE TC header; not asserted publisher-identical. DOI: https://doi.org/10.48550/arXiv.2603.01629. Source: https://arxiv.org/pdf/2603.01629v1. CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/; exact version page https://arxiv.org/abs/2603.01629v1. Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Noncommercial use only; cropped raster and adaptations under CC BY-NC-SA 4.0. No endorsement implied.

修改说明：Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Noncommercial use only; cropped raster and adaptations under CC BY-NC-SA 4.0.

## F7

**非实验图 · HBML的分层AXI4与模块化DMA前中后端**

![F7 从系统接口与HBM2E到Group/SubGroup/Tile的分层AXI4，DMA frontend、midend、backend。](../assets/arxiv-2026-terapool-F7-f5cf728d6020c455.png)

[原文物理 p7](https://arxiv.org/pdf/2603.01629v1#page=7) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [精选读法](../../docs/design-data-paths.md#terapool-shared-l1-and-hbm)。

§5.1/5.2：统一物理地址空间允许程序以单一DMA接口指定源、目的和长度，frontend向midend提交，midend按SubGroup的L1地址边界拆成子任务，backend负责L2与AXI4系统互连之间传输并连接L1 SPM bank。图中的多个backend为分布式数据路径，控制面仍统一。标称接口宽度和master数不等价于F9测量的有效带宽。

署名：Yichao Zhang、Marco Bertuletti、Chi Zhang、Samuel Riedel、Diyou Shen、Bowen Wang、Alessandro Vanelli-Coralli、Luca Benini. TeraPool: A Physical Design Aware, 1024 RISC-V Cores Shared-L1-Memory Scaled-up Cluster Design with High Bandwidth Main Memory Link. arXiv:2603.01629v1, 2 March 2026, 14-page author PDF with IEEE TC header; not asserted publisher-identical. DOI: https://doi.org/10.48550/arXiv.2603.01629. Source: https://arxiv.org/pdf/2603.01629v1. CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/; exact version page https://arxiv.org/abs/2603.01629v1. Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Noncommercial use only; cropped raster and adaptations under CC BY-NC-SA 4.0. No endorsement implied.

修改说明：Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Noncommercial use only; cropped raster and adaptations under CC BY-NC-SA 4.0.

## F8

**非实验图 · 混合地址映射与层次访问的零负载周期示意**

![F8(a)顺序／交错L1 bank区域与HBM2E通道映射；(b)local至remote Group的零负载访问路径周期。](../assets/arxiv-2026-terapool-F8-060e75f62cd32276.png)

[原文物理 p8](https://arxiv.org/pdf/2603.01629v1#page=8) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [精选读法](../../docs/design-data-paths.md#terapool-shared-l1-and-hbm)。

§5.4：4MiB L1 SPM默认分512KiB顺序区与3.5MiB交错区，可在设计时配置；顺序区就近分配、交错区分散访问。正文明确右图为随机访问地址时的zero-load latency示意，用层级线条和周期数说明距离，未显示样本频数或负载扫描。不是实测带宽或AMAT分布，也不意味不同地址区域完全没有竞争；对读F9的传输实验。

署名：Yichao Zhang、Marco Bertuletti、Chi Zhang、Samuel Riedel、Diyou Shen、Bowen Wang、Alessandro Vanelli-Coralli、Luca Benini. TeraPool: A Physical Design Aware, 1024 RISC-V Cores Shared-L1-Memory Scaled-up Cluster Design with High Bandwidth Main Memory Link. arXiv:2603.01629v1, 2 March 2026, 14-page author PDF with IEEE TC header; not asserted publisher-identical. DOI: https://doi.org/10.48550/arXiv.2603.01629. Source: https://arxiv.org/pdf/2603.01629v1. CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/; exact version page https://arxiv.org/abs/2603.01629v1. Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Noncommercial use only; cropped raster and adaptations under CC BY-NC-SA 4.0. No endorsement implied.

修改说明：Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Noncommercial use only; cropped raster and adaptations under CC BY-NC-SA 4.0.
