# IterSim: Rethinking Training Simulation in the Agent Era

[返回图集](../README.md) · IterSim · arXiv v1 · 样本外补充

研究对象：单 GPU 执行仿真、远端通信进度建模与分布式训练性能重建（样本外）。精确来源：arXiv:2612.21875v1, 14 December 2026, 17-page preprint。

[固定 PDF](https://arxiv.org/pdf/2612.21875v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2612.21875v1) · [DOI](https://doi.org/10.48550/arXiv.2612.21875)。PDF 610,345 字节，SHA-256 `e1756222c21545203ee05fb5970ca75a2c0eaa8ce062d7b2b5907560ddeb0c3d`；PDF 不随库发布。

[图号导航：F2 单 GPU 执行边界](#f2) · [F4 分布式时间重建](#f4)

## F2

**非实验图 · 一块物理 GPU 的本地执行与远端模型控制边界**

![IterSim F2：Target Rank、Offline Prep、Single-GPU Emulation、Tier1/2、物理 GPU 与 PP Stitch。](../assets/arxiv-2026-itersim-F2-5370bb3811a0d4dc.png)

[原文物理 p4](https://arxiv.org/pdf/2612.21875v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#itersim-single-gpu-boundary)

§3–4 灰色表示未经修改的栈/硬件，蓝色为模型执行域；红色斜纹 +Δ 表共享资源争用导致的额外时间示意，非性能测量。目标 r 的原 compute kernels 在一块 H200 或 A100 上实际执行，remote peer readiness 和 transfer service 由采样与校准模型提供。两种 Tier 是互斥选择：Tier1 proxy 保留 launch geometry、HBM traffic 与 service budget；通信 kernel 修改或超校准域时 Tier2 跑 native kernel 的本地逻辑、拦截远端传输，使用校准 link rates，不能理解为真实远端数据已从集群到达。Peer wait 在设备持有 SM slots，保留 compute 与 comm 的并发争用；蓝色虚线是 offline control（采样、gate、link profiles），非网络链路。PP>1 才串行回放不同 stage 之后重建时间，不是单 GPU 能等速运行整个模型；F2 的输出是估计 step time、overlap、peak HBM，图本身不证明准确率。

署名：Yanru Li, Ting Sun, Xiaojie Huang, Zeyu Li, Junfeng Lin, Zongle Huang, Xingyi Li, Zhehao Lin, Guangrong He, ChonLam Lao, Mingyu Gao. IterSim: Rethinking Training Simulation in the Agent Era. Version: arXiv:2612.21875v1, 14 December 2026, 17-page preprint. DOI: https://doi.org/10.48550/arXiv.2612.21875. Source: https://arxiv.org/pdf/2612.21875v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from exact arXiv v1 PDF at 432 dpi; original diagram, labels and panel boundaries retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[53, 71, 558, 241]` PDF点；432 dpi；3030×1020；PNG SHA-256 `5370bb3811a0d4dcd4174c8bb3f2f5937ef3e404c83d47a469cf6e04fce81492`。

## F4

**非实验图 · 冻结的到达间隔与跨 stage 事件图重建**

![IterSim F4：open-loop arrival replay、设备等待与 service、credit-deducted PP stitch。](../assets/arxiv-2026-itersim-F4-1a293cdfa4b06417.png)

[原文物理 p6](https://arxiv.org/pdf/2612.21875v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#itersim-single-gpu-boundary)

§5.2–5.3 与式1：(a) 冻结 δi 是从同域前驱实际 release Rp(i) 到 peer readiness Ai 的模型间隔，不是固定绝对时刻；Si≥max(Ei,Ai)，Ri≥max(Fi,Si+Bi)。Ei 本地进入、Fi payload 完成、Bi Tier1 budget，早到 rank 等尚未就绪的 peer；晚到 rank 无额外 peer wait；CTA 调度与竞争可能进一步延迟。Tier2 用 Ai 锚定各 channel receive schedule 而非单一 Bi。(b) 每个独立 PP stage 顺序在一 GPU 回放时本地已支付 P2P budget，重建时在双方端点扣除 local credit，再通过一个 FIFO message node 只计一次 P2P；consumer 仍可先独立计算再 wait。事件 DAG 最长路径估计整体 step time，假定本地 compute intervals 固定，二次 re-timing 影响不在模型范围。图中条长是关系示意，无物理时间刻度或实测分布。

署名：Yanru Li, Ting Sun, Xiaojie Huang, Zeyu Li, Junfeng Lin, Zongle Huang, Xingyi Li, Zhehao Lin, Guangrong He, ChonLam Lao, Mingyu Gao. IterSim: Rethinking Training Simulation in the Agent Era. Version: arXiv:2612.21875v1, 14 December 2026, 17-page preprint. DOI: https://doi.org/10.48550/arXiv.2612.21875. Source: https://arxiv.org/pdf/2612.21875v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from exact arXiv v1 PDF at 432 dpi; original diagram, labels and panel boundaries retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[319, 74, 559, 241]` PDF点；432 dpi；1440×1002；PNG SHA-256 `1a293cdfa4b0641778634124fc46eb5cc52deb4d110460e2387615749f680f94`。
