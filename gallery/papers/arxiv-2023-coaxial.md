# A Case for CXL-Centric Server Processors

[返回图集](../README.md) · CoaXiaL · arXiv v1 · 样本外补充

研究对象：以 CXL 替换服务器处理器 DDR 接口的目标内存系统（样本外）。精确来源：arXiv:2305.05033v1, 8 May 2023, 13-page preprint; formal proceedings edition not asserted。

[固定 PDF](https://arxiv.org/pdf/2305.05033v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2305.05033v1) · [DOI](https://doi.org/10.48550/arXiv.2305.05033)。PDF 571,634 字节，SHA-256 `ab69deac5d9dc42f522c686f87f738a83250954abbf35247947426a869a2c98d`；PDF 不随库发布。

[图号导航：F2 排队动机](../../docs/experimental-components.md#coaxial-f2)（实验轨） · [F4 目标硬件](#f4) · [F6 时延分布](../../docs/experimental-sensitivity.md#coaxial-f6)（实验轨）

## F4

**非实验图 · 基线与提案的服务器芯片边缘内存接口对照**

![CoaXiaL F4：上图直接连接 DDR，下面以多个 CXL 接口连接 Type-3 设备及其 DDR 内存，芯片内部保留 cores/caches/NoC 抽象。](../assets/arxiv-2023-coaxial-F4-a17ea20a2eed311e.png)

[原文物理 p5](https://arxiv.org/pdf/2305.05033v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#coaxial-target-architecture)

F4(a) 上半幅为 DDR 基线：芯片边缘 DDR 控制器/接口连到 DIMM；(b) 为 CoaXiaL：相同内部 cores、caches、NoC 的功能抽象外侧换成更密集的 CXL 接口，通过 Type-3 设备访问 DDR 内存。§4 指出普通 Type-3 每通道背后仍由内存控制器管理 DDR5；CPU 实现 CXL.mem，核心缓存功能保持 64B cache line。不是把内存芯片本体改成 CXL，也不是多主机共享池或 CXL switch 拓扑。图中重复框、三点和断边说明接口可扩展，不是确切端口数、引脚配线或芯片面积。§4.2 表2 的 144核／12 DDR 通道产业规模设计点，与§5 表3 的 12核／1 DDR 通道缩小仿真区分；4× 方案为面积约束将 LLC 从 2MB/core 降到 1MB/core，不能称纯接口替换的同缓存容量对照。§4.3 非对称方案另有 Type-3 后接两个 DDR 控制器等假设，不能由这张普通接口图推导。

署名：Albert Cho, Anish Saxena, Moinuddin Qureshi, Alexandros Daglis. A Case for CXL-Centric Server Processors. Version: arXiv:2305.05033v1, 8 May 2023, 13-page preprint; formal proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2305.05033. Source: https://arxiv.org/pdf/2305.05033v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from the exact arXiv v1 PDF at 432 dpi; original panel captions, labels and boundaries retained; numbered main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[312, 181, 562, 400]` PDF点；432 dpi；1500×1314；PNG SHA-256 `a17ea20a2eed311eea9342b66af28687cbcd02967ab03f05c7df6a407ef8a77b`。
