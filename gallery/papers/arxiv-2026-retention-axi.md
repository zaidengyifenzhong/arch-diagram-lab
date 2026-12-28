# Retention-Aware RISC-V ISA Extension and Memory Controller on FPGA for MLC NVM

[返回图集](../README.md) · Retention-AXI

研究对象：可选择数据保留时间的RISC-V/AXI存储控制器、缓存行状态与位级转置（样本外）。

[精确PDF](https://arxiv.org/pdf/2608.06725v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2608.06725v1) · [DOI](https://doi.org/10.48550/arXiv.2608.06725)。16页，5,508,817 字节，SHA-256 `aefaa6746a41bb2e6634be412568c6b855276174ce99442c32df302baf3892de`；PDF不随库发布。

[F3](#f3) · [F5](#f5) · [F7](#f7) · [F8](#f8)。

精确 [arXiv:2608.06725v1 摘要页](https://arxiv.org/abs/2608.06725v1) 明确 CC BY 4.0；PDF未见冲突条款。收录F3/F5/F7/F8自有机制图；F8嵌入原作者Mina Ibrahim的本科论文演示页文字层，保留论文中的可见图示，署名含该作者。F1含设备图标，F2含背景器件图与引文，F4/F9装置照片，F6代码片段、F10泛化编译过程图均仅原文链接，不计图库。F11–F15为实证/波形/综合输出。样本外预印本，未宣称正式发表或运行FPGA实验。

## F3

**非实验图 · AXI到NVM控制器的模块职责与边界**

![nvRAM IP包围AXI converter和memory driver，五个AXI通道及FSM/Next State](../assets/arxiv-2026-retention-axi-F3-75e110e6542aefd3.png)

[原文物理 p5](https://arxiv.org/pdf/2608.06725v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-retention-axi)。

§4.1/F3：AXI converter承接处理器侧地址、数据、响应等通道，FSM控制协议/设备时序，Memory Driver与原型PCB上的NVM芯片交互。灰色外框标nvRAM IP，而不是整块SoC或所有存储介质。箭头显示接口与控制关系，不表示测量延迟，也没有画出所有信号位宽。正文说明AXI数据32bit、此NVM接口16bit，两半字分步处理，F5展示状态路径。

署名：Mina Ibrahim、Martel Shokry、Lokesh Siddhu、Lars Bauer、Hassan Nassar、Jörg Henkel. Retention-Aware RISC-V ISA Extension and Memory Controller on FPGA for MLC NVM. arXiv:2608.06725v1 (2026-08-07), exact 16-page preprint. DOI: https://doi.org/10.48550/arXiv.2608.06725. Source: https://arxiv.org/pdf/2608.06725v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; arXiv version-specific abstract license https://arxiv.org/abs/2608.06725v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · AXI控制状态机的上下半字与burst路径**

![idle、write low/up/wait/burst、read low/up/wait/burst与有向状态连接](../assets/arxiv-2026-retention-axi-F5-527e1e4333da3477.png)

[原文物理 p6](https://arxiv.org/pdf/2608.06725v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-retention-axi)。

§4.1/F5：32bit AXI字拆到16bit设备接口，low/up处理低高半字，读写有独立分支，wait/burst分别反映等待与连续传输路径。正文指出可跳过不需要的半字处理，并支持burst；图仅画状态连接而非所有转移的精确守卫，颜色语义未在图注明示。100MHz时钟使一个FSM时钟周期10ns，但访问总耗时依赖路径和等待，不等于数方框。

署名：Mina Ibrahim、Martel Shokry、Lokesh Siddhu、Lars Bauer、Hassan Nassar、Jörg Henkel. Retention-Aware RISC-V ISA Extension and Memory Controller on FPGA for MLC NVM. arXiv:2608.06725v1 (2026-08-07), exact 16-page preprint. DOI: https://doi.org/10.48550/arXiv.2608.06725. Source: https://arxiv.org/pdf/2608.06725v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; arXiv version-specific abstract license https://arxiv.org/abs/2608.06725v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F7

**非实验图 · fast-store缓存行标志驱动地址路由**

![四段Fast/Slow、地址MSB改写与AXI慢/快外围、SRAM可配置延迟示意](../assets/arxiv-2026-retention-axi-F7-99a40d97a928531b.png)

[原文物理 p8](https://arxiv.org/pdf/2608.06725v1#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-retention-axi)。

§4.2.1/F7：write-back cache每行四个double words，分别附fast-store flag，四个全部为fast才把地址MSB置1并转发整行至fast peripheral；任一slow则维持地址不变走slow peripheral。图中带可配置delay的SRAM表示原型中的时序实现安排，不表示实测NVM保留时间。示例行256bit与地址窗口是本文设计的选择，不是通用RISC-V规则。

署名：Mina Ibrahim、Martel Shokry、Lokesh Siddhu、Lars Bauer、Hassan Nassar、Jörg Henkel. Retention-Aware RISC-V ISA Extension and Memory Controller on FPGA for MLC NVM. arXiv:2608.06725v1 (2026-08-07), exact 16-page preprint. DOI: https://doi.org/10.48550/arXiv.2608.06725. Source: https://arxiv.org/pdf/2608.06725v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; arXiv version-specific abstract license https://arxiv.org/abs/2608.06725v1. Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F8

**非实验图 · 按位重要性写入的矩阵转置视图**

![Normal和Transposed view、同索引位列与slow/fast写入策略示意](../assets/arxiv-2026-retention-axi-F8-037dffd7dd8edf42.png)

[原文物理 p9](https://arxiv.org/pdf/2608.06725v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-retention-axi)。

§4.3/F8：原型外围缓冲的实际描述为64×64矩阵，图用省略后的少量行列举例；普通视图按行，转置视图按列聚集多个字中同索引bit，同列可选统一write mode。读时可逆转置，读写模式的两个独立单bit寄存器控制；外围标为non-cacheable避免不同视图访问产生陈旧缓存。图中具体列分配是选择策略示例，不表示测得retention时长或所有数据的MSB总必须slow。

署名：Mina Ibrahim、Martel Shokry、Lokesh Siddhu、Lars Bauer、Hassan Nassar、Jörg Henkel. Retention-Aware RISC-V ISA Extension and Memory Controller on FPGA for MLC NVM. arXiv:2608.06725v1 (2026-08-07), exact 16-page preprint. DOI: https://doi.org/10.48550/arXiv.2608.06725. Source: https://arxiv.org/pdf/2608.06725v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; arXiv version-specific abstract license https://arxiv.org/abs/2608.06725v1. Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
