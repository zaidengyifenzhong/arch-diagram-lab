# Beyond Binary Priorities: Multi-Tier SLA Scheduling for Large Language Model Serving

[返回图集](../README.md) · Beyond Binary Priorities · arXiv v1 · 样本外补充

研究对象：多档 SLA 的全局调度、replica 局部调度与运行中 KV 缓存迁移（样本外）。精确来源：arXiv:2608.16336v1, 17 August 2026, 13-page preprint; formal proceedings edition not asserted。

[固定 PDF](https://arxiv.org/pdf/2608.16336v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2608.16336v1) · [DOI](https://doi.org/10.48550/arXiv.2608.16336)。PDF 8,227,400 字节，SHA-256 `4dce2d8b994f62cdabd7e2bbd6b0e1e0a403c379ff4fa976cb7f465ff221b036`；PDF 不随库发布。

[图号导航：F1 调度结构](#f1) · [F2 虚拟容量](#f2) · [F3 解析预算](#f3) · [F4 迁移时序](#f4) · [F5 分档时延 CDF／小提琴](../../docs/experimental-sensitivity.md#beyond-binary-f5)（实验轨）

## F1

**非实验图 · 全局调度与副本局部调度的双层逻辑图**

![Beyond Binary F1：带优先级的请求流、全局 scheduler、多个 Llumlet 与三种箭头。](../assets/arxiv-2026-beyond-binary-F1-4698fe63b9b95bcf.png)

[原文物理 p4](https://arxiv.org/pdf/2608.16336v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#beyond-binary-scheduler-migration)

输入 P0 至 P(K−1) 表示优先级标签而非独立物理网卡，蓝色实线由全局调度器向 Llumlet dispatch，橙虚线回报 freeness，绿色双向虚线代表副本之间的迁移。三种箭头是不同语义，并非同一请求往返。N 是逻辑 replica 数，图中省略号不限定真实拓扑、GPU 数或链路带宽。§3.4 的 Ffull 含 headroom 用于派发和迁移目标，Fnormal 排除 headroom 用于扩缩容；§4.1 说明该实现运行在 Vidur 模拟器中的调度策略，不应把图理解成 Vidur 事件引擎模块或已经部署的物理集群。

署名：Anders Vestrum, Arya Raeesi, Hanna Roed. Beyond Binary Priorities: Multi-Tier SLA Scheduling for Large Language Model Serving. Version: arXiv:2608.16336v1, 17 August 2026, 13-page preprint; formal proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2608.16336. Source: https://arxiv.org/pdf/2608.16336v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from exact arXiv v1 PDF at 432 dpi; original labels, arrows and legend retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[72, 53, 540, 216]` PDF点；432 dpi；2808×978；PNG SHA-256 `4698fe63b9b95bcf03ace9353634e3ed01ef34a654a48fcedf5bcf6440386fba`。

## F2

**非实验图 · 虚拟KV容量构成与freeness定义示例**

![Beyond Binary F2：35%运行占用、15%队首需求、20%优先级余量、30%虚拟剩余，及freeness公式。](../assets/arxiv-2026-beyond-binary-F2-e6771cb00ba26762.png)

[原文物理 p4](https://arxiv.org/pdf/2608.16336v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-data-paths.md#beyond-binary-virtual-capacity)

35%、15%、20%、30%是单个副本的示例，不是实测 GPU 内存占比；§3.2 式(1)以总 KV block 容量 M 减虚拟占用之和，再除以当前运行 batch size B。HoL 需求及 headroom 是虚拟承诺，不是已实际分配的 KV block；图中虚拟余量30%意味着 F=0.30M/B（B>0），不是可直接读出的物理剩余百分比。§3.4 的 Ffull 用于派发和迁移，Fnormal 排除 headroom 用于扩缩容。

署名：Anders Vestrum, Arya Raeesi, Hanna Roed. Beyond Binary Priorities: Multi-Tier SLA Scheduling for Large Language Model Serving. Version: arXiv:2608.16336v1, 17 August 2026, 13-page preprint; formal proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2608.16336. Source: https://arxiv.org/pdf/2608.16336v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from exact arXiv v1 PDF at 432 dpi; original labels and formula retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[70, 395, 296, 520]` PDF点；432 dpi；1356×750；PNG SHA-256 `e6771cb00ba26762673562f4f12b596c08938cfe6e461556c50befa7d951906d`。

## F3

**非实验图 · 优先级余量指数衰减的解析参数示意**

![Beyond Binary F3：四档优先级的容量百分比20.0、7.4、2.7、1.0及指数衰减虚线。](../assets/arxiv-2026-beyond-binary-F3-9e8d19b20a4a56b6.png)

[原文物理 p5](https://arxiv.org/pdf/2608.16336v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-data-paths.md#beyond-binary-virtual-capacity)

§3.3 式(3)固定 K=4、hmax=0.20、λ=1.0，纵轴为每档 headroom Hp/M，四档是公式代入（20e^−p%），不是实验采样；四档全活跃的总预算约31.1% M。式(4)只在相应优先级存在请求时计入该档完整预算，因此单一请求也可触发该档预算；未必四档均有请求，也不是实际占用或隔离收益。虚线只连接指数衰减关系，p 为离散档位。

署名：Anders Vestrum, Arya Raeesi, Hanna Roed. Beyond Binary Priorities: Multi-Tier SLA Scheduling for Large Language Model Serving. Version: arXiv:2608.16336v1, 17 August 2026, 13-page preprint; formal proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2608.16336. Source: https://arxiv.org/pdf/2608.16336v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 3 cropped from exact arXiv v1 PDF at 432 dpi; original labels and formula retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[78, 54, 290, 278]` PDF点；432 dpi；1272×1344；PNG SHA-256 `9e8d19b20a4a56b69a1693e337982c069ca5fb0d2e9d1dd65b81dc2c46225999`。

## F4

**非实验图 · 运行中请求的分段 KV 迁移与提交边界示意**

![Beyond Binary F4：A/B 两实例泳道，两个标注复制阶段、最终 commit、切换后在 B 执行。](../assets/arxiv-2026-beyond-binary-F4-7f258eb568faceca.png)

[原文物理 p5](https://arxiv.org/pdf/2608.16336v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#beyond-binary-scheduler-migration)

源 A 的执行色块横跨 Stage 1–3，前两个橙色箭头写明分块 copy，第三个红箭头与 commit 标记对应，完成后 B 的执行块开始，A 标记 freed；这是一条请求的逻辑状态切换，图中未画每 token 事件。§3.5 正文称运行中请求每 stage 复制固定 KV 块，最终阶段提交到 B，交接有短暂重新入队。示意三个 stage 不是所有请求固定三次复制，正文按 ceil(Br/Bstage) 计算阶段数；图的横轴 time 无数值刻度，因此不能从宽度读毫秒、复制带宽或证明零中断。等待、实际通信量与吞吐须由另图测量。

署名：Anders Vestrum, Arya Raeesi, Hanna Roed. Beyond Binary Priorities: Multi-Tier SLA Scheduling for Large Language Model Serving. Version: arXiv:2608.16336v1, 17 August 2026, 13-page preprint; formal proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2608.16336. Source: https://arxiv.org/pdf/2608.16336v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from exact arXiv v1 PDF at 432 dpi; original labels, arrows and legend retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[315, 55, 540, 181]` PDF点；432 dpi；1350×756；PNG SHA-256 `7f258eb568facecae341d60d6a4fd77ff4989bbfeac46420b4ed3c684f6f28a2`。

同源实验对读：[F6 整体百分位](../../docs/experimental-sensitivity-reliability.md#beyond-binary-f6) · [F7 请求及阶段指标](../../docs/experimental-sensitivity-reliability.md#beyond-binary-f7) · [F8 高斯分布](../../docs/experimental-sensitivity-reliability.md#beyond-binary-f8) · [F9 企业型合成分布](../../docs/experimental-sensitivity-reliability.md#beyond-binary-f9)。F6/F7为低负载10 QPS，F5/F8/F9为1250 QPS；不可混为相同条件。
