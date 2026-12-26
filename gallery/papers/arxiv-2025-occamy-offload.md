# Taming Offload Overheads in a Massively Parallel Open-Source RISC-V MPSoC: Analysis and Optimization

[返回图集](../README.md) · Occamy Offload · arXiv v1 · 样本外补充

研究对象：Occamy RISC-V异构SoC内的主机offload、互连多播与完成同步（样本外）。

[精确PDF](https://arxiv.org/pdf/2505.05911v1) · [版本及 CC BY-SA 4.0 声明](https://arxiv.org/abs/2505.05911v1) · [DOI](https://doi.org/10.48550/arXiv.2505.05911)。13页，2,184,734 字节，SHA-256 `c0595246cc5d230d3f89f7e8fc030de4c0a4f8eaeda5c994a16000a63ddb47fd`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4) · [F5](#f5) · [F6](#f6) · [实验轨](../../experimental/credits-arxiv-2025-occamy-offload.md)。

F1–F6 为完整非实验架构与机制图（F1为文中基于ARM GIC规范的抽象示意，F3按观测定性绘制而非实测刻度trace）；F7–F12为独立实验轨。13页v1全12张已分类。CC BY-SA 4.0，裁切栅格化版本及改编作品按同许可共享。

## F1

**非实验图 · GIC规范中的中断分发抽象**

![F1 Distributor、Redistributor、CPU interface与处理元素PE的抽象连接。](../assets/arxiv-2025-occamy-offload-F1-5b0f3acc48a676c5.png)

[原文物理 p3](https://arxiv.org/pdf/2505.05911v1#page=3) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [精选读法](../../docs/design-data-paths.md#occamy-offload-from-topology-to-phases)。

§2.3结合ARM GIC架构规范描述标准中断分发，左侧Distributor、Redistributor与右侧CPU接口/处理元素给出抽象连接。并非Occamy中使用的CLINT/MCIP路径，也不是对特定ARM芯片物理布线或中断延迟的测量。正文引用了规范，图内无独立第三方图源署名。

署名：Luca Colagrande、Luca Benini. Taming Offload Overheads in a Massively Parallel Open-Source RISC-V MPSoC: Analysis and Optimization. arXiv:2505.05911v1, 9 May 2025, 13-page preprint. DOI: https://doi.org/10.48550/arXiv.2505.05911. Source: https://arxiv.org/pdf/2505.05911v1. CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/; exact version page https://arxiv.org/abs/2505.05911v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0.

## F2

**非实验图 · 主机与加速器簇、窄/宽互连分层的目标硬件**

![F2 CVA6、64/512bit AXI XBAR、scratchpad、多个quadrant与cluster的分层展开。](../assets/arxiv-2025-occamy-offload-F2-b69dd78834907b3a.png)

[原文物理 p4](https://arxiv.org/pdf/2505.05911v1#page=4) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [精选读法](../../docs/design-data-paths.md#occamy-offload-from-topology-to-phases)。

§3.1：文中配置单CVA6加288个Snitch核，32簇组织为8个quadrant，每quadrant四簇。每簇共享TCDM由32个4KiB bank组成，有8个计算核与DMA用途的核；64位narrow网络处理配置和常规数据访问，512位wide网络服务宽数据及I$/DMA等。图用嵌套边界放大cluster内部；宽度是总线位宽，不代表实测带宽。

署名：Luca Colagrande、Luca Benini. Taming Offload Overheads in a Massively Parallel Open-Source RISC-V MPSoC: Analysis and Optimization. arXiv:2505.05911v1, 9 May 2025, 13-page preprint. DOI: https://doi.org/10.48550/arXiv.2505.05911. Source: https://arxiv.org/pdf/2505.05911v1. CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/; exact version page https://arxiv.org/abs/2505.05911v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0.

## F3

**非实验图 · 按观察定性绘制的offload A–I阶段时序**

![F3 2簇Occamy 19条hart轨道，A–I阶段及虚线中断延迟、红色barrier。](../assets/arxiv-2025-occamy-offload-F3-b3566b39c99a4088.png)

[原文物理 p5](https://arxiv.org/pdf/2505.05911v1#page=5) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [精选读法](../../docs/design-data-paths.md#occamy-offload-from-topology-to-phases)。

图注明确Segments drawn to qualitatively reflect actual observations；图中Hart0是host，其他轨道为两簇执行资源，A–I对应发送job信息、唤醒、获取指针／参数／操作数、执行、写回、完成通知、host恢复。虚线示意中断触发与接收延迟，红线为同步barrier。不同hart开始位置非同时，但无定量时间刻度，不能用像素长短推导速度比；F11是RTL模拟的阶段运行时间统计。

署名：Luca Colagrande、Luca Benini. Taming Offload Overheads in a Massively Parallel Open-Source RISC-V MPSoC: Analysis and Optimization. arXiv:2505.05911v1, 9 May 2025, 13-page preprint. DOI: https://doi.org/10.48550/arXiv.2505.05911. Source: https://arxiv.org/pdf/2505.05911v1. CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/; exact version page https://arxiv.org/abs/2505.05911v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0.

## F4

**非实验图 · 4×4 AXI交叉开关的地址解码及多路选择**

![F4 四master/slave、address decode、axi demux/mux及彩色互连。](../assets/arxiv-2025-occamy-offload-F4-f3e8b7d4016ba444.png)

[原文物理 p6](https://arxiv.org/pdf/2505.05911v1#page=6) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [精选读法](../../docs/design-data-paths.md#occamy-offload-from-topology-to-phases)。

§4.2：master连接slave port，目标端slave连接master port；解码依据请求地址与地址映射选择目标，demux转发、mux仲裁。彩色线显示结构连接而非记录某一周期同时活跃的四组事务。作者基于现有XBAR架构讨论多播扩展；图不提供吞吐、拥塞或实际布线信息。

署名：Luca Colagrande、Luca Benini. Taming Offload Overheads in a Massively Parallel Open-Source RISC-V MPSoC: Analysis and Optimization. arXiv:2505.05911v1, 9 May 2025, 13-page preprint. DOI: https://doi.org/10.48550/arXiv.2505.05911. Source: https://arxiv.org/pdf/2505.05911v1. CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/; exact version page https://arxiv.org/abs/2505.05911v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0.

## F5

**非实验图 · 地址位域和mask的多地址编码算例**

![F5 32位address和mask的位域示意，quadrant idx与cluster idx分别括出。](../assets/arxiv-2025-occamy-offload-F5-6adbc3865b847ccf.png)

[原文物理 p6](https://arxiv.org/pdf/2505.05911v1#page=6) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [精选读法](../../docs/design-data-paths.md#occamy-offload-from-topology-to-phases)。

§4.2：在文中多播写请求的编码中，mask为1的地址位被视为不关心，在匹配目的地址时可取0或1。因此用mask表达多个在相关位不同的目的位置。图中quadrant和cluster字段展示Occamy的地址空间布局，不是二进制统计，也不是通用地址位域规范。

署名：Luca Colagrande、Luca Benini. Taming Offload Overheads in a Massively Parallel Open-Source RISC-V MPSoC: Analysis and Optimization. arXiv:2505.05911v1, 9 May 2025, 13-page preprint. DOI: https://doi.org/10.48550/arXiv.2505.05911. Source: https://arxiv.org/pdf/2505.05911v1. CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/; exact version page https://arxiv.org/abs/2505.05911v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0.

## F6

**非实验图 · job completion unit的寄存器与计数比较逻辑**

![F6 Offload、Arrivals、MSIP寄存器和写入、比较与完成标志电路逻辑。](../assets/arxiv-2025-occamy-offload-F6-c2905b4c02c20757.png)

[原文物理 p7](https://arxiv.org/pdf/2505.05911v1#page=7) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [精选读法](../../docs/design-data-paths.md#occamy-offload-from-topology-to-phases)。

§4.3：host为所选簇数量配置Offload寄存器，各簇完成时使Arrivals计数递增，达到指定数量才标job done；MSIP用于通知host，完成后计数复位以备下一job。图为逻辑电路抽象，寄存器位宽是所选配置的实现细节，没有给出总面积、功耗或时序闭合实测；对读F11(H)的完成通知运行时间。

署名：Luca Colagrande、Luca Benini. Taming Offload Overheads in a Massively Parallel Open-Source RISC-V MPSoC: Analysis and Optimization. arXiv:2505.05911v1, 9 May 2025, 13-page preprint. DOI: https://doi.org/10.48550/arXiv.2505.05911. Source: https://arxiv.org/pdf/2505.05911v1. CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/; exact version page https://arxiv.org/abs/2505.05911v1. Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0. No endorsement implied.

修改说明：Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0.
