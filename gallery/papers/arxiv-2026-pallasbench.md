# PallasBench: Can Agents Beat Expert TPU Kernels?

[返回图集](../README.md) · PallasBench

研究对象：TPU TensorCore/SparseCore生产级Pallas内核与Agent优化评测（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.31396v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.31396v1) · [DOI](https://doi.org/10.48550/arXiv.2612.31396)。31页，706,083 字节，SHA-256 `38d329ead336a252fec0288f0ad1b65787fab1b45582233e6aa43fe4db962a97`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F5](#f5) · [实验轨](../../experimental/credits-arxiv-2026-pallasbench.md)。

精确arXiv v1 CC BY 4.0，31页。全文7张原图：F1/F2/F5非实验，F3/F4数据表征（非实测速度）与F6/F7实验归数据轨。65p参考并非生产Pallas内核，另行解释；单芯片TPU v6e、一种模型及每任务一次agent run的结果，未量化随机波动。

## F1

**非实验图 · 新旧基准任务与验证管线对比图**

![JAXBench与PallasBench各自输入、Agent、Harness、基线转换、聚合方式](../assets/arxiv-2026-pallasbench-F1-61d82aedc2331ee9.png)

[原文物理 p2](https://arxiv.org/pdf/2612.31396v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-pallasbench)。

§1–3：JAXBench用XLA编译的JAX工作负载作分母，50任务各一配置，8个手调Pallas参考仅作上界；PallasBench把8个参考纳入基线，扩为23任务84配置，提交Pallas源码，compile→全声明配置正确→profile；先对配置算几何平均，再对工作负载聚合。§8另明确65p FP8 splash参考不是专家Pallas内核。上下框是评测定义变化而非同任务硬件加速的直接实测。

署名：Cathy Gao、Nina Cai、Shangkun Wang、Yuxuan Chen、George Vanica、Deepak Patil、Andi Gavrilescu、Sethu Sankaran. PallasBench: Can Agents Beat Expert TPU Kernels?. arXiv 2612.31396v1. DOI: https://doi.org/10.48550/arXiv.2612.31396. Source: https://arxiv.org/pdf/2612.31396v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.31396v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · DeepSeek-V4单层目标数据流与TPU计算资源映射图**

![KV compressor、CSA/indexer/HCA cache、StreamIndex top-k、MLA-SWA、CSA、Masked-dense MLA、HCA、mHC；TensorCore/SparseCore/HBM图例](../assets/arxiv-2026-pallasbench-F2-871b96ac8ac2cc8e.png)

[原文物理 p7](https://arxiv.org/pdf/2612.31396v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-pallasbench)。

§3.2 B：这是DeepSeek-V4层在TPU推理时的数据流和基准覆盖，方框颜色区分TensorCore、TensorCore+SparseCore（两次launch）和HBM页式cache。58p压缩写入，55p用TC计算分数及SC精确top-k，51p/54p分别执行稀疏读取与mask路径，53p未压缩滑窗，52p高度压缩分支，56p残差混合；蓝虚线为softmax域与attention sinks合并，不等于top-k索引传输。图按算子和缓存表示，不是芯片物理布线、并发时间或单次推理固定执行全部七个独立工作负载的证明。

署名：Cathy Gao、Nina Cai、Shangkun Wang、Yuxuan Chen、George Vanica、Deepak Patil、Andi Gavrilescu、Sethu Sankaran. PallasBench: Can Agents Beat Expert TPU Kernels?. arXiv 2612.31396v1. DOI: https://doi.org/10.48550/arXiv.2612.31396. Source: https://arxiv.org/pdf/2612.31396v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.31396v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · Agent优化循环与主机—TPU作业队列机制图**

![Orchestrator/state.json、worker六阶段、compile修复上限、TPU job queue和知识库](../assets/arxiv-2026-pallasbench-F5-7083fc7239022da8.png)

[原文物理 p13](https://arxiv.org/pdf/2612.31396v1#page=13) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-pallasbench)。

§4：orchestrator按持久状态逐迭代调度worker，不写kernel；worker每轮新上下文，plan→implement→compile→test→autotune→profile，compile最多6次修复。编译、正确性/配对计时、调优及profiling通过host tpu_client到TPU VM tpu_server作业队列。规划与实现从知识库获取信息，XProf反馈下轮计划；默认5轮并保留通过正确性的最快candidate，并非芯片数据流水，也不是每轮必定加速。

署名：Cathy Gao、Nina Cai、Shangkun Wang、Yuxuan Chen、George Vanica、Deepak Patil、Andi Gavrilescu、Sethu Sankaran. PallasBench: Can Agents Beat Expert TPU Kernels?. arXiv 2612.31396v1. DOI: https://doi.org/10.48550/arXiv.2612.31396. Source: https://arxiv.org/pdf/2612.31396v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.31396v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
