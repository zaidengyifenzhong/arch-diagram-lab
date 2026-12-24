# UNIFERENCE: A Discrete Event Simulation Framework for Developing Distributed AI Models

[返回图集](../README.md) · UNIFERENCE · arXiv v1 · 样本外补充

研究对象：分布式推理的离散事件执行、独立逻辑时钟与通信同步（样本外）。精确来源：arXiv:2603.26469v1, 27 March 2026, 6-page preprint。

[固定 PDF](https://arxiv.org/pdf/2603.26469v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2603.26469v1) · [DOI](https://doi.org/10.48550/arXiv.2603.26469)。PDF 423,379 字节，SHA-256 `0c86b88de8c2611d43979c72b697f9589aad33acddf586d47791f67ab615914b`；PDF 不随库发布。

[图号导航：F1 双时间轴](#f1) · [F2 轨迹对照（实验轨）](../../docs/experimental-time.md#uniference-f2)

## F1

**非实验图 · 宿主串行执行与逻辑设备并行事件的双时间轴**

![UNIFERENCE F1：上方 World/Device/Network 的 Real Time 顺序，下方三个逻辑进程的 Simulation Time。](../assets/arxiv-2026-uniference-F1-64b4feae4b422901.png)

[原文物理 p3](https://arxiv.org/pdf/2603.26469v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#uniference-logical-time)

§III-A–D：分隔线上方 Real Time 是宿主执行顺序示意，World 调度 Device 1/2 的 Attention、MLP 和 Network；下方 Simulation Time 以 Network、Device 1、Device 2 三条逻辑时间线表达事件关系。两设备在模型时间中的 Attention/MLP 可以重叠，但各自 All Gather 与 All Reduce 需要交互就绪，Network 的 Transfer 与它们对应；通信原语或程序指定 yield 点触发同步。正文解释以独立逻辑时钟和因果依赖协调进程，host emulation 中每个设备是宿主内轻量线程，不表示两块真实 GPU 同时执行；实际部署是另一种模式。网络带宽/时延来自用户参数或 profiler，通信模型按活动动态分配带宽。图未画真实物理互连、GPU 资源争用或带刻度的时长，不能由上下条带长度计算模拟加速或硬件收益；静态 slowdown factor 的异构建模局限见 §VI。

署名：Doğaç Eldenk and Stephen Xia. UNIFERENCE: A Discrete Event Simulation Framework for Developing Distributed AI Models. Version: arXiv:2603.26469v1, 27 March 2026, 6-page preprint. DOI: https://doi.org/10.48550/arXiv.2603.26469. Source: https://arxiv.org/pdf/2603.26469v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from exact arXiv v1 PDF at 432 dpi; both timelines, labels and colors retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[322, 49, 553, 112]` PDF点；432 dpi；1386×378；PNG SHA-256 `64b4feae4b42290129f5cea21147c60e54cf2fb97df2faca4347c2526a9efe50`。
