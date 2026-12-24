# BlockLLM: Multi-tenant Finer-grained Serving for Large Language Models

[返回图集](../README.md) · BlockLLM · arXiv v2 · 样本外补充

研究对象：机器学习训练与推理系统。精确来源：arXiv:2404.18322v2（2024-09-23，15页预印本）。不声明正式会议稿。

[固定 PDF](https://arxiv.org/pdf/2404.18322v2) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2404.18322v2) · [arXiv DOI](https://doi.org/10.48550/arXiv.2404.18322)。PDF 1,201,287 字节，SHA-256 `b9cab86925b7766323e924578563d3016e37192822392927337871a2ae2e142e`；PDF 不随库发布。

[图号导航：F1 系统总览](#f1) · [F6 KV cache 协调](#f6) · [F17 输入请求轨迹](../../docs/experimental-time.md#blockllm-f17) · [F18 请求完成 CDF](../../docs/experimental-sensitivity.md#blockllm-f18)（独立实验轨）

## F1

**非实验图 · 离线块库与在线服务系统双域总览**

![BlockLLM F1：离线 block zoo、等价关系与 stitch，在线 scheduler、agent、请求与 KV cache。](../assets/arxiv-2024-blockllm-F1-203a03d7ce9afbf3.png)

[原文物理 p2](https://arxiv.org/pdf/2404.18322v2#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#blockllm-block-zoo)

图左为离线准备域：从模型评估等价性、惰性切块、profiling、建立关系，另训练不同 embedding 尺寸的 stitch 层；等价关系表是模型块的候选替换关系，不是在线网络路由表。右侧为在线服务域：scheduler 给请求组织 block chain，并分发至 agent；各 agent 管理块实例队列、KV cache，Sb3 是 b3 的 surrogate。图中 R 为请求，b1…b7 是块标识（非GPU编号），虚线外框划分离线与在线职责。块链是逻辑执行依赖，不承诺所有请求使用图中同一链、三台 agent 就是三台物理服务器、或等价候选具有完全相同精度。

署名：Bodun Hu, Jiamin Li, Le Xu, Myungjin Lee, Akshay Jajoo, Geon-Woo Kim, Hong Xu, Aditya Akella. BlockLLM: Multi-tenant Finer-grained Serving for Large Language Models. Version: arXiv:2404.18322v2, 23 Sep 2024, 15-page preprint; formal proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2404.18322. Source: https://arxiv.org/pdf/2404.18322v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from the exact arXiv v2 PDF at 432 dpi, original labels, boundaries and arrows retained; numbered caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[317, 71, 560, 171]` PDF点；432 dpi；1458×600；PNG SHA-256 `203a03d7ce9afbf3462df7f6bcc62ce700a8b00aa0fbe12d9b08c5d6cb41dda0`。

## F6

**非实验图 · 按模型与按块部署的请求状态协调问题对照**

![BlockLLM F6：整模型独立部署与块部署，两种请求跨实例时 KV cache 可用性。](../assets/arxiv-2024-blockllm-F6-e602866e85cbb38a.png)

[原文物理 p5](https://arxiv.org/pdf/2404.18322v2#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#blockllm-block-zoo)

F6(a) 两种颜色代表不同请求，分别由整模型实例处理，循环箭头表示自回归后续迭代沿原实例；(b) 细粒度部署把 Block A1/A2 作为不同实例，A1 与 B 可以同时处理两种请求，但蓝色请求若改派 A2，图中标明 No KV cache。§3 C2 说明每个块被独立配置、可处理不同批次，后续迭代却需要此前请求的 KV cache。颜色区分请求及缺失状态情形，红线不是实测慢路径耗时，也不等于已执行迁移；后续的重算、传输、调度选择需另读正文。

署名：Bodun Hu, Jiamin Li, Le Xu, Myungjin Lee, Akshay Jajoo, Geon-Woo Kim, Hong Xu, Aditya Akella. BlockLLM: Multi-tenant Finer-grained Serving for Large Language Models. Version: arXiv:2404.18322v2, 23 Sep 2024, 15-page preprint; formal proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2404.18322. Source: https://arxiv.org/pdf/2404.18322v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 6 cropped from the exact arXiv v2 PDF at 432 dpi, original labels, boundaries and arrows retained; numbered caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[53, 73, 295, 149]` PDF点；432 dpi；1452×456；PNG SHA-256 `e602866e85cbb38a44dd2b90606021c650bbdd691a55295e8285ca94574c477c`。
