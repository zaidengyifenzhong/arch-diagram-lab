# PIPM: Partial and Incremental Page Migration for Multi-host CXL Disaggregated Shared Memory

[返回图集](../README.md) · PIPM · ASPLOS 2026 · 样本外补充

研究对象：缓存、地址转换与DRAM系统 / 多主机CXL共享内存的部分与增量页迁移（样本外补充）

16页作者发布ASPLOS 2026排版稿，固定Git版本；收录范围以下方完整图卡为准。样本外补充，不改变固定100篇。

读图路径：[F1 目标硬件](#f1) → [F2 目录与供数分支](#f2) → [F3 迁移后的访问动机](#f3) → [F6 映射](#f6) → [F7 策略](#f7) → [F8 朴素方案](#f8) → [F9 事件](#f9)。先确定哪台主机、哪个本地地址，再问映射选定后，哪一个真实访存事件才让一条缓存线迁移。映射按页维护，不代表立刻搬完一页。

对照 [vCXLGen F6](asplos-2026-vcxlgen.md#f6)：PIPM 要同时追踪目录状态、内存位和数据物理落点；vCXLGen 从同一初态与请求展开不同消息分支。练习：图里的一个状态究竟编码了什么，触发转换的条件在哪里？两篇解决的问题不同，不据此推导协议等价。

评估另读 [§5.1（物理p9）](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=9)与 [F10–F12（p10）](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=10)；F10 仅链接原文，已收录的 [F11](../../docs/experimental-components.md#pipm-f11)／[F12](../../docs/experimental-components.md#pipm-f12) 可在独立实验轨直接看原图。

版本与许可：[作者固定Git文件](https://github.com/hlitz/hlitz.github.io/blob/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf)，839,164字节、16个物理页。首页可见 CC BY 4.0、作者版权声明及 DOI 10.1145/3779212.3790203。Git commit：`5cc00b78573fa90cf6e87abdd66969aadda36d8d`；blob：`0613485dc778d47325872ccf5c4749283fbc7060`；源PDF SHA-256：`890b258e08f6fca92c656e0180d9f2a7ab93bc5c9818b33fcb51cd5bf4055853`。本轮实取文件与给定精确摘要一致；不另下载第二作者副本，不声称独立比对了两个发布渠道。已目视核对首页、p5/p6/p8整页、图注和三张最终裁图，并核对 §4.1–4.3.3；未见三图的第三方署名或单图许可例外。不上传PDF，不将其余图视为已审核。

实验原图：[F14：单向链路延迟与相对 IPC](../../docs/experimental-sensitivity.md#pipm-f14) · [F15：带宽扫描](../../docs/experimental-sensitivity.md#pipm-f15)。较高相对收益不表示较慢链路下绝对性能更高；F16 另用无限缓存作参照。

实验原图：[F10：完整方案、消融与 Local-only 上界](../../docs/experimental-sensitivity.md#pipm-f10)。OS-skew 与 HW-static 不代表可相加的阶段收益，Local-only 另有资源假设。

## F1

**非实验图 · 多主机CXL共享内存的目标硬件边界**

![PIPM F1：多主机本地 DRAM 与 CXL 共享内存节点、root complex 和 CXL 链路。](../assets/asplos-2026-pipm-F1-fd20fca07ac1a5b5.png)

§2.1 的目标硬件抽象：每台主机有 CPU、内存控制器、本地 DRAM 和 CXL/PCIe root complex；右侧共享内存节点含 CXL 控制器和自己的 DRAM。双向箭头表示 CXL 链路，不是消息时序或测得的带宽。共享的是 CXL 内存池，不能据此把主机本地 DRAM 当作其他主机可直接共享的池；正文允许的可选交换机未画出。F6 再展开目录与重映射机制，F9 才给出条件化的缓存行迁移事件。

[原文物理 p2](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [下一步：F6 目录与重映射](#f6)

署名：Gangqi Huang, Heiner Litz, and Yuanchao Xu. PIPM: Partial and Incremental Page Migration for Multi-host CXL Disaggregated Shared Memory. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790203. Copyright 2026 held by the owner/author(s). Source: https://github.com/hlitz/hlitz.github.io/blob/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf. Version: 16-page author-hosted ASPLOS 2026 conference-layout PDF, Git commit 5cc00b78573fa90cf6e87abdd66969aadda36d8d, blob 0613485dc778d47325872ccf5c4749283fbc7060; publisher-byte identity not independently asserted. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from the exact 16-page author PDF and rasterized at 360 dpi; all host layers, local/shared DRAM boundaries, controllers and CXL-link label retained; caption and surrounding prose excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from the exact 16-page author PDF and rasterized at 360 dpi; all host layers, local/shared DRAM boundaries, controllers and CXL-link label retained; caption and surrounding prose excluded; no redrawing or recoloring. 源文件 SHA-256 沿用本页精确版本；本图独立核查 p2 和 §2.1，无图级例外。PNG SHA-256：`fd20fca07ac1a5b5b42c76a8edece413c6ce78e5bcc298a5150cac70dec1e9dd`。

## F6

**非实验图 · 主机与CXL节点的目录和重映射**

![PIPM F6，作者会议稿物理p5：先分清目录与重映射表：Global Remapping Table 记录每个 CXL-DSM 页的迁移目的主机 ID；该主机的 Local Remapping Table 给出对应本地 DRAM 的物理页地址。图中缓存这些表的 remapping cache 不等同于存放应用数据的 DRAM。练习：先找“去哪台主机”，再找“该主机哪个地址”。](../assets/asplos-2026-pipm-F6-4ba81c7e9fa7bba7.png)

[原文物理页5](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=5) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

先分清目录与重映射表：Global Remapping Table 记录每个 CXL-DSM 页的迁移目的主机 ID；该主机的 Local Remapping Table 给出对应本地 DRAM 的物理页地址。图中缓存这些表的 remapping cache 不等同于存放应用数据的 DRAM。练习：先找“去哪台主机”，再找“该主机哪个地址”。 样本外补充，不计入固定100篇覆盖。

署名：Gangqi Huang, Heiner Litz, and Yuanchao Xu. PIPM: Partial and Incremental Page Migration for Multi-host CXL Disaggregated Shared Memory. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790203. Copyright 2026 held by the owner/author(s). Source: https://github.com/hlitz/hlitz.github.io/blob/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf. Version: 16-page author-hosted ASPLOS 2026 conference-layout PDF, Git commit 5cc00b78573fa90cf6e87abdd66969aadda36d8d, blob 0613485dc778d47325872ccf5c4749283fbc7060; publisher-byte identity not independently asserted. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figure cropped from the exact author-hosted PDF and rasterized at 400 dpi; caption and adjacent figures/text excluded, all diagram labels, tables and state transitions retained; no redrawing or recoloring. No endorsement implied.

修改说明：Whole figure cropped from the exact author-hosted PDF and rasterized at 400 dpi; caption and adjacent figures/text excluded, all diagram labels, tables and state transitions retained; no redrawing or recoloring.

## F7

**非实验图 · 目的主机选择与部分迁移策略**

![PIPM F7，作者会议稿物理p6：沿访问计数追踪候选主机选择和全局／局部映射更新。§4.2 明确，启动部分迁移只确定目的主机并更新表，不立即搬走整页，也不要求页表更新或 TLB 失效。撤销迁移是另一操作，可把已迁入的线送回 CXL；不要把启动与撤销混成同一步。](../assets/asplos-2026-pipm-F7-cb0a679d1a400975.png)

[原文物理页6](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=6) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

沿访问计数追踪候选主机选择和全局／局部映射更新。§4.2 明确，启动部分迁移只确定目的主机并更新表，不立即搬走整页，也不要求页表更新或 TLB 失效。撤销迁移是另一操作，可把已迁入的线送回 CXL；不要把启动与撤销混成同一步。 样本外补充，不计入固定100篇覆盖。

署名：Gangqi Huang, Heiner Litz, and Yuanchao Xu. PIPM: Partial and Incremental Page Migration for Multi-host CXL Disaggregated Shared Memory. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790203. Copyright 2026 held by the owner/author(s). Source: https://github.com/hlitz/hlitz.github.io/blob/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf. Version: 16-page author-hosted ASPLOS 2026 conference-layout PDF, Git commit 5cc00b78573fa90cf6e87abdd66969aadda36d8d, blob 0613485dc778d47325872ccf5c4749283fbc7060; publisher-byte identity not independently asserted. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figure cropped from the exact author-hosted PDF and rasterized at 400 dpi; caption and adjacent figures/text excluded, all diagram labels, tables and state transitions retained; no redrawing or recoloring. No endorsement implied.

修改说明：Whole figure cropped from the exact author-hosted PDF and rasterized at 400 dpi; caption and adjacent figures/text excluded, all diagram labels, tables and state transitions retained; no redrawing or recoloring.

## F9

**非实验图 · 目录状态与逐线增量迁移**

![PIPM F9，作者会议稿物理p8：结合 §4.3.2–4.3.3，把目录状态、每线的内存位和数据物理落点分开。Case 1：已选择部分迁移目的主机后，符合条件、尚未迁入本地内存且本地目录为 M 的线，在本地 writeback 时增量迁入主机 DRAM。Case 2：线已迁入本地、两侧为 I′ 且没有有效缓存副本时，另一主机的读／写请求可触发其回到 CXL。用这两个例子追踪条件与落点；图及这段导读不是完整协议枚举，也不是性能测量。](../assets/asplos-2026-pipm-F9-1fae487e6e262bc9.png)

[原文物理页8](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=8) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

结合 §4.3.2–4.3.3，把目录状态、每线的内存位和数据物理落点分开。Case 1：已选择部分迁移目的主机后，符合条件、尚未迁入本地内存且本地目录为 M 的线，在本地 writeback 时增量迁入主机 DRAM。Case 2：线已迁入本地、两侧为 I′ 且没有有效缓存副本时，另一主机的读／写请求可触发其回到 CXL。用这两个例子追踪条件与落点；图及这段导读不是完整协议枚举，也不是性能测量。 样本外补充，不计入固定100篇覆盖。

从机制转到结果：[同版 F1 → F5／F11／F4 原图对读](../../docs/design-systems.md#pipm-topology-evidence)，分别看硬件边界、有害迁移占比、本地命中率与时间损失；F5 是设计动机，不是对 F9 个别分支的性能验证。

署名：Gangqi Huang, Heiner Litz, and Yuanchao Xu. PIPM: Partial and Incremental Page Migration for Multi-host CXL Disaggregated Shared Memory. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790203. Copyright 2026 held by the owner/author(s). Source: https://github.com/hlitz/hlitz.github.io/blob/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf. Version: 16-page author-hosted ASPLOS 2026 conference-layout PDF, Git commit 5cc00b78573fa90cf6e87abdd66969aadda36d8d, blob 0613485dc778d47325872ccf5c4749283fbc7060; publisher-byte identity not independently asserted. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figure cropped from the exact author-hosted PDF and rasterized at 400 dpi; caption and adjacent figures/text excluded, all diagram labels, tables and state transitions retained; no redrawing or recoloring. No endorsement implied.

修改说明：Whole figure cropped from the exact author-hosted PDF and rasterized at 400 dpi; caption and adjacent figures/text excluded, all diagram labels, tables and state transitions retained; no redrawing or recoloring.

## F3

**非实验图 · 同一已迁移页面的两种访问路径**

§3.1（物理p3）的迁移后页面访问动机图，不是 PIPM 部分迁移方案。①–⑤追踪 compute node 0 经 CXL memory node 访问 node 1 本地已迁移页面，并将不可缓存的数据块返回请求核心；A/B 另示拥有者的本地访问。正文说明拥有者先查本地一致性目录确定最新副本在缓存还是内存，跨主机读回块在请求方不可缓存。五个步骤标记不等于五跳：正文称该跨主机访问四跳，不能按编号或箭头长度换算延迟。页迁移本身涉及的页表更新和 TLB 失效是同页另述过程，不是图中这次访问的全部内容。

![PIPM F3：①–⑤跨主机访问已迁移页面，A/B为拥有者本地访问。](../assets/asplos-2026-pipm-F3-d710c6f7e8e6cda6.png)

[原文物理页3：F3 与 §3.1](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

画法提示：复用同一个拥有者节点，用数字与字母区分跨主机和本地路径，保留请求入口与返回终点。读完背景再看 [F7 的部分迁移策略](#f7)和 [F9 的一致性事件](#f9)，不要把背景图的不可缓存设计直接套给新方案。

修改：Complete Figure 3 cropped from the exact 16-page author Git PDF and rasterized at 432 dpi; both compute nodes, CXL memory node, numbered 1-5 path, A/B local path, unified PA and uncacheable block labels retained; caption and prose excluded; no redrawing or recoloring.

署名：Gangqi Huang, Heiner Litz, and Yuanchao Xu. PIPM: Partial and Incremental Page Migration for Multi-host CXL Disaggregated Shared Memory. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790203. Copyright 2026 held by the owner/author(s). Source: https://github.com/hlitz/hlitz.github.io/blob/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf. Version: 16-page author-hosted ASPLOS 2026 conference-layout PDF, Git commit 5cc00b78573fa90cf6e87abdd66969aadda36d8d, blob 0613485dc778d47325872ccf5c4749283fbc7060; publisher-byte identity not independently asserted. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 3 cropped from the exact 16-page author Git PDF and rasterized at 432 dpi; both compute nodes, CXL memory node, numbered 1-5 path, A/B local path, unified PA and uncacheable block labels retained; caption and prose excluded; no redrawing or recoloring. No endorsement implied.

## F2

**非实验图 · 同一目录结构上的条件供数路径**

先按两个 Compute node 与 CXL memory node 外框定位本地目录和设备目录。§2.2（物理 p2–3）说明：请求先查本地目录（1），本地 miss 才到设备目录（2）；若最新数据在另一处理器的 M 状态副本，走（3–6）取回并更新目录；若可由 CXL 内存供数，则走（7）。因此 1–7 不是每次访问必经的七个阶段。箭头叠加在部件连接上表示访问与返回关系，不是等间隔硬件周期或物理布线。此图为简化的 CXL-DSM 背景一致性设计，每主机一个处理器是正文假定，不是 PIPM 新迁移机制或实测性能。

![PIPM F2：两主机的本地目录、CXL 设备目录及按缓存状态选择的供数路径。](../assets/asplos-2026-pipm-F2-f32d0f78200150a8.png)

[原文物理页3：F2 与 §2.2](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=3) · [§2.2 起始页2](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

画法提示：需要解释同一系统中为何向不同位置取数时，保留共享部件边界，将分支条件写在路径旁，再用编号与正文对应。先看 [F1 的硬件总览](#f1)，再比较 [F3 的迁移后访问](#f3)；后者涉及另一主机本地内存中的页，不要把两张背景图的缓存条件混成同一次请求。

修改：Complete Figure 2 cropped from the exact 16-page author Git PDF and rasterized at 432 dpi; both compute nodes, CXL memory node, directories, DRAM, all numbered arrows and branch labels retained; caption and prose excluded; no redrawing or recoloring.

署名：Gangqi Huang, Heiner Litz, and Yuanchao Xu. PIPM: Partial and Incremental Page Migration for Multi-host CXL Disaggregated Shared Memory. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790203. Copyright 2026 held by the owner/author(s). Source: https://github.com/hlitz/hlitz.github.io/blob/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf. Version: 16-page author-hosted ASPLOS 2026 conference-layout PDF, Git commit 5cc00b78573fa90cf6e87abdd66969aadda36d8d, blob 0613485dc778d47325872ccf5c4749283fbc7060; publisher-byte identity not independently asserted. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from the exact 16-page author Git PDF and rasterized at 432 dpi; both compute nodes, CXL memory node, directories, DRAM, all numbered arrows and branch labels retained; caption and prose excluded; no redrawing or recoloring. No endorsement implied.

## F8

**非实验图 · 数据在本地，为何还要查询远端目录？**

从 Reads 进入拥有页的主机本地目录（1）；§4.3.1（物理p6–7）说明本地缓存未找到最新数据时，仍须查询 CXL 设备目录（2）。其他主机缓存也未命中后，再按 in-memory bit 判断由 CXL 内存（3）还是本地 DRAM（4）供数；不能把 3、4 都写成每次必经的取数步骤。箭头画目录与供数的依赖路径，不是周期、实测时延或页迁移流量。图示是作者讨论的 naive solution，不是 PIPM 的最终一致性设计。右侧 Migrated pages 标签保留原样，数据最新位置须按正文的位状态判断，不能仅凭方框位置认定所有最新数据仍在 CXL 内存。

![PIPM F8：朴素一致性方案中，本地主机读取部分迁移页的目录绕行。](../assets/asplos-2026-pipm-F8-9d848ffd776bf861.png)

[原文物理页6：F8 与 §4.3.1](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=6) · [§4.3.1–4.3.2，p7](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

画法提示：解释替代方案的问题时，保留请求起点、两个节点边界和必需的目录检查；把取数条件放在正文或边标签中，避免读成固定四步流程。再看 [F9 的新增状态与访问事件](#f9)，区分旧方案的问题与新方案的机制；这组设计示意本身不量化省下多少延迟。

修改：Complete Figure 8 cropped from the exact 16-page author Git PDF and rasterized at 576 dpi; compute and CXL memory node boundaries, both directories, DRAM, in-memory-state and migrated-page labels, Reads input and all numbered arrows retained; caption and prose excluded; no redrawing or recoloring.

署名：Gangqi Huang, Heiner Litz, and Yuanchao Xu. PIPM: Partial and Incremental Page Migration for Multi-host CXL Disaggregated Shared Memory. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790203. Copyright 2026 held by the owner/author(s). Source: https://github.com/hlitz/hlitz.github.io/blob/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf. Version: 16-page author-hosted ASPLOS 2026 conference-layout PDF, Git commit 5cc00b78573fa90cf6e87abdd66969aadda36d8d, blob 0613485dc778d47325872ccf5c4749283fbc7060; publisher-byte identity not independently asserted. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 8 cropped from the exact 16-page author Git PDF and rasterized at 576 dpi; compute and CXL memory node boundaries, both directories, DRAM, in-memory-state and migrated-page labels, Reads input and all numbered arrows retained; caption and prose excluded; no redrawing or recoloring. No endorsement implied.
