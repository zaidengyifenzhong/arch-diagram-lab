# AGENTFS: Rethinking MicroVM Sandbox Filesystems for Stateful AI Agents

[返回图集](../README.md) · AgentFS

研究对象：基于KVM MicroVM的宿主用户态版本化文件系统（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.33321v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.33321v1) · [DOI](https://doi.org/10.48550/arXiv.2612.33321)。17页，1,440,669 字节，SHA-256 `ba7ca1e66d53ba8b90b77b12f44a43a97de8561b7a36d8634ec2510799952798`；PDF不随库发布。

[F1](#f1) · [F4](#f4) · [F5](#f5) · [F6](#f6) · [实验轨](../../experimental/credits-arxiv-2026-agentfs.md)。

精确预印本 v1 共16幅编号图，本批收录F1、F4–F6非实验原图与F2、F3、F7–F9实验原图，F10–F16待收录。

## F1

**非实验图 · 有状态任务生命周期流程图**

![RL rollout与迭代编码两种有状态沙箱生命周期](../assets/arxiv-2026-agentfs-F1-b04430f38ed611cf.png)

[原文物理 p3](https://arxiv.org/pdf/2612.33321v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-agentfs)。

上方并发任务先OCI admission、VM boot、seal，再1→N分支进入并行 rollout，retry 回到 LLM action；下方已有 snapshot、恢复并就绪后进入搜索/撤销，undo 同样回到 LLM action。阶段方块并不代表运行时间，Reward 与 Patch 是不同工作产物；图未给出实际分支数或失败重试比例。

署名：Yifan Zhang、Xinkui Zhao、Hengxuan Lou、Siying Sun、Xiaoyi Li、Ruixin Huang、Naibo Wang、Chang Liu、Guanjie Cheng、Yanbin Wang、Min Chen. AGENTFS: Rethinking MicroVM Sandbox Filesystems for Stateful AI Agents. arXiv:2612.33321v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.33321. Source: https://arxiv.org/pdf/2612.33321v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33321v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 宿主与客户机系统架构图**

![AgentFS跨OCI admission、宿主共享层及per-sandbox状态与MicroVM的边界](../assets/arxiv-2026-agentfs-F4-aec8a66cb8e15dc0.png)

[原文物理 p4](https://arxiv.org/pdf/2612.33321v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-agentfs)。

左侧 admission 将OCI层去重并生成flat namespace，落入宿主全局 immutable pool；右侧每沙箱 CoW overlay、version cache、pre-zeroed journal 和 AsyncPublisher，经 vhost-user virtiofs 连接标准客户机内核。MicroVM 中 supervisor、CoW-Fork、proc obj 负责进程侧状态；实线数据与虚线控制/元数据区分路径。§3五个原语 admit/spawn/commit/rollback/gc 对应生命周期。图不证明真实驻留字节、无竞争或所有外部副作用可恢复；§3.6外部网络副作用另需补偿。

署名：Yifan Zhang、Xinkui Zhao、Hengxuan Lou、Siying Sun、Xiaoyi Li、Ruixin Huang、Naibo Wang、Chang Liu、Guanjie Cheng、Yanbin Wang、Min Chen. AGENTFS: Rethinking MicroVM Sandbox Filesystems for Stateful AI Agents. arXiv:2612.33321v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.33321. Source: https://arxiv.org/pdf/2612.33321v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33321v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · 磁盘日志与版本分支布局图**

![不可变前缀、追加区域、未提交尾部及32字节版本seal头](../assets/arxiv-2026-agentfs-F5-ed758c1538c273b6.png)

[原文物理 p5](https://arxiv.org/pdf/2612.33321v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-agentfs)。

图上 epoch-1 在 off_1/off_2 已封存 v1/v2，未提交尾部崩溃时丢弃；回退 v1 借 SpareSegmentPool 预零化备用文件重命名进新 epoch，保留祖先前缀。32B header 8+4+8+4+8，含 magic、kind、length、payload CRC 与 header CRC/pad；§3.2 指日志段上限1GiB。O(1) 描述分支切段操作，不代表任意回放、数据写盘或GC均为恒定时间；§3.2轮转还有目录持久化。

署名：Yifan Zhang、Xinkui Zhao、Hengxuan Lou、Siying Sun、Xiaoyi Li、Ruixin Huang、Naibo Wang、Chang Liu、Guanjie Cheng、Yanbin Wang、Min Chen. AGENTFS: Rethinking MicroVM Sandbox Filesystems for Stateful AI Agents. arXiv:2612.33321v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.33321. Source: https://arxiv.org/pdf/2612.33321v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33321v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F6

**非实验图 · 持久提交临界路径与异步工作时序图**

![Agent提交fdatasync及AsyncPublisher后台元数据发布的重叠时序](../assets/arxiv-2026-agentfs-F6-0ad67294a2f481b6.png)

[原文物理 p5](https://arxiv.org/pdf/2612.33321v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-agentfs)。

普通内联4KiB更新依次序列化delta、pwrite journal、fdatasync持久点、cache+return OK；后台 descriptor 排队、临时文件、fsync/rename/fsync(dir) 与 LLM 推理时间重叠。§3.2 大私有extent或进程状态超过阈值有先持久化extent的额外屏障；轮转亦需目录同步。seal自身携带恢复所需元数据，并非省略持久性工作。图的时间跨度是示意而非测量；不保证每次提交固定延迟。

署名：Yifan Zhang、Xinkui Zhao、Hengxuan Lou、Siying Sun、Xiaoyi Li、Ruixin Huang、Naibo Wang、Chang Liu、Guanjie Cheng、Yanbin Wang、Min Chen. AGENTFS: Rethinking MicroVM Sandbox Filesystems for Stateful AI Agents. arXiv:2612.33321v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.33321. Source: https://arxiv.org/pdf/2612.33321v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33321v1. Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
