# 架构与机制图：怎样把系统讲清楚？

[首页](../README.md) · [实验数据图](experimental-figures.md) · [按19类研究对象找原图](../catalog/by-object.md) · [按对象看设计精选](../catalog/by-object.md#design-by-object) · [贡献案例](../CONTRIBUTING.md)

先选读者要追踪的对象，再决定框和箭头。下面 54 个案例、145 张原图卡使用已发布、逐图标注来源与许可的原图；点击图号直接在 GitHub 看图。建议是原创解读，每张保留精确版本与审核记录，不以单图审核代替整篇论文审核。

<a id="browse-design"></a>
## 按问题扫图

点击缩略图直接打开完整图页（含作者、版本、许可与修改说明）；“读法”跳到本页解释。以下是同一批已发布资产的缩小展示，不是新增图片；小图看不清的字段请进入原图查看。

**按用途直接看图：** [硬件连接还是工具流程？](#browse-hardware-tool) · [硬件资源与系统边界](#browse-structure) · [流水线与跨层数据流](#browse-flow) · [软件接口与运行时](#browse-software) · [协议事件与状态表示](#browse-state) · [仿真工具与执行工作流](#browse-simulation)

**连线代表什么？** [Quartz F3／F7 的层级与局部结构](#hardware-vs-tool)、[DCC F3 的编译产物](../gallery/papers/isca-2026-dcc.md#f3)、[CXL-NIC F6 的轮询事件顺序](../gallery/papers/micro-2025-cxlnic.md#f6)不能共用一种无标签箭头。画图时在图例或箭头旁注明结构连接、数据、事件或产物；结构与先后关系都要讲时分面，局部放大引线不当作传输，事件间距不当作实测时间。

**两分钟先看图作答：** [相似数字是对象索引、条件路径，还是操作步骤？](exercises.md#three-number-meanings) 用 Cxlalloc F2、LVM F7 与 HMFS F5 对照，答案折叠。

**颜色也要辨含义：** [渐变、候选色阶与定量热图的两分钟对照](exercises.md#color-meaning-evidence)。

<a id="browse-hardware-tool"></a>
### 硬件连接还是工具流程？先看框里装什么

| 目标硬件的组件与互连 | 生成模拟器与 RTL 的工具流程 |
|---|---|
| [<img src="../gallery/assets/micro-2025-quartz-F3-970b96e1e742e25f.png" alt="Quartz F3：chiplet 内的 tile 与互连，局部展开 PE、Router 和 Scratchpad" width="240">](../gallery/papers/micro-2025-quartz.md#f3)<br>[Quartz F3 · p4 · 来源与许可](../gallery/papers/micro-2025-quartz.md#f3) · [读法](#hardware-vs-tool) | [<img src="../gallery/assets/isca-2025-assassyn-F3-4c249b7e781d32ba.png" alt="Assassyn F3：语言前端经编译与改写生成模拟器和 RTL 两种后端" width="240">](../gallery/papers/isca-2025-assassyn.md#f3)<br>[Assassyn F3 · p3 · 来源与许可](../gallery/papers/isca-2025-assassyn.md#f3) · [已有完整图与读法](#simulator-vs-rtl) |
| **软件选择、硬件阵列与单元放大怎样同图分层？**<br>[<img src="../gallery/assets/dac-2026-zkflex-F4-45f3915265ca78ec.png" alt="ZK-Flex F4：CPU 软件优化器、ASIC 阵列与 TCore 局部架构" width="240">](../gallery/papers/dac-2026-zkflex.md#f4)<br>[F4 · p3 · 完整图与署名](../gallery/papers/dac-2026-zkflex.md#f4) · [读法](#zkflex-software-array-core) | 虚线划软硬件域，图例区分计算、存储和路由；放大箭头与编译产物流向分开读。 |
| **计算芯粒怎样接到 I/O die？**<br>[<img src="../gallery/assets/isca-2026-dicephy-F1-d575c7e9879a13b4.png" alt="DICE PHY F1：四个 CCD 经 PHY 连接 IOD，区分芯粒内缓存与内存控制器" width="240">](../gallery/papers/isca-2026-dicephy.md#f1)<br>[F1 · p1 · 来源与许可](../gallery/papers/isca-2026-dicephy.md#f1) · [边界与数据通路对读](#chiplet-boundaries) | 先看组件归属，再从 F4 看数据与反馈；不是模拟器宿主结构。 |
| **同一流水线，事件与 RTL 如何对应？**<br>[<img src="../gallery/assets/isca-2025-assassyn-F2-f8f1595bc593dab5.png" alt="Assassyn F2：目标流水线、FIFO 数据握手、事件模型、RTL 与周期轨迹" width="240">](../gallery/papers/isca-2025-assassyn.md#f2)<br>[F2 · p3 · 来源与许可](../gallery/papers/isca-2025-assassyn.md#f2) · [与 F3 对读](#simulator-vs-rtl) | F2 对齐目标流水线的不同表达；上方同文 F3 才画工具怎样生成两种后端。 |
| **Tile 内部怎样接到存储与网络？**<br>[<img src="../gallery/assets/micro-2025-quartz-F7-0233a726699a8692.png" alt="Quartz F7：SRAM、合并器、PE 内两类任务结构和 Router 的连接" width="240">](../gallery/papers/micro-2025-quartz.md#f7)<br>[F7 · p7 · 完整图与署名](../gallery/papers/micro-2025-quartz.md#f7) · [与总览对读](#hardware-vs-tool) | F3 给层级位置，F7 放大内部连接；框的大小不是物理面积。 |
| **如何让候选生成、剪枝和最终映射可追踪？**<br>[<img src="../gallery/assets/arxiv-2511.15503v5-dcc-F5-d874d8c17610b446.png" alt="DCC F5：带编号的tiling草案经剪枝进入数据到计算tile映射" width="240">](../gallery/papers/isca-2026-dcc.md#f5)<br>[F5 · p6 · 完整图与署名](../gallery/papers/isca-2026-dcc.md#f5) · [读法](#dcc-draft-trace) | 保留淘汰前后编号，区分数据划分与计算映射；阶段箭头不是硬件连线。 |
| **编译时传递的是什么？**<br>[<img src="../gallery/assets/arxiv-2511.15503v5-dcc-F3-fd89211ea5ca3324.png" alt="DCC F3：内核经调度生成、代码优化与预测形成配置和 IR" width="240">](../gallery/papers/isca-2026-dcc.md#f3)<br>[F3 · p4 · 来源与许可](../gallery/papers/isca-2026-dcc.md#f3) · [对读](#dcc-workflow-backends) | **配置面向什么硬件层级？**<br>[<img src="../gallery/assets/arxiv-2511.15503v5-dcc-F4-e4433ec2827f2ad1.png" alt="DCC F4：主机内存与 XPU，三个 PIM 后端的组、通道和 bank 层级" width="240">](../gallery/papers/isca-2026-dcc.md#f4)<br>[F4 · p5 · 来源与许可](../gallery/papers/isca-2026-dcc.md#f4) · [对读](#dcc-workflow-backends) |

首行 Quartz 找资源归属与连通关系，Assassyn F3 沿 ProgIR、Sim、Impl 找表示变换和产物；两篇不是同一硬件设计。Assassyn F2/F3 则可同文对读，区分目标系统的表达与工具生成流程。

<a id="browse-structure"></a>
### 硬件资源、实现结构与系统边界

找主机、存储层、目录和数据落点；生成 RTL 的局部实现另标明，不与整机拓扑混为一张图。

| 原图 | 原图 |
|---|---|
| **阶段名称怎样变成明确的局部流水线？**<br>[<img src="../gallery/assets/micro-2025-atr-F9-5675b3fae584c031.png" alt="ATR F9：SRT 与译码输入、Cycle 1/2 及两路输出" width="240">](../gallery/papers/micro-2025-atr.md#f9)<br>[F9 · p7 · 完整图与署名](../gallery/papers/micro-2025-atr.md#f9) · [读法](#atr-bulk-marking-pipeline) | 保留级间结构、显式周期标签与输出名；不从框距推断端到端耗时。 |
| **局部检查流水线属于哪套主机—设备系统？**<br>[<img src="../gallery/assets/asplos-2026-naylor-F9-46a7f0f8348461b5.png" alt="CHERI-SIMT F9：SIMTight SM、Host CPU 与共享 Tag Controller 的系统连接" width="240">](../gallery/papers/asplos-2026-naylor.md#f9)<br>[F9 · p9 · 完整图与署名](../gallery/papers/asplos-2026-naylor.md#f9) · [读法](#cheri-host-device-system) | 分别保留 SM 与 CPU 路径，再找共享控制器；Host 标签不自动代表仿真器宿主。 |
| **新增跟踪逻辑落在原处理器的哪里？**<br>[<img src="../gallery/assets/micro-2025-atr-F7-0cc41160a0a87ffa.png" alt="ATR F7：原处理器结构、蓝色修改标记与 Consumer Count 字段放大" width="240">](../gallery/papers/micro-2025-atr.md#f7)<br>[F7 · p6 · 署名与许可](../gallery/papers/micro-2025-atr.md#f7) · [对读](#atr-hardware-modifications) | 保留原结构，颜色只标修改；字段放大和流水阶段不混作时间线。 |
| **单元编号与局部处理编号怎样分开读？**<br>[<img src="../gallery/assets/arxiv-2504.03732v4-sage-F11-42927f57a2dcfaf8.png" alt="SAGe F11：扫描、读段构建与控制单元，含寄存器、编码表和编号路径" width="240">](../gallery/papers/hpca-2026-sage.md#f11)<br>[F11 · p9 · 完整图与署名](../gallery/papers/hpca-2026-sage.md#f11) · [读法](#sage-unit-paths) | 外框分单元，输入名对应寄存器，内部路径另编号；不是 13 个时钟周期。 |
| **从模块放大到单元，哪些线只是指示范围？**<br>[<img src="../gallery/assets/micro-2025-columndisturb-F3-4cba120faefb1d15.png" alt="ColumnDisturb F3：DRAM 模块、Bank、Subarray、单元与感放的逐级放大" width="240">](../gallery/papers/micro-2025-columndisturb.md#f3)<br>[F3 · p3 · 完整图与署名](../gallery/papers/micro-2025-columndisturb.md#f3) · [读法](#dram-zoom-levels) | Memory Channel 是连接，虚线是放大对应；层级、器件符号和实际芯片版图不能混读。 |
| **三个队列分别保存什么，条件路径如何标出？**<br>[<img src="../gallery/assets/isca-2026-loadeddice-F3-5d72b06fe12d364f.png" alt="Loaded Dice F3：SSQ、SHQ、PMQ 与选择、相交、更新和缓解路径" width="240">](../gallery/papers/isca-2026-loadeddice.md#f3)<br>[F3 · p4 · 完整图与署名](../gallery/papers/isca-2026-loadeddice.md#f3) · [读法](#prism-queue-roles) | 队列名称与字段分开标注，随机选择符号和条件出口保留；示意格数不表示实际容量。 |
| **同一加速功能放在不同边界内，怎样并列？**<br>[<img src="../gallery/assets/arxiv-2504.03732v4-sage-F12-92c826d14ac38d59.png" alt="SAGe F12：独立设备、分析加速器内与 SSD 内的三种集成方案" width="240">](../gallery/papers/hpca-2026-sage.md#f12)<br>[F12 · p10 · 署名与许可](../gallery/papers/hpca-2026-sage.md#f12) · [读法](#sage-integration-boundaries) | 用面板与外框表示替代部署；编号不是执行步骤，位置不表示时延。 |
| **请求分配到哪个设备，设备内部又在哪里计算？**<br>[<img src="../gallery/assets/arxiv-2504.17584v2-chime-F6-1ef61890f453e99e.png" alt="CHIME F6：GPU–DIMM-PIM系统总览图" width="240">](../gallery/papers/isca-2026-chime.md#f6)<br>[F6 · p6 · 署名与许可](../gallery/papers/isca-2026-chime.md#f6) · [对读](#chime-placement-pipeline) | 请求映射、PCIe 路径与部件放大分别读；不是宿主运行流程。 |
| **可重构阵列中，哪些对象移动、哪些保持原位？**<br>[<img src="../gallery/assets/dac-2024-qpilot-F2-196d27fc2b2fe887.png" alt="Q-Pilot F2：固定 SLM 原子、可移动 AOD 网格与 Rydberg 范围" width="240">](../gallery/papers/dac-2024-qpilot.md#f2)<br>[F2 · p1 · 署名与许可](../gallery/papers/dac-2024-qpilot.md#f2) · [读法](#qpilot-movable-grid) | 用编号追踪前后位置，图例分开网格、作用范围与有效 CZ；不是连续运动轨迹或时延图。 |
| **配对连接与共享池怎样并排交代？**<br>[<img src="../gallery/assets/asplos-2026-cxlmodel-F4-91b77ebbe8e73c88.png" alt="CXL0 F4：Host-Device Pairing 与 Memory Pool 两种组织" width="240">](../gallery/papers/asplos-2026-cxlmodel.md#f4)<br>[F4 · p9 · 署名与许可](../gallery/papers/asplos-2026-cxlmodel.md#f4) · [读法](#cxl-topology-contrast) | 保留相同 Host／Cache 标记，以协议标签区分连接；不是访问时间线。 |
| **包内格式怎样区别于队列放行条件？**<br>[<img src="../gallery/assets/micro-2025-netsparse-F6-96942c06a22e11fa.png" alt="NetSparse F6：分层协议字段、字节宽度与重复 PR 记录" width="240">](../gallery/papers/micro-2025-netsparse.md#f6)<br>[F6 · p7 · 完整图与署名](../gallery/papers/micro-2025-netsparse.md#f6) · [读法](#netsparse-packet-fields) | 用层名、字段宽度和重复记录画格式；等待条件另用队列图表达。 |
| **局部交换机之外，网络规模怎样画？**<br>[<img src="../gallery/assets/micro-2025-netsparse-F11-0b43923fed66f223.png" alt="NetSparse F11：Core Layer、ToR Switch 与带省略号的节点分组拓扑" width="240">](../gallery/papers/micro-2025-netsparse.md#f11)<br>[F11 · p10 · 完整图与署名](../gallery/papers/micro-2025-netsparse.md#f11) · [读法](#netsparse-network-scale) | 保留层名、组边界和节点标签；省略号不当成断连，可见框数不当完整规模。 |
| **局部单元怎样同时交代主机、内存与网络出口？**<br>[<img src="../gallery/assets/micro-2025-netsparse-F5-b1f5b94d3f5b8955.png" alt="NetSparse F5：RIG 单元内部缓冲、逻辑引擎与主机、内存、网络接口" width="240">](../gallery/papers/micro-2025-netsparse.md#f5)<br>[F5 · p6 · 署名与许可](../gallery/papers/micro-2025-netsparse.md#f5) · [读法](#netsparse-rig-ports) | 保留单元外框，让内部状态与外部收发接口分别可见。 |
| **硬件共享层次怎样变成可搜索配置？**<br>[<img src="../gallery/assets/dac-2026-sandwich-F6-3795d05b686a339c.png" alt="Sandwich F6：资源层次、TopoTree 变换与配置解释双面板" width="240">](../gallery/papers/dac-2026-sandwich.md#f6)<br>[F6 · p5 · 署名与许可](../gallery/papers/dac-2026-sandwich.md#f6) · [读法](#sandwich-resource-tree) | 树边是共享层次；Group／Remove 改变搜索表示与用核方案，不改造芯片。 |
| **事务阶段和存储区域怎样放在一张总览中？**<br>[<img src="../gallery/assets/asplos-2026-crest-F5-63832b623bf1967b.png" alt="CREST F5：计算池的事务工作流与内存池的记录、日志分区" width="240">](../gallery/papers/asplos-2026-crest.md#f5)<br>[F5 · p5 · 署名与许可](../gallery/papers/asplos-2026-crest.md#f5) · [读法](#crest-pools-workflow) | 用池边界分位置，用内部框分职责；两列不是两条时间轴。 |
| **跨芯粒数据与反馈分别接到哪里？**<br>[<img src="../gallery/assets/isca-2026-dicephy-F11-22986ba083898424.png" alt="DICE PHY F11：发送缓冲、串行链路、接收与解码，以及 ACK/NACK 回线" width="240">](../gallery/papers/isca-2026-dicephy.md#f11)<br>[F11 · p8 · 来源与许可](../gallery/papers/isca-2026-dicephy.md#f11) · [读法](#dice-router-feedback) | 在路由器边界内标缓冲和处理部件，反向线标消息名；连线不是时间轴。 |
| **本地执行用哪个版本，何时跨节点取入？**<br>[<img src="../gallery/assets/asplos-2026-crest-F8-772f5d07f35be051.png" alt="CREST F8：CN 本地记录缓存、MN 远端记录与执行区域" width="240">](../gallery/papers/asplos-2026-crest.md#f8)<br>[F8 · p7 · 署名与许可](../gallery/papers/asplos-2026-crest.md#f8) · [读法](#crest-local-remote) | 先画存放边界，再展开执行块；取入箭头不是每次请求的必经路径。 |
| **请求跨过哪些硬件节点与协议域？**<br>[<img src="../gallery/assets/asplos-2026-vcxlgen-F3-268516eb2f782bc2.png" alt="vCXLGen F3：Intel/Arm 主机与 CXL 内存节点、协议域和编号请求路径" width="240">](../gallery/papers/asplos-2026-vcxlgen.md#f3)<br>[F3 · p5 · 完整原图与署名](../gallery/papers/asplos-2026-vcxlgen.md#f3) · [边界→时序](#protocol) | 颜色区分协议域，编号箭头追请求与响应；不是物理布线或延迟坐标。 |
| **模型存在哪里，访问它的硬件在哪里？**<br>[<img src="../gallery/assets/micro-2025-lvm-F7-07ace1bb2e10e1a8.png" alt="LVM F7：处理器 MMU 内的 Walk Cache、Walker 与主存中的模型和页表项" width="240">](../gallery/papers/micro-2025-lvm.md#f7)<br>[F7 · p9 · 完整图与署名](../gallery/papers/micro-2025-lvm.md#f7) · [读法](#lvm-hardware-placement) | 处理器部件与主存内容分边界画；页内表示的放大不应读成新增硬件单元。 |
| **系统有哪些部件，数据在哪里？**<br>[<img src="../gallery/assets/asplos-2026-pipm-F6-4ba81c7e9fa7bba7.png" alt="PIPM F6：主机、CXL 节点与映射表；查询不等于搬运" width="240">](../gallery/papers/asplos-2026-pipm.md#f6)<br>[PIPM F6 · 完整图与署名](../gallery/papers/asplos-2026-pipm.md#f6) · [读法](#overview) · [F6/F9 对读](#pipm-resource-events) | **逻辑共享的数据实际在哪里？**<br>[<img src="../gallery/assets/eurosys-2026-ldc-F4-22562e616ccd60b3.png" alt="LDC F4：本地命中、远程命中与写入分流" width="240">](../gallery/papers/eurosys-2026-ldc.md#f4)<br>[LDC F4 · 完整图与署名](../gallery/papers/eurosys-2026-ldc.md#f4) · [读法与实验](#cache-placement) |
| **文件内容与元数据结构怎么分开？**<br>[<img src="../gallery/assets/socc-2025-hmfs-F3-746a3cf5aea89e93.png" alt="HMFS F3：数据服务器、元数据服务器与局部索引展开" width="240">](../gallery/papers/socc-2025-hmfs.md#f3)<br>[HMFS F3 · 完整图与署名](../gallery/papers/socc-2025-hmfs.md#f3) · [读法与实验](#metadata-structure) | **共享池中的哪些内容需要协调？**<br>[<img src="../gallery/assets/sosp-2026-xtra-F3-8a43d513a34f2413.png" alt="XTRA F3：协调目录的锁与版本，以及分离的应用数据、索引和日志" width="240">](../gallery/papers/sosp-2026-xtra.md#f3)<br>[XTRA F3 · 完整图与署名](../gallery/papers/sosp-2026-xtra.md#f3) · [读法与实验](#xtra-coordination) |
| **生成 RTL 怎样实现 stage、寄存器和 FIFO？**<br>[<img src="../gallery/assets/isca-2025-assassyn-F10-78eb47fb1dd25852.png" alt="Assassyn F10：stage、寄存器与 FIFO 的 RTL 支持结构" width="240">](../gallery/papers/isca-2025-assassyn.md#f10)<br>[Assassyn F10 · 完整图与署名](../gallery/papers/isca-2025-assassyn.md#f10) · [读法](#simulator-vs-rtl) | 这是工具生成的硬件支持结构，不是宿主模拟器进程；同文 F9 才展开软件调度。 |
| **连线是部署关系，还是一次访问？**<br>[<img src="../gallery/assets/eurosys-2026-ldc-F1-fb0a7d432fae664f.png" alt="LDC F1：副本内缓存与磁盘，跨副本 RDMA 逻辑池" width="240">](../gallery/papers/eurosys-2026-ldc.md#f1)<br>[F1 · 完整图与署名](../gallery/papers/eurosys-2026-ldc.md#f1) · [与 F4 对读](#cache-placement) | 副本边界不等于网络布线；F4 再标具体读写路径。 |
| **对象关联到哪个同步槽，槽里存什么？**<br>[<img src="../gallery/assets/sosp-2026-xtra-F4-34e7fed99bb5a5df.png" alt="XTRA F4：共享对象映射与 64 位同步槽字段" width="240">](../gallery/papers/sosp-2026-xtra.md#f4)<br>[XTRA F4 · 完整图与署名](../gallery/papers/sosp-2026-xtra.md#f4) · [F3→F4→F5 读法](#xtra-coordination) | 映射箭头与字段放大表达静态关系；事务先后另看 F5。 |
| **主机接口与网络收发在哪里相接？**<br>[<img src="../gallery/assets/micro-2025-netsparse-F4-1fc3e7b46551bd57.png" alt="NetSparse F4：Host、PCIe、NoC 与 Concat/Deconcat 收发通路" width="240">](../gallery/papers/micro-2025-netsparse.md#f4)<br>[NetSparse F4 · 完整图与署名](../gallery/papers/micro-2025-netsparse.md#f4) · [读法](#nic-boundaries) | 先认硬件边界，再按箭头区分出站拼接与入站拆分。 |
| **本地在哪里，百分比数的又是什么？**<br>[<img src="../gallery/assets/asplos-2026-pipm-F1-fd20fca07ac1a5b5.png" alt="PIPM F1：主机本地 DRAM 与 CXL 共享池的拓扑边界" width="240">](../gallery/papers/asplos-2026-pipm.md#f1)<br>[F1 · 完整图与署名](../gallery/papers/asplos-2026-pipm.md#f1) · [拓扑与 F5/F11 对读](#pipm-topology-evidence) | 区分迁移次数、访问命中与时间损失，不能由链路推出比例。 |
| **结果的每一项从哪里来？**<br>[<img src="../gallery/assets/micro-2025-loopfrog-F5-6efbe3c3508752f8.png" alt="LoopFrog F5：T1 结果逐项选择 SSB 条目或 Memory" width="240">](../gallery/papers/micro-2025-loopfrog.md#f5)<br>[F5 · p6 · 完整图与署名](../gallery/papers/micro-2025-loopfrog.md#f5) · [读法](#loopfrog-read-selection) | 将存储位置与结果按行对齐，用箭头标明本例选中的来源；不把选择关系画成时间轴。 |
| **软件分配与硬件查询怎样放在同一总览？**<br>[<img src="../gallery/assets/arxiv-2508.02007v2-revelator-F4-ef9471b6a055c395.png" alt="Revelator F4：OS分配与硬件转换的独立入口、协同边界和回退出口" width="240">](../gallery/papers/isca-2026-revelator.md#f4)<br>[F4 · p5 · 完整图与署名](../gallery/papers/isca-2026-revelator.md#f4) · [读法](#revelator-os-hardware) | 跨层总览分别标请求入口、共享规则与出口；编号不等于一次请求的连续时序。 |
| **不同误差分别作用在哪里？**<br>[<img src="../gallery/assets/todaes-2026-redon-F13-de39ca94e106c8f5.png" alt="ReDON F13：层间错位、读出噪声与元表面制造误差" width="240">](../gallery/papers/todaes-2026-redon.md#f13)<br>[F13 · p15 · 完整图与署名](../gallery/papers/todaes-2026-redon.md#f13) · [读法](#redon-error-locations) | 按受影响对象分面，分别画位置、读出和器件变化；示意波形没有测量坐标。 |
| **新增部件放在哪里？**<br>[<img src="../gallery/assets/micro-2025-loopfrog-F3-12f4d67c0e11b787.png" alt="LoopFrog F3：共享、分区、复制和新增的处理器结构" width="240">](../gallery/papers/micro-2025-loopfrog.md#f3)<br>[F3 · 完整图与署名](../gallery/papers/micro-2025-loopfrog.md#f3) · [对读](#loopfrog-buffer-boundary) | **该部件内部保存什么？**<br>[<img src="../gallery/assets/micro-2025-loopfrog-F4-34807b550c7a3b1a.png" alt="LoopFrog F4：推测状态缓冲区的切片、字段及读写接口" width="240">](../gallery/papers/micro-2025-loopfrog.md#f4)<br>[F4 · 完整图与署名](../gallery/papers/micro-2025-loopfrog.md#f4) · [对读](#loopfrog-buffer-boundary) |
| **查询在哪里进入计算型 SSD？**<br>[<img src="../gallery/assets/arxiv-2606.26468v1-grains-F6-f5465aed3651a526.png" alt="GRAINS F6：主机、SSD 控制器、内部 DRAM 元数据与 NAND die 内 PE" width="240">](../gallery/papers/isca-2026-grains.md#f6)<br>[F6 · p7 · 完整图与署名](../gallery/papers/isca-2026-grains.md#f6) · [读法](#grains-host-device) | 用嵌套边界区分主机、控制器和闪存内部；编号路径不是延迟刻度。 |


<a id="browse-flow"></a>
### 流水线与跨层数据流

找数据通路、反馈和算子到器件的对应。

| 原图 | 原图 |
|---|---|
| **部件连接和通信／计算重叠怎样分面？**<br>[<img src="../gallery/assets/arxiv-2504.17584v2-chime-F7-15d3ad473023bbc0.png" alt="CHIME F7：PIM处理单元设计与无气泡流水机制图" width="240">](../gallery/papers/isca-2026-chime.md#f7)<br>[F7 · p7 · 署名与许可](../gallery/papers/isca-2026-chime.md#f7) · [对读](#chime-placement-pipeline) | 左侧放硬件边界，右侧放流水关系；示意不等于测量时间线。 |
| **多个候选通过第一关，为何只输出一个？**<br>[<img src="../gallery/assets/arxiv-2508.02007v2-revelator-F6-45f9d830f0301332.png" alt="Revelator F6：候选利用率标记、带宽推测度限制与过滤结果" width="240">](../gallery/papers/isca-2026-revelator.md#f6)<br>[F6 · p7 · 完整图与署名](../gallery/papers/isca-2026-revelator.md#f6) · [读法](#revelator-filter-example) | 把两个输入条件、各自判断和最终结果分别画出；示例色阶不是实验热图。 |
| **读与写只是把箭头反过来吗？**<br>[<img src="../gallery/assets/arxiv-2504.03732v4-sage-F5-933228a5d9e08968.png" alt="SAGe F5：请求和数据准备路径，与主机压缩写入的双面板" width="240">](../gallery/papers/hpca-2026-sage.md#f5)<br>[F5 · p6 · 完整图与署名](../gallery/papers/hpca-2026-sage.md#f5) · [读法](#sage-read-write-roles) | 按读写分面标处理职责，区分请求、压缩数据和准备后的数据。 |
| **嵌套过程怎样同时交代两层遍历？**<br>[<img src="../gallery/assets/arxiv-2508.02007v2-revelator-F8-52898d8cfcb00fef.png" alt="Revelator F8：两层页表遍历的括号范围与水平、对角路径" width="240">](../gallery/papers/isca-2026-revelator.md#f8)<br>[F8 · p8 · 完整图与署名](../gallery/papers/isca-2026-revelator.md#f8) · [读法](#revelator-nested-paths) | 给两层过程各自标范围，再区分路径端点；图的横纵方向不是时间坐标。 |
| **矩阵条目与节点间传输是一对一吗？**<br>[<img src="../gallery/assets/micro-2025-netsparse-F1-d360ed1ed7f49ff9.png" alt="NetSparse F1：矩阵条目、属性编号与节点间传输的对应" width="240">](../gallery/papers/micro-2025-netsparse.md#f1)<br>[F1 · p2 · 完整图与署名](../gallery/papers/micro-2025-netsparse.md#f1) · [看图作答](#netsparse-entry-transfer) | 用条目字母、属性编号和端点身份连接两种表示，不按非零项数直接数传输。 |
| **多个操作怎样组成一个任务？**<br>[<img src="../gallery/assets/micro-2025-quartz-F4-2af0f268959dcd7b.png" alt="Quartz F4：Einsum、分区后的依赖与组合任务三步对照" width="240">](../gallery/papers/micro-2025-quartz.md#f4)<br>[F4 · p4 · 完整图与署名](../gallery/papers/micro-2025-quartz.md#f4) · [看图作答](#quartz-task-composition) | 保留颜色身份、依赖箭头和收发符号跨步骤对应；渐变色不表示性能。 |
| **分支汇合时，三种形状标注怎样分开？**<br>[<img src="../gallery/assets/asplos-2026-step-F6-7c0e588c5053d0ff.png" alt="STeP F6：混合专家流程中的 Tensor、Stream 与 Datatype (Tile) 标注" width="240">](../gallery/papers/asplos-2026-step.md#f6)<br>[F6 · p7 · 完整图与署名](../gallery/papers/asplos-2026-step.md#f6) · [读法](#step-three-shapes) | 同时保留整体张量、流与 tile 标签，沿分支核对；形状数字不充当时间或设备数。 |
| **流形状与内存中的 Tile 怎样同时交代？**<br>[<img src="../gallery/assets/asplos-2026-step-F3-36b36abc1a8dc2fb.png" alt="STeP F3：Bufferize、Memory 与带独立 Ref. 输入的 Streamify" width="240">](../gallery/papers/asplos-2026-step.md#f3)<br>[F3 · p5 · 完整图与署名](../gallery/papers/asplos-2026-step.md#f3) · [读法](#step-stream-buffer-shapes) | 操作框旁保留形状和参数，内存对象另画；Ref. 与 Input 分开接入，不把流箭头当物理总线。 |
| **流水线路径与阶段名称怎样分开标注？**<br>[<img src="../gallery/assets/micro-2025-stackengine-F1-170949b73328587d.png" alt="StackEngine F1：Decode、Op Queue、Stack Engine、Dispatch Window、Scheduler 与端口概览" width="240">](../gallery/papers/micro-2025-stackengine.md#f1)<br>[F1 · p3 · 完整图与署名](../gallery/papers/micro-2025-stackengine.md#f1) · [读法](#stackengine-pipeline-labels) | 主路径用实线，Dispatch／Issue 文字另列；概览格数不是实测吞吐或周期数。 |
| **token 位置怎样变成容量模型？**<br>[<img src="../gallery/assets/micro-2025-streamtensor-F8-e2b6d518c231949b.png" alt="StreamTensor F8：token 位置、分段线性模型与 FIFO 延迟约束六面板" width="240">](../gallery/papers/micro-2025-streamtensor.md#f8)<br>[F8 · p10 · 完整图与署名](../gallery/papers/micro-2025-streamtensor.md#f8) · [读法](#streamtensor-token-model) | 保留编号与 Source／Target 配色跨面板对应；Tokens–Time 模型线不是实测时间序列。 |
| **同一计算怎样在图表示和序列表示间对齐？**<br>[<img src="../gallery/assets/dac-2026-trace-F3-7d4e6e8d53241921.png" alt="TRACE F3：Graph View、Sequence View 与分层编码及函数差异学习" width="240">](../gallery/papers/dac-2026-trace.md#f3)<br>[F3 · p3 · 署名与许可](../gallery/papers/dac-2026-trace.md#f3) · [读法](#trace-graph-sequence) | 同名算子和变量跨列对齐；层次变化不是芯片流水周期。 |
| **调用怎样改写为 FIFO 与事件订阅？**<br>[<img src="../gallery/assets/isca-2025-assassyn-F7-93b62c9d8ab8083d.png" alt="Assassyn F7：inc/adder 的等待、bind 与 FIFO 降低五面板" width="240">](../gallery/papers/isca-2025-assassyn.md#f7)<br>[F7 · p7 · 署名与许可](../gallery/papers/isca-2025-assassyn.md#f7) · [读法](#assassyn-call-lowering) | 变换箭头标出编译动作；不是消息顺序或硬件连线。 |
| **矩阵块怎样对应数据分段和校验输出？**<br>[<img src="../gallery/assets/isca-2026-dicephy-F6-ca588d40980f68f8.png" alt="DICE PHY F6：同色矩阵块与 flit 分段对应，展开校验计算" width="240">](../gallery/papers/isca-2026-dicephy.md#f6)<br>[F6 · p5 · 来源与许可](../gallery/papers/isca-2026-dicephy.md#f6) · [读法](#dice-encoding-layout) | 颜色保持对象对应，运算树交代组合关系；不是芯粒拓扑或周期序列。 |
| **模型中的数据流与参数影响怎样分开？**<br>[<img src="../gallery/assets/isca-2026-dicephy-F2-c53bd0bbd36d3519.png" alt="DICE PHY F2：实线数据变换与虚线参数输入" width="240">](../gallery/papers/isca-2026-dicephy.md#f2)<br>[F2 · p1 · 完整图与署名](../gallery/papers/isca-2026-dicephy.md#f2) · [读法](#dice-model-parameters) | 在线旁标信息位、编码位和符号，在另一类线旁标参数；模型依赖不等于硬件连线或测量结果。 |
| **数据与反馈走哪条路？**<br>[<img src="../gallery/assets/isca-2026-dicephy-F4-25eb5384717827f2.png" alt="DICE PHY F4：正向数据通路与反向 ACK/NACK" width="240">](../gallery/papers/isca-2026-dicephy.md#f4)<br>[DICE PHY F4 · 完整图与署名](../gallery/papers/isca-2026-dicephy.md#f4) · [读法](#pipeline) | **软件算子怎样落到光电器件？**<br>[<img src="../gallery/assets/todaes-2026-redon-F2-c604ae5143df274d.png" alt="ReDON F2：软件模型与光学传播、传感、电子调制的对应" width="240">](../gallery/papers/todaes-2026-redon.md#f2)<br>[ReDON F2 · 完整图与署名](../gallery/papers/todaes-2026-redon.md#f2) · [读法](#optical-mapping) |
| **一个条件怎样对应多个数据位置？**<br>[<img src="../gallery/assets/ipdps2026-vla-quantum-F1-233c6d5be3f5b3e9.png" alt="VLA Quantum F1：条件数组、T/F 谓词与逐位置中间结果" width="240">](../gallery/papers/ipdps2026-vla-quantum.md#f1)<br>[F1 · p3 · 完整图与署名](../gallery/papers/ipdps2026-vla-quantum.md#f1) · [读法](#vector-predicate-example) | 将代码条件与数据列对齐，保留谓词行和中间结果；未画写回时不从中间零值推断输出被清零。 |
| **四面板是四步，还是两条比较维度？**<br>[<img src="../gallery/assets/ics-2025-fused3s-F4-36d1adeafdee3fdb.png" alt="Fused3S F4：左右 SDDMM 与 SpMM，上下原始与置换布局" width="240">](../gallery/papers/ics-2025-fused3s.md#f4)<br>[F4 · p8 · 完整图与署名](../gallery/papers/ics-2025-fused3s.md#f4) · [读法](#fused3s-layout-comparison) | 算子分列、布局分行，固定一列比较变换前后；输入与输出布局分别跟踪，不把四格连成执行顺序。 |
| **同色跨图还代表同一级任务吗？**<br>[<img src="../gallery/assets/ics-2025-fused3s-F3-7fcdc00083f32567.png" alt="Fused3S F3：各warp寄存器与共享内存的四面板划分" width="240">](../gallery/papers/ics-2025-fused3s.md#f3)<br>[F3 · p7 · 完整图与署名](../gallery/papers/ics-2025-fused3s.md#f3) · [读法](#fused3s-warp-storage) | 从线程块进入warp层级时重新读图例；用同名矩阵和尺寸对齐分工，不把颜色当利用率。 |
| **同一行由几个线程块负责？**<br>[<img src="../gallery/assets/ics-2025-fused3s-F2-7e2e1166c3d4aee1.png" alt="Fused3S F2：node-parallel 与 edge-parallel 数据归属" width="240">](../gallery/papers/ics-2025-fused3s.md#f2)<br>[Fused3S F2 · 完整图与署名](../gallery/papers/ics-2025-fused3s.md#f2) · [读法](#thread-block-ownership) | **逻辑状态怎样装入宿主寄存器？**<br>[<img src="../gallery/assets/ipdps2026-vla-quantum-F4-43f0b9e0fd3d6e69.png" alt="VLA Quantum F4：交错复数状态向量从内存拆到 v0/v1" width="240">](../gallery/papers/ipdps2026-vla-quantum.md#f4)<br>[VLA Quantum F4 · 完整图与署名](../gallery/papers/ipdps2026-vla-quantum.md#f4) · [读法](#vector-register-mapping) |
| **等待怎样变成执行块重叠？**<br>[<img src="../gallery/assets/asplos-2026-crest-F9-f4e21793853d19ca.png" alt="CREST F9：键依赖、等待与事务执行块重叠" width="240">](../gallery/papers/asplos-2026-crest.md#f9)<br>[CREST F9 · 完整图与署名](../gallery/papers/asplos-2026-crest.md#f9) · [读法](#transaction-block-overlap) | **依赖声明能当作执行时间线吗？**<br>[<img src="../gallery/assets/eurosys-2026-fix-F4-410a92b0d6dabeda.png" alt="Fix F4：目录引用与递归调用的立即及后续依赖" width="240">](../gallery/papers/eurosys-2026-fix.md#f4)<br>[Fix F4 · 完整图与署名](../gallery/papers/eurosys-2026-fix.md#f4) · [与 CREST F9 对读](#dependency-vs-order) |
| **减少的是组内参数还是跨层参数？**<br>[<img src="../gallery/assets/todaes-2026-redon-F5-0355ff0c7c3ab802.png" alt="ReDON F5：组内共享与跨层共享的两种参数归属" width="240">](../gallery/papers/todaes-2026-redon.md#f5)<br>[ReDON F5 · 完整图与署名](../gallery/papers/todaes-2026-redon.md#f5) · [读法](#parameter-sharing) | 对齐共享前后结构与参数表达式；实验另看同文 F11。 |
| **电路表示：同一节点何时从算子变为中间值？**<br>[<img src="../gallery/assets/dac-2026-trace-F2-e2992a6a6cc7635d.png" alt="电路表示：同一节点何时从算子变为中间值？" width="240">](../gallery/papers/dac-2026-trace.md#f2)<br>[TRACE F2 · 完整图与署名](../gallery/papers/dac-2026-trace.md#f2) · [读法](#circuit-node-roles) | 固定节点编号，改变算子与中间值角色；步骤不是时钟。 |
| **内存保护：检查放进哪一级数据通路？**<br>[<img src="../gallery/assets/asplos-2026-naylor-F8-abbb5d79fa7137c6.png" alt="内存保护：检查放进哪一级数据通路？" width="240">](../gallery/papers/asplos-2026-naylor.md#f8)<br>[CHERI-SIMT F8 · 完整图与署名](../gallery/papers/asplos-2026-naylor.md#f8) · [读法](#capability-pipeline) | 沿地址计算找能力检查；共享功能单元单独接出。 |
| **融合前后，哪些连接改变了？**<br>[<img src="../gallery/assets/micro-2025-streamtensor-F1-d25ec9d1420051dd.png" alt="StreamTensor F1：经外存连接、FIFO 流连接及多批数据的重叠调度" width="240">](../gallery/papers/micro-2025-streamtensor.md#f1)<br>[F1 · p1 · 完整图与署名](../gallery/papers/micro-2025-streamtensor.md#f1) · [与接口布局对读](#tensor-layout-contract) | 保留 Kernel0–2 名称追踪连接变化；调度面板另画 Data 0/1/2，不把连线当时间轴。 |
| **同一张量为何还需要布局转换？**<br>[<img src="../gallery/assets/micro-2025-streamtensor-F5-eaf9a6c1af1ded62.png" alt="StreamTensor F5：同一张量的三种迭代布局与生产消费接口匹配" width="240">](../gallery/papers/micro-2025-streamtensor.md#f5)<br>[StreamTensor F5 · 完整图与署名](../gallery/papers/micro-2025-streamtensor.md#f5) · [读法](#tensor-layout-contract) | 先固定逻辑张量，再比较迭代映射；下一张 F6 展开编译变换。 |
| **阵列、单元与代码怎样保持对应？**<br>[<img src="../gallery/assets/isca-2025-assassyn-F5-ec7810a7283415a1.png" alt="Assassyn F5：阵列层级与代码映射" width="240">](../gallery/papers/isca-2025-assassyn.md#f5)<br>[F5 · p6 · 来源与许可](../gallery/papers/isca-2025-assassyn.md#f5) · [读法](#assassyn-array-mapping) | 先保持端口名，再分开单元内部与实例连接。 |
| **多来源写回怎样对应仲裁改写？**<br>[<img src="../gallery/assets/isca-2025-assassyn-F8-2caa9b9c001e7371.png" alt="Assassyn F8：共享资源与编译改写" width="240">](../gallery/papers/isca-2025-assassyn.md#f8)<br>[F8 · p7 · 来源与许可](../gallery/papers/isca-2025-assassyn.md#f8) · [读法](#assassyn-arbiter-rewrite) | 先标共享资源，再用颜色追踪改写前后的操作数。 |
| **优化一个阶段，会把代价移到另一个阶段吗？**<br>[<img src="../gallery/assets/dac-2026-sandwich-F1-85f36f21200182ea.png" alt="Sandwich F1：四种方案的 prefill 与 decode 时间示意" width="240">](../gallery/papers/dac-2026-sandwich.md#f1)<br>[F1 · p1 · 完整图与署名](../gallery/papers/dac-2026-sandwich.md#f1) · [读法](#sandwich-stage-tradeoff) | 保留相同阶段与两类耗时标记，比较取舍；无数值刻度的示意不能读出实测加速比。 |
| **两条分组路径怎样放进同一结构？**<br>[<img src="../gallery/assets/micro-2025-netsparse-F8-cd541d11f9825863.png" alt="NetSparse F8：入口、缓存处理与出口管线中的两条编号路径" width="240">](../gallery/papers/micro-2025-netsparse.md#f8)<br>[F8 · p8 · 完整图与署名](../gallery/papers/micro-2025-netsparse.md#f8) · [读法](#netsparse-switch-paths) | 先分管线角色，再沿每条路径的入口与出口读编号；不把全部编号串成统一时序。 |
| **循环结构怎样接到执行窗口示意？**<br>[<img src="../gallery/assets/micro-2025-loopfrog-F2-02c9d5e121fcfcc5.png" alt="LoopFrog F2：循环提示、顺序执行与并行执行的完整三面板" width="240">](../gallery/papers/micro-2025-loopfrog.md#f2)<br>[F2 · p3 · 完整图与署名](../gallery/papers/micro-2025-loopfrog.md#f2) · [读法](#loopfrog-loop-window) | 结构与执行分面，沿用 Header／Body／Continuation 配色；窗口不是测得的时长。 |
| **数据分区怎样接到分布式计算？**<br>[<img src="../gallery/assets/micro-2025-quartz-F6-35ce730e8e1a8a38.png" alt="Quartz F6：两 tile 的 A/B/Z 分区与 LB/LZ、发送接收视图" width="240">](../gallery/papers/micro-2025-quartz.md#f6)<br>[F6 · p5 · 完整图与署名](../gallery/papers/micro-2025-quartz.md#f6) · [读法](#quartz-partition-compute) | 按列保留 tile 身份，按行分开分区与计算；数据图不是硬件布线图。 |
| **数据依赖究竟落在哪个局部条目？**<br>[<img src="../gallery/assets/micro-2025-quartz-F9-495ebc4e86bb9b47.png" alt="Quartz F9：两个 tile 的矩阵与向量，用红框红线定位数据依赖" width="240">](../gallery/papers/micro-2025-quartz.md#f9)<br>[F9 · p8 · 完整图与署名](../gallery/papers/micro-2025-quartz.md#f9) · [读法](#quartz-data-dependencies) | 画出局部数据及下标后再连具体条目；依赖线不是物理链路或等间隔时间。 |
| **改变分区，还是改变输入数据？**<br>[<img src="../gallery/assets/micro-2025-quartz-F10-f4845980471b0dcd.png" alt="Quartz F10：相同稀疏矩阵的按行与轮转分区着色对照" width="240">](../gallery/papers/micro-2025-quartz.md#f10)<br>[F10 · p8 · 完整图与署名](../gallery/papers/micro-2025-quartz.md#f10) · [读法](#quartz-partition-colors) | 保留相同非零位置和输入／输出向量，只改变分配着色；分区示意不是物理布局或性能测量。 |

<a id="browse-software"></a>
### 软件接口与运行时

找 API、语言适配与调用边界；接口连线不是物理数据通路或周期时序。

| 原图 | 读图边界 |
|---|---|
| **逻辑线程层级就是物理部署吗？**<br>[<img src="../gallery/assets/asplos-2025-tally-F1-3dedb561c6b1006f.png" alt="Tally F1：Kernel、Thread Block、Warp 与32线程的嵌套放大" width="240">](../gallery/papers/asplos-2025-tally.md#f1)<br>[F1 · p3 · 完整图与署名](../gallery/papers/asplos-2025-tally.md#f1) · [读法](#tally-thread-hierarchy) | 嵌套框与放大线解释对象层级；SM 位置、调度顺序和占用率需另给证据。 |
| **同一 kernel 的两种执行改写怎样并列？**<br>[<img src="../gallery/assets/asplos-2025-tally-F3-af27362904bcfa39.png" alt="Tally F3：内核切分、可抢占执行及同步指令改写" width="240">](../gallery/papers/asplos-2025-tally.md#f3)<br>[F3 · p6 · 署名与许可](../gallery/papers/asplos-2025-tally.md#f3) · [读法](#tally-kernel-transform) | 共享原始 block 编号，分开画切分结果与 worker/队列；右侧是代码改写，不是硬件连线。 |
| **电路表示、预测和梯度回传怎样分层？**<br>[<img src="../gallery/assets/dac-2026-hypas-F3-60e6b06aaa230f94.png" alt="HyPAS F3：网表到图与物理特征、前向预测和反向梯度" width="240">](../gallery/papers/dac-2026-hypas.md#f3)<br>[F3 · p3 · 完整图与署名](../gallery/papers/dac-2026-hypas.md#f3) · [读法](#hypas-model-gradients) | 把目标电路与优化工具分开，预测量与回传量分别命名；图的依赖范围不等于实现更新范围。 |
| **阶段内部职责如何展开，又怎样回到合法布局？**<br>[<img src="../gallery/assets/dac-2026-hypas-F2-8a2ef3073199dfd2.png" alt="HyPAS F2：左侧处理流程与右侧离散、连续阶段职责展开" width="240">](../gallery/papers/dac-2026-hypas.md#f2)<br>[F2 · p2 · 署名与许可](../gallery/papers/dac-2026-hypas.md#f2) · [读法](#hypas-stage-handoff) | 实线箭头表处理顺序，虚线展开阶段职责；不是目标芯片数据通路。 |
| **三个优化范式怎样共享同一输入输出？**<br>[<img src="../gallery/assets/dac-2026-hypas-F1-7df1a442d4ec7b09.png" alt="HyPAS F1：共享布局输入输出的离散、可微及混合路径" width="240">](../gallery/papers/dac-2026-hypas.md#f1)<br>[F1 · p1 · 署名与许可](../gallery/papers/dac-2026-hypas.md#f1) · [读法](#hypas-paradigm-paths) | 颜色配合编号对齐方法路径，不把方法编号当步骤编号。 |
| **推理系统：离线生成与运行时切换分开画**<br>[<img src="../gallery/assets/dac-2026-sandwich-F5-bf41e80e4cbcb698.png" alt="推理系统：离线生成与运行时切换分开画" width="240">](../gallery/papers/dac-2026-sandwich.md#f5)<br>[Sandwich F5 · 完整图与署名](../gallery/papers/dac-2026-sandwich.md#f5) · [读法](#serving-plan-runtime) | 离线生成配置与运行时切换各有边界。 |
| **输入名称相同，表示是否保留了角色？**<br>[<img src="../gallery/assets/dac-2026-trace-F1-d9b0de97a8a317d7.png" alt="TRACE F1：MUX 输入的独立消息聚合，对照算子、输入与位置编码" width="240">](../gallery/papers/dac-2026-trace.md#f1)<br>[F1 · p1 · 来源与许可](../gallery/papers/dac-2026-trace.md#f1) · [读法](#trace-input-roles) | 保留同一最小例子，分别标算子、输入及编码；示意优势不等于准确率验证。 |
| **改写能做什么，调度器何时选择它？**<br>[<img src="../gallery/assets/asplos-2025-tally-F4-c34e55d9aae733a1.png" alt="Tally F4：用条件、缩进和退出语句表达优先级调度" width="240">](../gallery/papers/asplos-2025-tally.md#f4)<br>[F4 · p7 · 完整图与署名](../gallery/papers/asplos-2025-tally.md#f4) · [读法](#tally-scheduling-conditions) | 条件复杂时保留伪代码，勿将互斥分支压成一条串行流水线。 |
| **分层框图是否意味着每层都必经？**<br>[<img src="../gallery/assets/ipdps2026-uctrace-F1-c08b5a7f0b595400.png" alt="ucTrace F1：应用经通信库或直达 UCP/UCT 的分层关系" width="240">](../gallery/papers/ipdps2026-uctrace.md#f1)<br>[F1 · p2 · 完整图与署名](../gallery/papers/ipdps2026-uctrace.md#f1) · [读法](#uctrace-layer-paths) | 保留跨层入口与传输类别；不能将上下层级读成固定调用序列。 |
| **剖析工具：记录事件与事后归因分开画**<br>[<img src="../gallery/assets/ipdps2026-uctrace-F2-aca82ef147801b81.png" alt="剖析工具：记录事件与事后归因分开画" width="240">](../gallery/papers/ipdps2026-uctrace.md#f2)<br>[ucTrace F2 · 完整图与署名](../gallery/papers/ipdps2026-uctrace.md#f2) · [读法](#trace-attribution) | 运行时采集与事后日志处理分开；不是网络拓扑。 |
| **传统程序如何接上运行时？**<br>[<img src="../gallery/assets/eurosys-2026-fix-F5-ddd4b5a650504c29.png" alt="Fix F5：POSIX/C、WASI 与 Fixpoint API 的软件边界" width="240">](../gallery/papers/eurosys-2026-fix.md#f5)<br>[Fix F5 · 完整图与署名](../gallery/papers/eurosys-2026-fix.md#f5) · [读法](#software-boundaries) | 接口层不是物理互连；函数调用示意也不是实测时间线。 |
| **形式定义怎样落到一个可追踪的例子？**<br>[<img src="../gallery/assets/asplos-2025-fusion-F2-ba5a763eb98908aa.png" alt="Diffuse F2：IR 语法与同色数据分区、Point Tasks 对应" width="240">](../gallery/papers/asplos-2025-fusion.md#f2)<br>[F2 · p3 · 完整图与署名](../gallery/papers/asplos-2025-fusion.md#f2) · [读法](#diffuse-ir-example) | 先用语法表定义对象，再用同色子区域和任务对应解释关系；不是设备放置图。 |
| **依赖边怎样对应读写分区？**<br>[<img src="../gallery/assets/asplos-2025-fusion-F4-ef7b588b0c1a089c.png" alt="Diffuse F4：逐点、stencil 与不同读写分区的依赖映射三面板" width="240">](../gallery/papers/asplos-2025-fusion.md#f4)<br>[F4 · p5 · 完整图与署名](../gallery/papers/asplos-2025-fusion.md#f4) · [读法](#diffuse-partition-dependencies) | 用相同任务编号连接分区和依赖边；依赖图不等于实际传输或调度。 |
| **不同域点一定对应不同数据块吗？**<br>[<img src="../gallery/assets/asplos-2025-fusion-F3-200df24065a82b45.png" alt="Diffuse F3：分块形状、偏移及投影导致的别名分块，保留全部五面板" width="240">](../gallery/papers/asplos-2025-fusion.md#f3)<br>[F3 · p4 · 完整图与署名](../gallery/papers/asplos-2025-fusion.md#f3) · [读法](#domain-to-store) | 对照域点与 store 子区域；不同颜色不保证独立存储，投影可能让域点别名。 |
| **编译变换怎样保留嵌套层级与局部对应？**<br>[<img src="../gallery/assets/micro-2025-streamtensor-F7-a3a14de93f4bffb6.png" alt="StreamTensor F7：四阶段程序表示、嵌套任务与跨面板对应" width="240">](../gallery/papers/micro-2025-streamtensor.md#f7)<br>[F7 · p8 · 完整图与署名](../gallery/papers/micro-2025-streamtensor.md#f7) · [读法](#streamtensor-nested-rewrite) | 并排保留任务、循环和操作层级，用跨面板引线追踪变化；程序表示不是芯片布局。 |
| **工具自动生成什么，哪里仍需人工输入？**<br>[<img src="../gallery/assets/micro-2025-streamtensor-F3-868774976094d76c.png" alt="StreamTensor F3：人工与自动箭头、四类编译产物及两个后端" width="240">](../gallery/papers/micro-2025-streamtensor.md#f3)<br>[F3 · p3 · 完整图与署名](../gallery/papers/micro-2025-streamtensor.md#f3) · [读法](#streamtensor-generation-boundary) | 用线型图例区分人工与自动工作，产物并列不等于运行阶段串行。 |
| **整块动作拆成分块后，怎样保持配对？**<br>[<img src="../gallery/assets/asplos-2025-pccheck-F7-6ac4f47529c334b4.png" alt="PCcheck F7：GPU、DRAM、SSD 三行中的分块 C 与 P 以双下标配对" width="240">](../gallery/papers/asplos-2025-pccheck.md#f7)<br>[F7 · p5 · 完整图与署名](../gallery/papers/asplos-2025-pccheck.md#f7) · [读法](#pccheck-chunk-overlap) | 层级行定位资源，同一双下标追踪分块；重叠示意不提供测量时间。 |
| **检查结果与继续细化的回路怎样分开？**<br>[<img src="../gallery/assets/asplos-2026-compass-F1-9667122e96f92d53.png" alt="Compass F1：属性与插桩 RTL 输入 Model Checker，伪反例回到污点方案细化" width="240">](../gallery/papers/asplos-2026-compass.md#f1)<br>[F1 · p5 · 完整图与署名](../gallery/papers/asplos-2026-compass.md#f1) · [读法](#compass-check-refine) | 属性作为独立输入；输出名称和回路条件保留原文，不把 timeout 与完整证明合并。 |
| **报告失败的位置，就是需要修改的位置吗？**<br>[<img src="../gallery/assets/dac-2025-rights-F1-ceac754c43b7b57c.png" alt="Rights F1：绿色断言触发行、红色逻辑错误行与引用代码行号的人工分析" width="240">](../gallery/papers/dac-2025-rights.md#f1)<br>[F1 · p1 · 完整图与署名](../gallery/papers/dac-2025-rights.md#f1) · [读法](#rights-trigger-location) | 用相同行号跨代码与分析框定位；触发点与错误点分色，编号不是时钟或动态执行轨迹。 |
| **调试案例怎样把日志与改动位置对应起来？**<br>[<img src="../gallery/assets/dac-2025-mage-F3-fc3ba6ea3abc8e6a.png" alt="MAGE F3：同一 RTL 案例中无检查点与有检查点的日志、修改与仿真结果对照" width="240">](../gallery/papers/dac-2025-mage.md#f3)<br>[F3 · p6 · 完整图与署名](../gallery/papers/dac-2025-mage.md#f3) · [读法](#mage-debug-evidence) | 保留输入、实际／期望值及被修改下标；成功／失败是此案例结果，不是总体成功率。 |
| **软件保护动作落在哪一层，可靠性边界又在哪里？**<br>[<img src="../gallery/assets/asplos-2026-radshield-F3-0dbdc0e17d6d4221.png" alt="Radshield F3：任务复制、缓存动作与两种 ECC 配置的可靠性边界" width="240">](../gallery/papers/asplos-2026-radshield.md#f3)<br>[F3 · p5 · 完整图与署名](../gallery/papers/asplos-2026-radshield.md#f3) · [读法](#radshield-protection-boundaries) | 软件动作叠在存储层次上；边界旁写清硬件条件，不把可选 ECC 画成所有配置共有。 |
| **并发版本怎样贯穿不同存储层？**<br>[<img src="../gallery/assets/asplos-2025-pccheck-F5-a4b4fd793119eecf.png" alt="PCcheck F5：检查点颜色跨 GPU、DRAM 与 SSD/PMEM，CPU 管理角色另列" width="240">](../gallery/papers/asplos-2025-pccheck.md#f5)<br>[F5 · p4 · 完整图与署名](../gallery/papers/asplos-2025-pccheck.md#f5) · [读法](#pccheck-version-placement) | 颜色标版本归属，外框标存放层级；位置与连线不能替代一致性证明。 |
| **主流程之外，候选改进回路放在哪里？**<br>[<img src="../gallery/assets/asplos-2025-chassis-F1-e7b88dea69c3ccdb.png" alt="Chassis F1：FPCore 到 C 的主路径与 Variants 周围的改进回路" width="240">](../gallery/papers/asplos-2025-chassis.md#f1)<br>[F1 · p3 · 完整图与署名](../gallery/papers/asplos-2025-chassis.md#f1) · [读法](#chassis-candidate-loop) | 共用一个候选集合连接主路径与回路；回箭头不表示目标硬件反馈或固定迭代次数。 |
| **表示图里的环就是执行循环吗？**<br>[<img src="../gallery/assets/asplos-2025-chassis-F4-2c2d5a895e7fae37.png" alt="Chassis F4：混合精度表示中的虚线分组、算子节点与回边" width="240">](../gallery/papers/asplos-2025-chassis.md#f4)<br>[F4 · p6 · 完整图与署名](../gallery/papers/asplos-2025-chassis.md#f4) · [读图问答](#chassis-representation-cycles) | 先读节点精度标签与分组，再辨边的含义；不把表示关系当成执行轨迹。 |
| **目标算子的语义和成本怎样交代？**<br>[<img src="../gallery/assets/asplos-2025-chassis-F3-eb49cea66f3cc170.png" alt="Chassis F3：算子类型、approx/link/cost 字段与目标定义" width="240">](../gallery/papers/asplos-2025-chassis.md#f3)<br>[F3 · p5 · 来源与许可](../gallery/papers/asplos-2025-chassis.md#f3) · [读法](#chassis-target-description) | 代码图把接口字段放在一起；cost 数字不能直接当作实测周期或纳秒。 |
| **数据、引用与待执行调用怎样区分？**<br>[<img src="../gallery/assets/eurosys-2026-fix-F1-3fe29338bdc030bc.png" alt="Fix 图 1，PDF物理第5页：先区分数据 Blob/Tree 与引用它们的 Handle，再读 Object、Ref、Thunk 和 Encode。调用及数据依赖用统一可序列化格式表达；Thunk 表示延迟计算，Strict/Shallow Encode 分别要求以求值结果的 Object/Ref 替换 Thunk。图是表示规则与示例，不是执行时间线。" width="240">](../gallery/papers/eurosys-2026-fix.md#f1)<br>[F1 · p5 · 署名与许可](../gallery/papers/eurosys-2026-fix.md#f1) · [读法](#fix-representation-vocabulary) | 用分区与形状先定义对象词汇，再读同文 F4 的递归依赖。 |
| **调用交给谁，数据由谁保存？**<br>[<img src="../gallery/assets/eurosys-2026-fix-F6-055dbfa5f1582b84.png" alt="Fix F6：节点边界、共享队列与存储、工作线程及网络工作者" width="240">](../gallery/papers/eurosys-2026-fix.md#f6)<br>[F6 · p7 · 署名与许可](../gallery/papers/eurosys-2026-fix.md#f6) · [读法](#fix-runtime-boundaries) | 软件节点内外分层；线程不是 CPU 核，连接不是耗时轴。 |


<a id="browse-state"></a>
### 协议事件与状态表示

找消息等待、状态分支与表项字段；字段图不表达事件顺序。

| 原图 | 原图 |
|---|---|
| **位段怎样控制存储段的选择？**<br>[<img src="../gallery/assets/micro-2025-netsparse-F9-6ed90615dabc0ae4.png" alt="NetSparse F9：Property index 位段、Segment Selector、模式与段使能" width="240">](../gallery/papers/micro-2025-netsparse.md#f9)<br>[F9 · p9 · 署名与许可](../gallery/papers/micro-2025-netsparse.md#f9) · [读法](#netsparse-segment-selection) | 用字段切分、选择逻辑和存储阵列三层交代映射，不给箭头虚构周期。 |
| **谁必须等谁？**<br>[<img src="../gallery/assets/asplos-2026-vcxlgen-F4-59777761ef8bdad6.png" alt="vCXLGen F4：参与者泳道、消息名称与先后关系" width="240">](../gallery/papers/asplos-2026-vcxlgen.md#f4)<br>[vCXLGen F4 · 完整图与署名](../gallery/papers/asplos-2026-vcxlgen.md#f4) · [读法](#protocol) | **一个表项到底存什么？**<br>[<img src="../gallery/assets/micro-2025-lvm-F8-78b813d9e61ee061.png" alt="LVM F8：可见字段与位宽，不是完整存储预算" width="240">](../gallery/papers/micro-2025-lvm.md#f8)<br>[LVM F8 · 完整图与署名](../gallery/papers/micro-2025-lvm.md#f8) · [读法](#representation) |
| **字段如何用于跨cell一致性检查？**<br>[<img src="../gallery/assets/asplos-2026-crest-F7-fed5dc9c4c6aac98.png" alt="CREST F7：新旧值混合的冲突与记录头、cell 快照检查" width="240">](../gallery/papers/asplos-2026-crest.md#f7)<br>[CREST F7 · 完整图与署名](../gallery/papers/asplos-2026-crest.md#f7) · [读法](#cell-conflict) | **检查所需状态存在哪里？**<br>[<img src="../gallery/assets/asplos-2026-crest-F6-076281c78a2ca002.png" alt="CREST F6：记录头汇集锁与 epoch，cell 保留版本和值" width="240">](../gallery/papers/asplos-2026-crest.md#f6)<br>[CREST F6 · 完整图与署名](../gallery/papers/asplos-2026-crest.md#f6) · [与 F7 对读](#cell-conflict) |
| **局部插入怎样改变两个层次的结构？**<br>[<img src="../gallery/assets/micro-2025-lvm-F5-0bdcf9b856116199.png" alt="LVM F5：插入前后的地址空间、模型与 GPT 扩展示意" width="240">](../gallery/papers/micro-2025-lvm.md#f5)<br>[F5 · p8 · 完整图与署名](../gallery/papers/micro-2025-lvm.md#f5) · [读法](#lvm-insertion-before-after) | 保留相同对象和范围标记，再突出改变处；结构前后对照不是搬移轨迹或耗时。 |
| **同一请求有哪些状态分支？**<br>[<img src="../gallery/assets/asplos-2026-vcxlgen-F6-098feee83088faff.png" alt="vCXLGen F6：从同一初态与 GetM 请求展开不同消息和状态分支" width="240">](../gallery/papers/asplos-2026-vcxlgen.md#f6)<br>[vCXLGen F6 · 完整图与署名](../gallery/papers/asplos-2026-vcxlgen.md#f6) · [读法](#protocol) | **何时真的移动一条缓存线？**<br>[<img src="../gallery/assets/asplos-2026-pipm-F9-1fae487e6e262bc9.png" alt="PIPM F9：目录状态、内存位与条件化缓存线迁移" width="240">](../gallery/papers/asplos-2026-pipm.md#f9)<br>[PIPM F9 · 完整图与署名](../gallery/papers/asplos-2026-pipm.md#f9) · [读法](#pipm-resource-events) |
| **开篇怎样让旧路径与新路径可比？**<br>[<img src="../gallery/assets/arxiv-2508.02007v2-revelator-F1-73854cf4cb16f63f.png" alt="Revelator F1：同一虚拟地址入口，传统转换与预测地址提前取数的示意对照" width="240">](../gallery/papers/isca-2026-revelator.md#f1)<br>[F1 · p3 · 署名与 CC0 1.0](../gallery/papers/isca-2026-revelator.md#f1) · [读法](#same-input-new-path) | 保留共同阶段名，只突出新增预测支路；Saved Cycles 不是实测值。 |
| **队列何时停止等待、送往下一阶段？**<br>[<img src="../gallery/assets/micro-2025-netsparse-F7-c03ba56f285289d9.png" alt="NetSparse F7：拼接队列、到期时间队列与满队列或到期放行条件" width="240">](../gallery/papers/micro-2025-netsparse.md#f7)<br>[F7 · p7 · 完整图与署名](../gallery/papers/micro-2025-netsparse.md#f7) · [与系统边界对读](#nic-boundaries) | 分开画请求存放位置与到期记录，再把放行条件写在出口；不是拥塞测量图。 |
| **目录枚举怎样重叠请求与读取？**<br>[<img src="../gallery/assets/socc-2025-hmfs-F6-3b57a34746c5213a.png" alt="HMFS F6：五种配置的请求、PM 与 DRAM 读取时序" width="240">](../gallery/papers/socc-2025-hmfs.md#f6)<br>[HMFS F6 · 完整图与署名](../gallery/papers/socc-2025-hmfs.md#f6) · [读法](#directory-listing-timeline) | 同文 F3 定位资源，F6 展开时序；横轴没有实测刻度。 |
| **描述符与数据怎样跨区域对应？**<br>[<img src="../gallery/assets/asplos-2026-cxlalloc-F2-54aca3dc2225a853.png" alt="Cxlalloc F2：HWcc、SWcc 与 App Memory 的分区和重复编号" width="240">](../gallery/papers/asplos-2026-cxlalloc.md#f2)<br>[F2 · p4 · 完整图与署名](../gallery/papers/asplos-2026-cxlalloc.md#f2) · [读法](#allocator-layout-labels) | 用区域框、括号与相同编号表达对应，不用时序箭头串起静态布局。 |
| **slab 满了以后还归谁管？**<br>[<img src="../gallery/assets/asplos-2026-cxlalloc-F4-65ce4d6ec2841890.png" alt="Cxlalloc F4：TL sized 按 full 与 remote 条件进入 Detached 或 Disowned" width="240">](../gallery/papers/asplos-2026-cxlalloc.md#f4)<br>[Cxlalloc F4 · 完整图与署名](../gallery/papers/asplos-2026-cxlalloc.md#f4) · [读法](#allocator-lifecycle) | 状态框描述管理状态，边标签同时写触发操作和条件；不是物理搬运路线。 |
| **初始尝试失败后，进入哪一批并行补救？**<br>[<img src="../gallery/assets/arxiv-2507.00254v3-bpsf-F4-919d277f6fa24f4c.png" alt="BP-SF F4：初始 BP 成功直接返回，失败后并行探索修改校验子" width="240">](../gallery/papers/hpca-2026-bpsf.md#f4)<br>[BP-SF F4 · 完整图与署名](../gallery/papers/hpca-2026-bpsf.md#f4) · [读法](#success-and-fallback) | 两个判定点界定初始尝试与并行补救；分支长短不表示耗时。 |
| **返回失败，就画出了回退吗？**<br>[<img src="../gallery/assets/asplos-2026-cxlalloc-F6-ca77477ec8b188c2.png" alt="Cxlalloc F6：mCAS 匹配与不匹配返回、两线程竞争" width="240">](../gallery/papers/asplos-2026-cxlalloc.md#f6)<br>[Cxlalloc F6 · 完整图与署名](../gallery/papers/asplos-2026-cxlalloc.md#f6) · [与 BP-SF 对读](#success-and-fallback) | 区分成功／失败返回与失败之后的路径；消息顺序不是硬件周期。 |
| **格式声明在哪里进入工具，最后得到什么？**<br>[<img src="../gallery/assets/asplos-2026-rteaal-F14-a8f10e595aae7b9a.png" alt="RTeAAL F14：电路与配置输入、OIM 生成以及 JSON 和可执行文件输出" width="240">](../gallery/papers/asplos-2026-rteaal.md#f14)<br>[F14 · p10 · 完整图与署名](../gallery/papers/asplos-2026-rteaal.md#f14) · [读法](#rteaal-input-output) | 配置与电路分组，表示文件与可执行产物分别命名；工具流程不充当目标硬件数据通路。 |
| **格式声明怎样呈现两类改动？**<br>[<img src="../gallery/assets/asplos-2026-rteaal-F12-c0fd6bb210c09483.png" alt="RTeAAL Sim F12：未优化、优化及 S–N 换序的完整三栏格式声明" width="240">](../gallery/papers/asplos-2026-rteaal.md#f12)<br>[F12 · p8 · 完整图与署名](../gallery/papers/asplos-2026-rteaal.md#f12) · [读法](#rteaal-format-diff) | 同名字段逐项比较取值，rank-order 单独标层次顺序；声明不是执行轨迹。 |
| **同一逻辑树，哪些数组必须存？**<br>[<img src="../gallery/assets/asplos-2026-rteaal-F13-b7a160010e40204d.png" alt="RTeAAL Sim F13：OIM 纤维树与坐标、载荷数组对应" width="240">](../gallery/papers/asplos-2026-rteaal.md#f13)<br>[RTeAAL Sim F13 · 完整图与署名](../gallery/papers/asplos-2026-rteaal.md#f13) · [读法](#logical-tree-to-arrays) | 逻辑层次不等于指针或物理存储层级；红框只标保留数组。 |
| **字段排列怎样接到创建步骤？**<br>[<img src="../gallery/assets/socc-2025-hmfs-F4-4bf70ec29ee8fd84.png" alt="HMFS F4：文件与目录字段复用及字节偏移" width="240">](../gallery/papers/socc-2025-hmfs.md#f4)<br>[F4 · p5 · 来源与许可](../gallery/papers/socc-2025-hmfs.md#f4) · [与 F5 对读](#create-commit-boundary) | 布局标存放位置，编号标操作；持久化要求另核正文。 |
| **创建文件在哪一步提交？**<br>[<img src="../gallery/assets/socc-2025-hmfs-F5-75b2e6c621de6087.png" alt="HMFS F5：插入 Creating 元数据、更新父目录提交、转为 Normal" width="240">](../gallery/papers/socc-2025-hmfs.md#f5)<br>[HMFS F5 · 完整图与署名](../gallery/papers/socc-2025-hmfs.md#f5) · [读法](#create-commit-boundary) | 操作编号标顺序，指针标引用；不是目录枚举或实测时间线。 |
| **并发语义：箭头终点保证写到了哪里？**<br>[<img src="../gallery/assets/asplos-2026-cxlmodel-F1-e11614782937136f.png" alt="并发语义：箭头终点保证写到了哪里？" width="240">](../gallery/papers/asplos-2026-cxlmodel.md#f1)<br>[CXL0 F1 · 完整图与署名](../gallery/papers/asplos-2026-cxlmodel.md#f1) · [读法](#store-flush-semantics) | 箭头终点标传播保证，线型区分操作与非确定传播。 |
| **值已不用，为什么还不能等同于确认可释放？**<br>[<img src="../gallery/assets/micro-2025-atr-F3-270df22dfb060390.png" alt="ATR F3：In-use、Unused、Verified-unused 与指令事件" width="240">](../gallery/papers/micro-2025-atr.md#f3)<br>[ATR F3 · 完整图与署名](../gallery/papers/micro-2025-atr.md#f3) · [读法](#register-lifetime) | 先用最小指令序列说明生命周期，再去 F7 找硬件跟踪位置。 |
| **一次事务何时进入提交？**<br>[<img src="../gallery/assets/sosp-2026-xtra-F5-f074d5f522d8a5eb.png" alt="XTRA F5：执行、验证与提交跨越主机缓存和CXL目录" width="240">](../gallery/papers/sosp-2026-xtra.md#f5)<br>[XTRA F5 · 完整图与署名](../gallery/papers/sosp-2026-xtra.md#f5) · [三图读法](#xtra-coordination) | F3 先定位资源，F5 展开事务事件；F9 另测工作负载下的结果。 |
| **公式输出的是最终物理页号吗？**<br>[<img src="../gallery/assets/micro-2025-lvm-F4-119ad67382ce1697.png" alt="LVM F4：同一 VPN 在地址关系、分段模型与树形查找中的对应" width="240">](../gallery/papers/micro-2025-lvm.md#f4)<br>[F4 · p5 · 完整图与署名](../gallery/papers/micro-2025-lvm.md#f4) · [与字段图对读](#representation) | 先画一个贯穿多种表示的输入，再区分 PTE 地址和 PTE 内的 PPN。 |
| **角色与请求名称怎样跨图表对应？**<br>[<img src="../gallery/assets/micro-2025-cxlnic-F8-1dbcafa6cbbc3c33.png" alt="CXL-NIC F8：producer/consumer 角色、HMC/DMC 与四面板编号请求表" width="240">](../gallery/papers/micro-2025-cxlnic.md#f8)<br>[F8 · p8 · 署名与 CC BY-NC-SA 4.0](../gallery/papers/micro-2025-cxlnic.md#f8) · [读法](#cxlnic-role-request-map) | 保留每面板的角色和编号表；相同位置不表示相同角色，编号不自动组成流程。 |
| **主机怎样连到网络接口？**<br>[<img src="../gallery/assets/micro-2025-cxlnic-F5-a255a4638b7a3451.png" alt="CXL-NIC F5：CXL 控制器、用户设计和 Tx/Rx 边界" width="240">](../gallery/papers/micro-2025-cxlnic.md#f5)<br>[F5 · p6 · 署名与 CC BY-NC-SA 4.0](../gallery/papers/micro-2025-cxlnic.md#f5) · [对读](#cxlnic-structure-polling) | **指针更新后发生哪些消息？**<br>[<img src="../gallery/assets/micro-2025-cxlnic-F6-ea664375c511a518.png" alt="CXL-NIC F6：NC-read 与 CO-read 的尾指针轮询和失效事件" width="240">](../gallery/papers/micro-2025-cxlnic.md#f6)<br>[F6 · p6 · 署名与 CC BY-NC-SA 4.0](../gallery/papers/micro-2025-cxlnic.md#f6) · [对读](#cxlnic-structure-polling) |
| **怎样在同一事件图上加检测信息？**<br>[<img src="../gallery/assets/asplos-2026-crest-F10-6cfa756fcf68a21d.png" alt="CREST F10：两事务跨执行块逆序，右侧用执行时间戳检测较晚版本。" width="240">](../gallery/papers/asplos-2026-crest.md#f10)<br>[F10 · p8 · 署名与许可](../gallery/papers/asplos-2026-crest.md#f10) · [读法](#crest-order-detection) | 保留泳道和对象，叠加检测字段；时间先后不等于耗时。 |


<a id="browse-simulation"></a>
### 仿真工具与执行工作流

找抽样、模拟执行与软件调度步骤；目标周期由软件建模，不是宿主执行这些步骤所花的时间。生成 RTL 的结构见上方[资源与实现边界](#browse-structure)。

| 原图 | 原图 |
|---|---|
| **先选样本，还是先确定测量边界？**<br>[<img src="../gallery/assets/taco-2026-looppoint-F2-b5924a78d7c491e0.png" alt="LoopPoint F2：抽样选择与模拟执行的工作流" width="240">](../gallery/papers/taco-2026-looppoint.md#f2)<br>[LoopPoint F2 · 完整图与署名](../gallery/papers/taco-2026-looppoint.md#f2) · [读法](#workflow) | **生成的仿真器怎样调度与提交？**<br>[<img src="../gallery/assets/isca-2025-assassyn-F9-23bf8e60dca171d9.png" alt="Assassyn F9：生成的 Rust 周期精确仿真器的调度与提交机制" width="240">](../gallery/papers/isca-2025-assassyn.md#f9)<br>[Assassyn F9 · 完整图与署名](../gallery/papers/isca-2025-assassyn.md#f9) · [读法](#simulator-vs-rtl) |
| **功能请求与计时指令为什么分通道？**<br>[<img src="../gallery/assets/asplos-2025-virtuoso-F4-1c9aadaf5c76870f.png" alt="Virtuoso F4：功能通道与指令流通道跨越 MimicOS 和体系结构模拟器" width="240">](../gallery/papers/asplos-2025-virtuoso.md#f4)<br>[F4 · 完整图与署名](../gallery/papers/asplos-2025-virtuoso.md#f4) · [读法](#fault-channels) | **一次缺页怎样沿两条通道往返？**<br>[<img src="../gallery/assets/asplos-2025-virtuoso-F5-e9cfc1306307cdbe.png" alt="Virtuoso F5：A 处理缺页及恢复遍历，B 将处理程序指令送入核心模型" width="240">](../gallery/papers/asplos-2025-virtuoso.md#f5)<br>[F5 · 完整图与署名](../gallery/papers/asplos-2025-virtuoso.md#f5) · [读法](#fault-channels) |
| **新增指令轨迹怎样接入已有模拟器？**<br>[<img src="../gallery/assets/asplos-2025-virtuoso-F7-da857582ba2ba15d.png" alt="Virtuoso F7：Pin 生成的 MimicOS trace 与 App Trace 接入 ChampSim Core Model" width="240">](../gallery/papers/asplos-2025-virtuoso.md#f7)<br>[F7 · p9 · 署名与 CC0](../gallery/papers/asplos-2025-virtuoso.md#f7) · [读法](#virtuoso-trace-adapter) | 保留轨迹产生工具、格式和两个输入来源；功能请求与轨迹注入不是同一条边。 |
| **处理缺页时，哪些步骤取决于条件？**<br>[<img src="../gallery/assets/asplos-2025-virtuoso-F6-c0e41ecf7916d5fd.png" alt="Virtuoso F6：页表层级检查、Yes/No 分支与不同分配路径" width="240">](../gallery/papers/asplos-2025-virtuoso.md#f6)<br>[F6 · p8 · 署名与 CC0](../gallery/papers/asplos-2025-virtuoso.md#f6) · [与通道图对读](#fault-channels) | F4/F5 交代跨模型交互，F6 展开条件选择；不是每次缺页都遍历所有框。 |
| **先满足哪些设计条件，才需要这种模拟方式？**<br>[<img src="../gallery/assets/micro-2025-omnisim-F3-8bdba71f0ba8e7fe.png" alt="OmniSim F3：设计特征、程序行为及功能/性能模拟要求分类表" width="240">](../gallery/papers/micro-2025-omnisim.md#f3)<br>[F3 · p4 · 完整图与署名](../gallery/papers/micro-2025-omnisim.md#f3) · [读法](#omnisim-requirement-matrix) | 把输入设计的条件与工具要求分列，分类等级不是速度排名或缓存层级。 |
| [<img src="../gallery/assets/micro-2025-omnisim-F2-c44d751e21643ef7.png" alt="OmniSim F2：目标 FIFO 时序与宿主线程调度" width="240">](../gallery/papers/micro-2025-omnisim.md#f2)<br>[F2 · 完整图与署名](../gallery/papers/micro-2025-omnisim.md#f2) · [读法](#target-vs-scheduling) | [<img src="../gallery/assets/micro-2025-omnisim-F7-c8fbf52ba9a2f5f8.png" alt="OmniSim F7：功能线程暂停、查询与性能线程反馈" width="240">](../gallery/papers/micro-2025-omnisim.md#f7)<br>[F7 · 完整图与署名](../gallery/papers/micro-2025-omnisim.md#f7) · [读法](#target-vs-scheduling) |
| **构造模型的步骤，也是请求执行步骤吗？**<br>[<img src="../gallery/assets/asplos-2026-vcxlgen-F5-152dd5bffb882c66.png" alt="vCXLGen F5：两遍桥合成与原始、合成协议事务四面板" width="240">](../gallery/papers/asplos-2026-vcxlgen.md#f5)<br>[F5 · p7 · 完整图与署名](../gallery/papers/asplos-2026-vcxlgen.md#f5) · [读法](#bridge-synthesis-panels) | 将构造步骤与输入／输出事务分面；四面板不是连续时间轴。 |
| **验证时怎样缩小模型？**<br>[<img src="../gallery/assets/asplos-2026-vcxlgen-F8-4f80438ac629497d.png" alt="vCXLGen F8：全系统与组合 MESI 验证模型" width="240">](../gallery/papers/asplos-2026-vcxlgen.md#f8)<br>[F8 · p10 · 来源与许可](../gallery/papers/asplos-2026-vcxlgen.md#f8) · [读法](#vcxlgen-verification-abstraction) | 保留全局协议行为，不宣称定时或性能等价。 |

按名称找：[CREST](#cell-conflict) · [Fix](#software-boundaries) · [Quartz](#hardware-vs-tool) · [PIPM](#overview) · [DICE PHY](#pipeline) · [vCXLGen](#protocol) · [LVM](#representation) · [Assassyn](#simulator-vs-rtl) · [LoopPoint](#workflow) · [LDC](#cache-placement) · [HMFS](#metadata-structure) · [ReDON](#optical-mapping) · [XTRA](#xtra-coordination)。更多论文见[19类研究对象索引](../catalog/by-object.md)。

<a id="overview"></a>
## 1. 架构总览：位置、映射、搬运分开画

[![PIPM · ASPLOS 2026 · 样本外补充 F6：点击查看完整图、来源和许可](../gallery/assets/asplos-2026-pipm-F6-4ba81c7e9fa7bba7.png)](../gallery/papers/asplos-2026-pipm.md#f6)

*已显示原图 · CC BY 4.0 · [署名、来源与修改说明](../gallery/papers/asplos-2026-pipm.md#f6)*

<a id="pipm-topology-evidence"></a>
### 先定位内存，再选择要数的事件

[![PIPM F1：主机本地 DRAM 与 CXL 共享内存节点的硬件边界](../gallery/assets/asplos-2026-pipm-F1-fd20fca07ac1a5b5.png)](../gallery/papers/asplos-2026-pipm.md#f1)

*复用原图 · 16 页 ASPLOS 2026 作者稿，物理 p2 · CC BY 4.0 · [署名、精确来源与裁切说明](../gallery/papers/asplos-2026-pipm.md#f1)*

F1 先区分主机本地 DRAM 与 CXL 共享池；双向箭头表示链路，不是一次请求的先后或实测带宽。画这类论文时，先给资源命名，再用下列不同数据图回答不同问题：

| 想知道什么 | 直接看原图 | 不能混读 |
|---|---|---|
| 多少迁移反而增加整体执行时间？ | [F5：有害迁移占比，p4](experimental-figures.md#pipm-f5) | 分母是迁移事件，不是耗时或请求数 |
| 访问有多少命中本地主机内存？ | [F11：模拟本地命中率，p10](experimental-figures.md#pipm-f11) | 未命中还可能去另一主机；不是 F5 的互补比例 |
| 总时间及其组成怎样变化？ | [F4：归一化执行时间，p4](experimental-figures.md#pipm-f4) | 不能由上面两个百分比推算时间损失 |

F5 与 F11 比较的方案和统计事件不同；同名工作负载不保证访问量、迁移量或配置相同，不能逐柱相减。

**原图：** PIPM，16页 ASPLOS 2026 作者固定 Git 稿，[F6 p5](../gallery/papers/asplos-2026-pipm.md#f6) → [F7 p6](../gallery/papers/asplos-2026-pipm.md#f7) → [F9 p8](../gallery/papers/asplos-2026-pipm.md#f9)。F6 全局表选目的主机，局部表给本地地址；F7 更新映射不等于搬完一页，F9 才以条件化事件解释缓存行移动。

**画法：** 先圈主机与 CXL 节点的归属，给表项和应用数据不同的名称；为查询、映射更新、实际迁移标不同动词。总览只保留跨边界接口，具体条件放到 F9 式局部机制图；大量字段用表格，不把每一位挤进总览。

**反例：** 把更新目录的箭头画成整页传输，会误导读者以为选择主机就立即迁移。框是目标系统组件，不应混入运行模拟器的宿主进程。

<a id="pipm-resource-events"></a>
### 对读原图：资源位置与迁移事件不能共用一种箭头

[![PIPM F9：主机与设备两侧的目录、内存位、状态编码和事件触发的转换](../gallery/assets/asplos-2026-pipm-F9-1fae487e6e262bc9.png)](../gallery/papers/asplos-2026-pipm.md#f9)

*已显示既有原图 · 16 页 ASPLOS 2026 作者固定 Git 稿，物理 p8 · CC BY 4.0 · [完整署名、来源及裁切说明](../gallery/papers/asplos-2026-pipm.md#f9)。与上方 F6（物理 p5）配对，不是新增收录。*

**先问：** F6 已经指出目的主机与本地地址，为什么还需要 F9？沿 Case 1 的本地 writeback，哪一个事件才让一条缓存线真正进入主机 DRAM？

| 读者要找什么 | F6：资源与边界 | F9：状态与事件 |
|---|---|---|
| 两端是谁 | Compute node 与 CXL memory node；各有目录、控制器和 DRAM | 左侧展开 Local／Device Coherence Directory；右侧分别画主机与设备状态转换 |
| 映射与数据在哪里 | Global Remapping Table 选主机，Local Remapping Table 给本地地址；remapping cache 不是应用数据存储 | Mem. State 位与目录状态共同解释迁移后的状态，不能只看一个 M/S/I 字母 |
| 箭头能回答什么 | 组件之间的连接与访问边界，不给出完整执行先后 | 标号指向正文的事件条件与转换，不表示固定时间间隔，也不是必须依次执行的步骤 1→6 |

<details><summary>跟一条线核对，而不是把整页搬运想当然</summary>

先在 F6 找到目的主机 DRAM，再回 F9 的 Case 1。按 [§4.3.2–4.3.3，物理 p7](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=7)，在已经选定迁移目的主机、该线尚未迁入本地内存且本地目录为 M 的条件下，本地 writeback 才触发增量迁移；相关缓存／目录项失效、内存位更新，完成后两端的 PIPM 状态为 I′。这里移动的是符合条件的一条线，不是 F6 映射一更新就搬完整页。

随后若出现 Case 2 的另一主机请求，还必须满足该线已迁入、两侧为 I′ 且无有效缓存副本等条件，才沿正文追踪回迁。Case 2 不是 Case 1 后必然紧接的一步；不能将图中的编号读成一条全协议执行轨迹。

**选图建议：** 说明“谁拥有哪块资源”先画 F6 式结构；说明“遇到什么会改变状态”另画 F9 式转换，并用同名目录与 DRAM 对齐两图。如果问题是具体消息谁先发、谁等谁，应另外选一条合法路径画泳道或列事件表，不能用状态节点间的距离推导等待时间。只讲一个简单访问路径时可以在结构图上加有名箭头；一旦有状态条件和分支，就不要把所有转移塞进总览。

</details>

<a id="pipeline"></a>
## 2. Pipeline：数据与反馈不共用一个模糊箭头

<a id="chiplet-boundaries"></a>
[![DICE PHY F1：封装视图放大为 CCD、IOD、PHY 与 Mem Ctrl 的连接](../gallery/assets/isca-2026-dicephy-F1-d575c7e9879a13b4.png)](../gallery/papers/isca-2026-dicephy.md#f1)

*固定样本既有原图 · arXiv:2607.24221v2，物理 p1 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/isca-2026-dicephy.md#f1) · [原文页](https://arxiv.org/pdf/2607.24221v2#page=1)。*

**可借鉴的标注：** 先画封装范围，再放大 CCD 内的核心／缓存、IOD 上的 Mem Ctrl，并在两端都标 PHY，让资源归属与跨芯粒边界一眼可查。F1 的连接说明目标体系结构，不是宿主 gem5 的线程或进程；线长不表示延迟，四个 CCD 也不是性能验证。下方 F4 再展开一次传输的数据与反馈，避免在总览里堆满逐拍步骤。

[![DICE PHY · ISCA 2026 / arXiv v2 F4：点击查看完整图、来源和许可](../gallery/assets/isca-2026-dicephy-F4-25eb5384717827f2.png)](../gallery/papers/isca-2026-dicephy.md#f4)

*已显示原图 · CC BY 4.0 · [署名、来源与修改说明](../gallery/papers/isca-2026-dicephy.md#f4)*

<a id="dice-model-parameters"></a>
### 模型总览：数据表示与参数依赖分开画

[![DICE PHY F2：编码、调制、链路、解调与解码及参数依赖](../gallery/assets/isca-2026-dicephy-F2-c53bd0bbd36d3519.png)](../gallery/papers/isca-2026-dicephy.md#f2)

*固定样本既有原图 · Rashid Aligholipour、Stefanos Kaxiras、Yuan Yao · 精确 arXiv:2607.24221v2，15 页作者稿，物理 p1 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/isca-2026-dicephy.md#f2) · [同版原文页](https://arxiv.org/pdf/2607.24221v2#page=1)*

沿实线追踪 Information bits `u`、Coded bits `u+p`、Transmitted symbols `[x]`，经过链路后成为 `[y]=[x]+[n]`，再经解调／LLR 计算与 LDPC 解码。虚线则把 Parity、SymbolRate、ConvergenceBound 以及链路质量、抖动和串扰接到相关阶段。画模型总览时，在箭头旁保留数据表示，在参数线上写影响因素，读者才能分清“传递什么”与“受什么控制”。

下方 Latency 列出的参数依赖没有给出数值、函数形状或测量结果；折返排列也不是数据在同一物理线路上往返。用 [F1](../gallery/papers/isca-2026-dicephy.md#f1) 看芯粒连接，用本图看端到端模型，再用 [F11](../gallery/papers/isca-2026-dicephy.md#f11) 看路由器内缓冲与 ACK/NACK，三个层次不可互相代替。各阶段的具体模型需按图内 §III-C–G 指引查正文，不能从框宽、线长推算耗时。

<a id="dice-router-feedback"></a>

[跨论文自测：表示关系、工具回路还是系统反馈？](exercises.md#three-return-arrows)

[![DICE PHY F11：两侧路由器内的数据路径与反馈终点](../gallery/assets/isca-2026-dicephy-F11-22986ba083898424.png)](../gallery/papers/isca-2026-dicephy.md#f11)

*固定样本既有原图 · Rashid Aligholipour、Stefanos Kaxiras、Yuan Yao · arXiv:2607.24221v2，15 页作者稿，物理 p8 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/isca-2026-dicephy.md#f11) · [同版 §III-H](https://arxiv.org/pdf/2607.24221v2#page=8)*

F4 分开正向数据与反馈后，F11 再把处理部件放回 Router A／B 边界：沿 Send buffer、Mod Arbiter、PAM4 + AWGN、Serial Link 找到 Receive Buffer，再看 LLR Compute Logic 与 FEC De-code。红色 NACK 与绿色 ACK 明确回到发送侧的缓冲位置，绿色线还通向接收侧 VA；这些是图上不同的控制连接，不能合并成一条无标签“返回”。画这种图时保留边界、缓冲条目及反馈终点，比只画一串处理框更能说明机制放在哪里。图中的 CCD／IOD 只是标注的例子，框距、缓冲格数和连线长度均不能给出实际时延、占用率或重传频率；具体触发规则须查正文，不能从颜色自行补全。

<a id="dice-encoding-layout"></a>

[![DICE PHY F6：矩阵表示、flit 分段与校验计算的对应](../gallery/assets/isca-2026-dicephy-F6-ca588d40980f68f8.png)](../gallery/papers/isca-2026-dicephy.md#f6)

*固定样本既有原图 · Rashid Aligholipour、Stefanos Kaxiras、Yuan Yao · arXiv:2607.24221v2，15 页作者稿，物理 p5 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/isca-2026-dicephy.md#f6) · [同版 §III-C](https://arxiv.org/pdf/2607.24221v2#page=5)*

F4／F11 画部件和反馈位置，F6 则回答“部件处理的数据怎样表示”：上部把 B 中的值与 H 的同色 P 块对应，并用 RotateRight 3 展开 P(3)；中部将 128-bit flit 的 u₀…u₇ 对齐到各块；下部以运算节点汇集为校验 p，再画输出 flit。适合需要同时解释数学表示、数据分段和组合计算的论文：保留同色、同名及对齐关系，而不要把三层都画成无区别模块框。这里的箭头与运算树不能读成物理布线、流水级数或等间隔周期；示例 Z=16 也不能自行推广为所有实验配置，具体参数差异见[已有字节账练习](reading-dicephy-figures.md)。

**原图：** DICE PHY，arXiv:2607.24221v2，[F4 p4](../gallery/papers/isca-2026-dicephy.md#f4)与[F11 p8](../gallery/papers/isca-2026-dicephy.md#f11)，必要时回到[F6 p5](../gallery/papers/isca-2026-dicephy.md#f6)。F4 展示串并边界及 ACK/NACK，F11 展开路由器内的缓冲与数据／控制连接；F6 才解释编码后的 flit 组成。

**画法：** 先沿单次正向数据标输入／输出表示，再用单独的线型或文字标反向控制；阶段框写执行动作，跨线处写传输对象。封包内部格式另画一个放大框，并沿用字段名称；其字节账与实际吞吐交给另一张评估图。

**反例：** 一根无标签回箭头无法区分重传、确认与循环处理；等宽框也不代表等时延。读者若需要精确条件，用短表列出 ACK/NACK 的触发与后续动作，而不是加更多装饰箭头。

<a id="protocol"></a>

[F5 完整四面板原图](../gallery/papers/asplos-2026-vcxlgen.md#f5)把桥合成步骤与原始／合成事务并列；面板次序不是目标请求的时间轴。


[F2 工具总览原图](../gallery/papers/asplos-2026-vcxlgen.md#f2)展示规格如何导出控制器和验证模型；与 F3 的硬件连接、F4/F6 的协议事件分开读。


[F8 验证抽象对读](#vcxlgen-verification-abstraction)说明模型如何缩小；下面 F4/F6 则展开消息先后与状态分支。

## 3. 时序／协议：消息顺序与状态分支分两张

<a id="bridge-synthesis-panels"></a>
### 先分开“怎样构造”与“构造出了什么”

[![vCXLGen F5：桥合成步骤与原始／合成事务流四面板](../gallery/assets/asplos-2026-vcxlgen-F5-152dd5bffb882c66.png)](../gallery/papers/asplos-2026-vcxlgen.md#f5)

*样本外 · 20 页 ASPLOS 2026 作者固定 Git 稿，物理 p7 · CC BY 4.0 · [完整署名、来源和裁切记录](../gallery/papers/asplos-2026-vcxlgen.md#f5)*

(a) 用两遍处理、四个编号步骤说明如何生成桥 FSM；(b) 展示合成的 store-miss 事务，(c)/(d) 是输入的 MESI／CXL.mem 事务。借鉴这种分面时，把**构造步骤**与**协议消息／状态**分别命名，保留输入与结果的对应；不能把 a→b→c→d 当作一次请求时间轴，或从排列距离读延迟。[F2 工具总览](../gallery/papers/asplos-2026-vcxlgen.md#f2)给出输入输出边界，下方 F3/F4 再定位硬件域和消息先后。

<a id="vcxlgen-verification-abstraction"></a>
**验证用什么抽象？**

[![vCXLGen F8：保留 MESI 子簇，以 CXL 控制器抽象 RCC 子簇](../gallery/assets/asplos-2026-vcxlgen-F8-4f80438ac629497d.png)](../gallery/papers/asplos-2026-vcxlgen.md#f8)

*既有原图 · 作者固定 Git 稿物理 p10 · CC BY 4.0 · [署名、精确来源及 §8.2–8.3](../gallery/papers/asplos-2026-vcxlgen.md#f8)*

F2 交代工具输入输出，F5 展开桥的构造，F8 才缩小验证模型：两面板保留 MESI 子簇，将 RCC 子簇替换为 `a_RCC = cc_CXL`。借鉴时给替代块命名，并写明保留的是全局协议（GP）可见消息与阻塞行为；正文要求双向 GP 等价检查，不是内部细粒度定时或性能等价，色块也不是物理面积。

[![vCXLGen F3：目标节点边界、协议域与跨域请求路径](../gallery/assets/asplos-2026-vcxlgen-F3-268516eb2f782bc2.png)](../gallery/papers/asplos-2026-vcxlgen.md#f3)

*复用既有原图 · 20页作者固定 Git 稿物理 p5 · CC BY 4.0 · [作者、精确来源与裁切说明](../gallery/papers/asplos-2026-vcxlgen.md#f3)*

**先认边界：** 从 Intel 节点的 ld/st 追到本地目录、CXL 全局目录及 Arm 节点；颜色表示协议域，蓝色桥区连接本地目录与全局一致性客户端。画概览时保留节点容器、协议图例和请求编号；编号箭头是一次路径，不是物理线缆或耗时。下面 F4 才用参与者泳道展开消息先后，F6 则展开合法状态分支；三图都不是运行生成器的宿主进程图。

[![vCXLGen · ASPLOS 2026 · 样本外补充 F4：点击查看完整图、来源和许可](../gallery/assets/asplos-2026-vcxlgen-F4-59777761ef8bdad6.png)](../gallery/papers/asplos-2026-vcxlgen.md#f4)

*已显示原图 · CC BY 4.0 · [署名、来源与修改说明](../gallery/papers/asplos-2026-vcxlgen.md#f4)*

**原图：** vCXLGen，20页 ASPLOS 2026 作者固定 Git 稿，[F4 p5](../gallery/papers/asplos-2026-vcxlgen.md#f4) → [F6 p7](../gallery/papers/asplos-2026-vcxlgen.md#f6)。先问本地 Ack 等哪条跨域响应，再从 `(S,S)+GetM` 找消息分支与后果。

**画法：** 以参与者为泳道，以有方向、带消息名的箭头表示发送与接收，标出等待结束条件。时序示例只讲一条具体路径；状态图补其他合法分支，边标触发／动作，节点注明状态属于谁。

<a id="protocol-branches"></a>
### 对读原图：从消息泳道转到状态分支

[![vCXLGen F6：从 (S,S)+GetM 展开 Cmp-E、Data 与 BISnpInv 分支，保留全部状态和动作注释](../gallery/assets/asplos-2026-vcxlgen-F6-098feee83088faff.png)](../gallery/papers/asplos-2026-vcxlgen.md#f6)

*已显示既有原图 · CC BY 4.0 · [作者、精确版本与裁切说明](../gallery/papers/asplos-2026-vcxlgen.md#f6) · 作者稿物理 p7，§6.3–6.5；不是新增收录。*

**先问：** F4 的泳道与 F6 的两个叠放状态是不是同一种“参与者”？收到 `Cmp-E` 就可以把本地 `Ack` 当作已经发出吗？

<details><summary>沿字段检查答案</summary>

不是。F4 按参与者排列消息；F6 一个节点中的状态对记录桥的本地目录（LP）和全局缓存（GP）视角，不是两台新机器。先沿上方分支：`GetM` 触发跨域的 `MemRd_A`，`Cmp-E` 后进入等待数据的状态，仍需沿 `Data` 到达后续状态，再读右侧 `reply Ack(#sharers)` 与向 sharers 组播 `Inv` 的动作。不能把权限响应和数据到达合成一个事件。

下方 `BISnpInv` 路径提醒读者还有嵌套分支；其中省略号不是一条已完整列出的执行路径。F6 展示合成转换图的一部分，不能据它证明全部协议行为或穷尽故障。

</details>

**画法选择：** 要说明“谁先给谁发什么”，用泳道；要说明“同一初态遇不同事件如何变化”，用状态图。节点写状态归属，边写触发消息，旁注写发送／回复动作，三者不要挤成无名箭头。读者需要跨图对齐时保留 `GetM`、`Data`、`Ack` 等名称，不把节点位置解释为时间比例。

**反例：** 示意箭头间距不是测量延迟；一条成功路径不证明协议正确或覆盖全部故障。若条件过多，转移表比交叉连线更易核查。

<a id="representation"></a>
## 4. 局部机制与表示：不要让字段图冒充完整预算

[![LVM F4：从虚拟页号经模型定位 PTE，再读取物理页号](../gallery/assets/micro-2025-lvm-F4-119ad67382ce1697.png)](../gallery/papers/micro-2025-lvm.md#f4)

*固定样本既有原图 · MICRO 2025 作者会议排版稿，物理 p5 · CC BY 4.0 · [完整署名、精确来源与裁切说明](../gallery/papers/micro-2025-lvm.md#f4)*

F4 用同一个橙色 VPN=139 贯穿 (a) 地址关系、(b) 分段映射与 (c) 模型树，直到 PTE 中标出的 PPN=0xff。适合借鉴的是**同一输入在不同表示间保持颜色和名称**：模型定位 PTE 与读取其中的物理页号是不同层次，不能把中间地址直接当作最终页号。下方 F8 再回答缓存条目怎样编码；F4 的曲线是映射示意，不是训练误差或性能测量。

[![LVM · MICRO 2025 F8：点击查看完整图、来源和许可](../gallery/assets/micro-2025-lvm-F8-78b813d9e61ee061.png)](../gallery/papers/micro-2025-lvm.md#f8)

*已显示原图 · CC BY 4.0 · [署名、来源与修改说明](../gallery/papers/micro-2025-lvm.md#f8)*

**原图：** LVM，MICRO 2025 作者版，[F7 p9](../gallery/papers/micro-2025-lvm.md#f7)与[F8 p9](../gallery/papers/micro-2025-lvm.md#f8)。同一模型请求有 walk cache 命中与主存按需取模型的备选路径；到叶节点后读取 PTE，PTE 不存 LWC。F8 所示位段不含正文提及但未定位的 ASID。

**画法：** 路径图用条件标明备选而非连续步骤；字段图按位段列名称与已知宽度，用同一名称连接正文。未画出的字段明确写“本图省略／正文另述”，不要自行补宽度。

**反例：** 把编号①②读成必经的先后步骤，或把可见位宽之和当完整存储预算。完整字段、对齐和实现开销更适合另列表格。

**字段属于哪个对象？** 对照 [XTRA F4：对象映射到目录槽，再用虚线放大 64-bit Slot](../gallery/papers/sosp-2026-xtra.md#f4)与 [LVM F8：缓存条目的 Tag／Model 分组](../gallery/papers/micro-2025-lvm.md#f8)。前者需要先定位字段依附的槽，后者用括注说明字段如何组成两组；LVM 这里是页表遍历缓存条目，不是 PTE 编码。借鉴时先命名容器，再画字段边界并逐项标位宽，不按框的像素宽度估算位数；放大引线和分组括注都不表示查询先后。两篇的字段名、位宽与语义各自成立，不能互相套用。

<a id="lvm-hardware-placement"></a>
### 模型与访问硬件：把存放边界画出来

[![LVM F7：处理器核心与主存之间的硬件部件、模型和页表项](../gallery/assets/micro-2025-lvm-F7-07ace1bb2e10e1a8.png)](../gallery/papers/micro-2025-lvm.md#f7)

*固定样本既有原图 · Kaiyang Zhao 等 · 留存的 MICRO 2025 历史精确稿，物理 p9 · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/micro-2025-lvm.md#f7) · [原文页](https://www.pdl.cmu.edu/PDL-FTP/BigLearning/kzhao-MICRO25.pdf#page=9)*

Processor Core 外框内先列 Exec Units 与 I/D Caches，再在 MMU 内区分 L1／L2 TLB、LVM Walk Cache 和 LVM Page Table Walker。Main Memory 另有自己的外框：右列是 Data Page、Model Page、GPT Page，左侧放大 model 与 PTE 的表示，并用虚线与页面对应。模型中的 `a`、`b` 与 `M` 标签不能因为画成小框，就当成处理器内新增的执行单元。

解释一种表示怎样落到系统中时，可先用这种“部件容器＋存储页面＋局部放大”的组合，再连接[同文 F4／F8 的地址关系与字段](#representation)：字段图回答存什么，本图回答位于哪一侧、由哪些具名部件连接。①–③可以帮助定位图中连线，却没有时间刻度；本卡不据编号补写缓存命中条件、完整访问序列、内存请求数或时延，也不把框的面积当成芯片面积或页容量。

[返回硬件结构缩略图](#browse-structure)

<a id="lvm-insertion-before-after"></a>
### 前后对照：保留对象身份，再标改变的位置

[![LVM F5：Before 与 Out-of-bounds Insertion 的完整双面板](../gallery/assets/micro-2025-lvm-F5-0bdcf9b856116199.png)](../gallery/papers/micro-2025-lvm.md#f5)

*固定样本既有原图 · Kaiyang Zhao 等 · 已登记精确 MICRO 2025 作者稿，物理 p8 · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/micro-2025-lvm.md#f5) · [原文页](https://www.pdl.cmu.edu/PDL-FTP/BigLearning/kzhao-MICRO25.pdf#page=8)*

两面板保留 Virtual Address Space、Model₀、M 与底部条目阵列；(a) 标 500／1000，(b) 另用橙色标出 1030 和 Insert，并保留 Minimal Insertion Distance 括注、Expanded GPT 与编号①②③。需要同时说明“输入范围哪里变了”和“相关结构哪里扩展”时，可固定这些共同参照，再以局部颜色和标签突出差异，不必把整个结构重新画成另一套系统。

与[同文 F4／F8](#representation)的地址映射、字段表示分开读：本图是一个插入前后示例。线长、块宽及编号不能给出复制字节数、真实内存地址、执行周期或插入代价；也不能仅凭图证明所有越界插入采用同样处理。本卡只解释可见变化，不补写最小距离的计算规则或物理搬移过程。

[返回状态与表示缩略图](#browse-state)

<a id="workflow"></a>
## 5. 方法工作流：抽样对象与测量边界另画

[![LoopPoint · TACO 2026 · 样本外补充 F2：点击查看完整图、来源和许可](../gallery/assets/taco-2026-looppoint-F2-b5924a78d7c491e0.png)](../gallery/papers/taco-2026-looppoint.md#f2)

*已显示原图 · CC BY 4.0 · [署名、来源与修改说明](../gallery/papers/taco-2026-looppoint.md#f2)*

**原图：** LoopPoint，25页 TACO 2026 扩展作者稿，[F2 p5](../gallery/papers/taco-2026-looppoint.md#f2) → [F4 p13](../gallery/papers/taco-2026-looppoint.md#f4)。前者沿循环限定区段选择代表性工作，后者用 ROIperf 描述真机测量的起止边界，不是结果曲线。

**画法：** 工作流框写输入产物、选择动作和去向；用不同标签区分真实执行、trace 与详细模拟。测量边界在单独时序图写出程序起止、ROI 起止和计数器读出，别让“选择区间”隐含测量已完成。

**再看评估：** [F9 完整实验原图](experimental-figures.md#looppoint-f9)把少模拟的指令量（Theoretical，排除自旋指令）与相对全应用模拟的实际耗时缩减（Actual）并列；二者不等同，也不是目标硬件提速。[同一扩展稿 §7.2，物理 p18–19](https://raw.githubusercontent.com/alenks/alenks.github.io/027cf9c84a73616667a9c349c733a39cd4e334da/pdf/looppoint_taco2026.pdf#page=18)定义这些口径。F2 解释区间如何进入模拟，F4 解释真机计数边界，F9 不验证 F4 的区间对齐是否正确。

**反例：** 将宿主执行步骤画成目标硬件拓扑，或把时间线的宽度读成实测。若关心样本权重和汇总公式，用表格／公式补证据，不把数字全塞入流程框。

<a id="simulator-vs-rtl"></a>

[F5 原图：阵列 → 单个 PE → 阶段函数与顶层连接](../gallery/papers/isca-2025-assassyn.md#f5)用同名端口对应硬件数据流与高层表示；这些面板不是执行时间轴，也不是性能验证。


[新增 F7 原图：阶段调用怎样降低到 FIFO 与事件](../gallery/papers/isca-2025-assassyn.md#f7)补足工具总览到运行实现的一步：transform/lower 箭头是编译改写，不是硬件连线或周期时间轴。

## 6. 仿真工具与硬件实现：同一语义，不是同一个结构

**先看图回答：** 哪一张解释“这一周期先做什么”，哪一张解释“信号连到哪里”？`wait_until` 未满足时，事件是否已被消费？

<a id="assassyn-target-and-tool"></a>
### 先看 F2：目标流水线怎样对应到两种表达

[![Assassyn F2：目标五级流水线与事件模型、RTL、周期轨迹的对应](../gallery/assets/isca-2025-assassyn-F2-f8f1595bc593dab5.png)](../gallery/papers/isca-2025-assassyn.md#f2)

*复用已发布原图 · 16 页 ISCA 2025 作者固定 Git 稿，物理 p3 · CC BY 4.0 · [完整署名、来源与裁切说明](../gallery/papers/isca-2025-assassyn.md#f2)*

(a)/(a.1) 先固定 IF→ID→EX→MA→WB 的目标流水线，分别标 `data` 与 `valid/ready`；(b)/(c) 用同名 stage 对齐事件推进和 RTL 事件监听，(d) 再按周期对应轨迹与波形。借鉴的是保留对象名、将硬件路径与执行表达分面，而不是把每种箭头都画成数据传输；RTL 面板明确省略 FIFO 实现及握手细节，示意周期也不是宿主耗时。

### 再看 F3：从语言到两个后端

[![Assassyn F3：语言前端、编译重写与仿真／RTL 双后端工作流](../gallery/assets/isca-2025-assassyn-F3-4c249b7e781d32ba.png)](../gallery/papers/isca-2025-assassyn.md#f3)

*新增原图 · 作者固定 Git 稿物理 p3 · CC BY 4.0 · [署名与完整来源](../gallery/papers/isca-2025-assassyn.md#f3)*

先追 `Prog IR` 到 `Sim`／`Impl`：这里是工具生成流程，不是芯片内数据通路。下方 F9/F10 分别展开输出的仿真调度与 RTL 支持；[F17 实验原图](experimental-figures.md#assassyn-f17)另回答 CPU 配置收益与综合面积成本，不能从流程箭头直接推出性能。

### F9：生成的周期精确仿真器

[![Assassyn F9：事件驱动的周期精确仿真调度，stage 执行与寄存器提交分为两阶段](../gallery/assets/isca-2025-assassyn-F9-23bf8e60dca171d9.png)](../gallery/papers/isca-2025-assassyn.md#f9)

*已显示原图 · CC BY 4.0 · [完整署名、来源与裁切说明](../gallery/papers/isca-2025-assassyn.md#f9)*

### F10：生成 RTL 所需的微架构支持

[![Assassyn F10：stage 总览、事件计数、寄存器读写与 FIFO 四个完整子图](../gallery/assets/isca-2025-assassyn-F10-78eb47fb1dd25852.png)](../gallery/papers/isca-2025-assassyn.md#f10)

*已显示原图 · CC BY 4.0 · [完整署名、来源与裁切说明](../gallery/papers/isca-2025-assassyn.md#f10)*



**精确版本：** Assassyn，16 页 ISCA 2025 作者固定 Git 稿，两图均为[物理 p8、§5](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=8)。复用已发布资产，本轮核对两张图片和该页正文；样本外补充，不增加固定样本覆盖。

| 要追踪什么 | F9：软件仿真调度 | F10：RTL 支持结构 |
|---|---|---|
| 事件何时消费 | stage 按拓扑顺序执行；条件不满足则不弹出事件 | (b) 用事件计数和执行条件控制，图中 `dec_ready` 返回减计数路径 |
| 寄存器何时变化 | 先记 `pending_write`，后半周期统一提交 | (c) 展示写使能、索引、数据与寄存器负载的连接 |
| 箭头表示什么 | (a) 是逻辑周期范围；代码旁细线把注释定位到操作 | (b)–(d) 是命名信号或数据的连接，不能当成消息延迟 |

<details><summary>答案与画法提示</summary>

F9 回答执行顺序，F10 回答实现连接；`wait_until` 为假时 F9 保留事件。F10 的 RTL 并不是运行 Rust 仿真器的宿主。软件事件队列与硬件计数器承担相关的事件管理职责，但不能据此认定它们是同一存储结构。

画自己的图时，先在标题写明“生成的仿真器”或“生成的 RTL”，再把一处共同语义拆成顺序与结构两种视角。F10(a) 只作 stage 总览，事件、寄存器和 FIFO 的细节另放子图；省略目的端也要像图中一样明确标注。若读者需要核查条件与后果，补一张小表比再加一根无名箭头更有用。

</details>

**换一种软硬件关系对读：** [ReDON F2](#optical-mapping) 将神经算子映到光电器件；这里则比较生成的软件仿真器与 RTL。两例可对照标题和映射标签的画法，不能视作同一种执行实现。

**避免误读：** F9 的两个阶段不是宿主耗时测量；F10 也不是整台目标芯片的完整拓扑。跨图比较应保持同一问题，不能用“细节多／少”直接评判图的优劣。

<a id="assassyn-array-mapping"></a>
### F5：阵列层级与代码映射

[![Assassyn F5：阵列层级与代码映射](../gallery/assets/isca-2025-assassyn-F5-ec7810a7283415a1.png)](../gallery/papers/isca-2025-assassyn.md#f5)

*复用已发布原图 · 16 页精确作者稿，物理 p6 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/isca-2025-assassyn.md#f5) · [正文 §3.6–3.10，物理 p5–6](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=5)*

以相同的 north／west／east／south 名称把阵列、单个 PE 数据通路、阶段函数与顶层实例连接起来；需要解释重复单元如何由代码生成时，这种分面比只放一张代码截图清楚。数据箭头与局部放大引线各有用途，不是调用耗时；图没有测量吞吐或面积，保留原代码大小写，不把示例当作已执行程序。

<a id="assassyn-call-lowering"></a>
### 同一小例子，逐步显露隐藏的实现

[![Assassyn F7：阶段调用到 FIFO 与事件订阅的编译变换](../gallery/assets/isca-2025-assassyn-F7-93b62c9d8ab8083d.png)](../gallery/papers/isca-2025-assassyn.md#f7)

*16 页 ISCA 2025 作者 Git 稿，物理 p7 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/isca-2025-assassyn.md#f7) · [§4.2–4.3](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=7)*

需要解释抽象如何落到实现时，像 F7 一样固定 inc/adder 例子，左右分开消费者的有效性等待与 FIFO pop、生产者的 bind 与 FIFO push／subscribe；在粗箭头上写 transform／lower，并保留省略注记。箭头表示编译改写，不是硬件连线、运行时消息或每步一个周期；(b.2) 的 `wait_until omitted` 也不表示等待被取消。对照 [F5 的阵列及阶段映射](#assassyn-array-mapping)，本图展开隐藏的实现动作；下方 F8 则针对多个调用者增加仲裁，不是这一例子的下一时刻。

<a id="assassyn-arbiter-rewrite"></a>
### F8：共享资源与编译改写

[![Assassyn F8：共享资源与编译改写](../gallery/assets/isca-2025-assassyn-F8-2caa9b9c001e7371.png)](../gallery/papers/isca-2025-assassyn.md#f8)

*复用已发布原图 · 16 页精确作者稿，物理 p7 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/isca-2025-assassyn.md#f8) · [正文 §4.2，物理 p7](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=7)*

保留 EX／MA／WB 名称，用同色 reg-id/result 对齐硬件路径、原始调用与改写后的操作数槽；虚线边界单独标出 Compiler Rewritten，适合说明工具增加了什么。§4.2 说明两路可能在同周期激活 WB，需仲裁；图中 MA 优先是本例策略，不是通用公平保证，也不能从箭头长度读等待周期。

F5 画多来源输入怎样绑定到各 PE，F8 画多调用者争用同一阶段怎样被改写；二者不是同一电路的前后步骤。回看 [F3 工具总览](#assassyn-target-and-tool)定位这些构造与变换，不把后端流程当作硬件数据通路。

<a id="cache-placement"></a>
## 7. 缓存分层：逻辑池与物理落点分开

[![LDC F1：独立缓存与经 RDMA 访问的逻辑缓存池，保留三个副本的边界](../gallery/assets/eurosys-2026-ldc-F1-fb0a7d432fae664f.png)](../gallery/papers/eurosys-2026-ldc.md#f1)

*既有原图 · EuroSys 2026，18 页作者固定 Git 稿，物理 p2 · CC BY 4.0 · [完整署名、来源与裁切说明](../gallery/papers/eurosys-2026-ldc.md#f1)。*

**借鉴标注：** F1 用副本外框保留缓存与磁盘的部署边界，RDMA 标记跨副本访问关系；下方 F4 再用图例和对象名 A／E／F 区分一次读写的路径。画自己的图时，把“资源连接”与“本次传输”分开标注；橙色逻辑池不能读成单台硬件，RDMA 虚线也没有给出网卡、交换机或端口布线，不能据它推断物理网络拓扑。

[![LDC F4：三个副本上的本地读、RDMA 读与主缓存／tiny queue 写路径](../gallery/assets/eurosys-2026-ldc-F4-22562e616ccd60b3.png)](../gallery/papers/eurosys-2026-ldc.md#f4)

*既有原图 · EuroSys 2026，18 页作者固定 Git 稿，物理 p6 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/eurosys-2026-ldc.md#f4) · 样本外补充。*

**先问：** 橙色范围是否表示缓存集中在一台机器？写 F 的绿色路径为何分成两类？

<details><summary>追落点，再选验证问题</summary>

逻辑池仍分布在 R1–R3。A 从 R1 本地缓存读，E 经 RDMA 从 R3 读；图例区分这两种读箭头。写前 F 已在 R3 主缓存中，所以更新该副本主缓存；R1/R2 没有 F，写入各自 tiny queue。箭头说明数据路径，不能把几何长度当时延，也不能仅凭橙色范围推断缓存永远无冗余。

**画法：** 先保留副本边界，再叠加逻辑共享范围；箭头标读／写及目的存储层，状态条件放在旁注。若要比较“相同吞吐需要多少缓存”，另看 [LDC F10 实验原图](experimental-figures.md#ldc-f10)：它扫描 OrigCache 的容量，对照固定 20% 缓存的 LDC 吞吐。F10 不能单独分离 tiny queue 或 RDMA 各自的贡献，也不是 F4 的一次请求回放。

</details>

<a id="metadata-structure"></a>

[新增 HMFS F4 原图：字段和索引键如何摆放](../gallery/papers/socc-2025-hmfs.md#f4)补足创建流程 F5 的布局依据；字节偏移不是时间轴，布局本身不证明崩溃一致性。

## 8. 元数据服务：系统分工与局部结构分两层

[![HMFS F3：左侧客户端、数据服务器与元数据服务器；右侧展开哈希表和元数据对象](../gallery/assets/socc-2025-hmfs-F3-746a3cf5aea89e93.png)](../gallery/papers/socc-2025-hmfs.md#f3)

*既有原图 · SoCC 2025，14 页作者固定 Git 稿，物理 p4 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/socc-2025-hmfs.md#f3) · 样本外补充。*

**先问：** 哪个框负责文件数据？右侧的 Hash Table 和 Meta Object 是否代表整份文件内容？

<details><summary>追结构，再选规模实验</summary>

左侧 Data Servers 与 Metadata Server 分工不同；右侧是元数据服务的局部展开，哈希表定位元数据对象，对象之间另有链接。可回 [F1](../gallery/papers/socc-2025-hmfs.md#f1) 区分单项查找与目录枚举；不能把元数据索引画成文件内容仓库，或把右侧两个 CPU 当成左侧两个服务器的对应展开。

**画法：** 总览保留客户端、分区与服务边界，放大框只展开要解释的结构；图中章节标签可以引向并行枚举、分配器和并发控制，避免将全部实现细节挤进总览。随后看 [HMFS F9 实验原图](experimental-figures.md#hmfs-f9)：一幅增加服务器，另一幅固定四服务器增加文件总量。二者检验不同扩展性问题；近线性或平坦曲线都不能单独证明哈希表是唯一原因，更不能替代崩溃一致性证据。

</details>

<a id="optical-mapping"></a>
## 9. 光电计算：算子映射与物理反馈分层表达

[![ReDON F2：上方软件模型与下方光电硬件，保留算子映射图例、感知调制和循环路径](../gallery/assets/todaes-2026-redon-F2-c604ae5143df274d.png)](../gallery/papers/todaes-2026-redon.md#f2)

*既有原图 · 18 页 ACM TODAES 2026 作者期刊稿，物理 p4 · CC BY 4.0 · [作者、固定 Git 版本及裁切说明](../gallery/papers/todaes-2026-redon.md#f2) · 样本外补充；不混用同名 arXiv 版。*

**先问：** 上方的 recurrence 与下方的器件连线处在同一抽象层吗？看到 Shared Φ，是否意味着每轮都重新加工光学元件？

<details><summary>从算子追到器件</summary>

上方先表达软件模型及哪些部分映到 ReDON、哪些映到后端处理器；下方才展开光电实现。沿分光、Sensor、电子变换 Ψ 到 LC-SLM 的路径，识别感知结果怎样参与调制。结合正文 §3/§3.3，加工后的超表面相位 Φ 在推理迭代间固定共享，调制参数 Θ 可随通道和迭代变化；不能把训练时可优化的 Φ 读成每轮重新加工。

**画法：** 把算子关系和器件实现放在有标题的两个层次，用明确的映射图例连接；光传播、电子变换与循环路径分别保留标签，避免所有线都叫“数据流”。参数共享维度需要另画 [F5](../gallery/papers/todaes-2026-redon.md#f5)，不能由总览中的一根回箭头推断。

对照 [Assassyn 的两个实现视角](#simulator-vs-rtl)：那里是软件仿真调度与生成 RTL，这里是算法到光电器件的映射；共同可借鉴的是先命名抽象层，再解释跨层对应。若转到 [SimPhony 的 TeMPO 光路分析练习](reading-simphony-figures.md#redon-device-dag-check)，累计损耗最大的路径服务于激光功率预算，不是最长执行时间，也不说明 SimPhony 已模拟此 ReDON 设计。此图不是实物验证或能效测量。

</details>

<a id="redon-error-locations"></a>
### 误差来源：先画作用对象，再谈数值大小

[![ReDON F13：三种误差来源与作用位置的完整示意](../gallery/assets/todaes-2026-redon-F13-de39ca94e106c8f5.png)](../gallery/papers/todaes-2026-redon.md#f13)

*样本外既有原图 · Ziang Yin、Qi Jing、Raktim Sarma、Zhaoran Rena Huang、Yu Yao、Jiaqi Gu · 18 页 ACM TODAES 2026 作者期刊稿，固定提交 `f5836099359bb3f1341c54efbd1751620590049f`，物理 p15 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/todaes-2026-redon.md#f13)*

三面板的标题分别是 Misalignment、Random Noise on Readout、Metasurface Fabrication Error。左侧用 E/W/N/S 与 δx 箭头标示平面错位；中间把 Sensor noise 和 System noise (Input noise, etc) 放在读出示意的不同位置；右侧用 Designed／Fabricated 和 Meta-atom size variation 对照元原子形状及 Φ 标签。它们回答的是“扰动在哪里”，不是同一统计量的三组测量。

介绍非理想因素时，可按受影响对象分面并保留位置标记，避免把不同来源压成一条无标签噪声箭头。图中的曲线没有时间／幅度刻度，位移箭头也没有可用于读数的标尺；不能从图形大小判断哪种误差最严重、精度下降多少或真实加工偏差。右侧是示意对照，不是显微照片。

先看 [F2 光电路径](../gallery/papers/todaes-2026-redon.md#f2)定位器件，再看本图区分误差来源；具体分布、强度与评估配置留给[已有同版方法及 Table 3 指引](../gallery/papers/todaes-2026-redon.md#f13)。本图不表达训练或逆向设计流程，也不补齐该研究对象的覆盖缺口。

<a id="xtra-coordination"></a>

## 10. 共享内存：协调元数据与应用数据分开

[![XTRA F3：主机上的并发控制与缓存一致性，共享池中的 Coordination Directory 与非硬件一致性数据区](../gallery/assets/sosp-2026-xtra-F3-8a43d513a34f2413.png)](../gallery/papers/sosp-2026-xtra.md#f3)

*既有原图 · SOSP 2026，17 页作者固定 Git 稿，物理 p5 · CC BY 4.0 · [完整署名、精确版本与裁切说明](../gallery/papers/sosp-2026-xtra.md#f3) · 样本外补充。*

新增 [F6：Shadow Directory 与三类访问分支完整原图](../gallery/papers/sosp-2026-xtra.md#f6)（物理 p8）：用槽布局放大图补足缓存校验条件，不能由容器位置或箭头长度推断硬件拓扑和延迟。

[![XTRA F4：共享对象到协调目录槽的映射与 64 位字段展开](../gallery/assets/sosp-2026-xtra-F4-34e7fed99bb5a5df.png)](../gallery/papers/sosp-2026-xtra.md#f4)

*既有原图 · 同版物理 p5 · CC BY 4.0 · [完整署名、来源与裁切说明](../gallery/papers/sosp-2026-xtra.md#f4)。*

[![XTRA F5：同一事务在主机缓存、目录槽与数据区之间执行、验证和提交](../gallery/assets/sosp-2026-xtra-F5-f074d5f522d8a5eb.png)](../gallery/papers/sosp-2026-xtra.md#f5)

*既有原图 · 同版物理 p6 · CC BY 4.0 · [完整署名、来源与裁切说明](../gallery/papers/sosp-2026-xtra.md#f5)。*

**F3 → F4 → F5 → [F9 结果原图](experimental-figures.md#xtra-f9)：** F3 回答资源放在哪里；F4 的粉色箭头表示对象到槽的确定性映射，虚线放大槽内字段，不是消息或时间轴；F5 用 Execution／Validation／Commit 展开事务生命周期，圆形目录槽与方形数据分开编码，箭头间距不是耗时。F9 则在工作负载条件变化时量吞吐与 P99，不能由这些汇总结果反推某一次事务走了哪条路径。

**先问：** `Lock & Version` 与 `Data Table` 放在同一个一致性区域吗？F9 的 P99 曲线能证明图中的整套目标硬件已在八台实体主机上验证吗？

<details><summary>先认存储边界，再看验证平台</summary>

F3 将同步元数据集中到 Coordination Directory；应用数据、索引与 redo log 则放在标为 `Non-hardware-cache-coherent memory` 的区域。主机上的版本变化分别用于识别读写冲突与过期缓存，不能把共享池一概画成由硬件保持一致的内存。这里描述目标系统的组织与访问边界，不是实验机器清单。

再看 [XTRA F9 实验原图与平台条件](experimental-figures.md#xtra-f9)：吞吐与 P99 分别回答处理能力和一个尾部分位数，P99 曲线不是 CDF。该实验在一台实体机器上用八个 VM 模拟八主机 pod，共享 CXL 2.0 设备并借助机器内一致性；不能据此称已验证实体八主机 CXL 3.0 系统，也不能从结果单独归因于目录分离。

<a id="xtra-structure-scaling"></a>
**F3 → F10：共享点在哪里，规模变化又测到了什么？** [打开 F3 完整结构图](../gallery/papers/sosp-2026-xtra.md#f3) → [打开 F10 完整规模实验与读法](experimental-figures.md#xtra-f10)。F3 先定位主机共同访问的 Coordination Directory，以及与它分离的应用数据区；图中连接说明访问关系，不表示路径时延或容量已经测定。F10 则在 1–8 主机、每主机数据量固定的条件下比较吞吐，总数据量也在增加；不是固定总负载的强扩展，也不支持外推到更大实体部署。

读 KVS／SmallBank 的下降时，§5.4 给出的是 Tigon／Sundial-CXL 的元数据工作集超出 HCC 容量的解释，不能把它误写成 XTRA 的 Coordination Directory 已达到同一瓶颈。要将下降独立归因于某条链路，还需要控制容量与路径的额外对照；F3 的箭头和 F10 的曲线本身并不足够。

**画法：** 先画主机与共享池边界，再将协调状态和应用数据分区，箭头旁写清版本变化服务的不同目的。部署数量、设备代际和资源匹配另列实验设置；不要把测试平台框直接替换成设计总览的主机框。若要解释消息先后与等待条件，转到 [vCXLGen 的时序／状态对读](#protocol)，不能用 F3 的双向关联箭头推断完整协议。

</details>

<a id="hardware-vs-tool"></a>
## 11. 硬件拓扑：先画资源与连接，不借工具流程当芯片图

[![Quartz F3：分布式加速器 chiplet、tile 及 PE、Router、Scratchpad 局部展开](../gallery/assets/micro-2025-quartz-F3-970b96e1e742e25f.png)](../gallery/papers/micro-2025-quartz.md#f3)

*复用既有原图 · MICRO 2025 精确作者会议排版稿，物理 p4 · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/micro-2025-quartz.md#f3)。固定样本已有资产，本轮未重新取得 PDF 或新增原图。*

**先问：** 哪些框表示目标硬件资源，哪些线能回答“连到谁”？

Quartz F3 将 Tile 放在 Chiplet 边界内，并放大显示 PE、Router、Scratchpad；连接回答组件的组织关系，不给出一项任务的完整执行顺序。放大框的引线用于定位局部结构，不能与 tile 间的连接混读。

### 从 F3 的 Tile 放大到 F7 的部件连接

[![Quartz F7：计算 Tile 内的存储、任务执行结构与网络入口](../gallery/assets/micro-2025-quartz-F7-0233a726699a8692.png)](../gallery/papers/micro-2025-quartz.md#f7)

*固定样本既有原图 · MICRO 2025 精确作者会议排版稿，物理 p7 · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/micro-2025-quartz.md#f7)*

先从左侧 Router 看 Send & Receive Logic，再沿图中连线找 Update／Send Task Fabric；上方 Load/Store Coalescer 连接 SRAM 与执行结构。F3 的 Scratchpad 对应 F7 的 SRAM（§4 称 scratchpad SRAM）；PE、Router 沿用原名。画局部放大图时说明名称对应关系，并把不同任务结构放进明确的容器，读者才能从 F3 的层级定位到 F7 的内部路径。这是微架构连接图，不是按比例的芯片布局；箭头不提供时钟、访问延迟或一次任务的完整先后顺序。

对照[上方并排原图](#browse-hardware-tool)中的 Assassyn F3：Language Frontend → Compiler Opt. & Rewrite → 两个后端，箭头描述表示变换与生成的产物。图中出现 stage 和模拟器引擎，不代表这些软件步骤是 Quartz 的硬件组件，也不意味着 RTL 运行在模拟器上。

**选图建议：** 想解释计算和存储位于哪里，保留层级边界、组件名称及互连；想解释设计怎样变成可运行的模拟器，另画输入表示、转换步骤与输出。需要说明一次访问先后时，再加有名的事件路径；不要从静态拓扑的距离推算延迟，也不要把芯粒数量直接当作性能证据。

<a id="quartz-task-composition"></a>
### 从操作到任务：颜色身份与收发边界一起保留

[![Quartz F4：Iterative Einsum Cascade、Partitioned Einsum Cascade 与 Resulting Tasks](../gallery/assets/micro-2025-quartz-F4-2af0f268959dcd7b.png)](../gallery/papers/micro-2025-quartz.md#f4)

*固定样本既有原图 · Courtney Golden、Axel Feldmann、Joel S. Emer、Daniel Sanchez · 冻结的 MICRO 2025 作者会议排版稿，物理 p4；不声明与出版社文件字节一致 · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/micro-2025-quartz.md#f4) · [原文页](https://people.csail.mit.edu/emer/media/papers/2020s/2025/2025.10.micro.quartz.pdf#page=4)*

**先看图：** Step 3 的渐变任务框能表示耗时从高到低吗？回到 Step 2，哪些标签与色块位于两个斜纹收发符号之间？

<details><summary>展开答案：先按图例认身份，再看组合边界</summary>

图例明确说颜色表示不同 Einsum，箭头表示 data dependence，斜纹表示 inter-tile send/receive。Step 2 在 PE 0／PE 1 下分别保留 E1、Local E2、Local E3、E2、E3；Step 3 的上方任务框组合红／紫／黄，下方组合绿／蓝，二者之间仍画收发符号。渐变沿用操作的颜色身份，没有数值色条，不能读成热度或耗时。Step 1–3 是表示变换的步骤，也不是三个等长硬件周期。

**画法选择：** 解释“哪些操作组合成任务”时，先展示带名称的组成项，再在同一列保留组合后的颜色和边界符号；比只给新任务换一个名字更容易追踪。跨 PE 依赖、操作组合和收发符号分别编码，不能由连线数量推出消息量、带宽或加速。本卡仅按图例与面板对应读图，不补写融合合法性或调度策略。

</details>

[同文 F3／F7：硬件层级与 Tile 内部](#hardware-vs-tool) · [F6：数据分区与计算对应](#quartz-partition-compute) · [返回数据流缩略图](#browse-flow)

<a id="quartz-partition-compute"></a>
### 两列固定参与者，两行改变观察问题

[![Quartz F6：Partitioning of A, B, and Z 与 Distributed Computation 的完整四格图](../gallery/assets/micro-2025-quartz-F6-35ce730e8e1a8a38.png)](../gallery/papers/micro-2025-quartz.md#f6)

*固定样本既有原图 · Courtney Golden、Axel Feldmann、Joel S. Emer、Daniel Sanchez · 冻结的 MICRO 2025 作者会议排版稿，物理 p5；不声明与出版社 PDF 字节一致 · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/micro-2025-quartz.md#f6) · [原文页](https://people.csail.mit.edu/emer/media/papers/2020s/2025/2025.10.micro.quartz.pdf#page=5)*

上排明确标 Partitioning of A, B, and Z，两列分别是 tile 0／1；下排换成 Distributed Computation，沿用 A 的格子位置，加入 LB、LZ，并把 B、Z 放到虚线右侧，分别标 sent、receiv’d。需要从数据归属转向计算关系时，可保持参与者列和数据名称，只在下一行加入局部表示与交换标签，让读者不用重新辨认对象。

先用[F3／F7](#hardware-vs-tool)看硬件容器，再看本图的数据组织；与[F10 的分区方案对比](#quartz-partition-colors)也分开：本图上下排不是两种分区算法。矩阵格、向量格和虚线不能当作物理存储地址或链路，箭头与 sent／receiv’d 没有给出消息数量、传输时长或完整调度。本卡只读图内对应，不补写颜色代表的精确所有权规则或 LB／LZ 的图外实现。

[返回数据流缩略图](#browse-flow)

<a id="quartz-data-dependencies"></a>

[![Quartz F9：在两个 tile 的局部表示上定位 BFS 数据依赖](../gallery/assets/micro-2025-quartz-F9-495ebc4e86bb9b47.png)](../gallery/papers/micro-2025-quartz.md#f9)

*固定样本既有原图 · Courtney Golden、Axel Feldmann、Joel S. Emer、Daniel Sanchez · 登记的 MICRO 2025 作者会议排版稿，物理 p8；不声称与出版社 PDF 字节一致 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/micro-2025-quartz.md#f9) · [同版原文页](https://people.csail.mit.edu/emer/media/papers/2020s/2025/2025.10.micro.quartz.pdf#page=8)*

F3／F7 先定位硬件容器，F9 再把 tile 0、tile 1 各自的矩阵 A 和向量放进边界：A 标出 src／dest，LD 与 D 保留 i−1／i 下标，红框圈出具体格子，红线连起跨 tile 与局部条目。需要说明“依赖哪份数据、哪个位置”时，这比只在两个 tile 大框之间画一根箭头更明确；局部矩阵中的不同着色与红色高亮也应分开解释。此处按原图可见标签读对应关系，不据箭头数量推断消息数、周期或带宽，也不将左右排列当物理放置。随后看 [F10](#quartz-partition-colors)：它改变的是分区着色，不能把两图的颜色当作同一性能色标。

<a id="quartz-partition-colors"></a>
### 同一输入的两种分配：保持位置，改变颜色

[![Quartz F10：Row-Based 与 Round Robin 分区，保留矩阵及两侧向量](../gallery/assets/micro-2025-quartz-F10-f4845980471b0dcd.png)](../gallery/papers/micro-2025-quartz.md#f10)

*固定样本既有原图 · Courtney Golden、Axel Feldmann、Joel S. Emer、Daniel Sanchez · 同一 MICRO 2025 作者会议排版稿，物理 p8 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/micro-2025-quartz.md#f10) · [原文图页](https://people.csail.mit.edu/emer/media/papers/2020s/2025/2025.10.micro.quartz.pdf#page=8)*

与 F3／F7 的硬件容器不同，F10 固定矩阵 A 的非零位置和两侧向量，左右分别标 Row-Based Partitioning、Round Robin Partitioning。左图同一行的非零格保持同色，右图同一行可出现多种颜色；TraverseEdges 与 UpdateFrontier 保留相同方向。比较分配策略时，这种并排画法能让读者直接看到“输入没变，分配变了”，不必再画两套芯片。这里只按完整图可见标签与对应位置读分区；颜色不是热度、耗时或实测负载，箭头间距不是周期，也不能由这张示意图断言哪种方案更快。

<a id="software-boundaries"></a>

[新增 Fix F11 原图：一次 Python 调用封装哪些输入](../gallery/papers/eurosys-2026-fix.md#f11)将程序、文件依赖和命令行参数分区；它不是网络客户端到返回 HTML 的时序图。

## 12. 软件分层：接口边界不要画成硬件连接

[![Fix F5：传统程序与直接调用分别进入 Fixpoint API](../gallery/assets/eurosys-2026-fix-F5-ddd4b5a650504c29.png)](../gallery/papers/eurosys-2026-fix.md#f5)

*新增原图 · EuroSys 2026 精确作者稿，物理 p7 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/eurosys-2026-fix.md#f5)*

<a id="fix-representation-vocabulary"></a>
### 先定义表示词汇，再展开依赖

[![Fix F1：Data 与 Handle 分区，Object、Ref、Thunk 和 Encode 的表示](../gallery/assets/eurosys-2026-fix-F1-3fe29338bdc030bc.png)](../gallery/papers/eurosys-2026-fix.md#f1)

*物理 p5 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/eurosys-2026-fix.md#f1) · [同版图注与 §3.4](https://raw.githubusercontent.com/yhdengh/yhdengh.github.io/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf#page=5)*

需要介绍一套数据表示时，先用分区和固定形状区分 Data、可访问的 Object、不可直接访问的 Ref 与延迟计算 Thunk，再用 Strict／Shallow 标明求值结果的表示；这些是语义类别，不是内存字节布局或执行阶段。接着看下方 F4 怎样用这套词汇表达递归依赖，不从图中对象的左右排列推断调用时间。

<a id="dependency-vs-order"></a>
### 依赖表示与执行先后：先看箭头连的是什么

[![Fix F4：嵌套目录 Tree、引用选择及递归调用的依赖声明](../gallery/assets/eurosys-2026-fix-F4-410a92b0d6dabeda.png)](../gallery/papers/eurosys-2026-fix.md#f4)

*复用已发布原图 · EuroSys 2026 精确作者稿，物理 p6 · CC BY 4.0 · [署名、来源与完整图](../gallery/papers/eurosys-2026-fix.md#f4)*

先对照[上方并排缩略图](#browse-flow)和 [CREST F9 完整图](#transaction-block-overlap)：哪张告诉你下一次调用需要哪些对象，哪张显示另一个事务何时可以继续？

<details>
<summary>核对答案与画法</summary>

Fix F4 用 TreeRef、选择操作与路径缩短表达递归推进；Strict/Shallow 分开立即需要的信息和后续引用。它不是纯静态全程序依赖图，也没有为箭头分配执行时长。CREST F9（同文物理 p8）则保留 Txn1/Txn2 泳道，标出键依赖造成的 Block1/Block2 边界、等待及释放本地锁后的重叠。前者适合画“对象与调用怎样生成”，后者适合画“有依赖时谁先继续”；两图均不能由线长或框距算出网络延迟、宿主耗时或性能收益，也不是同一系统的前后两步。

</details>

先在图中找 POSIX/C、WASI 和 Fixpoint API 三个接口标注。§4.1.4 说明 Flatware 用 Fixpoint API 实现 WASI 接口，将 Thunk 参数视作 Unix 式文件系统；这是一条软件适配路径，不是芯片资源归属或调用的定时轨迹。图中的 if／fib 也不必经过 CPython 那条路径。

**画法：** 用不同层列出调用方、适配库和运行时，给边界写接口名；调度与网络工作者另见下方 F6，不要将它们全塞进接口栈。性能证据另看[实验 F8](experimental-figures.md#fix-f8)，不能由层数直接推出耗时或性能收益。

<a id="fix-runtime-boundaries"></a>
### 从接口分层转到运行时职责

[![Fix F6：Fixpoint 节点内的调度、存储和网络连接](../gallery/assets/eurosys-2026-fix-F6-055dbfa5f1582b84.png)](../gallery/papers/eurosys-2026-fix.md#f6)

*精确作者 Git 稿，物理 p7 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/eurosys-2026-fix.md#f6) · [§4.2.1，物理 p7](https://raw.githubusercontent.com/yhdengh/yhdengh.github.io/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf#page=7)*

需要解释运行时由谁负责求值时，像 F6 一样先画 Fixpoint node 边界，将共享作业队列、存储与线程内 Scheduler 分开，并给跨节点路径写明 Jobs as Fix Objects；再用 Handles→Data 与 Handles→linked programs 区分数据和程序登记。对照[同文 F1 的表示词汇](#fix-representation-vocabulary)与上方 F5 接口栈：这里是软件职责及连接，不是物理芯片拓扑，不能把每个 Worker Thread 当作一颗核，或由 Send job 箭头读出网络时延。

<a id="cell-conflict"></a>
## 13. 字段与事件：新旧值为什么不能混读？

[![CREST F6：记录头与 cell 的状态布局](../gallery/assets/asplos-2026-crest-F6-076281c78a2ca002.png)](../gallery/papers/asplos-2026-crest.md#f6)

*复用既有原图 · 作者 Git 稿物理 p6 · CC BY 4.0 · [署名与来源](../gallery/papers/asplos-2026-crest.md#f6)*

**先画状态，再画事件：** F6 把 Lock 与 EN Array 放在记录头，把 EN、提交时间戳和值放在 cell；F7 再用相同字段名追踪交错读取及快照检查。布局图省略事件先后，事件图省略完整字段预算，两图不能互相替代。

[![CREST F7：跨 cell 读写冲突及快照一致性检查](../gallery/assets/asplos-2026-crest-F7-fed5dc9c4c6aac98.png)](../gallery/papers/asplos-2026-crest.md#f7)

*复用既有原图 · 作者 Git 稿物理 p6（含 ACM 封面） · CC BY 4.0 · [署名与裁切记录](../gallery/papers/asplos-2026-crest.md#f7)*

左侧 Txn2 先读 C1 的旧值、后读 C2 的新值，展示跨 cell 的不一致快照；右侧将记录头中的锁和 epoch 快照与 cell 快照对照。§4.3 的检查同时要求相关锁未被其他事务持有且 epoch 匹配，不能只比较一个版本号。编号是示例事件顺序，不是实测时间。样本外补充，不计入固定100篇。

**画法：** 左边用一个最小的交错事件例子说明问题；右边换成检查所需的数据结构，以同名 cell 对齐。回到[同文 F6](../gallery/papers/asplos-2026-crest.md#f6)找 Lock 与 EN Array，再读 §4.3 的两个条件；不要把示例序号复制成实现中的固定流水阶段，或把单个 cell 的原子读取当作跨 cell 快照已经一致。

结果另看[CREST F14 时延分解](experimental-figures.md#crest-f14)，该评估不能单独证明此检查规则正确。

<a id="thread-block-ownership"></a>
## 14. 工作划分：同一行由几个线程块负责？

[![Fused3S F2：两个线程块分工方案与三个算子阶段](../gallery/assets/ics-2025-fused3s-F2-7e2e1166c3d4aee1.png)](../gallery/papers/ics-2025-fused3s.md#f2)

*ICS 2025，15 页会议 Git 稿物理 p6 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/ics-2025-fused3s.md#f2) · 样本外。*

上排 node-parallel、下排 edge-parallel，颜色表示 thread block 对数据块的归属；多色 Q/O 块表示多个线程块共享。沿 SDDMM → softmax → SpMM 追踪同一行，下面的拆分可能需要跨线程块协调。这里是工作划分而非 GPU 硬件拓扑或实测负载；样本外补充，不计入固定100篇。

先看 [F1：稀疏掩码到 BSB 存储编码的完整原图](../gallery/papers/ics-2025-fused3s.md#f1)（物理 p4）：用红框跨表示保留同一行窗口的对应，压缩箭头不是 GPU 传输或时钟。再看下面的任务归属。

**画法：** 保留同一组算子列和数据标签，用上下两排改变任务归属，让读者看到跨线程块共享出现在哪里。另画 [F3](../gallery/papers/ics-2025-fused3s.md#f3) 才能展开线程块内的 warp；不要把两级分工混成同一种颜色含义。[实验 F7](experimental-figures.md#fused3s-f7) 检查行窗口重排前后的逐 SM 活动时间，本图本身不证明性能收益。

<a id="fused3s-warp-storage"></a>
### 层级变了，颜色的含义也要重新说明

[![Fused3S F3：SDDMM与SpMM的warp寄存器及共享内存划分](../gallery/assets/ics-2025-fused3s-F3-7fcdc00083f32567.png)](../gallery/papers/ics-2025-fused3s.md#f3)

*样本外既有原图 · Zitong Li、Aparna Chandramowlishwaran · 15 页 ICS 2025 会议仓库精确稿，固定提交 `94c712ec96716e25cdea168e8e1a6e81a16dc547`，物理 p7 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/ics-2025-fused3s.md#f3) · [同版原文页](https://raw.githubusercontent.com/HPCRL/ICS2025-webpage/94c712ec96716e25cdea168e8e1a6e81a16dc547/program/Proceedings_ICS25/ics25-70.pdf#page=7)*

先读底部图例：红、绿、蓝、紫是 **registers of different warps**，黄色是 **shared memory accessed by all warps**。左列 SDDMM、右列 SpMM 保持各自输入／输出矩阵名称；上排输出 Sᵢ／Oᵢ 为多色条块，下排输出改为黄色，对应输入块的着色也改变。图中 r、c、d、N、cW 保留了划分维度，不能只比较色块大小而略过尺寸标签。

画同一算子的两种工作划分时，可以像这里保持列、对象名与尺寸标记，用上下两排只改变分工；虚线划分方案与算子，不是芯片边界。与 [F2](../gallery/papers/ics-2025-fused3s.md#f2) 对读，必须重新解释颜色：F2 区分线程块，F3 展开一个线程块内的 warp 与存储归属。颜色不是实测利用率或耗时，矩阵间箭头也没有给出硬件周期、同步次数或带宽；不能仅凭共享区多寡判定哪个方案更快。

<a id="fused3s-layout-comparison"></a>
### 两条比较维度：算子分列，布局分行

[![Fused3S F4：SDDMM 与 SpMM 的原始、置换寄存器布局四面板](../gallery/assets/ics-2025-fused3s-F4-36d1adeafdee3fdb.png)](../gallery/papers/ics-2025-fused3s.md#f4)

*样本外既有原图 · Zitong Li、Aparna Chandramowlishwaran · 15 页 ICS 2025 会议仓库精确稿，固定提交 `94c712ec96716e25cdea168e8e1a6e81a16dc547`，物理 p8 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/ics-2025-fused3s.md#f4) · [同版图注](https://raw.githubusercontent.com/HPCRL/ICS2025-webpage/94c712ec96716e25cdea168e8e1a6e81a16dc547/program/Proceedings_ICS25/ics25-70.pdf#page=8)*

图注明确左列 SDDMM、右列 SpMM，上排 original layouts、下排 permuted layouts。先固定一列往下比较，而不是从左上一路读到右下：左列 Qᵢ 的横向尺寸由 16 改为 32，Sᵢ 的图示布局保持；右列 V̂ⱼ 与 Oᵢ 的线程编号排列都改变。与 [F3 的 warp／存储分工](#fused3s-warp-storage)不同，这里深入同一算子的寄存器布局，四格不是四个执行阶段。

**图外条件：** [§3.4（物理 p7）](https://raw.githubusercontent.com/HPCRL/ICS2025-webpage/94c712ec96716e25cdea168e8e1a6e81a16dc547/program/Proceedings_ICS25/ics25-70.pdf#page=7)说明 SDDMM 配对置换以保持计算，SpMM 输出在写回 HBM 时反向置换。后一动作没有单独画在 F4 中，不能仅凭底排 Oᵢ 就断言最终输出格式改变；图也没有测量时间或收益。

**画法：** 两个算子都要展示优化前后时，用列标题固定对象、行标题固定变体，并保留输出端，便于发现哪些布局跟着变。需要交代恢复格式的条件时补正文定位，不把示意矩阵宽度当作带宽或加速比。

[返回数据与任务映射缩略图](#browse-flow)

<a id="directory-listing-timeline"></a>
## 15. 增量优化：目录枚举在哪里重叠工作？

[![HMFS F6：Basic 到压缩的五种目录枚举配置](../gallery/assets/socc-2025-hmfs-F6-3b57a34746c5213a.png)](../gallery/papers/socc-2025-hmfs.md#f6)

*SoCC 2025，14 页作者固定 Git 稿物理 p6 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/socc-2025-hmfs.md#f6) · 样本外。*

沿 Basic、+Pipeline、+Parallel、+Cache、+Compress 比较客户端请求和服务器读取。预取将 PM 读取与后续请求重叠，并行预取拆分链表；缓存命中改由 DRAM 服务，压缩减少传输数据。横轴是机制示意时间，没有测量刻度；图注省略了初始 opendir。样本外补充，不计入固定100篇。

**画法：** 保留 Client/Server 两条泳道与统一图例，每次只展开新增优化改变的请求或读取关系。先从[同文 F3](#metadata-structure)定位资源，再沿本图看重叠；不要把示意线段当作实验数据。量化收益另看[同文实验 F10](experimental-figures.md#hmfs-f10)，三个面板分别固定目录大小，各柱比较系统或累加优化配置，纵轴为测得的枚举耗时；不是同一次枚举随时间变化的轨迹。

## 23. 流水化：画出谁在等、谁能先继续

<a id="crest-pools-workflow"></a>
### 先分清资源边界与事务阶段

[![CREST F5：计算池的事务工作流与内存池的记录、日志](../gallery/assets/asplos-2026-crest-F5-63832b623bf1967b.png)](../gallery/papers/asplos-2026-crest.md#f5)

*Qihan Kang、Mi Zhang、Patrick P. C. Lee、Yongkang Hu · ASPLOS 2026 作者固定 Git 稿，18 物理页（含 ACM 封面），物理 p5 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/asplos-2026-crest.md#f5) · [同版 §3](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=5) · 样本外。*

需要同时交代“在哪里”和“做什么”时，先画 Compute Pool／Memory Pool 两个外框，再把左侧 Txn Workflow 与右侧 In-Memory Store／Redo Log 分开：Localized Execution、Parallel Commits 是事务阶段，记录与日志是存储区域，不能按上下对齐把它们读成同步流水级。跨池箭头分别标 Cell-Level Access、Updates Apply，表达交互关系，没有耗时刻度。§3 说明未提交结果先写同计算节点的 Record Cache，提交使用依赖跟踪 redo logging；具体访问条件看下方 F8，等待与重叠再看 F9。总览不画完整提交顺序，也不证明持久化正确性或性能收益。

<a id="transaction-block-overlap"></a>

[![CREST F9：左侧键依赖，右侧等待与执行块重叠对照](../gallery/assets/asplos-2026-crest-F9-f4e21793853d19ca.png)](../gallery/papers/asplos-2026-crest.md#f9)

*作者固定 Git 稿 · 物理 p8 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/asplos-2026-crest.md#f9) · [原文 §5.2](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=8)*

<a id="crest-local-remote"></a>
### 先定位版本，再展开等待

[![CREST F8：本地记录缓存与远端访问边界](../gallery/assets/asplos-2026-crest-F8-772f5d07f35be051.png)](../gallery/papers/asplos-2026-crest.md#f8)

*18 物理页作者 Git 稿（含 ACM 封面），物理 p7 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/asplos-2026-crest.md#f8) · [同版 §5.1](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=7)*

画“执行所用的数据在哪里”时，像 F8 一样先用 CNs／MNs 分界隔开本地 Record Cache 与 Remote Records，再把 Txn Logic、Cache Management 和 Admission 分别标在箭头旁。§5.1 说明先查本地缓存，未缓存的记录才从内存池取入；本地 Version List 保存未提交版本，不是每次操作都远端执行。随后用上方 F9 单独展开等待与执行块重叠，避免把存放位置与先后顺序混成一条路径。F8 的小流水示意不提供实测时长，也没有完整画出提交规则，不能由重叠方框证明事务已经提交。

<a id="crest-order-detection"></a>

[![CREST F10：同一跨块逆序事件，加上执行时间戳检测](../gallery/assets/asplos-2026-crest-F10-6cfa756fcf68a21d.png)](../gallery/papers/asplos-2026-crest.md#f10)

*物理 p8 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/asplos-2026-crest.md#f10) · [同版 §5.2](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=8)*

F9 画出块重叠后，F10 用同名事务、对象和泳道保留最小逆序情形，右侧只叠加执行时间戳与红框，让读者看见检测依据 `TS(B)=t2 > t1`。正文规定检测后中止而非修复顺序；Time Order 是先后，时间戳不是提交时间或墙钟，图也不给出冲突频率。

**可借鉴：** 左侧把代码依赖对应到 Block1/Block2，右侧保持 Txn1/Txn2 两条泳道，对照阻塞与重叠；比只列执行阶段更容易看出谁能先继续。[同文 F5 概览](../gallery/papers/asplos-2026-crest.md#f5)定位协调器与远端记录，本图才展开本地执行事件。

**边界：** 左侧用 key(R2)=R1.v 标出键依赖，R1 更新后才能取得 R2；右侧对照整段等待与执行块流水化，让不同事务的块重叠。§5.2 说明块结束后释放本地锁并取下一块记录；释放锁不等于事务已提交，§6 另述提交。这里是软件事务执行，不是硬件流水级；方框宽度不是实测时长。 跨块顺序还需正文的协调规则；不能仅凭这一例证明所有事务可串行化。

[返回缩略图](#browse-flow)

## 从草稿到可审阅的图组

1. 写出唯一主问题，选一条数据、消息或状态贯穿全图。
2. 为每种框和箭头写一句图例；总览与局部图复用名称。
3. 若第二张图换了对象、场景或版本，显式标明；不要假造连续执行。
4. 机制图解释“如何”，实验图再检验“是否有效”：继续到[实验轨](experimental-figures.md)。

更多练习：[两张机制图怎么对照读](reading-mechanism-pairs.md)、[跨图追踪同一数据](tracing-data-across-figures.md)、[选图指南](figure-selection.md)、[风格约定](style-and-conventions.md)、[练习与答案](exercises.md)。

<a id="fault-channels"></a>
## 16. 跨层往返：功能完成与目标计时分开表达

[![Virtuoso F4：功能与指令流的跨层边界](../gallery/assets/asplos-2025-virtuoso-F4-1c9aadaf5c76870f.png)](../gallery/papers/asplos-2025-virtuoso.md#f4)

*固定样本既有原图 · arXiv:2403.04635v2，物理 p6 · CC0 1.0 · [完整署名与裁切说明](../gallery/papers/asplos-2025-virtuoso.md#f4) · [原文页](https://arxiv.org/pdf/2403.04635v2#page=6)*

借鉴 F4 的两个命名通道：功能通道传递缺页与恢复页表遍历，指令流通道把内核指令送入 Core Model；这是模拟软件与模型的接口，不是目标机器的物理互连。

[![Virtuoso F5：功能与指令流的跨层边界](../gallery/assets/asplos-2025-virtuoso-F5-e9cfc1306307cdbe.png)](../gallery/papers/asplos-2025-virtuoso.md#f5)

*固定样本既有原图 · arXiv:2403.04635v2，物理 p8 · CC0 1.0 · [完整署名与裁切说明](../gallery/papers/asplos-2025-virtuoso.md#f5) · [原文页](https://arxiv.org/pdf/2403.04635v2#page=8)*

F5 保留 A/B 通道并展开一次缺页：A 请求处理并恢复遍历，B 注入 handler 指令以体现目标核心执行代价；编号用于追踪事件，不是耗时刻度，也不单凭此图证明模型精度。

[![Virtuoso F6：用条件分支区分页表检查与分配路径](../gallery/assets/asplos-2025-virtuoso-F6-c0e41ecf7916d5fd.png)](../gallery/papers/asplos-2025-virtuoso.md#f6)

*固定样本既有原图 · arXiv:2403.04635v2，物理 p8 · CC0 1.0 · [完整署名与裁切说明](../gallery/papers/asplos-2025-virtuoso.md#f6) · [原文页](https://arxiv.org/pdf/2403.04635v2#page=8)*

画条件选择时，可借 F6 把页表层级检查、分配操作与 Yes／No 分支分开标注，再用 F4/F5 交代跨模型通道。图中不同页大小与分配路径不是每次缺页必经的统一步骤；箭头及编号不能读出真实故障耗时或分支发生概率。

[返回缩略入口](#browse-simulation) · [整篇证据与计时层次](reading-virtuoso-figures.md)

<a id="virtuoso-trace-adapter"></a>
### 接入现有工具：画出适配过程与原有输入

[![Virtuoso F7：MimicOS、Intel Pin Tool、ChampSim Trace Format 与 ChampSim 两类模型](../gallery/assets/asplos-2025-virtuoso-F7-da857582ba2ba15d.png)](../gallery/papers/asplos-2025-virtuoso.md#f7)

*固定样本既有原图 · Konstantinos Kanellopoulos 等 · arXiv:2403.04635v2，22 页作者稿，物理 p9；不声明与出版社 PDF 字节一致 · CC0 1.0 · [完整署名、来源与裁切记录](../gallery/papers/asplos-2025-virtuoso.md#f7) · [原文页](https://arxiv.org/pdf/2403.04635v2#page=9)*

左框将 MimicOS → Intel Pin Tool → 标有 ChampSim Trace Format 的指令记录串起，红色 B 线明确标 Inject MimicOS instructions from trace，进入右框 Core Model；已有 App Trace 从另一入口接入。同图的 A 线则连接 MMU model 与 Virtuoso，保留 Handle page fault／Restart PTW 标签。画集成方案时，应留下原工具的输入，再标新增数据从哪里产生、以什么格式、接到哪个模型，避免只画一个含糊的“插件”。

与[F4／F5 的通道抽象](#fault-channels)对读时，本图补的是轨迹生成和接入，不是新硬件数据通路。图内 Load／Store 示例、EOF 和编号不能给出完整指令数、执行周期或宿主耗时，也不能证明与真实操作系统行为完全一致；本卡不补写未画出的接口实现或编号步骤。

[返回仿真工作流缩略图](#browse-simulation)

<a id="allocator-lifecycle"></a>
## 17. 生命周期：把触发操作与分支条件写在边上

[![Cxlalloc F4：小对象堆 slab 的管理状态与分配、释放条件](../gallery/assets/asplos-2026-cxlalloc-F4-65ce4d6ec2841890.png)](../gallery/papers/asplos-2026-cxlalloc.md#f4)

*固定样本既有原图 · 冻结的 ASPLOS 2026 作者排版稿，物理 p5 · CC BY 4.0 · [署名、精确源哈希与裁切说明](../gallery/papers/asplos-2026-cxlalloc.md#f4) · [原文页](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=5)。不声明与出版社文件字节相同。*

**借鉴画法：** 绿色／红色分别表示有／无拥有者，虚线框表示不在任何空闲链表；满的 Detached 仍有拥有者。从 TL sized 出发，两个标有 `alloc, full` 的分支还用 `remote=#block` 与 `remote≠#block` 区分去向；把操作与条件并写在边上，让读者能判断为什么进入 Detached 或 Disowned，再沿 `local free, non-full` 找返回路径。

**读图边界：** 这是小对象堆中一个 slab（含多个可分配块）的管理生命周期，不是每个对象的完整执行轨迹、物理内存拓扑或实测时延；边长、颜色和布局都不能用来比较性能。与[协议消息泳道](#protocol)对照时，先区分状态转换条件和参与者之间的消息顺序。

[返回缩略图](#browse-state)

<a id="allocator-layout-labels"></a>
### 同一组编号跨区域出现：布局先于状态

[![Cxlalloc F2：HWcc Memory、SWcc Memory 与 App Memory 中的描述符和数据分区](../gallery/assets/asplos-2026-cxlalloc-F2-54aca3dc2225a853.png)](../gallery/papers/asplos-2026-cxlalloc.md#f2)

*固定样本既有原图 · Newton Ni、Yan Sun、Zhiting Zhu、Emmett Witchel · 冻结的 ASPLOS 2026 作者排版稿，物理 p4；不声明与出版社文件字节相同 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/asplos-2026-cxlalloc.md#f2) · [原文页](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=4)*

图内三层分别标为 HWcc Memory、SWcc Memory、App Memory。上两层的 Small／Large 区用括号区分 Global 或 Local 与 Desc；S0–S4、L0–L3 在描述符区及下方数据区重复出现，Huge 区也可追踪 H0–H2。下层再以 Small Data／Large Data／Huge Data 括号标明分组，SWcc 的 Local 区另有 Ta、Tb。

需要同时交代“记录放在哪里”和“记录对应哪类数据”时，可借这种分层框、范围括号和重复编号，让读者跨区定位；再用[同文 F4](#allocator-lifecycle)另画管理状态及转换条件。F2 没有时间轴或访问箭头，横向排列不是请求顺序，重复编号也不独自证明指针编码、对象搬移或数据复制；图中块宽、灰区和间距不能直接量出真实地址、容量或性能。本卡只解释图内可见组织，不补写 Ta／Tb 或一致性机制的图外定义。

[返回状态与表示缩略图](#browse-state)

<a id="target-vs-scheduling"></a>
## 18. 目标时序与宿主调度：同叫线程，别共用时间轴

[![OmniSim F2：目标 FIFO 时序与宿主线程调度](../gallery/assets/micro-2025-omnisim-F2-c44d751e21643ef7.png)](../gallery/papers/micro-2025-omnisim.md#f2)

*固定样本既有原图 · arXiv:2508.19299v1，物理 p2 · CC BY 4.0 · [署名、源哈希与裁切说明](../gallery/papers/micro-2025-omnisim.md#f2) · [原文页](https://arxiv.org/pdf/2508.19299v1#page=2)*

**借鉴标注：** F2 把 Real HW behavior 与 C simulation 分区，突出 FIFO 写入与轮询的位置；上方 toy timer 输出 `cycles=3`，下方两种宿主调度可产生 4 或 0，提醒读者软件执行先后不能代替目标硬件时序。这个输出是例子的功能结果，不是完整设计的总延迟，也不是宿主耗时。

[![OmniSim F7：功能线程暂停、查询与性能线程反馈](../gallery/assets/micro-2025-omnisim-F7-c8fbf52ba9a2f5f8.png)](../gallery/papers/micro-2025-omnisim.md#f7)

*固定样本既有原图 · arXiv:2508.19299v1，物理 p9 · CC BY 4.0 · [署名、源哈希与裁切说明](../gallery/papers/micro-2025-omnisim.md#f7) · [原文页](https://arxiv.org/pdf/2508.19299v1#page=9)*

**借鉴标注：** F7 用 Func Sim Threads／Perf Sim Thread 分区，再以 B／NB、暂停、查询 Q1/Q2 和恢复箭头说明接口协作；这是模拟器执行机制，不是芯片里的线程互连。它解释如何获取时序反馈，但不能当作 F2 同一输入的逐步回放，箭头长度也不代表实测延迟。

<a id="omnisim-requirement-matrix"></a>
### 分类表先交代条件，再读线程流程

[![OmniSim F3：设计类型与模拟要求的对应表](../gallery/assets/micro-2025-omnisim-F3-8bdba71f0ba8e7fe.png)](../gallery/papers/micro-2025-omnisim.md#f3)

*固定样本既有原图 · Rishov Sarkar、Cong Hao · arXiv:2508.19299v1，MICRO 2025 会议排版作者稿，物理 p4 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/micro-2025-omnisim.md#f3) · [同版原文页](https://arxiv.org/pdf/2508.19299v1#page=4)*

要说明工具适用范围，可像 F3 一样将 Module Dependency、Dataflow Type、Program Behaviors 与 Func Sim／Perf Sim 要求分列。Type B/C 都允许循环依赖和非阻塞数据流，但程序行为一栏分别写“单一、与 NB 无关”和“多个、取决于 NB”，对应功能模拟要求也不同。不能仅凭同样出现 Non-blocking 就合并两类；下方同色标记将特征与并发／周期依赖的解释对应起来。

这里的 L1–L3 位于模拟要求列，不是缓存层级、实测速度或准确率排名。与上方 F2/F7 的时序和线程协作对读时，先用分类表核对条件，再看协作方式；不能从表中 Supported by 一栏推出任何负载的加速比。具体代码例子另见[同页 F4](../gallery/papers/micro-2025-omnisim.md#f4)，图中的分类条件也不能推广成所有 HLS 工具的统一标准。

[返回缩略入口](#browse-simulation) · [OmniSim 八图专题：功能输出、目标周期与宿主时间](reading-omnisim-figures.md)


<a id="vector-register-mapping"></a>
## 19. 逻辑状态到寄存器：同名数据跨越存储边界

[![VLA Quantum F4：内存中交错的实部和虚部分别进入向量寄存器 v0 与 v1](../gallery/assets/ipdps2026-vla-quantum-F4-43f0b9e0fd3d6e69.png)](../gallery/papers/ipdps2026-vla-quantum.md#f4)

*固定样本既有原图 · arXiv:2602.09604v3，物理 p4 · CC BY 4.0 · [完整署名、版本与裁切说明](../gallery/papers/ipdps2026-vla-quantum.md#f4) · [原文页](https://arxiv.org/pdf/2602.09604v3#page=4)。*

**借鉴画法：** 把 `state vector in [mem]` 与 `v0`／`v1` 分区，跨区重复 `s[i].re`／`s[i].im` 等下标标签，让箭头说明同一个数据项如何从交错内存布局进入实、虚部分离的寄存器；`threadID` 标记起始地址的归属，而不是另一条硬件连线。

**读图边界：** 状态向量表示被模拟的量子状态，内存与向量寄存器属于执行模拟器的 ARM 宿主；方格不是量子处理器，箭头也不是物理互连拓扑或测得的传输时间。代码对应另看 [F3](../gallery/papers/ipdps2026-vla-quantum.md#f3)；[F5](../gallery/papers/ipdps2026-vla-quantum.md#f5)是另一布局方案，不能接成同一次加载的下一步。

[返回缩略图](#browse-flow) · [沿同名数据跨图追踪](tracing-data-across-figures.md)


<a id="vector-predicate-example"></a>
### 从条件语句到逐位置示例：保留谓词这一行

[![VLA Quantum F1：condi 大于零的条件与四列谓词、加载和乘二结果](../gallery/assets/ipdps2026-vla-quantum-F1-233c6d5be3f5b3e9.png)](../gallery/papers/ipdps2026-vla-quantum.md#f1)

*固定样本既有原图 · Ruimin Shi、Gabin Schieffer、Pei-Hung Lin、Maya Gokhale、Andreas Herten、Ivy Peng · arXiv:2602.09604v3，2026-03-12，14 页作者稿，物理 p3；不称出版社正式版 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/ipdps2026-vla-quantum.md#f1) · [同版原图页](https://arxiv.org/pdf/2602.09604v3#page=3)*

上方代码只在 `condi[i] > 0` 时赋值 `a[i] = b[i] * 2`。下方四列以 `1、−2、−4、3` 为输入，经过 `cmpgt condi,0` 对齐到 `p0` 的 `T、F、F、T`；再分别列出 `load b[i]` 与乘二的中间结果。左右两列保留 `b[0]`、`b[3]`，中间两列用斜纹与 0 表示示例中的中间值。

**画法：** 解释条件如何作用于一组数据时，将同一位置竖直对齐，分别写输入、判断结果和运算结果，比只画一条“向量化”箭头更便于逐列核对。[F4 的存储布局](#vector-register-mapping)回答数据放在哪里，本图回答示例条件选中哪些位置；不是量子门线路或硬件周期图。

**读图边界：** 图没有单独画出向 `a` 写回的步骤。不能把中间列的 0 当成 `a[1]`、`a[2]` 被写零，也不能由四列推断实际固定向量长度、吞吐或所有指令的未激活位置语义。本卡只解释图示代码与四列数据，不扩展未显示的指令规则。

[返回数据映射缩略图](#browse-flow)

<a id="success-and-fallback"></a>
## 20. 直接返回与失败后补救：把分支条件留在图上

[![Cxlalloc F6：mCAS 成功或失败返回，以及两线程竞争的消息顺序](../gallery/assets/asplos-2026-cxlalloc-F6-ca77477ec8b188c2.png)](../gallery/papers/asplos-2026-cxlalloc.md#f6)

*固定样本既有原图 · ASPLOS 2026 作者稿，物理 p9 · CC BY 4.0 · [署名、精确来源与裁切说明](../gallery/papers/asplos-2026-cxlalloc.md#f6)*

**先看两图：返回失败，就等于画出了回退路径吗？** Cxlalloc F6(a) 将匹配／不匹配连接到 Y／N 返回，(b) 在 CPU、NMP、Mem 三条线上画出 T1-Y 与 T2-N；图中没有 T2 失败后的重试或退出路径。下方 BP-SF F4 则从第一次 `success?` 的 N 明确连到修改校验子和并行尝试，再经 `any success?` 返回或 Fail。需要解释“失败之后做什么”时，应把后续分支画出来，不能只标一个 N；F6 的事件排布也没有给出硬件周期或实测耗时。这里比较画法，不将两篇视作同一种协议。

[![BP-SF F4：两次成功判定区分初始 BP 与失败后的并行校验子翻转尝试](../gallery/assets/arxiv-2507.00254v3-bpsf-F4-919d277f6fa24f4c.png)](../gallery/papers/hpca-2026-bpsf.md#f4)

*固定样本既有原图 · arXiv:2507.00254v3，物理 p5 · CC BY 4.0 · [署名、精确版本与裁切说明](../gallery/papers/hpca-2026-bpsf.md#f4) · [原文页](https://arxiv.org/pdf/2507.00254v3#page=5) · [§IV／Algorithm 1](https://arxiv.org/html/2507.00254v3#S4)。不将此版图号冒充其他版本。*

**借鉴画法：** 用 `success?` 的 Y/N 将初始 BP 的直接返回与失败后的修改校验子分开，再用 `parallel` 框和 `any success?` 标出这一批补救尝试的边界，分别通向还原输出或 Fail。

**不能证明：** 这是简化算法流程，不是硬件时序或实测快慢路径，不能从箭头长度推出耗时、从并行框推出实际处理器数量，也不表示失败后必然恢复成功。

[返回缩略图](#browse-state)


<a id="logical-tree-to-arrays"></a>
## 21. 逻辑树到数组：同一对象，不同存储表示

[![RTeAAL Sim F13：五级 OIM 纤维树与坐标和载荷数组，红虚线框标出优化后保留项](../gallery/assets/asplos-2026-rteaal-F13-b7a160010e40204d.png)](../gallery/papers/asplos-2026-rteaal.md#f13)

*固定样本既有原图 · arXiv:2601.18140v1 扩展版，物理 p8 · CC BY 4.0 · [署名、版本与裁切说明](../gallery/papers/asplos-2026-rteaal.md#f13) · [原文页](https://arxiv.org/pdf/2601.18140v1#page=8) · [§5.1](https://arxiv.org/html/2601.18140v1#S5.SS1)。不混用出版社图号。*

**借鉴画法：** 把同一 OIM 的逻辑纤维树与具体数组并列，保留 I/S/N/O/R 的层次标签和 coordinate／payload 列名，让读者从 S 层的 1、2、5 找到 `[1, 2, 5]`，再用红虚线框标出优化后仍需存储的数组。

**读图边界：** 右侧展示未优化表示的全部数组，红框才是此例优化后保留项；树边不是硬件互连或实际指针，I/O 的显式坐标及部分载荷可由结构隐含，省去数组不等于删掉逻辑运算，也不能由本图推断缓存命中或运行加速。

[返回缩略图](#browse-state) · [F12：三栏格式声明对读](#rteaal-format-diff)


<a id="rteaal-input-output"></a>
### 配置、表示与产物：给工作流的两端明确类型

[![RTeAAL F14：FIRRTL 与 Kernel Configuration 输入，OIM JSON 与 Kernel Executable 输出](../gallery/assets/asplos-2026-rteaal-F14-a8f10e595aae7b9a.png)](../gallery/papers/asplos-2026-rteaal.md#f14)

*固定样本既有原图 · Yan Zhu、Boru Chen、Christopher W. Fletcher、Nandeeka Nayak · 精确 arXiv:2601.18140v1 扩展版，20 页作者稿，物理 p10；不是出版社 PDF · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/asplos-2026-rteaal.md#f14) · [原文页](https://arxiv.org/pdf/2601.18140v1#page=10)*

上方两组虚线框分别是 Digital Circuit（FIRRTL）与 Kernel Configuration（Loop Order、Format、Unrolled Ranks）。左侧 OIM Generation 容器内列出构建、优化、分层和坐标分配；向下输出 OIM Tensor in JSON，另以标为 OIM 的粗箭头接入右侧 C++ Kernel Generation。右侧接收配置侧的输入，再经 Clang++ 指向 Kernel Executable。

当工具既生成数据表示又生成执行程序时，可用两种具名出口避免把它们画成同一个“结果”；配置与被处理的电路也分别标清。连读[同文 F12 的格式声明](#rteaal-format-diff)与[F13 的树／数组表示](#logical-tree-to-arrays)，能定位这些局部图所属的工作流。图中上下排列没有编译耗时，粗 OIM 箭头不表示硬件带宽；也不能据此认定每个配置字段都影响所有阶段、两份产物可以独立执行，或仿真性能与正确性已获验证。

[返回状态与表示缩略图](#browse-state)

<a id="rteaal-format-diff"></a>
### 先比较声明，再看具体表示

[![RTeAAL Sim F12：Unoptimized Format、Optimized Format 与 S-N Swizzled Format 的三栏声明](../gallery/assets/asplos-2026-rteaal-F12-c0fd6bb210c09483.png)](../gallery/papers/asplos-2026-rteaal.md#f12)

*固定样本既有原图 · Yan Zhu、Boru Chen、Christopher W. Fletcher、Nandeeka Nayak · arXiv:2601.18140v1，20 页扩展作者稿，物理 p8；不是出版社 PDF · CC BY 4.0 · [完整署名、版本与裁切记录](../gallery/papers/asplos-2026-rteaal.md#f12) · [原文页](https://arxiv.org/pdf/2601.18140v1#page=8)*

(a)→(b) 的 `rank-order` 都是 `[I, S, N, O, R]`，S／N／O／R 的 `pbits` 则由 `non-zero` 变为 `0`；(c) 将顺序列成 `[I, N, S, O, R]`，N 的 `format`、`cbits`、`pbits` 也与 (b) 不同。对比声明时保留同名字段，分别突出取值变化和层次换序，比把一切压成“优化后”更便于逐项核查。

接着看[上方 F13](#logical-tree-to-arrays)的树与数组，区分格式声明和实例表示。三栏不是三个硬件阶段，`0`／`non-zero` 不是耗时或已量出的存储字节；仅凭这些字段不能断言任意输入的空间节省、访问顺序或加速比。本卡不扩写 U／C 及各字段的图外定义。

[返回表示缩略图](#browse-state)

<a id="create-commit-boundary"></a>
## 22. 写入到提交：用编号连接状态与指针变化

[![HMFS F4：同一字节网格中的文件／目录字段与索引键](../gallery/assets/socc-2025-hmfs-F4-4bf70ec29ee8fd84.png)](../gallery/papers/socc-2025-hmfs.md#f4)

*既有原图 · 同版物理 p5，§3.2–3.3 · CC BY 4.0 · [署名、来源及正文页](../gallery/papers/socc-2025-hmfs.md#f4)*

先用 F4 的字节偏移和红／蓝字段名解释“存在哪里”，再在 F5 沿同名 `mtime`／子指针追踪“怎样更新”。相邻字段不表示先后执行；持久化与原子更新条件须查 §3.3，不能由字节排列或流程示意单独证明崩溃一致性或性能。[F6 枚举路径](#directory-listing-timeline)是另一操作，不是创建的下一阶段。

[![HMFS F5：创建 F2 的三个元数据更新步骤及提交前后引用关系](../gallery/assets/socc-2025-hmfs-F5-75b2e6c621de6087.png)](../gallery/papers/socc-2025-hmfs.md#f5)

*样本外既有原图 · 14 页 SoCC 2025 作者固定 Git 稿，物理 p6 · CC BY 4.0 · [署名、精确来源、裁切及原文页](../gallery/papers/socc-2025-hmfs.md#f5)。*

**借鉴画法：** 保留同名字段与前后引用，用①插入 `StatusCreating` 元数据、②更新父目录 `child` 指针和 `mtime`（正文的 Commit Point）、③改为 `StatusNormal` 串起操作顺序，让提交点落在具体更新上。

**读图边界：** 线是元数据引用，编号不是实测时长；[F2(a) 的 InfiniFS／SingularFS create 基线](experimental-figures.md#hmfs-f2)只说明设计动机，不是 F5 的性能验证，F6 的目录枚举也不是这里的 create 操作。

[返回缩略图](#browse-state)

<a id="parameter-sharing"></a>
## 24. 参数共享：结构减少了哪一维自由度？

[![ReDON F5：组内像素共享与多个调制层共享，保留两面板和参数表达式](../gallery/assets/todaes-2026-redon-F5-0355ff0c7c3ab802.png)](../gallery/papers/todaes-2026-redon.md#f5)

*复用已发布原图 · 18 页 ACM TODAES 作者稿，物理 p8 · CC BY 4.0 · [署名与精确来源](../gallery/papers/todaes-2026-redon.md#f5)*

**可借鉴：** (a) 保留像素平面，改变组边界；(b) 保留层序列，把多个控制函数改为共享控制。各自把参数表达式放在对应结构下，读者能看出减少的是空间组内还是层间的独立系数，而不必用颜色猜共享对象。

**到实验核查：** [同文 F11](experimental-figures.md#redon-f11)在固定层设置后改变共享粒度，查看成本代理量与准确率；[F9](experimental-figures.md#redon-f9)则改变层配置，不能当成 F5 两种共享方式的直接消融。结构公式不是存储字节、实测能耗或精度保证，图中的光路也不是测量时间轴。

[返回缩略图](#browse-flow)

<a id="nic-boundaries"></a>
## 25. 网络接口：先定位边界，再追收发方向

[![NetSparse F4：主机接口、网卡内存、NoC 与网络收发模块](../gallery/assets/micro-2025-netsparse-F4-1fc3e7b46551bd57.png)](../gallery/papers/micro-2025-netsparse.md#f4)

*固定样本既有原图 · MICRO 2025 作者 17 页会议排版稿，物理 p5 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/micro-2025-netsparse.md#f4) · [原文页](https://gergerog.github.io/files/micro25-3.pdf#page=5)*

**先看哪条路：** 从 Host、PCIe 到 NoC 找主机边界，再沿 Q Control → Concat → Packet Buffer／Flow Control／Traffic Manager 找出站方向；入站从后者指向 Deconcat。Tx Q／Rx Q、RIG Unit 与 NIC DRAM 单独标出，让队列、处理单元和存储不会混成同一个“网卡”盒子。

**可借鉴与边界：** 用同一张结构图保留主机侧、片内连接和网络侧三种位置，并给相反方向的操作各自命名；适合解释新增处理模块接在什么路径上。这里的连线不是按比例的延迟，也不显示每次请求的全部事件顺序或整个集群拓扑；不能由模块数推断吞吐。

**下一张看事件：** [同文 F3：一次属性请求跨 Host、SNIC 与交换机的过程](../gallery/papers/micro-2025-netsparse.md#f3)（同版物理 p5）。F4 先交代模块接在哪里，F3 再用编号追踪过滤、缓存命中／未命中与响应回写；画网络接口论文时，可用这对图分开回答“接在哪”和“请求怎样走”，但编号不是耗时刻度，正文还说明有图中未画出的请求合并检查。

<a id="netsparse-entry-transfer"></a>
### 从数据位置到通信关系：保留条目与端点的身份

[![NetSparse F1：稀疏矩阵、输入输出属性数组与有用的节点间传输](../gallery/assets/micro-2025-netsparse-F1-d360ed1ed7f49ff9.png)](../gallery/papers/micro-2025-netsparse.md#f1)

*固定样本既有原图 · Gerasimos Gerogiannis 等 · 留存的 17 页 MICRO 2025 作者会议排版稿，物理 p2 · CC BY 4.0 · [完整署名、版本与裁切记录](../gallery/papers/micro-2025-netsparse.md#f1) · [原文页](https://gergerog.github.io/files/micro25-3.pdf#page=2)*

**先看图：** `d` 与 `e` 是两个矩阵条目，右侧是否画了两条传输？`c` 与 `f` 都对应 P6，右侧是否只有一条传输？

<details><summary>展开答案：条目数量、属性身份与目的节点分开读</summary>

右侧标题限定为 Inter-node (useful) transfers：`d,e` 共列在一行，画 P3 从 N1 到 N2；`c` 的 P6 从 N3 到 N1，`f` 的 P6 则从 N3 到 N2。左侧保留矩阵坐标、N0–N3 分组以及输入／输出数组，虚线以 `c` 为例连接输入位置与输出位置。因此，不能只数矩阵条目，或只按相同 P 编号合并右侧箭头。

**画法选择：** 数据布局与通信关系需要一起解释时，分别画矩阵和具名端点，用字母与属性编号交叉定位；保留多对一及同属性不同目的地的实例，比在系统大框之间画匿名箭头更具体。这里显示的是示例中的有用传输关系，不是完整网络报文轨迹；图未给包数、重试、带宽或调度时间，也不证明实际实现总能按此合并访问。

</details>

[同文 F4：网卡内部边界](#nic-boundaries) · [F6：包内字段与记录](#netsparse-packet-fields) · [返回数据流缩略图](#browse-flow)

<a id="netsparse-rig-ports"></a>
### 局部放大时保留三个方向的接口

[![NetSparse F5：RIG 单元微架构及接口](../gallery/assets/micro-2025-netsparse-F5-b1f5b94d3f5b8955.png)](../gallery/papers/micro-2025-netsparse.md#f5)

*固定样本既有原图 · MICRO 2025 作者 17 页会议排版稿，物理 p6 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/micro-2025-netsparse.md#f5) · [原文页](https://gergerog.github.io/files/micro25-3.pdf#page=6)*

F4 定位整张网卡，F5 才展开 RIG Unit：外框内分开 Logic Engine、Idx Buffer、Pending PR Table 和 Rx Property Buffer，外框外保留右侧 DMA／Host、左侧 L1／L2／SNIC DRAM，以及下方 Tx／Rx Queue。读图先沿 `Read PR` 向下到发送队列，再沿 `Resp PR` 从接收队列向上，不将请求和响应混成同一箭头。

可借鉴这种“局部内部结构＋边界外端点”的画法，让放大图仍能接回系统总览；Logic Engine 内列出的功能框不自动构成定时流水级。图没有时钟或延迟刻度，编号、虚线长度和缓冲框大小都不能用来推算周期、容量或吞吐。请求拼接后的等待与放行条件另看下方 F7。

[![NetSparse F7：请求拼接队列与到期时间队列的关联和放行条件](../gallery/assets/micro-2025-netsparse-F7-c03ba56f285289d9.png)](../gallery/papers/micro-2025-netsparse.md#f7)

*固定样本既有原图 · Gerasimos Gerogiannis 等 · 同一 MICRO 2025 作者 17 页会议排版稿，物理 p7 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/micro-2025-netsparse.md#f7) · [原文页](https://gergerog.github.io/files/micro25-3.pdf#page=7)*

**再把等待与放行条件画在出口：** F7 将 CQ 内的请求、公共头字段和 EQ index，与上方 EQ 的到期记录分开；新请求遇空 CQ 时登记 ET，出口注明“位于 EQ 队首且 Time > ET”或“CQ Full”才送往下一流水级。可借鉴这种“存在哪里＋何时放行”的画法来补足 F4 的模块连线；箭头不是周期轴，画出的槽数不应当作实际容量，也不能单凭此图判断等待时长、队列公平性或拥塞下的吞吐。

<a id="netsparse-packet-fields"></a>
### 包内字段与队列条件分开画

[![NetSparse F6：协议层、公共字段与重复 PR 记录](../gallery/assets/micro-2025-netsparse-F6-96942c06a22e11fa.png)](../gallery/papers/micro-2025-netsparse.md#f6)

*固定样本既有原图 · Gerasimos Gerogiannis 等 · 同一 17 页 MICRO 2025 作者会议排版稿，物理 p7 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/micro-2025-netsparse.md#f6) · [同版原文页](https://gergerog.github.io/files/micro25-3.pdf#page=7)*

F6 用 Upper Layers、Concatenation Layer、PR Layer 分开层次：Type／Dest／Len／#PRs 在公共部分，右侧两行重复 Src、Src tid、Idx、ID、Payload，并保留字段上方的字节宽度。需要解释“一个包里怎样容纳多条记录”时，可用这种公共部分＋重复记录的布局，再与上方 F7 的队列和放行条件分图表达。两行记录不是两个发送周期，字段左右排列也不是处理流水线；Payload 未标宽度，不能按框宽补算固定包长或有效载荷比例。这里只按原图可见字段读格式，不从格式推断等待时长、传输带宽或协议执行顺序。

<a id="netsparse-switch-paths"></a>
### 同一结构里分开追踪两条路径

[![NetSparse F8：Ingress、Middle、Egress 管线与两条分组路径](../gallery/assets/micro-2025-netsparse-F8-cd541d11f9825863.png)](../gallery/papers/micro-2025-netsparse.md#f8)

*固定样本既有原图 · Gerasimos Gerogiannis 等 · 同一 17 页 MICRO 2025 作者会议排版稿，物理 p8 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/micro-2025-netsparse.md#f8) · [同版原文页](https://gergerog.github.io/files/micro25-3.pdf#page=8)*

先按列认 Ingress Pipes（Input）、Middle Pipes（Caching）、Egress Pipes（Output），再沿箭头分别读：下方 Rsp Pkt 经 ① 进入下排缓存处理，② 连到出口；上方 Rd Pkt 经 ③ 进入上排处理，④ 连到另一出口。中间保留 De-Concat、PR、Prop Cache、Concat 与 Rsp Pkt，两个 XBAR 则标出跨管线路由边界。需要在一张图里解释不同入口怎样经过共同类型的处理结构时，可保留这样的列分组和逐路径编号，而不是把所有箭头排成一条流水线。

①–④ 不是每个包必经的四个连续阶段；图中也没有时钟或延迟刻度，不能由箭头间距读出处理耗时、端口带宽或物理布线。上方 F6 解释字段怎样组织，F7 解释队列何时放行，本图才定位分组在交换机内经过哪些结构；三种图的横向排列不可共用一个时间含义。

[返回硬件缩略图](#browse-structure)

<a id="netsparse-network-scale"></a>
### 从部件内部退到网络：分组与省略同时可见

[![NetSparse F11：Core Layer 与 ToR Switch 下节点组的仿真网络拓扑](../gallery/assets/micro-2025-netsparse-F11-0b43923fed66f223.png)](../gallery/papers/micro-2025-netsparse.md#f11)

*固定样本既有原图 · Gerasimos Gerogiannis 等 · 精确留存的 17 页 MICRO 2025 作者会议排版稿，物理 p10 · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/micro-2025-netsparse.md#f11) · [原文页](https://gergerog.github.io/files/micro25-3.pdf#page=10)*

图卡登记为仿真网络拓扑。上排标 Core Layer，下排灰色分组各含 ToR Switch 与节点；可见节点标签包括 N0／N15、N16／N31、N112／N127，中间保留省略号。画重复规模时，可像这样展示层间连接、组内关系和代表性编号，既让读者看到重复组织，又提醒哪些部分未展开。

连着看[同文 F4 的网卡边界](#nic-boundaries)与[F8 的交换机管线](#netsparse-switch-paths)，区分网络连接、部件内部结构和分组路径。不能把三块可见灰区当作完整网络，也不能把省略号读成断连；线条交叉不是额外交换节点，线长、框距不代表物理距离、跳转耗时或带宽。本图没有实验数据，本卡不补写未标出的链路参数、路由算法或通信负载。

[返回硬件资源缩略图](#browse-structure)

<a id="netsparse-segment-selection"></a>
### 字段、选择逻辑与存储段分层画

[![NetSparse F9：分段属性缓存结构](../gallery/assets/micro-2025-netsparse-F9-6ed90615dabc0ae4.png)](../gallery/papers/micro-2025-netsparse.md#f9)

*固定样本既有原图 · MICRO 2025 作者 17 页会议排版稿，物理 p9 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/micro-2025-netsparse.md#f9) · [原文页](https://gergerog.github.io/files/micro25-3.pdf#page=9)*

要解释可变粒度的存储组织，可借鉴 F9 的三层排列：顶层把 Property idx 拆成 Tag／Segment／Set bits，中层让 Segment bits 与 Mode 接入 Segment Selector，下层将 Enable 连到各段，再汇到 Property 输出。这样读者能分别找到字段、选择条件和被选择的数据，而不把位字段本身当作一个存储块。图中 16B–512B 标在 Mode 旁，不是延迟；箭头不给出访问周期、冲突策略或命中率。对照[同文 F5 的单元接口](#netsparse-rig-ports)，本图关注存储内部选择，不是另一次请求的事件顺序。

<a id="tensor-layout-contract"></a>
## 26. 编译表示：同一张量不等于同一流接口

[![StreamTensor F1：融合前后的连接与流式调度三个面板](../gallery/assets/micro-2025-streamtensor-F1-d25ec9d1420051dd.png)](../gallery/papers/micro-2025-streamtensor.md#f1)

*固定样本既有原图 · Hanchen Ye、Deming Chen · MICRO 2025 作者会议排版稿，物理 p1 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/micro-2025-streamtensor.md#f1) · [原文页](https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf#page=1)*

**先画连接变化，再画重叠：** F1(a)/(b) 保留 Kernel0–2 名称，让读者对照经 External Memory 的连接与融合后的 FIFO、Converter0；(c) 再按模块排开 Data 0/1/2，表达多批数据的调度重叠。适合用同名部件贯穿变换前后，而不是让读者猜两幅图的对应关系；(a)/(b) 的箭头不是时间轴，(c) 没有量化刻度，不能据此读出实测延迟或加速比。下面 F5 再解释流接口为何仍需布局匹配。

[![StreamTensor F5：三种 itensor 布局、相同与不同接口及布局转换器](../gallery/assets/micro-2025-streamtensor-F5-eaf9a6c1af1ded62.png)](../gallery/papers/micro-2025-streamtensor.md#f5)

*固定样本既有原图 · MICRO 2025 作者会议排版稿，物理 p4 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/micro-2025-streamtensor.md#f5) · [原文页](https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf#page=4)*

**何时先用这张图：** 论文要引入新的张量／流表示时，先固定底部的 `tensor<8x8xf32>`，再沿 (a)–(c) 的编号、箭头和 `iter_map` 比较布局。右侧保持生产者 S、消费者 T 不变：`itensor(b)` 对 `itensor(b)` 可直接匹配；对 `itensor(c)` 则插入 Layout Converter。让“逻辑数据相同”和“接口布局相同”成为两个可检查的问题。

**何时还需下一张：** [F6（物理 p7）](../gallery/papers/micro-2025-streamtensor.md#f6)才把分块、转为 dataflow、融合以及 pack/widen 放回编译流程；沿 Kernel 0/1 与张量类型继续追踪。F5 的数字与箭头不是硬件时钟、实测传输时长或吞吐保证，不能仅凭转换器方框估算面积与延迟。

<a id="streamtensor-generation-boundary"></a>
### 人工输入、自动产物与目标系统分开画

[![StreamTensor F3：人工与自动工作边界及编译产物](../gallery/assets/micro-2025-streamtensor-F3-868774976094d76c.png)](../gallery/papers/micro-2025-streamtensor.md#f3)

*固定样本既有原图 · Hanchen Ye、Deming Chen · 冻结的 MICRO 2025 作者会议排版稿，物理 p3，未断言与出版社文件字节一致 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/micro-2025-streamtensor.md#f3) · [同版原文页](https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf#page=3)*

要说明自动化边界，可借 F3 先给 Manual／Automated 线型图例：Application 到上方 Dataflow Kernels 的虚线是人工路径，进入绿色 StreamTensor 框的实线另表自动处理。Dataflow Compiler 向右分出 Dataflow Kernels、Layout Converters、DMAs and FIFOs、Dataflow Schedule 四类产物，再接 Hardware Compiler／Software Compiler 与各自输出；这些并列框不是应用运行的四个连续阶段，也不能把两条后端路径画成同一芯片内的通信线。

对照上方 F1 的目标连接与 F5 的接口布局，本图回答“怎样生成”，而不是“数据运行时怎样走”。保留人工路径能避免将整套工作流说成全自动；箭头没有编译时间、硬件时钟或性能刻度，也不证明每种目标都能使用同一硬件实现。

[返回数据流缩略图](#browse-flow)

<a id="streamtensor-nested-rewrite"></a>
### 编译变换：保留容器，再追踪局部操作

[![StreamTensor F7：数据流物化、折叠与向量化的四个完整面板](../gallery/assets/micro-2025-streamtensor-F7-a3a14de93f4bffb6.png)](../gallery/papers/micro-2025-streamtensor.md#f7)

*固定样本既有原图 · Hanchen Ye、Deming Chen · 冻结的 MICRO 2025 作者会议排版稿，物理 p8；不声明与出版社文件字节一致 · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/micro-2025-streamtensor.md#f7) · [原文页](https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf#page=8)*

(a)–(d) 都保留 host 外框；内部用虚线框嵌套 `dataflow.task` 与 `scf.for(s)`，操作框和张量类型另列。面板之间标出 Materialize DMA、Fold Iterative Tensor、Vectorize Iterative Tensor，红色引线跨面板连接局部位置；(b) 分开的 DMA 0 与 Kernel 0 在 (c) 标为 DMA 0 + Kernel 0，(d) 又显式出现 `vector.transfer_read` 等操作。

当变换涉及多个层级时，可以像这样保留外层容器、相同名称与局部引线，让读者辨认“哪里改变了”，而不是只画四个编译阶段大框。[F3 的工具总览](#streamtensor-generation-boundary)回答产物从哪里来，本图展示产物内部表示怎样变化；[F5 的接口布局](#tensor-layout-contract)则先解释转换对象。这里只读可见操作和对应关系：红线不是跨芯片数据传输，虚线框不是物理资源占地，四面板也不是同一请求的运行时间轴；图本身不证明变换正确性、资源节省或性能收益。

[返回软件表示缩略图](#browse-software)

<a id="streamtensor-token-model"></a>
### 从逐 token 示意到容量模型：保留跨面板对应

[![StreamTensor F8：token 位置、分段线性表示、不同速率条件及线性规划示例](../gallery/assets/micro-2025-streamtensor-F8-e2b6d518c231949b.png)](../gallery/papers/micro-2025-streamtensor.md#f8)

*固定样本既有原图 · Hanchen Ye、Deming Chen · 冻结的 MICRO 2025 作者会议排版稿，物理 p10；不声称与出版社文件字节一致 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/micro-2025-streamtensor.md#f8) · [原文页](https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf#page=10)*

(a) 在 Input／Inter／Output FIFO 与 Source／Target Kernel 行中放置编号 token，注明两个 Kernel 的 Pipeline II 与 Initial delay；红色引线把局部对应到 (b) 的 Tokens–Time 图，标题明确写 modeled with piecewise linear functions。(c)–(e) 分别标出源／目标吞吐关系及有无 starvation，并用括号标 delay、max_tokens；(f) 再将 Kernel0–2 的连接、delay 下标和约束放在一起。

解释一个容量模型时，可先用离散对象展示示例，再以同名 Source／Target 和相同编号连接抽象曲线，最后单独画约束适用的拓扑。这与[上方 F1／F5](#tensor-layout-contract)的连接和接口布局是不同层次：这里有 Time 轴，但图内已声明是模型示意，不能当作硬件采样轨迹或实测 FIFO 占用；(a) 的 Max tokens = 3 也不能推广为所有配置的容量。各条件面板不应拼成同一次运行，括号间距和连线斜率不能脱离图示假设推断真实时延、吞吐或资源节省；本卡不补写图外的优化求解规则。

[返回数据流缩略图](#browse-flow)

<a id="register-lifetime"></a>
## 27. 处理器机制动机：不用了与确认不用了分开画

[![ATR F3：三条指令及寄存器值的使用、空闲与确认空闲阶段](../gallery/assets/micro-2025-atr-F3-270df22dfb060390.png)](../gallery/papers/micro-2025-atr.md#f3)

*固定样本既有原图 · 14 页 MICRO 2025 作者会议稿，物理 p3 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/micro-2025-atr.md#f3) · [原文页](https://hlitz.github.io/papers/atr.pdf#page=3)*

**第一张机制图先回答什么：** 左侧 I1 定义 r1、I2 使用它、I3 再定义 r1；右侧将 Renamed、Consumed/Redefined、Precommitted、Committed 事件与上方 In-use、Unused、Verified-unused 区间对齐。适合先解释“值不再被使用”与“能够确认这一点”之间的区别，而不是立即堆出所有硬件表项。

**下一张才回答在哪里实现：** [F7（物理 p6）](../gallery/papers/micro-2025-atr.md#f7)用 Original Design／ATR Modification 图例，把 Consumer Count、Consumed Tracking 等放回寄存器文件、执行单元及相关结构。F3 是生命周期示意，没有周期刻度；区间长度不是实测延迟、寄存器节省比例或加速比，也不能把 Unused 起点直接当成任意实现都安全的释放点。

<a id="atr-hardware-modifications"></a>
### 将生命周期概念放回硬件结构

[![ATR F7：蓝色修改标记与寄存器字段放大](../gallery/assets/micro-2025-atr-F7-0cc41160a0a87ffa.png)](../gallery/papers/micro-2025-atr.md#f7)

*同一 14 页 MICRO 2025 作者会议稿，物理 p6 · Yinyuan Zhao、Surim Oh、Mingsheng Xu、Heiner Litz · CC BY 4.0 · [完整署名、来源与裁切说明](../gallery/papers/micro-2025-atr.md#f7) · [同版原文 p6](https://hlitz.github.io/papers/atr.pdf#page=6)*

要交代“原机器改了哪里”，可保留 Register File、Reorder Buffer、Issue Queue 与 Functional Units 的外框，再用 Original Design／ATR Modification 图例区分原结构和新增信息。底部放大把 3-bit Consumer Count 与 64/256-bit Value 并排，蓝色虚线定位 ATR Identify、Consumed Tracking；顶部另列 Renaming 到 Commit 的阶段。放大引线不是额外数据总线，阶段排列也不表示每段各耗一拍；本图没有给出面积、时延或寄存器释放正确性的证明。

先用[上方 F3](#register-lifetime)区分 In-use、Unused、Verified-unused，再到此图找相应硬件位置，不能从字段宽度或块面积推算实现开销。


<a id="atr-bulk-marking-pipeline"></a>

[![ATR F9：批量标记的局部两周期流水线](../gallery/assets/micro-2025-atr-F9-5675b3fae584c031.png)](../gallery/papers/micro-2025-atr.md#f9)

*固定样本既有原图 · Yinyuan Zhao、Surim Oh、Mingsheng Xu、Heiner Litz · 冻结的 14 页 MICRO 2025 作者会议排版稿，物理 p7 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/micro-2025-atr.md#f9) · [同版原文页](https://hlitz.github.io/papers/atr.pdf#page=7)*

F7 定位新增逻辑，F9 再展开批量标记：左侧 SRT 明列 arch_id／ptag，Per-way decoder 接入选择结构；中间的 ATR Cycle 1、ATR Cycle 2 由级间结构分开，右侧分别标 Bulk marking 与 SRT pipelined。需要交代某个局部逻辑怎样分级时，保留输入选择、级间边界与各输出名称，比只画“标记模块”更清楚。这里的 Cycle 标签是图中明确给出的；不能把 F7 的所有阶段也按同样方式计时，更不能由本图两个标签推出一条指令从发起到释放的完整延迟、工作频率或性能收益。图中的 SRT 字段与输出路径也不能移植为其他论文的同名机制。

[返回状态与事件缩略图](#browse-state)

## 28. 电路表示：同一节点何时从算子变为中间值？

<a id="trace-input-roles"></a>

[![TRACE F1：同一个 MUX，比较消息聚合与带位置的输入表示](../gallery/assets/dac-2026-trace-F1-d9b0de97a8a317d7.png)](../gallery/papers/dac-2026-trace.md#f1)

*固定样本既有原图 · Ziyang Zheng、Jiaying Zhu、Jingyi Zhou、Qiang Xu · arXiv:2509.21886v3，2026-06-16，8 页作者预印本，物理 p1；不是已确认的 DAC 正式版 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/dac-2026-trace.md#f1) · [同版原文页](https://arxiv.org/pdf/2509.21886v3#page=1)*

上排重复同名 S／A／B 与 MUX，每次突出一条输入边，将三个消息送入标着 Sum、Mean、Max 的 Naïve Aggr.；这是分解消息的画法，不是三段硬件流水。下排仍用这组符号，把橙色 Operator 与蓝色 Input Variable 分开，再加 Positional Encoding 送入 Transformer Encoder。解释“为什么要换表示”时，用同一最小例子、明确角色标签和前后对照，读者才知道改了什么；随后 F2/F3 再展开节点角色与图／序列处理。图中勾叉陈述的是作者的设计动机，不能据此断言模型已学会完整电路功能或精度更高，也不要把编码箭头当成芯片物理连接。

<a id="circuit-node-roles"></a>

[![电路表示：同一节点何时从算子变为中间值？](../gallery/assets/dac-2026-trace-F2-e2992a6a6cc7635d.png)](../gallery/papers/dac-2026-trace.md#f2)

*固定样本既有原图 · 8 页 arXiv:2509.21886v3 作者预印本，物理 p2 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/dac-2026-trace.md#f2) · [原文页](https://arxiv.org/pdf/2509.21886v3#page=2)*

介绍电路图表示时，保留节点编号、用颜色区分输入／算子／中间变量：Step 1 的节点 1、2 执行运算，Step 2 把结果交给后续算子，边表示数据依赖；这两步不是两个实测时钟周期，也不能把预印本的会议占位信息当正式出版证明。

<a id="trace-graph-sequence"></a>
### 同一计算的两种表示，按层对齐

[![TRACE F3：图表示、序列表示与函数差异学习的完整对照](../gallery/assets/dac-2026-trace-F3-7d4e6e8d53241921.png)](../gallery/papers/dac-2026-trace.md#f3)

*固定样本既有原图 · 8 页 arXiv:2509.21886v3 作者预印本，物理 p3；不是据占位会议名认定的正式刊版 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/dac-2026-trace.md#f3) · [同版原文页](https://arxiv.org/pdf/2509.21886v3#page=3)*

**画法：** 用相同 MUX／AND／OR 和变量名将 Graph View、Operator／Variables 与 Sequence View 按层排齐，保留算子变为中间值时的颜色变化；箭头表示表示转换及模型处理，不是物理连线或固定时钟间隔。

**再看表示怎样进入模型：** F3 左侧把 Graph View 与前缀 Sequence View 对齐：MUX、AND 的输出成为下一层 OR 的输入；右侧用共享的 x₂ 与独立的 x₂′ 对照，说明局部独立性近似会忽略重汇合依赖，Function Shift Learning 学习的是全局与局部函数之差。F2 讲节点在计算中的角色，F3 才讲模型如何编码并补偿这种依赖；它不是新增硬件数据通路，也不单凭示意图证明预测准确或电路功能正确。

[返回缩略图](#browse-flow)

<a id="capability-pipeline"></a>
## 29. 内存保护：检查放进哪一级数据通路？

[![内存保护：检查放进哪一级数据通路？](../gallery/assets/asplos-2026-naylor-F8-abbb5d79fa7137c6.png)](../gallery/papers/asplos-2026-naylor.md#f8)

*固定样本既有原图 · 17 页 ASPLOS 2026 作者会议稿，物理 p9 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/asplos-2026-naylor.md#f8) · [原文页](https://www.cl.cam.ac.uk/~tmj32/papers/docs/naylor26-asplos.pdf#page=9)*

解释能力检查如何加入现有流水线时，沿 Operand Fetch → Execute / Suspend → Writeback 追踪地址加法到 setAddr、isAccessInBounds 的连线，并用独立 SFU 请求／响应口区分共享功能与每 lane 数据通路；这是流水级和位宽标注，不是整颗 GPU 拓扑或实测检查开销。

[返回缩略图](#browse-flow)

<a id="cheri-host-device-system"></a>
### 从局部检查返回系统：两条路径，不抹平中间部件

[![CHERI-SIMT F9：SM、Host CPU、Tag Controller 和 DDR4 Controller 的完整系统图](../gallery/assets/asplos-2026-naylor-F9-46a7f0f8348461b5.png)](../gallery/papers/asplos-2026-naylor.md#f9)

*固定样本既有原图 · Matthew Naylor 等 · 冻结的 ASPLOS 2026 作者会议排版稿，物理 p9；不声明与出版社 PDF 字节一致 · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/asplos-2026-naylor.md#f9) · [原文页](https://www.cl.cam.ac.uk/~tmj32/papers/docs/naylor26-asplos.pdf#page=9)*

上框是 SIMTight SM，明确标 32 Lane、64 Warp SIMT Pipeline 和 Mailbox；下框是 Host CPU，含 UART、TCIM、CPU Pipeline、L1 Cache。两路接到共同 Tag Controller 再到 DDR4 Controller，CPU 一路经过 L1；Mailbox 另有连接通向下框。交代系统边界时保留这类路径差异，比只画“CPU 与 GPU 共享内存”更能定位部件。

[上方 F8](#capability-pipeline)回答局部能力检查如何接入流水线，本图回答系统部件如何相连。图中的 Host CPU 属于所画系统，不能只因 Host 一词就认作仿真软件的宿主；32／512 连接标记、32 Lane 和 64 Warp 也不是已测吞吐或执行时间。本图没有给出完整通信协议、物理版图或安全性证明，本卡不补写 Mailbox 的图外传输语义。

[返回硬件资源缩略图](#browse-structure)

<a id="store-flush-semantics"></a>
## 30. 并发语义：箭头终点保证写到了哪里？

[![并发语义：箭头终点保证写到了哪里？](../gallery/assets/asplos-2026-cxlmodel-F1-e11614782937136f.png)](../gallery/papers/asplos-2026-cxlmodel.md#f1)

*固定样本既有原图 · 18 页 ASPLOS 2026 作者会议稿，物理 p5 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/asplos-2026-cxlmodel.md#f1) · [原文页](https://www.cs.tau.ac.il/~orilahav/papers/asplos26.pdf#page=5)*

定义存储／刷新原语时，先固定两侧缓存与内存的位置，再用实线、双线和点线分别表示 store、flush 与非确定传播，箭头终点表示该操作或传播步骤保证到达的位置；编号是不同原语示例，均由左节点发出，不是必须依次执行的七步协议，也不描述完整一致性协议。

先自行判断：对照 [F3 的 (4)/(5)](../gallery/papers/asplos-2026-cxlmodel.md#f3)，机器 1 写入属于机器 2 的位置后，LFlush 与 RFlush 分别保证到哪里？机器 2 崩溃后，哪一个例子允许读回旧值 0？

<details>
<summary>展开答案：刷新终点与允许结果</summary>

F1 的远程位置示例中，LFlush 保证传播至所属机器的缓存，RFlush 则保证到其内存。F3 (4) 使用 LFlush，旧值 0 是允许结果（✓）；(5) 使用 RFlush，旧值 0 不允许（✗）。依据同版 [§3.4，物理 p7–8](https://www.cs.tau.ac.il/~orilahav/papers/asplos26.pdf#page=7)，这里假定内存非易失：(4) 的更新可能尚未到远端持久内存，(5) 则要求进一步传播。✓ 表示允许，不是必然发生或发生概率；排列是事件次序，不是实测时延，也不是漏洞复现步骤。

</details>

[返回缩略图](#browse-state)

<a id="cxl-topology-contrast"></a>
### 先比连接组织，再读操作语义

[![CXL0 F4：主机设备配对与内存池组织对比](../gallery/assets/asplos-2026-cxlmodel-F4-91b77ebbe8e73c88.png)](../gallery/papers/asplos-2026-cxlmodel.md#f4)

*固定样本既有原图 · ASPLOS 2026 精确冻结作者会议排版稿，物理 p9 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/asplos-2026-cxlmodel.md#f4) · [原文页](https://www.cs.tau.ac.il/~orilahav/papers/asplos26.pdf#page=9)*

比较系统组织时，像 F4 一样保留 Host／Cache 的相同图形，让 (a) 的 Host—Device 配对与 (b) 的 Host₁…Hostₙ 内存池并排：前者分别写 CXL.mem、CXL.cache，后者在共享连接上标 CXL.mem，并用 OR 明示备选组织。适合先回答“哪些端点连在一起”，再转[上方 F1 的 store／flush 语义](#store-flush-semantics)回答操作保证；两张图不能互相替代。F4 不是物理版图或访问时序，不能由连线长度、缓存框大小推出带宽、延迟或持久化保证。

<a id="serving-plan-runtime"></a>
## 31. 推理系统：离线生成与运行时切换分开画

[![推理系统：离线生成与运行时切换分开画](../gallery/assets/dac-2026-sandwich-F5-bf41e80e4cbcb698.png)](../gallery/papers/dac-2026-sandwich.md#f5)

*固定样本既有原图 · 7 页 DAC 2026 作者会议稿，物理 p3 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/dac-2026-sandwich.md#f5) · [原文页](https://i.cs.hku.hk/~cwu/papers/jtzhao-dac26.pdf#page=3)*

解释服务系统怎样把硬件信息变成运行配置时，用 S1/S2/S3 边界隔开配置生成、张量程序生成和 Runtime，先追 TopoTree → Service Configuration，再看 prefill／decode 的 Hot Switch；S1/S2 在离线执行，箭头不是每次请求都重新搜索的时间线，图也不能给出切换代价。

[返回缩略图](#browse-software)

<a id="sandwich-stage-tradeoff"></a>
### 阶段取舍：用相同标记对齐四种方案

[![Sandwich F1：计算与 LLC 争用在 prefill、decode 两阶段的四行示意](../gallery/assets/dac-2026-sandwich-F1-85f36f21200182ea.png)](../gallery/papers/dac-2026-sandwich.md#f1)

*固定样本既有原图 · Juntao Zhao、Jiuru Li、Chuan Wu · DAC 2026 作者会议稿，物理 p1 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/dac-2026-sandwich.md#f1) · [原文页](https://i.cs.hku.hk/~cwu/papers/jtzhao-dac26.pdf#page=1)*

四行分别标 Off-the-Shelf、Kernel Compilation、Partial Core Allocation、Sandwich: Joint-Search and Hot-switching；每行都保留 prefill／decode 分界，以及 comp 和 llc contention 两条标记。图示中，第二行缩短 prefill，第三行的 prefill 更长而 decode 更短，末行用虚线与 Time Saving 标出组合方案的差别。

当动机是“优化一阶段可能影响另一阶段”时，可用这种共享标签的并排示意，把阶段边界和两类耗时留在每一行。图虽有 Time 方向，却没有数值刻度或单位，不能按块宽计算实测加速比、争用占比或切换成本。随后看 [F5 的 S1／S2／S3](#serving-plan-runtime)，才知道配置生成、内核生成与运行时切换各放在哪里；F1 的阶段示意与 F5 的工具流程不是同一种箭头。

[返回缩略图](#browse-flow)

<a id="sandwich-resource-tree"></a>
### 从资源层次到配置截面

[![Sandwich F6：硬件层次到 TopoTree 及进程配置](../gallery/assets/dac-2026-sandwich-F6-3795d05b686a339c.png)](../gallery/papers/dac-2026-sandwich.md#f6)

*固定样本既有原图 · 7 页 DAC 2026 作者会议稿，物理 p5 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/dac-2026-sandwich.md#f6) · [原文页](https://i.cs.hku.hk/~cwu/papers/jtzhao-dac26.pdf#page=5)*

解释“软件搜索的对象怎样对应硬件”时，像 F6 一样保留三层表达：左侧资源框图、中间 TopoTree 变换、右侧配置解释。沿同名 NUMA／LLC／PU 和重复倍数核对层级；Group 补入共享层，Remove 示例将每组 PU 从 4 变 3，右面板用不同截面示例 8 与 48 个进程配置。树边表示归属与共享，不是数据流或完整芯片布线；删除树节点表示用核配置变化，不是物理切除核心，也不能据树形推断哪种配置更快。

回到[上方 F5](#serving-plan-runtime)，这张图展开的是 S1 怎样得到服务配置，不是 S3 的运行时切换时间线。可借鉴同名节点、乘数和截面配套标注，让读者区分硬件资源、搜索表示与配置输出。

<a id="trace-attribution"></a>
## 32. 剖析工具：记录事件与事后归因分开画

<a id="uctrace-layer-paths"></a>

[![ucTrace F1：通信软件层级与跨层入口](../gallery/assets/ipdps2026-uctrace-F1-c08b5a7f0b595400.png)](../gallery/papers/ipdps2026-uctrace.md#f1)

*固定样本既有原图 · Emir Gencer、Mohammad Kefah Taha Issa、Ilyas Turimbetov、James D. Trotter、Didem Unat · 13 页 arXiv:2602.19084v1 作者稿，物理 p2 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/ipdps2026-uctrace.md#f1) · [同版原文页](https://arxiv.org/pdf/2602.19084v1#page=2)*

先看 F1 的软件关系，再看 F2 的剖析流程。F1 将 UCP／UCT 放在同一虚线区域，上方分别画 OpenMPI/MPICH、OpenSHMEM 和 Runtime Systems，同时保留从 User Application 直达 UCP 与 UCT 的箭头；下方区分 InfiniBand、主机共享内存与设备传输。画分层接口时保留这些跨层入口，才不会把“依赖哪些接口”误画成“每次必经哪些阶段”。这些类别不是三台机器，箭头不报告调用次数、耗时，也不证明每个应用同时使用全部路径。F2 再单独解释记录、完成事件跟踪和日志处理，不把工具的数据处理流程混入被观察的软件层级。

<a id="uctrace-recording-flow"></a>

[![剖析工具：记录事件与事后归因分开画](../gallery/assets/ipdps2026-uctrace-F2-aca82ef147801b81.png)](../gallery/papers/ipdps2026-uctrace.md#f2)

*固定样本既有原图 · 13 页 arXiv:2602.19084v1 作者稿，物理 p2 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/ipdps2026-uctrace.md#f2) · [原文页](https://arxiv.org/pdf/2602.19084v1#page=2)*

介绍多层剖析工具时，用 UCX／ucTrace 边界定位调用拦截与 completion 跟踪，再沿日志箭头到运行结束后的 Log Processing 和 Visualizer；把 MPI rank、设备归因分别接入，便于说明证据来源，但这里是采集与处理流程，连线不是物理网络拓扑，编号也不是请求的实测时长。

[返回缩略图](#browse-software)


<a id="loopfrog-buffer-boundary"></a>
## 33. 系统新增部件到内部状态：先定位，再展开

[![LoopFrog F3：处理器流水线中的共享、分区、复制和新增结构](../gallery/assets/micro-2025-loopfrog-F3-12f4d67c0e11b787.png)](../gallery/papers/micro-2025-loopfrog.md#f3)

*固定样本既有原图 · MICRO 2025 冻结 14 页作者稿，物理 p5 · CC BY 4.0 · [完整署名、精确来源与裁切说明](../gallery/papers/micro-2025-loopfrog.md#f3)*

先按图例区分 Shared structure、Partitioned、Duplicated、New，再在右侧定位 Speculative State Buffer 与 Conflict Detector、L1 Data Cache 的连接。适合借鉴的是用颜色和纹理区分改造类别，并保留部件名称供下一张图定位；这是结构关系，不是芯片物理布局或流水级耗时。

[![LoopFrog F4：推测状态缓冲区的 Slice、Tags/Valid/Data 与读写接口](../gallery/assets/micro-2025-loopfrog-F4-34807b550c7a3b1a.png)](../gallery/papers/micro-2025-loopfrog.md#f4)

*同版既有原图，物理 p6 · CC BY 4.0 · [完整署名、精确来源与裁切说明](../gallery/papers/micro-2025-loopfrog.md#f4)*

F4 将这个部件展开为 Slice 0–3，在 Slice 0 中列出 Tags、Valid、Data，并用不同颜色分开 Writes、Reads 与 To/From Memory System。画局部状态时保留外部接口，再列内部字段；这里的“状态”是保存的数据，不是状态转换图，箭头不能给出冲突后的回退步骤或周期数。Read Logic 明确指向同文 [F5 读取示例](../gallery/papers/micro-2025-loopfrog.md#f5)，不要把整个读选择过程想象成 F4 已完整画出。

<a id="loopfrog-loop-window"></a>
### 同色循环块，结构图与执行窗口分开画

[![LoopFrog F2：循环结构和提示、顺序基线及并行执行窗口示意](../gallery/assets/micro-2025-loopfrog-F2-02c9d5e121fcfcc5.png)](../gallery/papers/micro-2025-loopfrog.md#f2)

*固定样本既有原图 · Márton Erdős 等 · 冻结的 MICRO 2025 作者稿，14 页，物理 p3 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/micro-2025-loopfrog.md#f2) · [原文页](https://www.cl.cam.ac.uk/~tmj32/papers/docs/erdos25-micro.pdf#page=3)*

(a) 用 Header、Body、Continuation 与三处 Exit 交代循环结构，边旁分别标 `detach`、`reattach`、`sync`；(b)／(c) 沿用蓝、绿、黄块，标题明确区分 Sequential execution (baseline) 与 Parallel execution (LoopFrog)，并叠加紫红色 OoO window。图法的关键是先给块的身份，再换一个面板展示它们与窗口的关系，避免把控制流图的返回边直接当作执行时间轴。

解释并行化思路时，可保留同一配色和提示名连接两种视图，再到[同文 F3／F4](#loopfrog-buffer-boundary)找实现部件和局部字段。这里没有周期刻度；窗口宽度、绿色块长度及错位不能换算吞吐、线程数或加速比，也不能仅凭这张示意证明所有退出路径正确。本卡不补写提示指令的图外执行语义。

[返回流水与数据流缩略图](#browse-flow)

<a id="loopfrog-read-selection"></a>
### 从部件布局转到逐项读取的例子

[![LoopFrog F5：Memory、SSB entries 与 Result (T1) 的逐项对应](../gallery/assets/micro-2025-loopfrog-F5-6efbe3c3508752f8.png)](../gallery/papers/micro-2025-loopfrog.md#f5)

*固定样本既有原图 · Márton Erdős 等 · MICRO 2025 冻结 14 页作者稿，物理 p6 · CC BY 4.0 · [完整署名、精确来源与裁切说明](../gallery/papers/micro-2025-loopfrog.md#f5) · [同版原文页](https://www.cl.cam.ac.uk/~tmj32/papers/docs/erdos25-micro.pdf#page=6)*

F4 说明缓冲区内部保存什么，F5 则把一个读取结果逐项展开：左侧 Memory 为 0、1、2、3，中间按 T0、T1、T2 列出 SSB entries，右侧明确标为 Result (T1)。沿四支箭头可直接读出结果 4、6、7、3：4 来自 T0，6、7 来自 T1，3 来自 Memory；图中红色 T2 的 8、9 没有成为本例结果。

需要解释“同一结果各部分来自不同位置”时，可借鉴这种按行对齐、保留未选条目、逐项连到结果的画法。这里的箭头表示本例选择的来源，不是四次操作的时间先后，也不提供读取周期、冲突处理或完整选择规则；这些须查同版正文，不能由这组数值推广。连着看 [F3：部件位置](../gallery/papers/micro-2025-loopfrog.md#f3) → [F4：字段与接口](../gallery/papers/micro-2025-loopfrog.md#f4) → F5，可分别回答“放在哪里、保存什么、这一例读到什么”。

[返回缩略图](#browse-structure)


<a id="grains-host-device"></a>
## 34. 计算型 SSD：请求跨边界，数据与元数据分别定位

[![GRAINS F6：主机查询入口、SSD 内部元数据和 NAND die 中的处理单元](../gallery/assets/arxiv-2606.26468v1-grains-F6-f5465aed3651a526.png)](../gallery/papers/isca-2026-grains.md#f6)

*固定样本既有原图 · arXiv:2606.26468v1，物理 p7 · CC BY 4.0 · [完整署名、版本与裁切说明](../gallery/papers/isca-2026-grains.md#f6) · [同版原文页](https://arxiv.org/pdf/2606.26468v1#page=7)；不声称与出版社版本相同。*

介绍近存储计算时，先沿 Host System 的 Input Query Preparation 找到 SSD 入口与 Send Results 返回，再区分 Internal DRAM 中两类 Metadata、SSD Controller 内的 FTL／调度器／ISP PE，以及 NAND die 内的 PE。借鉴这张图的嵌套边界与具名箭头，能把“谁发起查询”和“哪些部件在设备内部”同时说清；元数据框不是查询数据本身，不能据此断言所有数据始终原地不动。编号标出处理环节，不给出硬件周期、实际布线或各环节耗时；这些需另有时序或实验依据。

[返回缩略图](#browse-structure)


<a id="dcc-workflow-backends"></a>
## 35. 编译流程到后端层级：工具产物不是硬件通道

[![DCC F3：编译模块、草案与预测配置](../gallery/assets/arxiv-2511.15503v5-dcc-F3-fd89211ea5ca3324.png)](../gallery/papers/isca-2026-dcc.md#f3)

*固定样本既有原图 · arXiv:2511.15503v5，物理 p4 · CC BY 4.0 · [完整署名、精确来源与裁切说明](../gallery/papers/isca-2026-dcc.md#f3)；不声称与出版社版一致。*

介绍多后端编译器时，先用 F3 标出 ML Kernel with DCC API 的入口，以及箭头上传递的 core-level tiling drafts、optimized drafts 和 predicted best configurations；这些是编译阶段的产物，不是芯片之间的数据包。底部 Multi-Layer Abstraction 连向不同后端，下一张才解释它们的硬件层级。

[![DCC F4：HBM-PIM、AttAcc 与 SK Hynix AiM 的硬件抽象实例](../gallery/assets/arxiv-2511.15503v5-dcc-F4-e4433ec2827f2ad1.png)](../gallery/papers/isca-2026-dcc.md#f4)

*同版既有原图，物理 p5 · CC BY 4.0 · [完整署名、精确来源与裁切说明](../gallery/papers/isca-2026-dcc.md#f4)*

F4 保留 Host Memory Space／Host XPU 边界，并列三个设备实例，以 TG／pCH、BK 和 FPU／GEMV Unit／MAC Tree 展开资源。借鉴这种“共同抽象＋不同实例”的分图方式，可避免把 F3 的优化器画成 F4 的计算单元；三个 Example 不是一条依次经过的流水线，双向连接也没有给出请求顺序、带宽或实测耗时。

<a id="dcc-draft-trace"></a>
### 把总流程落到一个可追踪的候选生成例子

[![DCC F5：维度集、数据tile草案、剪枝与计算tile映射](../gallery/assets/arxiv-2511.15503v5-dcc-F5-d874d8c17610b446.png)](../gallery/papers/isca-2026-dcc.md#f5)

*固定样本既有原图 · Peiming Yang、Sankeerth Durvasula、Ivan Fernandez、Mohammad Sadrosadati、Onur Mutlu、Gennady Pekhimenko、Christina Giannoula · 精确 arXiv:2511.15503v5，物理 p6 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/isca-2026-dcc.md#f5) · [同版原文页](https://arxiv.org/pdf/2511.15503v5#page=6)；不声称与出版社版一致。*

要解释优化器如何从输入得到候选，可像 F5 保留顶部循环代码与张量引用表，再按 1–4 列出 Dimension Set Construction、Data-Tile Construction、Draft Pruning、Data-Tile to Compute-Tile Mappings。图中先列 Draft 1–7，再保留剪枝后的 `{1, 3, 4, 7, …}`，旁边标明被哪条 Rule 剪去；读者能追同一个编号，而不是误以为每行都将依次执行。

底部对 Draft 7 展示两种 mapping，并用绿色与棕色分别指向 core-level data-tile 和 compute-tile。适合借鉴的是“保留编号＋分别标示两种对象”的组织方式，不是照搬这组配置为其他后端的最优解。橙色箭头是编译阶段与产物的流向，不是 PIM 芯片连线、访存顺序或等间隔周期；被剪掉也不是运行失败或性能测到零。

与 F3 对读时，本图展开调度生成内部的具体例子；F4 才交代目标后端的硬件资源。图上的示例写有 2 groups、每组 4 cores，不能将它推广为所有后端的固定资源数，也不能从候选留下这一事实推出实测性能或全局最优性。

[返回缩略图](#browse-hardware-tool)


<a id="cxlnic-structure-polling"></a>
## 36. 网络接口：部件连接与轮询事件分开画

[![CXL-NIC F5：主机、CXL 控制器、用户设计及网络 Tx/Rx](../gallery/assets/micro-2025-cxlnic-F5-a255a4638b7a3451.png)](../gallery/papers/micro-2025-cxlnic.md#f5)

*固定样本既有原图 · 15 页 MICRO 2025 作者托管 ACM 排版稿，物理 p6；不声称与出版社字节一致 · [完整署名与修改说明](../gallery/papers/micro-2025-cxlnic.md#f5) · CC BY-NC-SA 4.0：仅限非商业使用，改编须相同许可共享。*

介绍接口结构时，沿 Host CPU → PCIe PHY → CXL controller 找主机侧入口，再定位 User design 中的 DMU、PFU 与 Network interface 的 Tx/Rx。F5 将粉色 Config. 虚线与部件连接分开标记；这是组件关系，不是物理版图，也没有展开一次轮询的消息顺序。

[![CXL-NIC F6：主机内存更新前后的非一致性与一致性读取事件](../gallery/assets/micro-2025-cxlnic-F6-ea664375c511a518.png)](../gallery/papers/micro-2025-cxlnic.md#f6)

*同版原图，物理 p6 · [完整署名、来源与修改说明](../gallery/papers/micro-2025-cxlnic.md#f6) · CC BY-NC-SA 4.0：仅限非商业使用，改编须相同许可共享。*

F6 改用 Host Mem.、HMC、CXL-NIC 参与者竖线，对照左侧 NC-read 与右侧 CO-read，在 N → N+1 更新旁保留 invalidation 标记。借鉴时让结构图回答“有哪些端点”，另用事件图回答“更新前后交换什么”；F6 是尾指针轮询示意，不是完整网络包传输过程，箭头间距不能读作等间隔周期或测得时延，HMC 也不能擅自等同于 F5 的某个内部框。

[返回缩略图](#browse-state)


<a id="cxlnic-role-request-map"></a>
### 图上定位，表中命名：保留每面板的角色

[![CXL-NIC F8：四种内存布局与请求映射，包含各自编号表](../gallery/assets/micro-2025-cxlnic-F8-1dbcafa6cbbc3c33.png)](../gallery/papers/micro-2025-cxlnic.md#f8)

*固定样本既有原图 · Houxiang Ji 等 · 15 页 MICRO 2025 作者托管 ACM 排版稿，物理 p8；不声明与出版社字节一致 · [完整署名、来源与裁切说明](../gallery/papers/micro-2025-cxlnic.md#f8) · [原文页](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf#page=8) · CC BY-NC-SA 4.0：仅限非商业使用，改编须相同许可共享。*

(a)／(b) 标 CPU (producer)、CXL (consumer)，(c)／(d) 则交换角色；左列标 HMC，右列标 DMC。每幅图中的①–④分别对应下方请求表，表里保留 st、nt-st、ld/nt-ld 及 Host-Bias 等标签。画多个配置的访问路径时，可在框顶重复角色，用编号连接位置与请求名称，避免把所有协议文字挤在箭头上。

与[同文 F5／F6](#cxlnic-structure-polling)的系统连接和轮询顺序分开读：这里的角色、布局与请求表必须按面板配对，不能跨面板套用，也不能只凭①–④认定所有请求必然依次执行。(d)③ 原图写 **Host-Bias / D2H NC-wr**，保留原文，不自行改成 D2D；本卡不解决该处语义。线长、块宽和路径数不能推出访问延迟、缓存命中率或性能优劣。

[返回协议与表示缩略图](#browse-state)

<a id="chassis-target-description"></a>
## 37. 目标描述：类型、近似语义与成本分开标

[![Chassis F3：目标算子及 avx 目标定义中的不同字段](../gallery/assets/asplos-2025-chassis-F3-eb49cea66f3cc170.png)](../gallery/papers/asplos-2025-chassis.md#f3)

*固定样本既有原图 · 14 页 arXiv:2410.14025v3 作者稿，物理 p5，非出版社 PDF · CC BY 4.0 · [完整署名、来源与裁切说明](../gallery/papers/asplos-2025-chassis.md#f3)*

论文需要说明编译器接受什么目标信息时，可以用这种短代码图：`binary32` 标类型，`#:approx` 给出表达式，`#:link` 指明链接项，`#:cost` 单列数值，下面的 `define-target avx` 再列目标配置。这样不会让“算什么”“接到哪里”“如何描述成本”挤在同一条箭头上；图中 4.0／10.0 没有周期或纳秒单位，不能当作硬件实测时间或完整程序加速比。

[同文 F1 编译流程原图](../gallery/papers/asplos-2025-chassis.md#f1)展示 FPCore 经 Sample、Variants、Regimes 到 C 的路径；F3 是目标描述实例，不能把其每个字段想象成 F1 中一个独立硬件模块。

<a id="chassis-representation-cycles"></a>

[跨论文自测：表示关系、工具回路还是系统反馈？](exercises.md#three-return-arrows)
### 表示关系有环，不等于程序正在循环

[![Chassis F4：带 f32／f64 标签的算子、变量与常量组成混合精度等价图示意](../gallery/assets/asplos-2025-chassis-F4-2c2d5a895e7fae37.png)](../gallery/papers/asplos-2025-chassis.md#f4)

*固定样本既有原图 · Brett Saiki 等 · arXiv:2410.14025v3，14 页作者稿，物理 p6，非出版社 PDF · CC BY 4.0 · [完整署名、版本与裁切记录](../gallery/papers/asplos-2025-chassis.md#f4) · [原文页](https://arxiv.org/pdf/2410.14025v3#page=6)*

**先看图：** 虚线框内有多个算子，边又返回同一组；这能说明程序必然反复执行这些算子吗？

<details><summary>展开：先辨认图中的对象</summary>

不能。已核验图卡将其登记为混合精度等价图示意。图内可见 `/`、`*`、`rcp`、`cast`、x、y、1 等节点，部分算子带 f32／f64 标签，虚线框包住多项并有交叉边和回边；它没有执行次数、时间轴或周期刻度。仅凭这些边不能列出一次实际运行的指令顺序，也不能证明所有精度下结果逐位相同或给出误差、性能收益。

</details>

**画法选择：** 表达多种候选表示时，保留分组边界、节点类型和精度标签；实际工具过程另看[同文 F1](#chassis-candidate-loop)，目标算子的字段另看[F3](#chassis-target-description)。不要把表示图直接画成唯一执行路径；颜色及各边的完整语义仍需正文定义，本卡不从着色猜测候选是否被选中。

[返回软件与表示缩略图](#browse-software)

<a id="chassis-candidate-loop"></a>

[跨论文自测：表示关系、工具回路还是系统反馈？](exercises.md#three-return-arrows)
### 主路径与候选改进回路：围绕同一个中间集合画

[![Chassis F1：Sample、Variants、Regimes 与 Heuristics／ISel／Evaluate 回路](../gallery/assets/asplos-2025-chassis-F1-e7b88dea69c3ccdb.png)](../gallery/papers/asplos-2025-chassis.md#f1)

*固定样本既有原图 · Brett Saiki 等 · 精确 arXiv:2410.14025v3，14 页作者稿，物理 p3，非出版社 PDF · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/asplos-2025-chassis.md#f1) · [同版原文页](https://arxiv.org/pdf/2410.14025v3#page=3)*

先沿上排 FPCore → Sample → Variants → Regimes → C 找输入与输出，再沿下排 Variants → Heuristics → ISel / = → Evaluate → Variants 找回路。文件形状标输入／输出，中间圆柱形 Variants 是两条路径共用的节点；它不是必须再复制一遍的处理阶段，也不能仅凭圆柱形认定为物理数据库或存储设备。

当方法既要交代最终产物，又要解释中间候选如何反复改进，可把主路径与回路分开放置，并保留共同节点及回箭头的明确终点。这里看得见流程连接，但看不出循环次数、停止条件、每阶段耗时或生成 C 的运行速度；图内 Evaluate 也不能单凭名字认作硬件实测。接看 [F3 目标描述](../gallery/papers/asplos-2025-chassis.md#f3)，可区分工具流程与目标算子的字段；二者均不应读成芯片布线。

[返回缩略图](#browse-software)


<a id="same-input-new-path"></a>
## 38. 开篇对照：固定同一入口，突出新增路径

[![Revelator F1：传统与推测地址转换的共同阶段及新增取数支路](../gallery/assets/arxiv-2508.02007v2-revelator-F1-73854cf4cb16f63f.png)](../gallery/papers/isca-2026-revelator.md#f1)

*固定样本既有原图 · Konstantinos Kanellopoulos 等 · 精确 arXiv:2508.02007v2，物理 p3 · CC0 1.0 · [完整署名、来源与裁切说明](../gallery/papers/isca-2026-revelator.md#f1) · [原文页](https://arxiv.org/pdf/2508.02007v2#page=3)；不声称与出版社版一致。*

开篇要解释“改变了哪一步”时，像本图一样让两面板都从 Virtual Address 进入，保留 TLB Lookup、Page Table Walk、Data Fetch，并用 TLB Miss 的虚线对齐；下方单独加 PA Predicted → Speculative Data Fetch，读者无需重新辨认一套模块。这里的 Saved Cycles、Likely DRAM access／Likely cache hit 表达设计动机，不是测量值或每次访问的保证；条块长度不能换算为时延，也没有展示预测失败后的完整处理路径。后续可看[同版 F4 的硬件／OS 总览](../gallery/papers/isca-2026-revelator.md#f4)，再定位负责这些动作的部件。

<a id="revelator-os-hardware"></a>
### 从动机对照到跨层实现：保留两个请求入口

[![Revelator F4：OS 分层分配、回退机制与硬件推测引擎](../gallery/assets/arxiv-2508.02007v2-revelator-F4-ef9471b6a055c395.png)](../gallery/papers/isca-2026-revelator.md#f4)

*固定样本既有原图 · Konstantinos Kanellopoulos 等 · 精确 arXiv:2508.02007v2，物理 p5 · CC0 1.0 · [完整署名与裁切记录](../gallery/papers/isca-2026-revelator.md#f4) · [同版原文页](https://arxiv.org/pdf/2508.02007v2#page=5)；不声称与出版社版一致。*

上半部的 Allocation Request 进入 OS 的 Tiered Hash-based Allocation，右侧单独标 Fallback → Conventional Allocation Mechanism；下半部的 Translation Request 则先进入硬件 TLB Hierarchy，Miss 再进入 Speculation Engine 并接向 Memory Hierarchy。虚线把 OS 与 Hardware 分开，蓝色跨层双向箭头标出协同连接。已有同版图卡说明两层共享哈希规则；图本身并未把这条连接展开为具体通信协议。

适合借鉴的是“分层＋各自入口＋明确回退出口”：先让读者知道谁处理哪类请求，再用共同的 VPN、Seed 和 Hash 标签联系两层。编号 1–8 分布在不同层，不意味着每次转换都从 OS 分配开始，也不是八个连续硬件周期。红色虚线、绿色勾与图内回退可以定位不同路径，但不能据此量化失败概率、等待时间或实测节省。

与 [F1 动机对照](../gallery/papers/isca-2026-revelator.md#f1) 连看：F1 示意新旧路径为何可能节省周期，F4 定位负责这些动作的 OS 与硬件部件。二者都不是性能测量；具体触发条件和效果仍需同版正文与评估证据。

[返回结构缩略图](#browse-structure)

[返回事件缩略图](#browse-state)


<a id="revelator-filter-example"></a>
### 多条件过滤：候选标记与数量限制分开画

[![Revelator F6：Utilization Monitor、Bandwidth Monitor 与 Filtering Result 的完整示例](../gallery/assets/arxiv-2508.02007v2-revelator-F6-45f9d830f0301332.png)](../gallery/papers/isca-2026-revelator.md#f6)

*固定样本既有原图 · Konstantinos Kanellopoulos 等 · 精确 arXiv:2508.02007v2，物理 p7；不声称与出版社版一致 · CC0 1.0 · [完整署名、版本与裁切记录](../gallery/papers/isca-2026-revelator.md#f6) · [原文页](https://arxiv.org/pdf/2508.02007v2#page=7)*

Utilization Monitor 下方输入是 Hash-Based Allocation Ratios：示例中的 Hash₁／Hash₂ 分别配 0.6／0.2 和绿色 1，Hashₙ 配 0.05 和红色 0。另一个 Bandwidth Monitor 从 Bandwidth Contention 接入，旁注明确写推测度最多允许 1；右侧 Filtering Result 只列 Hash₁，再指向 Memory Hierarchy。因此，第一部分的两个绿色 1 不是最终发出的两个结果。

解释多条件决策时，可保留两个条件的独立输入、各自判断位置与最终输出，而不把所有条件塞进一个“过滤器”黑框。图内 0–4 色阶标在推测度限制旁，已有图卡将这些数值登记为工作示例；没有工作负载或采样坐标，不能当作实验热图、成功率或测量带宽，也不能反推未标出的阈值、排序规则与自适应算法。与[F4 的系统总览](#revelator-os-hardware)连看，本图展开局部过滤职责；它不证明推测带来的性能收益。

[返回数据流缩略图](#browse-flow)

<a id="revelator-nested-paths"></a>
### 嵌套遍历：范围括号与路径端点分开读

[![Revelator F8：Nested／Guest Page Table Walk 及水平、对角路径](../gallery/assets/arxiv-2508.02007v2-revelator-F8-52898d8cfcb00fef.png)](../gallery/papers/isca-2026-revelator.md#f8)

*固定样本既有原图 · Konstantinos Kanellopoulos 等 · 精确 arXiv:2508.02007v2，物理 p8；不声称与出版社版一致 · CC0 1.0 · [完整署名、版本与裁切记录](../gallery/papers/isca-2026-revelator.md#f8) · [原文页](https://arxiv.org/pdf/2508.02007v2#page=8)*

底部括号标 Nested Page Table Walk，右侧括号标 Guest Page Table Walk；图内保留 gVA、gPA、hPA 和 gCR3 的不同标签。蓝色实线曲箭头对应 Revelator Horizontal，沿横向圆节点链跨接；橙色虚线对应 Revelator Diagonal，从 gVA 斜向右下 hPA。两层过程没有被压成一条匿名长箭头，省略号也保留了未展开部分。

要画“一个遍历里面还有遍历”时，可以借这种正交排布与范围括号，先确定每层覆盖哪些对象，再标新增路径的起止点。[F4](#revelator-os-hardware)定位 OS 与硬件职责，F8 则展开嵌套关系；二者不是同一层级的系统框图。不能将横纵方向当作两条时间轴，也不能按可见圆节点数计算全部内存访问；蓝／橙路径的长度与编号不提供时延、成功率或实际节省，具体条件仍须同版正文证据。

[返回数据流缩略图](#browse-flow)

<a id="domain-to-store"></a>
## 39. 数据分块：域点不同，不代表存储区域不同

<a id="diffuse-ir-example"></a>

[![Diffuse F2：IR 语法定义与数据模型、计算模型的对应](../gallery/assets/asplos-2025-fusion-F2-ba5a763eb98908aa.png)](../gallery/papers/asplos-2025-fusion.md#f2)

*固定样本既有原图 · Rohan Yadav 等 · 同一 16 页 ASPLOS 2025 作者会议排版稿，物理 p3 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/asplos-2025-fusion.md#f2) · [原文页](https://rohany.github.io/publications/asplos2025-fusion.pdf#page=3)*

需要介绍一种中间表示时，可像 F2 一样把形式定义与具体例子分面：上方列 Store、Partition、Privilege 和 Index Task，下方固定一个 shape (3,3) 的 Store，用三种颜色对应子区域及三个 Point Tasks。分叉箭头表达 Index Task 与 Point Tasks 的展开关系，不表示三台设备、实际并行启动或通信耗时。接着看 F3：先认清这些对象，才能判断不同域点是否映射到同一数据区域。

[![Diffuse F3：同一 store 的分块、偏移、别名投影与区域边界公式](../gallery/assets/asplos-2025-fusion-F3-200df24065a82b45.png)](../gallery/papers/asplos-2025-fusion.md#f3)

*固定样本既有原图 · Rohan Yadav 等 · 16 页 ASPLOS 2025 作者会议排版稿，物理 p4 · CC BY 4.0 · [完整署名、来源与裁切说明](../gallery/papers/asplos-2025-fusion.md#f3) · [原文页](https://rohany.github.io/publications/asplos2025-fusion.pdf#page=4)*

解释任务域如何对应数据区域时，保留本图的 Domain、shape、offset、proj 和全部面板，而不只用颜色表示“分好了”：(a) 一个域点对应 2×2 元素；(b) 改为整行分块；(c) 用偏移定位内部单元。(d) 明标 Aliased blocking，投影 `p → (p[0],)` 忽略第二坐标，因此 `(0,0)` 与 `(0,1)` 对应同一子区域；(e) 的边界公式让这个多对一关系可核算。它描述 store 内的逻辑区域，不给出物理地址、设备放置或复制次数，也不能由色块面积读出通信成本。需要先认 store、partition 和 point task 时，可对照[同版 F2](../gallery/papers/asplos-2025-fusion.md#f2)。

<a id="diffuse-partition-dependencies"></a>
### 依赖图两侧保留它所依赖的数据分区

[![Diffuse F4：逐点依赖、stencil 依赖和不同读写分区之间的任务依赖](../gallery/assets/asplos-2025-fusion-F4-ef7b588b0c1a089c.png)](../gallery/papers/asplos-2025-fusion.md#f4)

*固定样本既有原图 · Rohan Yadav 等 · 精确留存的 16 页 ASPLOS 2025 作者会议排版稿，物理 p5 · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/asplos-2025-fusion.md#f4) · [原文页](https://rohany.github.io/publications/asplos2025-fusion.pdf#page=5)*

(a) 的 T₁／T₂ 同编号节点逐点连接；(b) 改为 stencil，图下分别保留 `{p}` 与 `{p−1, p, p+1}` 的映射表达。(c) 左右明确标 writes(T₁,S)、reads(T₂,S)，用色块画不同分区，中间用相同的 0–3 编号和颜色连接任务。想说明依赖从哪里来时，可把读写区域和依赖边一起保留，避免只留下无法核查的任务网络。

先看[同文 F3](#domain-to-store)的域点与数据块，再看 F4 的跨任务关系：分区不相同，不能只按节点编号假定一对一。这里的边表示依赖，未给出消息包数、物理放置、并行执行次数或时间间隔；边界处的完整规则及融合合法性仍须正文，不能从有限示例自行补齐或证明性能收益。

[返回软件与表示缩略图](#browse-software)



[返回软件接口缩略图](#browse-software)


<a id="hypas-paradigm-paths"></a>
## 40. 方法对照：共享输入输出，按路径区分范式

[![HyPAS F1：离散、可微与混合优化范式](../gallery/assets/dac-2026-hypas-F1-7df1a442d4ec7b09.png)](../gallery/papers/dac-2026-hypas.md#f1)

*7 页 DAC 2026 作者 Git 稿，物理 p1 · 样本外 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/dac-2026-hypas.md#f1) · [同版引言](https://raw.githubusercontent.com/wuqian-tang/wuqian-tang.github.io/2338615840ae4671ca06729e955f175c700e68f2/site/files/papers/2026-dac-hypas.pdf#page=1)*

开篇要对照方法组成时，像 F1 一样共用 Input／Output Layout，将离散优化与可微细化画成两个阶段，再用颜色加 ①②③ 标明只离散、只可微、混合三条方法路径。编号表示范式，不是三次执行的先后；下方连线表示优化流程，上方 Sizing/Buffering 与 Cell Relocation 交代问题范围，都不是芯片互连。

图示不证明混合方法更快、收敛或结果总是更优；具体阶段交接继续看[下方 F2](#hypas-stage-handoff)，工具耗时另看[实验 F5](experimental-figures.md#hypas-f5)，不要将布局示意里的门尺寸当作测得的数据点。


<a id="hypas-stage-handoff"></a>
### 从范式对照到阶段交接

[![HyPAS F2：混合优化工具流程与阶段职责](../gallery/assets/dac-2026-hypas-F2-8a2ef3073199dfd2.png)](../gallery/papers/dac-2026-hypas.md#f2)

*7 页 DAC 2026 作者 Git 稿，物理 p2 · 样本外 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/dac-2026-hypas.md#f2) · [§3 流程说明](https://raw.githubusercontent.com/wuqian-tang/wuqian-tang.github.io/2338615840ae4671ca06729e955f175c700e68f2/site/files/papers/2026-dac-hypas.pdf#page=2)*

F1 比较三种范式，F2 才展开一次工具流程：从 Input Layout 经候选单元分组、离散优化、可微细化，再经过 Legalization and Detailed Placement 输出布局。可借鉴左侧保留交接顺序、右侧用同色区域及虚线展开职责的画法；虚线不是数据传输，右侧列表也不是目标电路的硬件流水级。连续细化结果不能跳过最后的合法化而直接称为完成布局。

图中的模型处理电路表示，不是电路运行本身；§3.4（[物理 p3](https://raw.githubusercontent.com/wuqian-tang/wuqian-tang.github.io/2338615840ae4671ca06729e955f175c700e68f2/site/files/papers/2026-dac-hypas.pdf#page=3)）明确当前梯度更新尺寸选择的 s-logits，单元位置仍由 DREAMPlace 优化。评估分别看 [F5 工具运行秒数](experimental-figures.md#hypas-f5)与 [F6 不同权重下的质量评分](experimental-figures.md#hypas-f6)：两者不是目标芯片时延，也不能拼成同配置的成本—质量配对。


<a id="hypas-model-gradients"></a>
### 目标电路、模型前向计算与梯度回传分层表达

[![HyPAS F3：网表表示、物理特征、预测损失与梯度回传](../gallery/assets/dac-2026-hypas-F3-60e6b06aaa230f94.png)](../gallery/papers/dac-2026-hypas.md#f3)

*样本外既有原图 · Fangzhou Liu 等 · 7 页 DAC 2026 作者仓库精确稿，固定提交 `2338615840ae4671ca06729e955f175c700e68f2`，物理 p3 · CC BY 4.0 · [完整署名、源哈希与裁切说明](../gallery/papers/dac-2026-hypas.md#f3) · [同版 F3 与 §3.4](https://raw.githubusercontent.com/wuqian-tang/wuqian-tang.github.io/2338615840ae4671ca06729e955f175c700e68f2/site/files/papers/2026-dac-hypas.pdf#page=3)*

上方先把 Input netlist 与 Heterogeneous graph 并排；向下蓝色路径经过物理特征、Prediction model、时序／功耗预测输出，到 Loss computation。右侧红色路径标出 Backward pass 和 Gradient propagation，回到上方参数。适合解释以模型辅助优化的工具：保留对象表示、预测量和损失量的名称，让前向计算与回传有各自方向，不把红色箭头读成电路信号逆向传播。

图中物理特征写有 `(x,y,s)` 依赖，但 **§3.4 明确当前版本的梯度只用于尺寸选择的 s-logits，单元位置仍由 DREAMPlace 优化**。因此不能从图的抽象依赖推断所有参数都沿同一梯度路径更新，也不能把时序／功耗预测当成硬件实测或把框的高度当成工具耗时。需要交代实现范围时，把这类限制紧靠图，而不是只让读者看到无条件的闭环箭头。

接 [F2 整体工具流程](../gallery/papers/dac-2026-hypas.md#f2) 定位这部分职责，再分别看 [F5 工具运行时间](experimental-figures.md#hypas-f5)与 [F6 结果质量评分](experimental-figures.md#hypas-f6)；模型结构、优化结果和工具代价需要不同证据。

<a id="tally-kernel-transform"></a>
## 41. 执行改写：共享原始对象，并列两种变换

<a id="tally-thread-hierarchy"></a>

[![Tally F1：线程组织的嵌套层级与局部放大](../gallery/assets/asplos-2025-tally-F1-3dedb561c6b1006f.png)](../gallery/papers/asplos-2025-tally.md#f1)

*固定样本既有原图 · Wei Zhao、Anand Jayarajan、Gennady Pekhimenko · 精确 arXiv:2410.07381v3，2025-02-28 会议排版作者稿，物理 p3 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/asplos-2025-tally.md#f1) · [同版原文页](https://arxiv.org/pdf/2410.07381v3#page=3)*

先按图中嵌套边界认 Kernel、Thread Block、Warp，再看标为 32 Threads 的局部展开；gridDim、blockDim、blockIdx、threadIdx 标在对应层级。虚线把 B 与 W 的局部展开接回父对象，并非数据通信或执行先后。介绍执行变换前，可先用这种嵌套与放大画法定义“改的是哪一级对象”，再看下方 F3 的 block 切分与 worker 队列。F1 没有画 SM 分配、同时驻留数量或时钟，不能将矩形位置当作芯片布局，亦不能由图中块数推算占用率。

[![Tally F3：同一 kernel 的 slicing、preemption 与同步／返回指令改写](../gallery/assets/asplos-2025-tally-F3-af27362904bcfa39.png)](../gallery/papers/asplos-2025-tally.md#f3)

*固定样本既有原图 · Wei Zhao、Anand Jayarajan、Gennady Pekhimenko · 精确 arXiv:2410.07381v3，会议排版作者稿，物理 p6 · CC BY 4.0 · [完整署名、来源与裁切说明](../gallery/papers/asplos-2025-tally.md#f3) · [同版图注及相邻正文](https://arxiv.org/pdf/2410.07381v3#page=6)*

要解释同一工作怎样改变执行组织时，可像本图一样保留 Original Kernel 的 block 编号，再分支画 slicing 与 preemption：上方用 Block Offset 标明四个子 kernel，下方用颜色区分 Worker 1、Worker 2 与 In Queue，并单列 Next block 和 Preempt Flag。右侧再将原始同步／返回指令与改写代码并排，用虚线指向对应解释，避免把代码细节塞进左侧执行组织图。

这些箭头表示变换与注释对应，不是 GPU 物理连线、执行时间轴或抢占延迟测量；图中的两个 worker 也不能据此认作两个 SM。需要理解 block 的层级先看[同版 F1（p3）](../gallery/papers/asplos-2025-tally.md#f1)，调度决策另看[F4 伪代码（p7）](../gallery/papers/asplos-2025-tally.md#f4)，不能仅由改写图推出优先级隔离效果。

<a id="tally-scheduling-conditions"></a>

[![Tally F4：候选配置选择与优先级调度的条件结构](../gallery/assets/asplos-2025-tally-F4-c34e55d9aae733a1.png)](../gallery/papers/asplos-2025-tally.md#f4)

*固定样本既有原图 · Wei Zhao、Anand Jayarajan、Gennady Pekhimenko · 精确 arXiv:2410.07381v3，2025-02-28 会议排版作者稿，物理 p7 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/asplos-2025-tally.md#f4) · [同版图与正文页](https://arxiv.org/pdf/2410.07381v3#page=7)*

F3 展示可用的内核改写，F4 用两个函数表达如何选择：`launch_and_profile` 先查询候选配置的测量记录，缺失才调用 profiling，并保留提前 `return`；`scheduler` 按优先级遍历客户端，高优先级分支在有待发 kernel 时抢占 best-effort kernel 后以默认配置启动，随后按是否仍有运行 kernel 决定 `break`。另一个分支区分配置已知、需要 profiling、正在运行和已停止后的 resume。适合表达条件与退出位置比模块连接更重要的机制：保留缩进、行号与分支，不把它们改读成每个请求都经历的阶段。此处只按完整伪代码的可见控制结构阅读，不由 `preempt` 的一个调用推算抢占延迟，也不把配置约束名称当作已测得或形式证明的时延上界。


[返回软件接口与运行时缩略图](#browse-software)


<a id="qpilot-movable-grid"></a>
## 42. 可重构硬件：保留实体编号，分开位置与作用范围

[![Q-Pilot F2：移动 AOD 网格前后的原子位置与有效 CZ 配对](../gallery/assets/dac-2024-qpilot-F2-196d27fc2b2fe887.png)](../gallery/papers/dac-2024-qpilot.md#f2)

*固定样本既有原图 · Hanrui Wang 等 · 10 页 arXiv:2311.16190v3 扩展作者稿，物理 p1；不是六页 DAC 正式版 · CC BY 4.0 · [完整署名、源哈希与裁切说明](../gallery/papers/dac-2024-qpilot.md#f2) · [同版原文 p1](https://scopex-asu.github.io/files/publications/Quant_DAC2024_Gu.pdf#page=1)*

解释可重构硬件时，先像本图一样用蓝色标固定 SLM 原子、黄色标可移动 AOD 原子，再用相同编号连接左右两种布局。虚线表示 AOD Grid，粉色区域表示 Rydberg Range，红色轮廓表示 Valid CZ Gates；把位置、作用范围与可执行配对分别列入图例，读者才能看出移动网格后哪些配对改变，而不是误以为全部原子都移动。

中间的 Move AOD Grid 箭头连接两种布局，不给出连续轨迹、移动耗时或物理尺度；图中“同时执行”也不等于展示了完整调度周期或实测门保真度。要从硬件约束转到编译器怎样安排工作，再读[同版 F4 的编译与路由流程（p3）](../gallery/papers/dac-2024-qpilot.md#f4)，不要用本图的空间布局代替工具流程。

[返回硬件资源缩略图](#browse-structure)


<a id="chime-placement-pipeline"></a>
## 43. 异构推理：先画设备分工，再展开部件与流水

[![CHIME F6：请求队列、映射与 GPU–DIMM-PIM 系统边界](../gallery/assets/arxiv-2504.17584v2-chime-F6-1ef61890f453e99e.png)](../gallery/papers/isca-2026-chime.md#f6)

*固定样本既有原图 · Qingyuan Liu 等 · 精确 arXiv:2504.17584v2，物理 p6 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/isca-2026-chime.md#f6) · [同版原文 p6](https://arxiv.org/pdf/2504.17584v2#page=6)；不声称与出版社版本一致。*

要先解释“谁做哪部分计算”，可借鉴 F6：左上保留 Decoding／Prefill Queue、Scheduler 和 Mapping，右侧用 CPU、DIMM-PIM、xPU 边界承接任务。棕色标注将 Dec. Attn 与 FC／Prefill Attn 分配到不同设备；蓝色 PCIe 路径与左下 DIMM 部件放大承担另外两种信息。不要把任务映射、设备连接和放大引线统一解释成逐请求的执行顺序，也不能从箭头长度推算传输耗时。

[![CHIME F7：rank/bank PU 硬件结构与单头计算流水双面板](../gallery/assets/arxiv-2504.17584v2-chime-F7-15d3ad473023bbc0.png)](../gallery/papers/isca-2026-chime.md#f7)

*同一固定版本，物理 p7 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/isca-2026-chime.md#f7) · [同版原文 p7](https://arxiv.org/pdf/2504.17584v2#page=7)*

需要展开“怎样组织内部计算”时，再用 F7 的两面板分工：(a) 将 CPU MC side、DRAM Chip side、Buffer Chip side 分开，标出 PIM CMDs、数据与共享缓冲；(b) 从 Rank／Bank PU 转到 External／Internal Buses 及 Chunk Softmax、Score、Context 的流水关系。结构和时间关系分面，可避免读者把软件队列与 DRAM bank 当同层部件。图内的 `T_comm ≤ T_comp` 是该流水示意的条件，不是实测耗时、所有输入下无气泡的保证或性能提升证据。

[返回硬件资源缩略图](#browse-structure) · [返回流水与数据流缩略图](#browse-flow)


<a id="sage-integration-boundaries"></a>
## 44. 集成选择：保持功能名称，改变它所属的系统边界

[![SAGe F12：三种基因分析加速器集成边界](../gallery/assets/arxiv-2504.03732v4-sage-F12-92c826d14ac38d59.png)](../gallery/papers/hpca-2026-sage.md#f12)

*固定样本既有原图 · Nika Mansouri Ghiasi 等 · 精确 arXiv:2504.03732v4，物理 p10 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/hpca-2026-sage.md#f12) · [同版原文 p10](https://arxiv.org/pdf/2504.03732v4#page=10)；不声称与出版社版本一致。*

比较同一加速功能的集成位置时，可像本图一样保留 SAGe HW、Genome Analysis ACC 和 SSD 的名称，只改变所属边界：① SAGe HW 为独立设备；② 嵌入分析加速器；③ 放入 SSD 内部，并展开通道、Flash Ctrl.、Double-Reg. 与内部 DRAM 中的元数据。用分面和外框让读者先判断“放在哪里”，再追数据通路，而不是为每个方案重新发明一套符号。

①②③ 是替代部署，不是一次请求的三个阶段；外框与箭头不能给出物理距离、带宽、延迟或哪个方案更优。需要解释进入这些设备的数据如何准备，可继续看[同版 F5 的压缩／数据准备流程（p6）](../gallery/papers/hpca-2026-sage.md#f5)；部署图本身不证明性能提升，也不能代替流程图说明操作顺序。


[返回硬件资源缩略图](#browse-structure)

<a id="sage-read-write-roles"></a>
### 读写分面：反向传输不等于职责完全对称

[![SAGe F5：分析请求的数据准备路径与主机压缩存储路径](../gallery/assets/arxiv-2504.03732v4-sage-F5-933228a5d9e08968.png)](../gallery/papers/hpca-2026-sage.md#f5)

*固定样本既有原图 · Nika Mansouri Ghiasi 等 · 精确 arXiv:2504.03732v4，物理 p6；不声称与出版社版一致 · CC BY 4.0 · [完整署名、版本与裁切记录](../gallery/papers/hpca-2026-sage.md#f5) · [原文页](https://arxiv.org/pdf/2504.03732v4#page=6)*

(a) 从 Genome Analysis System 的 Request Data 开始，另标 Receive Compressed Data、SAGe HW 的 Decomp. & Reformat，以及 Send Prepared Data in Desired Format；请求与返回的数据并非同一条无标签线。(b) 在 Host System 框内标 Compress Data，再用 Write Data 箭头连接同名 SAGe-Compressed Genomic Data。两侧都标出数据布局操作，但压缩与解压／重排的责任位置并不对称。

画读写流程时，可像这样共用存储对象名称，按角色分面，并沿边注明传递的是命令、压缩数据还是准备后的数据；不要只把箭头翻转便称作完整写路径。[F12 的集成方案](#sage-integration-boundaries)另说明硬件可以放在哪里，[F11](#sage-unit-paths)才展开其内部单元。此图的编号没有耗时或并发尺度，存储图标不是特定设备拓扑；也不能由双面板断言压缩吞吐、解压速度或二者成本相等。

[返回数据流缩略图](#browse-flow)

<a id="sage-unit-paths"></a>
### 部署边界之内：单元、寄存器与处理路径分层

[![SAGe F11：Scan Unit、Read Construction Unit 与 Control Unit 内外的编号数据路径](../gallery/assets/arxiv-2504.03732v4-sage-F11-42927f57a2dcfaf8.png)](../gallery/papers/hpca-2026-sage.md#f11)

*固定样本既有原图 · Nika Mansouri Ghiasi 等 · 精确 arXiv:2504.03732v4，物理 p9 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/hpca-2026-sage.md#f11) · [原文页](https://arxiv.org/pdf/2504.03732v4#page=9)；不声称与出版社版本一致。*

绿色 Scan Unit、蓝色 Read Construction Unit 和黄色 Control Unit 用彩色①②③标单元；黑底 1–13 则落在输入和局部处理位置。左侧 Array Config. Parameters、Position Guide Arrays、Position Arrays、Consensus Sequence 与 Mismatch Base/Type Array 分别接到具名寄存器；扫描部分还保留 Guide Array Entry Encoding／#Bits for Array Entry 小表，右下方 Reconstruct Reads、Format Encoder 接出 Decompressed and Formatted Reads。

画详细硬件时，可先用外框和颜色分单元，再用同名输入／寄存器对齐数据，并让局部编号采用另一种样式。不要把彩色单元编号、黑色路径编号和编码表里的位数都读成流水级数；黑底 1–13 也不是已测的 13 个周期。图中移位寄存器、计数器与连接说明组成和路径，不能给出面积、吞吐或访问耗时。与[上方 F12](#sage-integration-boundaries)对读时，F12 回答整体放在哪里，本图回答内部怎样组织；F12 的三种部署并不表示复制本图的三个功能单元。

[返回硬件资源缩略图](#browse-structure)

<a id="pccheck-version-placement"></a>
## 45. 并发检查点：版本归属与存放层级同时保留

[![PCcheck F5：检查点版本、存储层与管理角色](../gallery/assets/asplos-2025-pccheck-F5-a4b4fd793119eecf.png)](../gallery/papers/asplos-2025-pccheck.md#f5)

*固定样本既有原图 · Foteini Strati、Michal Friedman、Ana Klimovic · 冻结的 ASPLOS 2025 作者托管 ACM 会议排版稿，印刷页 811–827，物理 p4，未断言与出版社文件字节一致 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/asplos-2025-pccheck.md#f5) · [同版原文页](https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf#page=4)*

需要同时解释“哪个版本”和“放在哪里”时，可借 F5 保留两套编码：图例用蓝、青、黄区分 Concurrent Checkpoint 1、Concurrent Checkpoint 2、Latest Checkpoint；GPU VRAM、DRAM、SSD/PMEM 的边界则定位数据，CPU 框内另列 Orchestrator 与 Persistent Manager。沿同色块和虚线追踪对象，避免把蓝色同时解释成某一种设备，或把 CPU 管理角色误画成检查点数据本身。

这里只按图内标签读角色与位置：块的大小和数量不是实际容量，①–④ 与虚线不是实测时间轴，也不能单凭图中同时存在多个版本证明快照一致性、落盘完成或恢复正确性。需要另画重叠关系时，可看同版 [F3 传统执行时序](../gallery/papers/asplos-2025-pccheck.md#f3)与 [F4 训练／复制重叠](../gallery/papers/asplos-2025-pccheck.md#f4)（均物理 p3）；结构图和时序示意回答不同问题，后者也没有测量刻度。

<a id="pccheck-chunk-overlap"></a>
### 从整块时序到分块重叠：保留同一对象的下标

[![PCcheck F7：分块检查点在 GPU、DRAM 与 SSD 行间的重叠示意](../gallery/assets/asplos-2025-pccheck-F7-6ac4f47529c334b4.png)](../gallery/papers/asplos-2025-pccheck.md#f7)

*固定样本既有原图 · Foteini Strati、Michal Friedman、Ana Klimovic · 冻结的 ASPLOS 2025 作者托管 ACM 会议排版稿，印刷页 811–827，物理 p5，未断言与出版社文件字节一致 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/asplos-2025-pccheck.md#f7) · [同版原文页](https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf#page=5)*

要说明“同一工作拆块后怎样交叠”，可像 F7 一样沿用 GPU／DRAM／SSD 三行，但把 DRAM 的 C 和 SSD 的 P 用相同双下标配对：例如 C₁,₁ 对应 P₁,₁，C₁,₂ 对应 P₁,₂。图上 P₁,₁ 已开始时，后续 C₁,₂／C₁,₃ 仍在展开；编号让读者分清不同检查点与同一检查点的不同块，不必把每个块画成一个新硬件模块。

对照[同页 F6](../gallery/papers/asplos-2025-pccheck.md#f6) 的整块 C₁／P₁，F7 用重复下标和交叠排布表达分块；上方 F5 则定位版本存在哪里。这里仅按已核原图中的标签与排布读对应关系：F7 没有带单位的时间刻度，块宽不能当实测耗时，图示三块不等于固定分块数或相等字节数；也不能从重叠本身推出加速比、持久化完成条件或崩溃恢复正确性。

[返回软件接口与运行时缩略图](#browse-software)

<a id="radshield-protection-boundaries"></a>
## 46. 软件容错：保护动作与条件边界分开标注

[![Radshield F3：软件动作、CPU／缓存／存储层次及可靠性边界](../gallery/assets/asplos-2026-radshield-F3-0dbdc0e17d6d4221.png)](../gallery/papers/asplos-2026-radshield.md#f3)

*固定样本既有原图 · Haoda Wang、Steven Myint、Vandi Verma、Yonatan Winetraub、Junfeng Yang、Asaf Cidon · ASPLOS 2026 作者托管出版社 PDF，含 1 页封面及 15 页正文，物理 p5 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/asplos-2026-radshield.md#f3) · [原文页](https://www.asafcidon.com/uploads/5/9/7/0/59701649/radshield.pdf#page=5)*

先沿 Program → Job 看任务拆分，再读 CPU／L1／L2／DRAM／Storage 的层次。绿色动作旁分别写 Replicate jobs to multiple cores、Flush caches、Monitor and inject quiescence；它们把软件保护动作定位到已有部件。DRAM 的 ECC 标为 Optional，Storage 则标 ECC；两条红色虚线旁分别注明 with ECC DRAM 和 no ECC DRAM 的 Reliability Frontier，不能忽略条件把两线合成一个通用边界。

介绍“软件机制放在既有硬件的哪里”时，可保留底层部件链，在另一种线型／颜色上写动作，并把可选硬件条件紧贴边界。这张图只显示角色、连接和动作位置：CPU 框数不等于必须使用的核心数，黑色双向箭头不提供带宽或时延，绿色箭头也不是一条按周期执行的完整时间线。可靠性边界的标签不能单独证明故障率、覆盖率或恢复正确性。需要继续读具体流程，可转同版 [F4 空闲期闩锁检测流程（物理 p6）](../gallery/papers/asplos-2026-radshield.md#f4)；这里不补写图外的检测或恢复保证。

[返回软件接口与运行时缩略图](#browse-software)

<a id="step-stream-buffer-shapes"></a>
## 47. 流式表示：形状、缓冲对象与参考输入分开画

[![STeP F3：Bufferize 与 Streamify 之间的缓冲对象、形状标记及参考流](../gallery/assets/asplos-2026-step-F3-36b36abc1a8dc2fb.png)](../gallery/papers/asplos-2026-step.md#f3)

*固定样本既有原图 · Gina Sohn、Genghan Zhang、Konstantin Hossfeld、Jungwoo Kim、Nathan Sobotka、Nathan Zhang、Olivia Hsu、Kunle Olukotun · ASPLOS 2026 冻结作者托管 ACM 排版稿，21 页，物理 p5，未断言与出版社文件字节一致 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/asplos-2026-step.md#f3) · [原文页](https://weiya711.github.io/publications/asplos2026step.pdf#page=5)*

上方 Bufferize 框写出 `tile_shape=(16,16)` 与 `bufferize_rank=2`，输入旁标 Stream Shape，输出旁标 `[2]`；中央 Memory 单独画出 Buff1 及其形状。下方 Streamify 有两个分开的入口：从上方转接的 Input，以及右侧标 `[2,D_reg]` 的 Ref.；输出向左，旁边保留新的 Stream Shape 和 S₂／S₃ 标记。读图时先认箭头端点和输入名称，不能因为页面从上往下排就把 Ref. 读成最后一步。

当设计问题涉及“同一数据怎样在流与缓冲表示间转换”时，可借这种画法同时保留算子参数、每条边的形状、内存对象和参考输入，避免只画一条没有类型的箭头。这里仅按可见标签识别对应关系，不为 S／D 标记增补图外语义；形状标记不是字节容量，重复方块不是时钟周期，连线不是芯片布线，也不能据图推断访问次数、同步协议或吞吐收益。需要看前置加载表示，可连读同版 [F2 片外张量流加载（同为物理 p5）](../gallery/papers/asplos-2026-step.md#f2)。

[返回流水线与跨层数据流缩略图](#browse-flow)

<a id="step-three-shapes"></a>
### 分支与汇合：给每种形状自己的标注行

[![STeP F6：从 Route 到 Merge 的双 expert 路径及三类形状标注](../gallery/assets/asplos-2026-step-F6-7c0e588c5053d0ff.png)](../gallery/papers/asplos-2026-step.md#f6)

*固定样本既有原图 · Gina Sohn 等 · 冻结的 21 页 ASPLOS 2026 作者会议排版稿，物理 p7；不声明与出版社 PDF 字节一致 · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/asplos-2026-step.md#f6) · [原文页](https://weiya711.github.io/publications/asplos2026step.pdf#page=7)*

图左明确区分黑色 Tensor、红色 Stream、灰色 Datatype (Tile)。Route 后保留 D₁／D₂ 两分支，经 Pack、Broadcast、Load Weight、Compute 与 Pack／Unpack，再在 Merge 汇合；输入与输出张量分别标 `[10,64]`、`[10,256]`，两份权重都标 `[64,256]`。解释形状变化时，可像这样把操作名放上方、不同类型的形状分行标注，并让分支在汇合前仍可追踪，而不只给每个框一个含义不明的尺寸。

[同文 F3](#step-stream-buffer-shapes)另画流与缓冲对象的接口；F6 是一个完整执行流程示例，阶段宽度不是实测时间，Expert 1／2 也不自动对应两台物理设备。不能把红色 Stream 标注当作整个 Tensor 的尺寸，或由条纹块估算实测利用率；本卡不补写路由策略、填充规则或吞吐结论。

[返回数据流缩略图](#browse-flow)

<a id="mage-debug-evidence"></a>
## 48. RTL 调试：用同名信号串起证据与修改位置

[![MAGE F3：原始 RTL、无检查点调试与有检查点调试的完整三面板案例](../gallery/assets/dac-2025-mage-F3-fc3ba6ea3abc8e6a.png)](../gallery/papers/dac-2025-mage.md#f3)

*固定样本既有原图 · Yujie Zhao、Hejia Zhang、Hanxian Huang、Zhongming Yu、Jishen Zhao · arXiv:2412.07822v1，2024-12-10，7 页作者稿，物理 p6；不冒充 DAC 2025 最终 PDF · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/dac-2025-mage.md#f3) · [原文页](https://arxiv.org/pdf/2412.07822v1#page=6)*

(a) 保留带问题的 RTL；(b) 日志只列 `mux_in` 的 11 次 mismatch 和首次发生的 time 50，随后修改 `mux_in[2]`，底部标 SIMULATION FAILED；(c) 日志还列出输入 `c=1, d=1`、实际 `1000` 与期望 `1001`，后续修改指向 `mux_in[0]`，底部标 Update Checkpoint／SIMULATION PASSED。沿相同信号名和下标读三面板，比只看灰色 Failure 与绿色 Success 更能知道案例对照了什么。

展示工具诊断案例时，可保留共同输入、日志里可核的实际／期望值、具体改动位置和结果，让读者逐项对应；不要把日志细节全部换成一个“反馈”框。这里的箭头串联案例步骤，不是目标电路连线；time 50 没有单位，不能改写为 50 个硬件周期或工具耗时。11 次 mismatch 不是 11 个独立 benchmark，单次通过也不能证明总体成功率、形式等价或所有输入下的正确性。若要了解工具角色分工，可再看同版 [F1 系统总览（物理 p3，保留既有面板／图注顺序不一致提醒）](../gallery/papers/dac-2025-mage.md#f1)。

[返回软件接口与运行时缩略图](#browse-software)

<a id="rights-trigger-location"></a>
## 49. 断言定位：触发点与错误点使用不同标记

[![Rights F1：代码行号、失败日志、规格与人工定位之间的对应](../gallery/assets/dac-2025-rights-F1-ceac754c43b7b57c.png)](../gallery/papers/dac-2025-rights.md#f1)

*固定样本既有原图 · Jie Zhou、Youshu Ji、Ning Wang、Yuchen Hu、Xinyao Jiao、Bingkun Yao、Xinwei Fang、Shuai Zhao、Nan Guan、Zhe Jiang · arXiv:2503.04057v1，2025-03-06，物理 p1；不冒充 DAC 2025 最终 PDF · CC BY 2.5，由已核验的同版 White Rose 稿件记录支持 · [完整署名、许可依据与裁切记录](../gallery/papers/dac-2025-rights.md#f1) · [原文页](https://arxiv.org/pdf/2503.04057v1#page=1)*

左侧 Code 的第 16 行用绿色标 Triggered，第 8 行用红色标 Logic error；右侧 Human deduction 的 Code Analysis 依次引用 16、11、13、6、7、8，颜色与左侧端点一致。Logs 与 Spec 各自有箭头进入分析框，代码也从左侧接入；Spec 中的 Ports／Function 保留为 `xxx`，图没有给出完整规格。

画定位案例时，可保持源代码行号，再在分析框引用这些行号，用不同标记区分“在哪里发现失败”和“哪里被指出有问题”。这里的编号是代码位置，箭头不是目标电路连接，也不说明硬件按 16→11→13 的顺序执行。图题框明确写 Human deduction，不能把这条人工分析示意当成模型实际生成的轨迹、修复成功率或形式正确性证明。与 [MAGE F3](#mage-debug-evidence) 对照，后者保留日志内容、改动和仿真结果，本图着重把报告位置映射回代码；两图不是同一任务或同一评估。

[返回软件接口与运行时缩略图](#browse-software)

<a id="compass-check-refine"></a>
## 50. 验证流程：检查对象、属性与细化回路分开画

[![Compass F1：初始污点方案、模型检查输出与伪反例细化回路](../gallery/assets/asplos-2026-compass-F1-9667122e96f92d53.png)](../gallery/papers/asplos-2026-compass.md#f1)

*固定样本既有原图 · Yuheng Yang、Qinhan Tan、Thomas Bourgeat、Sharad Malik、Mengjia Yan · 作者托管 ASPLOS 2026 Volume 2 ACM 会议排版稿，物理 p5；不声称与出版社文件字节一致 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/asplos-2026-compass.md#f1) · [原文页](https://people.csail.mit.edu/mengjia/data/2026.ASPLOS.Compass.pdf#page=5)*

左侧 Initial Taint Scheme 标 Low Precision／Low Overhead，接到 RTL Design + Taint Logic，再进入 Model Checker；Security Property 从上方单独输入。右侧保留 Unbounded Proof、Bounded Proof (timeout)、Valid Counterexample 三种文字，Spurious Counterexample 则位于下方回路旁，沿 Refine the Taint Scheme 返回插桩设计。①②③ 标注流程位置，没有时钟或耗时刻度。

画迭代验证工具时，可将“被检查的表示”和“要检查的属性”分入口，并在回箭头旁标明触发细化的结果，避免用一条无条件反馈线暗示所有结果都重试。这里按图上标签区分结果，不把 Bounded Proof (timeout) 改称无界证明，也不从回路推断固定迭代次数、必然终止或验证覆盖率。框图描述工具流程，不是目标芯片数据通路；Low Overhead 是初始方案的图内描述，不是这张图提供的性能测量。本例仅用于辨认验证流程的输入、输出与反馈条件。

[返回软件接口与运行时缩略图](#browse-software)

<a id="prism-queue-roles"></a>
## 51. 防护队列：存放角色、选择与条件出口分别标注

[![Loaded Dice F3：PrISM 三类队列与采样、选择、更新及缓解连接](../gallery/assets/isca-2026-loadeddice-F3-5d72b06fe12d364f.png)](../gallery/papers/isca-2026-loadeddice.md#f3)

*固定样本既有原图 · Jeonghyun Woo、Junsu Kim、Aamer Jaleel、Prashant J. Nair · arXiv:2605.17358v1，2026-05-17，17 页，物理 p4；不声称与出版社 PDF 字节一致 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/isca-2026-loadeddice.md#f3) · [原文页](https://arxiv.org/pdf/2605.17358v1#page=4)*

图把 Sampled Slot Queue (SSQ)、Sampled History Queue (SHQ) 与 Pending Mitigation Queue (PMQ) 分成三个有名称的对象；PMQ 进一步标出 Row ADDR／ACT CNT 字段。SSQ 一路经过骰子与 Select 接入 PMQ，另有 Intersection? 与 If intersection 标记；SHQ 通过 Update 指向 Updated SHQ。PMQ 右侧的 Mitigation → TRR/RFM 与红色虚线 ALERT 出口分开，后者旁边保留原图的队列满／计数条件文字。

画含历史状态和待处理状态的机制时，可先命名不同队列，再给转移路径标动作或条件，并将字段名放在存储对象内部。这里仅描述已有防护结构：骰子表达随机选择，不给出采样概率；彩色格的数量不等于实际队列容量，①–⑥ 不表示六个硬件周期。图没有测量轴，不能由路径长度、格数或 ALERT 符号推断开销、告警频率或防护保证。它属于既有“缓存、地址转换与 DRAM 系统”研究对象，新增的是该论文的精选入口，不是新增研究对象或原图覆盖。

[返回硬件资源缩略图](#browse-structure)

<a id="dram-zoom-levels"></a>
## 52. DRAM 层级：逐级放大时保留对象名与引线范围

[![ColumnDisturb F3：从 Memory Controller 与 DRAM Module 到 Bank、Subarray、Cell 和 Sense Amplifier](../gallery/assets/micro-2025-columndisturb-F3-4cba120faefb1d15.png)](../gallery/papers/micro-2025-columndisturb.md#f3)

*固定样本既有原图 · İsmail Emir Yüksel、Ataberk Olgun、F. Nisa Bostancı、Haocong Luo、A. Giray Yağlıkçı、Onur Mutlu · 精确 arXiv:2510.14750v2 扩展作者稿，2025-10-17，物理 p3；不声称与 MICRO 2025 出版社排版一致 · CC BY 4.0 · [完整署名、版本依据与裁切记录](../gallery/papers/micro-2025-columndisturb.md#f3)*

左侧 Memory Controller 与 DRAM Module 之间画出双向 Memory Channel；模块里保留 DRAM Chip、Bank 和 I/O Logic。向右的虚线把局部放大为 DRAM Bank，内部列 Row Decoder、Subarray 0…N 和 Sense Amps；再放大为阵列，最后分别指向 DRAM Cell 与 Sense Amplifier。单元小图还保留 Wordline、Bitline、Access Transistor 与 capacitor 的不同标签。

需要跨多个硬件层级讲结构时，可用对象名称和虚线范围保持“这一层展开的是上一层哪里”，让实际连接与放大引线采用不同形式。这里不把从左到右的排布读成一次访存的时间顺序，也不把虚线读成数据链路；阵列点数、Bank 框数和器件符号不能当作容量、尺寸、制程版图或电气参数。图只支持结构层级的识别，不证明访问时延、扰动效应或防护能力。本例属于既有“缓存、地址转换与 DRAM 系统”对象，新增的是该论文的精选入口。

[返回硬件资源缩略图](#browse-structure)

<a id="zkflex-software-array-core"></a>
## 53. 协同架构：软件流程、硬件阵列与局部构件分层

[![ZK-Flex F4：SW Optimizer、Hardware Accelerator 与 TCore Architecture 三层表示](../gallery/assets/dac-2026-zkflex-F4-45f3915265ca78ec.png)](../gallery/papers/dac-2026-zkflex.md#f4)

*固定样本既有原图 · Adiwena Putra、Cuong Manh Duong、Anh Quang Pham、Joo-Young Kim · 精确 arXiv:2606.03046v1，2026-06-02，物理 p3；不声称与 DAC 2026 出版社 PDF 字节一致 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/dac-2026-zkflex.md#f4) · [原文页](https://arxiv.org/pdf/2606.03046v1#page=3)*

左侧明确写 SW Optimizer (CPU)，流程框接入 Instruction Generator (Compiler)，竖直虚线将其与 Hardware Accelerator (ASIC) 分开。中间阵列上方是 Global Controller，下方是 HBM Controller 与 External Memory；图例分别标 TC、Ruche Routers 和 On-chip Mem.。蓝色粗箭头接到右侧 TCore Architecture，右侧另列三类 PE、Hierarchical Adder Trees、TCore Controller 与 Shared Memory。

当一张图必须同时交代工具和目标硬件时，可先用域标签和边界分开 CPU 软件，再保留阵列图例，最后用局部展开呈现核心组成。这里的编译器输出方向、阵列内部连接与 TCore 放大不是同一类关系；不能把全部框按左右顺序串成芯片流水级。Estimator／Selector 是软件侧框名，不是实测数据点；图中的存储容量和构件标记也不能单独证明利用率、执行时间或性能收益。本例仅读架构表示与边界，不据图讨论密码算法的安全性。它属于既有“专用加速器与可重构/存内计算平台”对象。

[返回硬件与工具缩略图](#browse-hardware-tool)

<a id="stackengine-pipeline-labels"></a>
## 54. 处理器概览：部件路径、窗口与阶段标注分开读

[![StackEngine F1：主流水线路径、Dispatch／Issue 标注及端口分流](../gallery/assets/micro-2025-stackengine-F1-170949b73328587d.png)](../gallery/papers/micro-2025-stackengine.md#f1)

*固定样本既有原图 · Silvan Niederer、Sandro Rüegge、Ali Hajiabadi、Kaveh Razavi · 留存的 17 页 MICRO 2025 会议排版作者稿，物理 p3 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/micro-2025-stackengine.md#f1) · [原文页](https://comsec-files.ethz.ch/papers/stackengine_micro25.pdf#page=3)*

沿中央实线，从 Opcache / Decode 到 Op Queue / IDQ，再经绿色 Stack Engine、分格的 Dispatch Window，进入 Scheduler，最后分到 Port 1…5。左侧另有 Dispatch 与 Issue 文字及虚线标注，分别指向 Scheduler 与端口所在位置；它们与中央的部件连接采用不同线型。

画目标硬件概览时，可把队列／窗口、功能块和出口端口画成不同形状，再将阶段名称放在旁边，避免把每个术语都画成一个串联模块。这里只按原图定位部件和标签：不能把左侧虚线当成已证明的绕过 Stack Engine 的执行旁路，也不能由窗口格数、向下箭头数或端口数量推断每周期吞吐、队列实际深度或指令时延。图没有指令轨迹与周期刻度，不能据此补出动态行为；本例只用于正常处理器结构的图法，不展开论文其他机制或攻击内容。研究对象仍是既有 CPU/GPU 处理器与执行构件。

[返回流水线与跨层数据流缩略图](#browse-flow)
