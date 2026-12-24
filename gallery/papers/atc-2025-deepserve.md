# DeepServe: Serverless Large Language Model Serving at Scale

[返回图集](../README.md) · DeepServe · USENIX ATC 2025 / arXiv v3 · 样本外补充

研究对象：机器学习训练与推理系统。16 页作者预印本 arXiv:2501.14417v3，2025-06-09；[USENIX ATC 2025](https://www.usenix.org/conference/atc25/presentation/hu-junhao) 题名匹配，不声明会议 PDF 字节相同；样本外补充。

[固定 PDF](https://arxiv.org/pdf/2501.14417v3) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2501.14417v3) · [arXiv DOI](https://doi.org/10.48550/arXiv.2501.14417)。PDF 803,612 字节，SHA-256 `65d28d3e709bc575421aede738ec433c03fdc7a436da95edbe7b60ea7b4df798`。PDF 不随库发布。

[图号导航：F1 总览](#f1) · [F2 引擎和异步泳道](#f2) · [F6 配对 JCT 热图](../../docs/experimental-sensitivity.md#deepserve-f6)（独立实验轨）

## F1

**非实验图 · 请求—任务软件分层与底层 NPU 集群架构图**

![DeepServe F1：Frontend、JE/TE、RTC 群组、预热池、集群管理器与三代 NPU 资源形态。](../assets/atc-2025-deepserve-F1-dc4a65a36530d511.png)

[原文物理 p3](https://arxiv.org/pdf/2501.14417v3#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#deepserve-executor-hierarchy)

F1 从 request/job/task/actor 抽象把服务层与物理资源层分开：Frontend 接收 HTTP 请求，JE 按请求类型组织任务并调度 TE，TE group 的成员经 RTC/DistFlow 交换张量；Cluster Manager、Prewarm Pool 与底层 AI Cluster 分列。正文说明共置推理可拆成一个 task，PD 分离可拆成两个。图注尤其指出当前支持 Gen1（scale-out）及 Gen2（scale-up SuperPod），Gen3 分离 NPU/DRAM/CPU/DPU 池是规划，不能把绘出的三代都当已测量部署。叠框表示多实例概念，不是 NPU 计数；右侧 request/job/task/actors 是抽象层次，不是固定时序。

署名：Junhao Hu, Jiang Xu, Zhixia Liu, Yulong He, Yuetao Chen, Hao Xu, Jiang Liu, Jie Meng, Baoquan Zhang, Shining Wan, Gengyuan Dan, Zhiyu Dong, Zhihao Ren, Changhong Liu, Tao Xie, Dayun Lin, Qin Zhang, Yue Yu, Hao Feng, Xusheng Chen, Yizhou Shan. DeepServe: Serverless Large Language Model Serving at Scale. USENIX ATC 2025 (https://www.usenix.org/conference/atc25/presentation/hu-junhao); arXiv author preprint. arXiv DOI: https://doi.org/10.48550/arXiv.2501.14417. Version: arXiv:2501.14417v3, 9 June 2025, 16-page author preprint; publisher binary equivalence not asserted. Source: https://arxiv.org/pdf/2501.14417v3. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from the exact versioned arXiv PDF at 432 dpi; all labels, arrows and panels retained; caption excluded; no redrawing or recoloring. No endorsement implied.

裁框：`[52, 70, 562, 347]` PDF点；432 dpi；3060×1662；PNG SHA-256 `dc4a65a36530d5110040f3f07d14159a473c6bf8078e3974761561f56a9e6954`。

## F2

**非实验图 · 推理引擎组件图及异步执行泳道图**

![DeepServe F2：左侧 FlowServe Master/Executor 组件层次，右侧 KV cache 预取与模型执行的异步泳道。](../assets/atc-2025-deepserve-F2-78608d6c9114bdb4.png)

[原文物理 p5](https://arxiv.org/pdf/2501.14417v3#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#deepserve-executor-hierarchy)

F2(a) 将 F1 的 TE 继续展开：外部 TE Shell 与 FlowServe Engine 分界，Master 有 Scheduler 与 RTC 元数据，下面 per-NPU Executor 有 model generator、RTC Executor 和 DistFlow，广播 IPC 连接相关组件。F2(b) 换成 sched-enqueue、RTC、DistFlow、sched-loop、Model Generators 五条异步执行泳道；§4.2 说明先查缓存位置、用成本模型决定是否预取，再异步 populate/transfer，完成后请求进入就绪状态，调度与模型计算并行。Launch 与 Batch/Sample 的编号用于表达安排和重叠，不是实测耗时，右图没有时间单位。图注说明 FlowServe 可不依赖 TE Shell 部署；模型生成模块支持不同后端，不能把框当成每块 NPU 的硬件电路。

署名：Junhao Hu, Jiang Xu, Zhixia Liu, Yulong He, Yuetao Chen, Hao Xu, Jiang Liu, Jie Meng, Baoquan Zhang, Shining Wan, Gengyuan Dan, Zhiyu Dong, Zhihao Ren, Changhong Liu, Tao Xie, Dayun Lin, Qin Zhang, Yue Yu, Hao Feng, Xusheng Chen, Yizhou Shan. DeepServe: Serverless Large Language Model Serving at Scale. USENIX ATC 2025 (https://www.usenix.org/conference/atc25/presentation/hu-junhao); arXiv author preprint. arXiv DOI: https://doi.org/10.48550/arXiv.2501.14417. Version: arXiv:2501.14417v3, 9 June 2025, 16-page author preprint; publisher binary equivalence not asserted. Source: https://arxiv.org/pdf/2501.14417v3. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from the exact versioned arXiv PDF at 432 dpi; all labels, arrows and panels retained; caption excluded; no redrawing or recoloring. No endorsement implied.

裁框：`[52, 69, 562, 317]` PDF点；432 dpi；3060×1488；PNG SHA-256 `78608d6c9114bdb416657ae5bd1ed2257bd4470bf3d57e2d9981f56f74e09b05`。
