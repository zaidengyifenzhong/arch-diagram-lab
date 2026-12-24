# Bridging GNN Inference and Dataflow Stream Processing: Challenges and Opportunities

[返回图集](../README.md) · GNN Stream · GRADES-NDA 2025 · 样本外补充

研究对象：机器学习训练与推理系统。GRADES-NDA 2025 proceedings PDF hosted by the author at Boston University; 11 physical pages including ACM cover dated 7 January 2026, publication 22 June 2025; exact bytes identified by SHA-256。GRADES-NDA 是 SIGMOD/PODS 会议的研讨会，不是主会。

[精确 PDF](https://cs-people.bu.edu/vkalavri/assets/pdf/grades-nda25.pdf) · [许可声明，物理 p2](https://cs-people.bu.edu/vkalavri/assets/pdf/grades-nda25.pdf#page=2) · [DOI](https://doi.org/10.1145/3735546.3735856)。PDF 1,351,848 字节，SHA-256 `60e13044f66a00ec2c20533a742c632e1038c6988ef8d5d1f92ec5cc0274c047`；PDF 不随库发布。

[图号导航：F3 流式推理管线](#f3) · [F6 邻域配置箱线图](../../docs/experimental-sensitivity.md#gnn-stream-f6) · [F8 请求时延 CDF](../../docs/experimental-sensitivity.md#gnn-stream-f8)（后两图为独立实验轨）

## F3

**非实验图 · 流式 GNN 推理软件数据流与分阶段状态图**

![GNN Stream F3：两跳邻居采样、特征检索、子图组装、异步模型推理及 Kafka 输出。](../assets/grades-nda-2025-gnn-stream-F3-e2ef3edac867247f.png)

[原文物理 p6](https://cs-people.bu.edu/vkalavri/assets/pdf/grades-nda25.pdf#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#gnn-stream-pipeline)

F3 从带时间戳的目标节点 ID 出发，依次画 FirstHop Sampling、SecondHop Sampling、Feature Retrieval、Subgraph Constructor、异步 TorchServe 推理与 Kafka Sink；邻居采样和特征检索下方分别画 RocksDB 状态。§4 说明将递归的两跳遍历展开为两个无环算子，并通过重分键读取不同节点的状态；各阶段初始化时复制所需状态，DataLoader 预置图状态，Inference job 从 savepoint 恢复。组装子图由事件时间 watermark 与 timer 决定；JSON 传给 GraphSAGE，返回目标节点 embedding 后才发布到 Kafka。图中的箭头是数据／调用依赖，未给出各阶段耗时、状态容量或并发度，不能据框宽判断瓶颈。

署名：Naima Abrar Shami, Vasiliki Kalavri. Bridging GNN Inference and Dataflow Stream Processing: Challenges and Opportunities. GRADES-NDA 2025 (SIGMOD/PODS workshop); DOI: https://doi.org/10.1145/3735546.3735856. Version: GRADES-NDA 2025 proceedings PDF hosted by the author at Boston University; 11 physical pages including ACM cover dated 7 January 2026, publication 22 June 2025; exact bytes identified by SHA-256. Copyright 2025 the owner/authors. Source: https://cs-people.bu.edu/vkalavri/assets/pdf/grades-nda25.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 3 cropped from the exact proceedings PDF at 432 dpi; original labels, arrows, icons and data examples retained; numbered caption excluded; no redrawing or recoloring. No endorsement implied; trademarks retain their respective owners.

裁框：`[66, 84, 546, 210]` PDF 点；432 dpi；2880×756；PNG SHA-256 `e2ef3edac867247fd2b98b7ddfd943f12c594c662ec5a3754c6e2c47e9b71fed`。
