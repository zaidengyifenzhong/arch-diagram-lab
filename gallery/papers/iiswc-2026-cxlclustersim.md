# CXL-ClusterSim: Modeling CXL-based Disaggregated Memory Cluster for Pooling and Sharing using gem5 and SST

[返回图集](../README.md) · CXL-ClusterSim · IISWC 2026 / arXiv v1 · 样本外补充

研究对象：模拟器与仿真平台。arXiv:2605.27745v1，2026-05-26，13 页作者稿；IISWC 2026 会议 DOI 与题名匹配，但不声明与出版社文件字节一致。样本外补充。

来源：[固定 PDF](https://arxiv.org/pdf/2605.27745v1) · [版本和 CC BY 4.0 声明](https://arxiv.org/abs/2605.27745v1) · [DOI](https://doi.org/10.1109/IISWC71020.2026.00060)。PDF 937,442 字节，SHA-256 `5c571cc9b8467bb18dc5d5cca15abee86b31326f93a12248a08467202f67b576`。源 PDF 不随库发布。

[图号导航：F1 目标硬件](#f1) · [F3 理想切换](#f3) · [F4 检查点式实现](#f4)

## F1

**非实验图 · 目标硬件抽象与联合仿真边界图**

![CXL-ClusterSim F1：本地多核缓存与 DDR、CXL 类互连及远端 DDR 控制器；叠加 gem5 和 SST 的模拟责任边界。](../assets/iiswc-2026-cxlclustersim-F1-d02c4daa194e1c81.png)

[原文物理 p4](https://arxiv.org/pdf/2605.27745v1#page=4) · [§3 原文物理 p3–4](https://arxiv.org/pdf/2605.27745v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#cxlclustersim-target-boundary)

F1 先画被模拟的硬件：多个计算节点带本地 DDR、核心及缓存，CXL 类互连连接远端内存节点及四个 DDR 控制器；左下展开一个节点的核心与缓存层次，其他节点压缩为 Multicore & local caches。红色虚线与 SST/gem5 标识叠加模拟器分工。§3（物理p3–4）说明 gem5 模拟各主机的完整系统，SST 模拟互连和远端内存并承担并行主事件队列。一个框不是一个宿主线程；图中四个远端控制器也是示意配置，不能读出所有实验的节点数、链路宽度、延迟、实际带宽或协议时序。正文 §1 明确该框架不绑定 PCIe 或链路级细节，不能把 CXL-like 抽象声称为完整 CXL 物理层实现。

署名：Kaustav Goswami, Maryam Babaie, Hoa Nguyen, Venkatesh Akella, Jason Lowe-Power. CXL-ClusterSim: Modeling CXL-based Disaggregated Memory Cluster for Pooling and Sharing using gem5 and SST. IISWC 2026; arXiv author preprint. DOI: https://doi.org/10.1109/IISWC71020.2026.00060. Version: arXiv:2605.27745v1, 26 May 2026, 13-page author preprint; publisher binary equivalence not asserted. Source: https://arxiv.org/pdf/2605.27745v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from the exact arXiv v1 PDF at 432 dpi; all host/caches/DDR and CXL components, fabric, dashed boundary, and simulator identifiers retained; caption excluded; no redrawing or recoloring. Product logos are retained within the original figure only as identifiers; no separate trademark rights or endorsement implied.

裁框：`[50,68,298,189]` PDF点；432 dpi；1488×726；PNG SHA-256 `d02c4daa194e1c81d1469502ccd1f1991b02149516a6941ea4ff1492c9e45993`。

## F3

**非实验图 · 理想的模式切换时序示意图**

![CXL-ClusterSim F3：理想流程在 ROI 起点全局同步并从功能快进切换到计时精确模式。](../assets/iiswc-2026-cxlclustersim-F3-589469f8c8f23a66.png)

[原文物理 p5](https://arxiv.org/pdf/2605.27745v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [F3/F4 对读](../../docs/design-systems.md#cxlclustersim-roi-timeline) · [F1 目标硬件](#f1)

F3 表示理想流程：从 t0 开始功能快进，在 t1 一次全局同步并切换至计时精确模式，直到 ROI 结束 t2。§3.1.2（物理p4–5）说明其前提是跨节点观察到一致的共享内存状态。双向箭头标出 ROI 区间，并非通信消息方向；横轴未规定比例或单位。该图不是性能测量，也不是当前 CXL-ClusterSim 已直接实现的切换。

署名：Kaustav Goswami, Maryam Babaie, Hoa Nguyen, Venkatesh Akella, Jason Lowe-Power. CXL-ClusterSim: Modeling CXL-based Disaggregated Memory Cluster for Pooling and Sharing using gem5 and SST. IISWC 2026; arXiv author preprint. DOI: https://doi.org/10.1109/IISWC71020.2026.00060. Version: arXiv:2605.27745v1, 26 May 2026, 13-page author preprint; publisher binary equivalence not asserted. Source: https://arxiv.org/pdf/2605.27745v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 3 cropped from the exact arXiv v1 PDF at 432 dpi; event labels, time-axis markers, ROI range arrows and all annotations retained; caption excluded; no redrawing or recoloring. No endorsement implied.

裁框：`[62, 69, 289, 143]` PDF点；432 dpi；1362×444；PNG SHA-256 `589469f8c8f23a66a6ab9ff133f0559c60b9db47b71e66373da31f7a6032f672`。

## F4

**非实验图 · 检查点式双阶段模拟时序示意图**

![CXL-ClusterSim F4：gem5 功能初始化写检查点，恢复到 gem5/SST 后开始计时精确 ROI。](../assets/iiswc-2026-cxlclustersim-F4-1bd8c2fd05a004e8.png)

[原文物理 p5](https://arxiv.org/pdf/2605.27745v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [F3/F4 对读](../../docs/design-systems.md#cxlclustersim-roi-timeline) · [F1 目标硬件](#f1)

F4 将 F3 的一次模式切换展开为 t1′ 写内存检查点与 t2′ 恢复两个事件，再开始 gem5/SST 的计时精确 ROI。§3.1.2（物理p4–5）说明分布式 SST 缺少共享功能 backing store，故先逐节点以 gem5 AtomicSimpleCPU 或 KVM 快进，再在集成环境恢复 N 个检查点并切换为 O3 计时模型。t1′–t2′ 是两个标记，图中间距不能量化检查点开销，也不是目标程序额外执行的周期；不能把功能快进、宿主执行耗时与 ROI 模拟周期混为一谈。

署名：Kaustav Goswami, Maryam Babaie, Hoa Nguyen, Venkatesh Akella, Jason Lowe-Power. CXL-ClusterSim: Modeling CXL-based Disaggregated Memory Cluster for Pooling and Sharing using gem5 and SST. IISWC 2026; arXiv author preprint. DOI: https://doi.org/10.1109/IISWC71020.2026.00060. Version: arXiv:2605.27745v1, 26 May 2026, 13-page author preprint; publisher binary equivalence not asserted. Source: https://arxiv.org/pdf/2605.27745v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from the exact arXiv v1 PDF at 432 dpi; event labels, time-axis markers, ROI range arrows and all annotations retained; caption excluded; no redrawing or recoloring. No endorsement implied.

裁框：`[57, 558, 289, 665]` PDF点；432 dpi；1392×642；PNG SHA-256 `1bd8c2fd05a004e8d80b0230deb0aeabec5857426a87bb6a0a9ccf435dd8c1aa`。
