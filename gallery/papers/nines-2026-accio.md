# Accio: Rethinking OS-Architecture Co-Design for Next-Gen I/O

[返回图集](../README.md) · Accio

研究对象：处理器与操作系统协同的POSIX I/O快速路径、阻塞恢复及FPGA原型（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf#page=1) · [DOI](https://doi.org/10.4230/OASIcs.NINeS.2026.21)。24页，1,114,539 字节，SHA-256 `2859e57d249fe3991e8e66209b73aca2052eadf70d99be39a809f3141c3f9f9b`；PDF不随库发布。

[F2](#f2) · [F3](#f3) · [F4](#f4)。

正式出版PDF物理p1明确CC BY 4.0；F2、F3为机制图；F4为实验平台连接示意（不是测量结果）；F1/F5–F8为实验结果，已收录于独立实验轨。

**同源实验轨：** [F1 RTT分布](../../docs/experimental-network-interconnect.md#accio-f1) · [F5 频率缩放](../../docs/experimental-network-interconnect.md#accio-f5) · [F6 处理时间断轴](../../docs/experimental-network-interconnect.md#accio-f6) · [F7 CPU使用率](../../docs/experimental-network-interconnect.md#accio-f7) · [F8 多连接CDF](../../docs/experimental-network-interconnect.md#accio-f8)。

## F2

**非实验图 · 跨用户态、内核、CPU和NIC的快路径与阻塞接收**

![左侧两个主机四层泳道及通信链路，右侧阻塞接收方与中断、调度器](../assets/nines-2026-accio-F2-094d7f51485f975e.png)

[原文物理 p7](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-accio)。

§3/F2：左侧是连接已建立、OS已初始化缓冲区及硬件状态后的发送与接收快路径：应用检查I/O Connection Table中的就绪状态，NIC协议卸载和DMA推动数据流。右侧接收线程阻塞时，硬件ready queue提示OS，经中断唤醒，OS恢复上下文，线程再读取数据。不是始终绕过内核；控制面建立连接仍需OS参与。编号表达操作顺序而非时钟周期，虚线分隔角色而非导线；本图不呈现具体延迟。

署名：Amirmohammad Nazari、Rajit Manohar、Robert Soulé. Accio: Rethinking OS-Architecture Co-Design for Next-Gen I/O. NINeS 2026, OASIcs 139, article 21, pp. 21:1–21:24, publisher PDF. DOI: https://doi.org/10.4230/OASIcs.NINeS.2026.21. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf#page=1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · TX缓冲区满时的I/O慢路径**

![同样的四层泳道，旧包发送完成、硬件中断、唤醒、新包DMA与发送](../assets/nines-2026-accio-F3-39de3006466458fc.png)

[原文物理 p8](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-accio)。

§3/F3：应用欲发新数据而TX缓冲区满时先阻塞，NIC完成旧包发送后，专用中断与调度恢复线程，接着发送新包。它与F2(b)同样保留硬件状态表与ready queue，但触发条件由接收数据可用换成发送缓冲区可用；TX Old和TX New是不同操作的包，不是同一包必经的串行传输阶段。

署名：Amirmohammad Nazari、Rajit Manohar、Robert Soulé. Accio: Rethinking OS-Architecture Co-Design for Next-Gen I/O. NINeS 2026, OASIcs 139, article 21, pp. 21:1–21:24, publisher PDF. DOI: https://doi.org/10.4230/OASIcs.NINeS.2026.21. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf#page=1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · FPGA原型与对照服务器实验连接**

![50MHz FPGA、2.6GHz Server 1、Server 2及QSFP连接](../assets/nines-2026-accio-F4-e99647abdd3e428c.png)

[原文物理 p14](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf#page=14) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-accio)。

§8.1/F4：FPGA原型经QSFP连接Server1，Server2也经QSFP连接Server1，后者运行UDP echo；客户端在FPGA或Server2上测量包处理时间，echo端处理归入网络而排除。原型50MHz，服务器2.6GHz是不同设备的频率，§8.1–8.2以软件RTT减去NIC硬件RTT，使用服务器实际平均约2GHz而非图中标称2.6GHz，将FPGA内部处理时间除以40作为估计；另以CoreMark比值200作比较，不是全网络RTT缩放或实测服务器Accio。该图是实验配置，不代表F2机制中硬件模块的物理内部构造。

署名：Amirmohammad Nazari、Rajit Manohar、Robert Soulé. Accio: Rethinking OS-Architecture Co-Design for Next-Gen I/O. NINeS 2026, OASIcs 139, article 21, pp. 21:1–21:24, publisher PDF. DOI: https://doi.org/10.4230/OASIcs.NINeS.2026.21. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf#page=1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
