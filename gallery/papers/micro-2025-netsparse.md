# NetSparse: In-Network Acceleration of Distributed Sparse Kernels

[返回图集](../README.md) · NetSparse · MICRO 2025 · 10张非实验图

研究对象：互连、网络接口与数据通路 / SNIC与交换机协同的稀疏通信数据通路

本页仅显示以下非实验图，不包含原论文全部图组。混合图在子图分离复核完成前暂不收录。

版本许可依据：[来源](https://gergerog.github.io/files/micro25-3.pdf#page=1)。源PDF SHA256：`9a5f238a17a19f6f87f1c77c9d33baeed75a6136649870240d9cec3bd556e547`。PDF不随库分发。

## 图号导航

**同版实验对读：** [F10 软件基线校准](../../docs/experimental-sensitivity-reliability.md#netsparse-f10) · [F12 纯通信加速](../../docs/experimental-cost-continued.md#netsparse-f12) · [F13 端到端强扩展](../../docs/experimental-cost-continued.md#netsparse-f13) · [F14 计算和通信分解](../../docs/experimental-components-continued.md#netsparse-f14)。[F15 批大小](../../docs/experimental-sensitivity-reliability.md#netsparse-f15) · [F16 单元数](../../docs/experimental-sensitivity-reliability.md#netsparse-f16) · [F17 拼接等待](../../docs/experimental-sensitivity-reliability.md#netsparse-f17) · [F18 缓存容量](../../docs/experimental-sensitivity-reliability.md#netsparse-f18)；[F19 尾节点](../../docs/experimental-components-continued.md#netsparse-f19) · [F20 功耗面积](../../docs/experimental-components-continued.md#netsparse-f20) · [F21 CPU替代加速器](../../docs/experimental-cost-continued.md#netsparse-f21) · [F22 拓扑](../../docs/experimental-sensitivity-reliability.md#netsparse-f22)。全篇编号 F1–F22 现已按 10 张非实验图与 12 张实验图分类，F11 是模拟系统拓扑而非实测网络；另有数据表未计图。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4) · [F5](#f5) · [F6](#f6) · [F7](#f7) · [F8](#f8) · [F9](#f9) · [F11](#f11)

## F1

[精选练习：矩阵条目与节点间传输是否一对一](../../docs/design-execution.md#netsparse-entry-transfer) · [F4：网卡结构](#f4) · [F6：包内字段](#f6)。

**非实验图 · 稀疏核通信示意**

![图 1：稀疏核通信示意。原论文 NetSparse: In-Network Acceleration of Distributed Sparse Kernels，PDF 第 2 页。](../assets/micro-2025-netsparse-F1-d360ed1ed7f49ff9.png)

[原文物理页 2](https://gergerog.github.io/files/micro25-3.pdf#page=2) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Gerasimos Gerogiannis, Dimitrios Merkouriadis, Charles Block, Annus Zulfiqar, Filippos Tofalos, Muhammad Shahbaz, Josep Torrellas. NetSparse: In-Network Acceleration of Distributed Sparse Kernels. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756076. Version: Exact preserved 17-page conference-layout author PDF. Source: https://gergerog.github.io/files/micro25-3.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F2

**非实验图 · 属性请求生命周期**

![图 2：属性请求生命周期。原论文 NetSparse: In-Network Acceleration of Distributed Sparse Kernels，PDF 第 3 页。](../assets/micro-2025-netsparse-F2-181e4788d1f0c6e2.png)

[原文物理页 3](https://gergerog.github.io/files/micro25-3.pdf#page=3) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Gerasimos Gerogiannis, Dimitrios Merkouriadis, Charles Block, Annus Zulfiqar, Filippos Tofalos, Muhammad Shahbaz, Josep Torrellas. NetSparse: In-Network Acceleration of Distributed Sparse Kernels. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756076. Version: Exact preserved 17-page conference-layout author PDF. Source: https://gergerog.github.io/files/micro25-3.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F3

**非实验图 · NetSparse请求流程**

![图 3：NetSparse请求流程。原论文 NetSparse: In-Network Acceleration of Distributed Sparse Kernels，PDF 第 5 页。](../assets/micro-2025-netsparse-F3-db652f63400776ac.png)

[原文物理页 5](https://gergerog.github.io/files/micro25-3.pdf#page=5) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Gerasimos Gerogiannis, Dimitrios Merkouriadis, Charles Block, Annus Zulfiqar, Filippos Tofalos, Muhammad Shahbaz, Josep Torrellas. NetSparse: In-Network Acceleration of Distributed Sparse Kernels. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756076. Version: Exact preserved 17-page conference-layout author PDF. Source: https://gergerog.github.io/files/micro25-3.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F4

[精选读法：网络接口边界与收发方向](../../docs/design-execution.md#nic-boundaries) · [接着看 F7：请求队列的放行条件](#f7)

**非实验图 · 智能网卡架构**

![图 4：智能网卡架构。原论文 NetSparse: In-Network Acceleration of Distributed Sparse Kernels，PDF 第 5 页。](../assets/micro-2025-netsparse-F4-1fc3e7b46551bd57.png)

[原文物理页 5](https://gergerog.github.io/files/micro25-3.pdf#page=5) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Gerasimos Gerogiannis, Dimitrios Merkouriadis, Charles Block, Annus Zulfiqar, Filippos Tofalos, Muhammad Shahbaz, Josep Torrellas. NetSparse: In-Network Acceleration of Distributed Sparse Kernels. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756076. Version: Exact preserved 17-page conference-layout author PDF. Source: https://gergerog.github.io/files/micro25-3.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F5

**非实验图 · RIG单元微架构**

![图 5：RIG单元微架构。原论文 NetSparse: In-Network Acceleration of Distributed Sparse Kernels，PDF 第 6 页。](../assets/micro-2025-netsparse-F5-b1f5b94d3f5b8955.png)

[原文物理页 6](https://gergerog.github.io/files/micro25-3.pdf#page=6) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Gerasimos Gerogiannis, Dimitrios Merkouriadis, Charles Block, Annus Zulfiqar, Filippos Tofalos, Muhammad Shahbaz, Josep Torrellas. NetSparse: In-Network Acceleration of Distributed Sparse Kernels. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756076. Version: Exact preserved 17-page conference-layout author PDF. Source: https://gergerog.github.io/files/micro25-3.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F6

[精选对读：包内字段与队列放行条件](../../docs/design-execution.md#netsparse-packet-fields) · [F7：队列条件](#f7)。

**非实验图 · 网络协议字段**

![图 6：网络协议字段。原论文 NetSparse: In-Network Acceleration of Distributed Sparse Kernels，PDF 第 7 页。](../assets/micro-2025-netsparse-F6-96942c06a22e11fa.png)

[原文物理页 7](https://gergerog.github.io/files/micro25-3.pdf#page=7) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Gerasimos Gerogiannis, Dimitrios Merkouriadis, Charles Block, Annus Zulfiqar, Filippos Tofalos, Muhammad Shahbaz, Josep Torrellas. NetSparse: In-Network Acceleration of Distributed Sparse Kernels. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756076. Version: Exact preserved 17-page conference-layout author PDF. Source: https://gergerog.github.io/files/micro25-3.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F7

[回看 F4：系统结构与收发路径](#f4) · [结构与队列条件对读](../../docs/design-execution.md#nic-boundaries)；放行条件不是等待时间测量，也不是存储回收流程。

**非实验图 · 请求拼接队列机制**

![图 7：请求拼接队列机制。原论文 NetSparse: In-Network Acceleration of Distributed Sparse Kernels，PDF 第 7 页。](../assets/micro-2025-netsparse-F7-c03ba56f285289d9.png)

[原文物理页 7](https://gergerog.github.io/files/micro25-3.pdf#page=7) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Gerasimos Gerogiannis, Dimitrios Merkouriadis, Charles Block, Annus Zulfiqar, Filippos Tofalos, Muhammad Shahbaz, Josep Torrellas. NetSparse: In-Network Acceleration of Distributed Sparse Kernels. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756076. Version: Exact preserved 17-page conference-layout author PDF. Source: https://gergerog.github.io/files/micro25-3.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F8

[精选对读：交换机结构中的两条分组路径](../../docs/design-execution.md#netsparse-switch-paths) · [F6：字段布局](#f6) · [F7：队列条件](#f7)。

**非实验图 · 交换机分组流**

![图 8：交换机分组流。原论文 NetSparse: In-Network Acceleration of Distributed Sparse Kernels，PDF 第 8 页。](../assets/micro-2025-netsparse-F8-cd541d11f9825863.png)

[原文物理页 8](https://gergerog.github.io/files/micro25-3.pdf#page=8) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Gerasimos Gerogiannis, Dimitrios Merkouriadis, Charles Block, Annus Zulfiqar, Filippos Tofalos, Muhammad Shahbaz, Josep Torrellas. NetSparse: In-Network Acceleration of Distributed Sparse Kernels. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756076. Version: Exact preserved 17-page conference-layout author PDF. Source: https://gergerog.github.io/files/micro25-3.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F9

**非实验图 · 分段属性缓存结构**

![图 9：分段属性缓存结构。原论文 NetSparse: In-Network Acceleration of Distributed Sparse Kernels，PDF 第 9 页。](../assets/micro-2025-netsparse-F9-6ed90615dabc0ae4.png)

[原文物理页 9](https://gergerog.github.io/files/micro25-3.pdf#page=9) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Gerasimos Gerogiannis, Dimitrios Merkouriadis, Charles Block, Annus Zulfiqar, Filippos Tofalos, Muhammad Shahbaz, Josep Torrellas. NetSparse: In-Network Acceleration of Distributed Sparse Kernels. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756076. Version: Exact preserved 17-page conference-layout author PDF. Source: https://gergerog.github.io/files/micro25-3.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F11

[精选：网络尺度与分组省略](../../docs/design-execution.md#netsparse-network-scale) · [F4：网卡边界](#f4) · [F8：交换机管线](#f8)。

**非实验图 · 仿真网络拓扑**

![图 11：仿真网络拓扑。原论文 NetSparse: In-Network Acceleration of Distributed Sparse Kernels，PDF 第 10 页。](../assets/micro-2025-netsparse-F11-0b43923fed66f223.png)

[原文物理页 10](https://gergerog.github.io/files/micro25-3.pdf#page=10) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Gerasimos Gerogiannis, Dimitrios Merkouriadis, Charles Block, Annus Zulfiqar, Filippos Tofalos, Muhammad Shahbaz, Josep Torrellas. NetSparse: In-Network Acceleration of Distributed Sparse Kernels. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756076. Version: Exact preserved 17-page conference-layout author PDF. Source: https://gergerog.github.io/files/micro25-3.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

