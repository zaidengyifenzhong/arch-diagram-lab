# KIS-S: A GPU-Aware Kubernetes Inference Simulator with RL-Based Auto-Scaling

[返回图集](../README.md) · KIS-S · arXiv v1 · 样本外补充

研究对象：真实单节点 Kubernetes 推理仿真、GPU/CPU 逻辑分区与副本伸缩闭环（样本外）。精确来源：arXiv:2507.07932v1, 10 July 2025, 8-page preprint。

[固定 PDF](https://arxiv.org/pdf/2507.07932v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2507.07932v1) · [DOI](https://doi.org/10.48550/arXiv.2507.07932)。PDF 1,831,214 字节，SHA-256 `6cc67d6e57856b7f807416697eb70b82f7d6a61d9a87a4e1d84a01614ece72db`；PDF 不随库发布。

[图号导航：F1 仿真与控制闭环](#f1) · [F2 负载与 P95](../../docs/experimental-time.md#kis-s-f2) · [F3 训练轨迹](../../docs/experimental-time.md#kis-s-f3) · [F4 延迟反例](../../docs/experimental-cost.md#kis-s-f4)

## F1

**非实验图 · 负载生成、逻辑分区、监测与伸缩控制闭环**

![KIS-S F1：A合成负载、B单节点 KISim、C Kubernetes 控制面与 D KIScaler 伸缩反馈。](../assets/arxiv-2025-kis-s-F1-48470a10ad538960.png)

[原文物理 p4](https://arxiv.org/pdf/2507.07932v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#kis-s-control-loop)

§III-A–E：A 的四幅小图是合成负载模式的示意，不是实测曲线；Locust Master 协调 Worker 发请求。B1 只有一台真实 Intel i7、32 GB RAM、RTX 3080 的宿主，B2 的 CPU/GPU Partition 是逻辑分区，而非两台机器。GPU 区原图标有一个 Triton GPU Pod 和两个 Triton CPU Pod；§III-B2 对同区域的文字描述是三个 pod 中只有一个 GPU-enabled pod 同时活跃、其余 standby。图与文字标签应分别保留，不将其他 pod 一律重标为 GPU，也不推出有三块 GPU；§VI 明确同时仅能调度一个 GPU-based pod。B3 的 DCGM Exporter→Prometheus→Grafana 是监测/展示路径，Grafana 不直接参与策略；Prometheus 指标及 performance results 进入 KIScaler 环境。PPO Agent 的动作更新 Deployment 期望 GPU/CPU 副本数并通过控制面下达，而原生 scheduler 不修改；形成指标→策略→期望副本→生命周期→指标的闭环。训练流程的 RL Training Results 节点并不证明生产推理阶段持续在线训练，§III-E5 表明评价时使用保存的策略且不更新，§VI 说明训练因硬件限制用了合成反馈。连线不是物理互连或带时间刻度的性能证据，不能凭此认定模型已验证多节点/多卡行为。

署名：Guilin Zhang, Wulan Guo, Ziqi Tan, Qiang Guan, and Hailong Jiang. KIS-S: A GPU-Aware Kubernetes Inference Simulator with RL-Based Auto-Scaling. Version: arXiv:2507.07932v1, 10 July 2025, 8-page preprint. DOI: https://doi.org/10.48550/arXiv.2507.07932. Source: https://arxiv.org/pdf/2507.07932v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from exact arXiv v1 PDF at 432 dpi; all original regions, labels, mode icons, arrows and colors retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[62, 50, 549, 197]` PDF点；432 dpi；2922×882；PNG SHA-256 `48470a10ad538960fe8ef644acbb35764de74afa9366a8f4f0df53542d8f316b`。
