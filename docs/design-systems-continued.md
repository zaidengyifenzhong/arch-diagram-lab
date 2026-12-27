# 系统边界、协议与资源表示（续）

[设计精选总览](design-figures.md) · [按问题扫图](design-browse.md#browse-design) · [第一册](design-systems.md) · [第三册](design-systems-continued-2.md)

<a id="case-rill"></a>
## 141. Rill：用一个4 KiB页贯穿多个粒度与控制边界

[arXiv v1](https://arxiv.org/pdf/2612.40713v1) 全文仅两幅图，F1是实机部署的轨迹结果，F2是核心主机架构示意；大量其他量化对照放在 [Table 1–2（p2）](https://arxiv.org/pdf/2612.40713v1#page=2)、[Table 4（p5）](https://arxiv.org/pdf/2612.40713v1#page=5) 与 [Table 5（p6）](https://arxiv.org/pdf/2612.40713v1#page=6)，而非重复图。这是短系统论文中“核心机制图+一个动机结果图+精确表格”的范例。

### F2：跨层页回收与不对称搬运粒度

[![三列控制信号、host memory/ZRAM/SSD、page fault路径，红色p追踪单4 KiB页](../gallery/assets/arxiv-2026-rill-F2-45c20ba62724acf4.png)](../gallery/papers/arxiv-2026-rill.md#f2)

*样本外原图 · Rill · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-rill.md#f2) · [原文](https://arxiv.org/pdf/2612.40713v1#page=3)*

**先看图：** 为什么中间是2 MiB bulk eviction、512×4 KiB slots、up to 256 KiB CLW，但最右只恢复一个4 KiB页？红色路径是否每次都读SSD？

<details><summary>核对答案与画法</summary>

§3.1–3.3：agent活动与MGLRU页龄用于选择候选，NUMA deficit推动回收，spill/watermark控制写回。完整2 MiB huge page可批量逐页压缩为独立4 KiB索引的ZRAM对象，CLW把冷压缩对象打包成最多256 KiB顺序写；fault按p查其位置，若仍在ZRAM则解压该对象，若已写回则读含p的单4 KiB SSD block。红线追踪同一个逻辑页，不表示512页全部恢复、每次必经SSD或固定时间；控制虚线不是数据搬运。guest已验证的free pages handoff另见§3.4，F2没有画完整guest路径。

**选图建议：** 用三列将控制与数据分离，标同一对象及不同操作粒度；画清条件恢复分支并注明省略的guest协议，避免把箭头当成时序。

</details>

<a id="case-nexkv"></a>
## 142. NexKV：先给出远端存储硬件，再展开控制与数据布局

精确预印本 v1 共14幅编号图：F1、F2、F5–F7为非实验原图，F3、F4、F9–F14为定量证据；[F8 原文 p7](https://arxiv.org/pdf/2612.33383v1#page=7) 为接口签名，保留原文链接而非图库图卡。F1是拟采用的 S-JBOF 形态，§4.1测试台 BF2 的SSD却经 NVMe-oF RDMA 访问，并非直接挂接；F14的BF4一侧为投影，不是实测。

### F1：目标硬件系统抽象图

[![计算节点与 SmartNIC 管理 JBOF 的连接图](../gallery/assets/arxiv-2026-nexkv-F1-88432aab0c4ed9aa.png)](../gallery/papers/arxiv-2026-nexkv.md#f1)

*样本外原图 · NexKV · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-nexkv.md#f1) · [原文](https://arxiv.org/pdf/2612.33383v1#page=3)*

**先看图：** 绿色和橙色两个框的边界分别是什么？谁负责存储侧管理？

<details><summary>核对答案与画法</summary>

F1的绿色框含宿主CPU/DRAM、GPU及NIC，橙色框将SmartNIC与存储画在同一JBOF边界内；两侧通过RDMA连接。§2.2强调S-JBOF用嵌入式SmartNIC替代传统存储节点的主机CPU和DRAM，并非计算节点不再需要CPU/DRAM。§4.1实验台的SSD实际上不直接接BF2，而通过NVMe-oF over RDMA访问，因此不能把此示意当作实测物理连线。

**选图建议：** 硬件抽象首图先划节点边界、保留跨边界协议，之后单独交代实验配置差异。

</details>

### F2：SmartNIC内部资源框图

[![ARM、DRAM、加速器与PCIe和RDMA接口](../gallery/assets/arxiv-2026-nexkv-F2-7a2d609fcb244a46.png)](../gallery/papers/arxiv-2026-nexkv.md#f2)

*样本外原图 · NexKV · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-nexkv.md#f2) · [原文](https://arxiv.org/pdf/2612.33383v1#page=3)*

**先看图：** 图中哪些资源承担上下文选择，哪些提供数据移动路径？

<details><summary>核对答案与画法</summary>

§2.2说明嵌入式ARM和16–128 GB DRAM用于管理存储；F2中计算子系统内有ARM、DRAM和DMA/NVMe-oF等加速器，经PCIe根复合体和RDMA网络接口连接。图没有给出各模块比例、带宽或并发请求数。评分与索引实际分工需读F5及§3。

**选图建议：** 节点放大图保持硬件资源、控制接口和数据接口之间的关系，避免把方框面积误认作芯片面积。

</details>

### F5：系统方案与控制／数据流图

[![宿主调度及双带宽需求追踪器、SmartNIC上下文管理](../gallery/assets/arxiv-2026-nexkv-F5-ed96556399222822.png)](../gallery/papers/arxiv-2026-nexkv.md#f5)

*样本外原图 · NexKV · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-nexkv.md#f5) · [原文](https://arxiv.org/pdf/2612.33383v1#page=5)*

**先看图：** 主机的带宽预算与存储端的选择如何接起来？

<details><summary>核对答案与画法</summary>

§3.1、3.3及附录D：Host与JBOF两个需求追踪器分别考虑共享链路，取两侧份额较小者与需求之比形成预算；SmartNIC的Context Selector用索引及摘要选择KV页，向GPU流式取回。Context Store保存被驱逐上下文及评分元数据。F5不是每一步固定发生的时间线，具体的调用及完成条件见F8与附录D。

**选图建议：** 把控制决策和大数据路径分开表达，并标出两个争用域，而非只画一个远端KV方框。

</details>

### F6：分层数据布局图

[![上下文段内摘要区、KV区及两种页结构](../gallery/assets/arxiv-2026-nexkv-F6-8641d87eb7fe98d4.png)](../gallery/papers/arxiv-2026-nexkv.md#f6)

*样本外原图 · NexKV · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-nexkv.md#f6) · [原文](https://arxiv.org/pdf/2612.33383v1#page=5)*

**先看图：** 同一段为何同时画两种区域？摘要为何只出现0、6、42等层？

<details><summary>核对答案与画法</summary>

§3.2.1与3.3.2：512-token段为分配、索引及共享单位；每页16-token，故每层有32个KV页。摘要记每页key向量逐元素最小/最大值；默认每6层评分一次，复用接下来的5层选择，所以摘要区域与所有48层KV区域不是等量排列。段按1 MB块轮转跨SSD放置，但F6表示逻辑布局，不是每块SSD的物理位置。

**选图建议：** 用同一层号建立摘要与原数据的对应，局部页放大说明字段；若布局图不画物理条带，不把箭头当传输顺序。

</details>

### F7：混合索引结构图

[![路径压缩树、内联或哈希子项和段地址](../gallery/assets/arxiv-2026-nexkv-F7-ea60d5bd461effdc.png)](../gallery/papers/arxiv-2026-nexkv.md#f7)

*样本外原图 · NexKV · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-nexkv.md#f7) · [原文](https://arxiv.org/pdf/2612.33383v1#page=5)*

**先看图：** 为什么有的边只有一个段，有的压缩边包含多个段？

<details><summary>核对答案与画法</summary>

§3.2.2：共同前缀共享从根开始的路径，无分支链压缩成一条边；边内段的链式哈希和JBOF地址仍保留。低扇出节点在64字节节点中内联最多2个子项，高扇出用哈希表；图中颜色分别编码节点、哈希项及内联项，箭头表示结构指向，不是查找延迟或物理SSD连线。

**选图建议：** 索引论文可在同一局部例子中同时展示高扇出与长链，说明两种结构针对不同访问形状。

</details>

<a id="case-qtss"></a>
## 144. QTSS：一次编译与每次时间片的控制路径，以及目标区域映射

精确预印本v1共6幅编号图：F1–F3架构、时序示例、拓扑区域；F4–F6为实验原图。§5.1及表1分开本地16通道控制器（无QPU连接）直接测量的控制与脉冲生成、156-qubit QPU真实shot时间驱动的闭环仿真，以及其物理输出分布。不可将三类证据混称为完整156-qubit QTSS机器的实测。

### F1：系统控制架构及分层部署图

[![用户、编译服务器、设备本地运行时、FPGA控制器及云端备用路径](../gallery/assets/arxiv-2026-qtss-F1-74a2b56feaf599b2.png)](../gallery/papers/arxiv-2026-qtss.md#f1)

*样本外原图 · QTSS · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-qtss.md#f1) · [原文](https://arxiv.org/pdf/2612.31901v1#page=3)*

**先看图：** 哪些框是每作业一次，哪些是每个时间片执行？云端和本地FPGA为何并列？

<details><summary>核对答案与画法</summary>

§3.1把用户提交、准入前异位置编译数据生成与设备本地调度、增量装载分开。运行时持有队列并选择/放置，控制器以load/run/read驱动每qubit的核和共享时间片边界。左下Cloud Backend是在远程接口不开放区域控制时的替代实现，用组合电路提交；不是本地FPGA后续必须经过的阶段。§5.1实际16通道控制器连接数据转换器但不接QPU，156-qubit闭环评估借实测shot时间推进虚拟时钟。

**选图建议：** 将边界、执行频次和备用实现放在同一总图，相邻流程不必代表串行执行；实际平台条件另列。

</details>

### F2：可重定位门调度时序示例图

[![同一量子门程序在CZ为两单位和三单位位置的调度对比](../gallery/assets/arxiv-2026-qtss-F2-e5ba8114379870a0.png)](../gallery/papers/arxiv-2026-qtss.md#f2)

*样本外原图 · QTSS · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-qtss.md#f2) · [原文](https://arxiv.org/pdf/2612.31901v1#page=4)*

**先看图：** 为什么CZ时长从2变3，锚点门仍相同但开始时间表变了？

<details><summary>核对答案与画法</summary>

§3.2：输入仅固定门先后，ALAP调度使用每位置校准时长。Anchor门从每qubit表读取起始时刻，chained接着前一门执行。q0与q1第一个anchor仍为0、1；位置A后续为6、4，位置B改为7、5。不同位置的物理耦合器与时序数据在装载时绑定，指令顺序与anchor分类不变。横刻度是示例时间单位，非门实测纳秒或整个job时间。

**选图建议：** 用上下同一时间尺度并排展示变化前后，保持门类型标识、显式列变化的数据表，让读者看清机制不变量。

</details>

### F3：目标QPU物理拓扑与区域逻辑映射图

[![IBM Heron r2和Nighthawk r2拓扑上的半tile、unit tile、合并块与buffer qubit](../gallery/assets/arxiv-2026-qtss-F3-97d9d0436f961248.png)](../gallery/papers/arxiv-2026-qtss.md#f3)

*样本外原图 · QTSS · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-qtss.md#f3) · [原文](https://arxiv.org/pdf/2612.31901v1#page=5)*

**先看图：** 红、绿、蓝框是三种硬件类型还是资源分配粒度？灰色点是否必然永远不使用？

<details><summary>核对答案与画法</summary>

§3.4画基于HyperQ思想的区域划分，两种底层拓扑分别为4×4的16个reverse-C tile和12个2×2 tile。绿色半tile仅Heron；蓝为合并相邻tile的区域，包含其间qubit；灰色区通常用于隔离邻区，合并后可纳入区域。颜色表示逻辑分配粒度，不是新制造的物理单元或运行中测得串扰。图不说明所有区域同时执行，实际保真度需读表4等。

**选图建议：** 在同一底层连接图上叠逻辑区域和隔离边界，标明何时映射变化；不能只以线长推断门耗时或噪声。

</details>

<a id="case-agentfs"></a>
## 146. AgentFS：从有状态沙箱生命周期到持久提交边界

精确预印本 v1 共16幅编号图，4幅非实验原图（F1、F4–F6）及12幅实验原图（F2、F3、F7–F16），全部收录。

### F1：有状态任务生命周期流程图

[![RL rollout与迭代编码两种有状态沙箱生命周期](../gallery/assets/arxiv-2026-agentfs-F1-b04430f38ed611cf.png)](../gallery/papers/arxiv-2026-agentfs.md#f1)

*样本外原图 · AgentFS · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-agentfs.md#f1) · [原文](https://arxiv.org/pdf/2612.33321v1#page=3)*

**先看图：** 两行虚线返回路径分别回到哪一阶段？

<details><summary>核对答案与画法</summary>

上方并发任务先OCI admission、VM boot、seal，再1→N分支进入并行 rollout，retry 回到 LLM action；下方已有 snapshot、恢复并就绪后进入搜索/撤销，undo 同样回到 LLM action。阶段方块并不代表运行时间，Reward 与 Patch 是不同工作产物；图未给出实际分支数或失败重试比例。

**选图建议：** 用两条同层流程并排共享阶段语法，用虚线解释回边，并明确不同任务模式的输入与终点。

</details>

### F4：宿主与客户机系统架构图

[![AgentFS跨OCI admission、宿主共享层及per-sandbox状态与MicroVM的边界](../gallery/assets/arxiv-2026-agentfs-F4-aec8a66cb8e15dc0.png)](../gallery/papers/arxiv-2026-agentfs.md#f4)

*样本外原图 · AgentFS · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-agentfs.md#f4) · [原文](https://arxiv.org/pdf/2612.33321v1#page=4)*

**先看图：** 哪个组件只存在全局一份，哪个随沙箱扩展？线型区分什么？

<details><summary>核对答案与画法</summary>

左侧 admission 将OCI层去重并生成flat namespace，落入宿主全局 immutable pool；右侧每沙箱 CoW overlay、version cache、pre-zeroed journal 和 AsyncPublisher，经 vhost-user virtiofs 连接标准客户机内核。MicroVM 中 supervisor、CoW-Fork、proc obj 负责进程侧状态；实线数据与虚线控制/元数据区分路径。§3五个原语 admit/spawn/commit/rollback/gc 对应生命周期。图不证明真实驻留字节、无竞争或所有外部副作用可恢复；§5外部网络副作用另需补偿。

**选图建议：** 用全局/每实例及宿主/Guest双边界表达共享成本，图例分别标数据和控制，不把两台VM理解为物理服务器数。

</details>

### F5：磁盘日志与版本分支布局图

[![不可变前缀、追加区域、未提交尾部及32字节版本seal头](../gallery/assets/arxiv-2026-agentfs-F5-ed758c1538c273b6.png)](../gallery/papers/arxiv-2026-agentfs.md#f5)

*样本外原图 · AgentFS · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-agentfs.md#f5) · [原文](https://arxiv.org/pdf/2612.33321v1#page=5)*

**先看图：** 回退 v1 后为何不能覆盖原来 v2 所在的日志？

<details><summary>核对答案与画法</summary>

图上 epoch-1 在 off_1/off_2 已封存 v1/v2，未提交尾部崩溃时丢弃；回退 v1 借 SpareSegmentPool 预零化备用文件重命名进新 epoch，保留祖先前缀。32B header 8+4+8+4+8，含 magic、kind、length、payload CRC 与 header CRC/pad；§3.2 指日志段上限1GiB。O(1) 描述分支切段操作，不代表任意回放、数据写盘或GC均为恒定时间；§3.2轮转还有目录持久化。

**选图建议：** 用地址偏移、封存边界和斜线/虚线将存储状态与恢复动作分开；格式细节放局部展开。

</details>

### F6：持久提交临界路径与异步工作时序图

[![Agent提交fdatasync及AsyncPublisher后台元数据发布的重叠时序](../gallery/assets/arxiv-2026-agentfs-F6-0ad67294a2f481b6.png)](../gallery/papers/arxiv-2026-agentfs.md#f6)

*样本外原图 · AgentFS · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-agentfs.md#f6) · [原文](https://arxiv.org/pdf/2612.33321v1#page=5)*

**先看图：** 哪个节点返回 OK，为什么后面的 fsync 不在这条提交临界路径？

<details><summary>核对答案与画法</summary>

普通内联4KiB更新依次序列化delta、pwrite journal、fdatasync持久点、cache+return OK；后台 descriptor 排队、临时文件、fsync/rename/fsync(dir) 与 LLM 推理时间重叠。§3.2 大私有extent或进程状态超过阈值有先持久化extent的额外屏障；轮转亦需目录同步。seal自身携带恢复所需元数据，并非省略持久性工作。图的时间跨度是示意而非测量；不保证每次提交固定延迟。

**选图建议：** 采用双泳道、明确返回与耐久边界，异步后台活动并列而非删掉；特殊路径另在正文标注。

</details>

<details><summary>串图练习：日志已封存但描述文件尚未发布时崩溃，应该到哪里找证据？</summary>

F5 的未提交尾部与 F6 的 fdatasync 持久点给出了两个不同窗口。读 [§4.6（物理 p14）](https://arxiv.org/pdf/2612.33321v1#page=14)：作者报告 86 次 pre-fdatasync 进程终止恢复先前封存版本；1,114 次 post-fdatasync、AsyncPublisher 前终止恢复已提交文件。这两个分母相加为 1,200 次 daemon SIGKILL，而 [F16](experimental-system-performance-continued.md#agentfs-f16) 画的是恢复延迟和存储成本，不能从曲线推出正确性试验数量或断电验证。[§5（物理 p15）](https://arxiv.org/pdf/2612.33321v1#page=15) 又明确外部副作用不随本地沙箱回退。类比：本地项目回滚不会撤销已经推送的远端 GitHub commit；应分开核对本地、远端状态。这只是边界类比，不代表本项目使用 AgentFS。

</details>

<a id="case-coverpipe"></a>
## 147. CoverPipe：用时间泳道与传播路径解释流水通信

精确预印本 v1 共15幅编号图，2幅非实验原图（F1–F2）及13幅实验原图（F3–F15），全部收录。

### F1：流水并行调度与通信重叠示意图

[![1F1B四stage分别有计算、发送、接收泳道，显示残差重叠转发](../gallery/assets/arxiv-2026-coverpipe-F1-a74844a96419632d.png)](../gallery/papers/arxiv-2026-coverpipe.md#f1)

*样本外原图 · CoverPipe · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-coverpipe.md#f1) · [原文](https://arxiv.org/pdf/2612.36109v1#page=5)*

**先看图：** 数字1到7代表GPU编号、时间周期还是microbatch？附加通信为何绕过一个stage？

<details><summary>核对答案与画法</summary>

图中数字是microbatch ID，横向时间左→右，stage1–4各有comp/send/receive三流；浅蓝forward、浅绿backward，深蓝/深绿是新增残差传输。红箭头示例microbatch1，额外信息从stage ℓ直达ℓ+2，在ℓ+1计算时发送；反向梯度绕过对应计算。§3.2 条件是额外传输落进通信空闲窗口且不与主路径冲突才无额外stall。并非每个方块=固定毫秒；图为四stage示意，Appendix C 评估主模型8stage、8 microbatches×4序列。

**选图建议：** 画同一工作量的前后调度，用分离的计算/发送/接收泳道和统一微批编号追依赖；不以示意长度代替量化延迟。

</details>

### F2：跨stage身份路径传播对比图

[![完整传播、固定瓶颈子空间和输入自适应连续/绕行路径](../gallery/assets/arxiv-2026-coverpipe-F2-fb286c8b104f1419.png)](../gallery/papers/arxiv-2026-coverpipe.md#f2)

*样本外原图 · CoverPipe · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-coverpipe.md#f2) · [原文](https://arxiv.org/pdf/2612.36109v1#page=6)*

**先看图：** 不同颜色是否代表GPU或通信方向？跨越F的虚线能否证明全维无损？

<details><summary>核对答案与画法</summary>

F1–F3 是变换模块，图中行表示hidden directions，不同颜色表示输入。无压缩各方向保留直接identity path，固定低维压缩反复保护相同子空间；CoverPipe按每输入选主坐标，虚线表示跨过一stage的补充路径。§3.2 Eq.19 是主路径重建和上一额外信息的加和，额外坐标从未选分量取样；§3.3 强调扩展直接梯度覆盖而非每次传输都全维无损。证明梯度是否广泛还需F7/F12测量，图中色彩不代表实际张量值或物理线路。

**选图建议：** 同形状布局只替换各设计的传播边，明确颜色语义与虚线条件，便于比较哪些信息路径被保留。

</details>

<a id="case-sbox"></a>
## 148. SBox：系统调用快慢路径与可信边界

精确预印本 v1 共7幅编号图，F1为架构原图、F3–F7为实验原图；F2为威胁场景插图，仅保留[原文页](https://arxiv.org/pdf/2612.39046v1#page=5)，不计设计/实验原图。原图及裁切按CC BY-SA 4.0 共享，改编须沿用相同许可。

### F1：用户态拦截与可信快慢路径图

[![CPU、用户进程、内核和可信监控组件及快慢两条系统调用路线](../gallery/assets/arxiv-2026-sbox-F1-e3d76197784aad98.png)](../gallery/papers/arxiv-2026-sbox.md#f1)

*样本外原图 · SBox · 物理 p4 · CC BY-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-sbox.md#f1) · [原文](https://arxiv.org/pdf/2612.39046v1#page=4)*

**先看图：** 红绿路径中的数字是否可以跨颜色合并成一条时间序列？

<details><summary>核对答案与画法</summary>

§3.2 图示区分首次拦截 slow path（红色）和已处理调用 fast path（绿色），用户进程、CPU和内核是三种不同边界，蓝/粉为信任归属。可信用户态monitor与内核validator承担不同职责；数字仅表示各路径内部步骤。§3.1 假定monitor正确及底层可信，侧信道、硬件故障与fault injection不在评估范围内。图不能证明性能、安全性或所有应用兼容；表2与F3–F7是实证，威胁模型也需单独阅读。

**选图建议：** 把快慢路径编号分开，信任及执行层级用边框与图例编码；数字不是时间，安全证明和开销数据另列。

</details>

<a id="case-brace"></a>
## 160. BRACE：区分发送端控制路径、KV数据路径和离线训练

整体F3把offline profiling与sender/receiver实际运行分开；它先解释跨上下文KV重用的控制动作，随后[10张实验原图](../experimental/credits-arxiv-2026-brace.md)说明可靠性、预算、工作量、通信和真实服务容量不是同一尺度。

### F3：发送端规划与接收端KV修复的在线／离线数据流

[![发送端消息/特征、token scorer、distortion predictor、plan selector、KV/TEXT路径以及接收端selective prefill；下为离线profiling](../gallery/assets/arxiv-2026-brace-F3-36584e7f22806306.png)](../gallery/papers/arxiv-2026-brace.md#f3)

*样本外原图 · BRACE · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-brace.md#f3) · [原文](https://arxiv.org/pdf/2612.17590v1#page=4)*

**先看图：** 矩阵中的蓝格是否代表已经通过网络传来的KV？谁决定修复集合？

<details><summary>核对答案与画法</summary>

§2.1–2.4：蓝格是需在reader重算的token-layer cells，灰色复用；sender按context signature、token prioritization与cost预测在传输前选计划。TEXT只发token IDs，cache方案发sender KV；无cache的外部工具结果走TEXT。receiver按选定集合执行，不再次选择。离线模型和repair profile加载并不属于每次消息的传输成本。示意小柱只是priority不是实验数据。

**选图建议：** 用图例分开payload、online control、offline profiling、模型加载；动作矩阵轴标position和depth，不把重算格当成网络传输字节。

</details>

<a id="case-reflex"></a>
## 161. ReFlex：画清规格状态、实现状态与验证中间表示

F2展示标准精化映射，F4提出批处理反例，F5引入ghost log补齐逻辑效果并重组，F8将同一思路用于并发。另有[6张系统性能原图](../experimental/credits-arxiv-2026-reflex.md)用于区分验证开销和性能纠错；不是验证证明的替代。

### F2：抽象规格与具体状态的精化映射

[![Spec S0→S4与Impl C0→C6两行，虚线上映射](../gallery/assets/arxiv-2026-reflex-F2-151f04c6e629e416.png)](../gallery/papers/arxiv-2026-reflex.md#f2)

*样本外原图 · ReFlex · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-reflex.md#f2) · [原文](https://arxiv.org/pdf/2612.17672v1#page=3)*

**先看图：** C1→C2为何没有新增spec步骤，C2→C3为何跨了两个？

<details><summary>核对答案与画法</summary>

§2.2：C1/C2均映射到S1，为stuttering；C2→C3对应S1→S2→S3。单个代码步骤可对应零或多spec步骤。图是合法性关系示意，不暗示每箭头固定运行时间或物理状态机。

**选图建议：** 用两行不同符号保持抽象层次，映射用虚线、各自合法顺序用实线，明确零到多而非强制一一对应。

</details>

### F4：批量append/flush打破逐步对应的反例

[![上spec逐项HAE及ack，下impl分两批append后flush与ack2/4](../gallery/assets/arxiv-2026-reflex-F4-cc847f922333c67a.png)](../gallery/papers/arxiv-2026-reflex.md#f4)

*样本外原图 · ReFlex · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-reflex.md#f4) · [原文](https://arxiv.org/pdf/2612.17672v1#page=3)*

**先看图：** C2和S4都有四条entries，是否已经足以证明观察行为等价？

<details><summary>核对答案与画法</summary>

§3.1：C2尚未持久化确认，S4已发四个ack；C3虽同样完成四条，具体只发送ack2/ack4。中间状态和可观测消息历史均不同，直接逐步映射不成立。双行展示逻辑顺序而非物理耗时。

**选图建议：** 反例图保留共同状态字段及不同副作用，使读者能定位哪一约束失效，不只画优化前后功能框。

</details>

### F5：ghost log连接实现I/O与规约的事件重组

[![Spec、grouped、ghost log、Impl、I/O五行，按事件segment着色，抽象ack虚框](../gallery/assets/arxiv-2026-reflex-F5-e4c2d3b9964f3451.png)](../gallery/papers/arxiv-2026-reflex.md#f5)

*样本外原图 · ReFlex · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-reflex.md#f5) · [原文](https://arxiv.org/pdf/2612.17672v1#page=4)*

**先看图：** ghost log里的ack1/ack3是否是真实发送过的网络消息？

<details><summary>核对答案与画法</summary>

§3.2：I/O wrapper记录真实batch receive和ack2/4；ghost log将single-entry逻辑recv与append/ack记录下来，ack1/3虚框仅抽象send。重组须保留事件、replay等价状态与send-before-receive顺序，grouped段对应合法spec动作。标①对应实现/日志，②重组，③规格合法性，Close省略。ghost instrumentation编译时擦除，不是运行时新增日志网络成本。

**选图建议：** 用独立lane画证据边界，并按同一segment着色，虚框区分抽象事件；用编号指向不同证明义务，而非将grouped顺序当成执行时间线。

</details>

### F8：并发独立行锁、共享持久化及ghost log重组

[![两线程row1/2 lock, update, persist both, ack unlock，以及ghost log和grouped](../gallery/assets/arxiv-2026-reflex-F8-5ceac29868df7968.png)](../gallery/papers/arxiv-2026-reflex.md#f8)

*样本外原图 · ReFlex · 物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-reflex.md#f8) · [原文](https://arxiv.org/pdf/2612.17672v1#page=8)*

**先看图：** 两个线程共享persist，是否意味着它们需要一个全表互斥锁？

<details><summary>核对答案与画法</summary>

§4.4：A/B分别持有row1/2独立锁，各自维护local StateMatch；persist后ack和Close，IOMatch等共享条件以atomic invariant保护。grouped把同一更新事件相邻化，不表示实际互斥执行顺序。不能由横向距离推等待时间。

**选图建议：** 并发lane保留资源边界，把共享事件用跨lane标记、逻辑归组单放上层，颜色标对应事务而非时间。

</details>

<a id="case-ndguard"></a>
## 163. NDGuard：把硬件交接风险与应用决策边界分开

先从[原文F2总览](https://arxiv.org/pdf/2612.40881v1#page=2)识别DMA→VTCM→HVX解量化→HMX乘加→HVX输出读取的两处交接，再用F14看应用如何限制输出影响，最后对读[实验轨](../experimental/credits-arxiv-2026-ndguard.md)。

### F14：NPU代理应用事实与模型输出的决策隔离图

[![传感器事实经检索、belief、模型重排、gate、bounded merge得到发布决策，设备状态另由事实直达](../gallery/assets/arxiv-2026-ndguard-F14-fa8f1ed97aba99ff.png)](../gallery/papers/arxiv-2026-ndguard.md#f14)

*样本外原图 · NDGuard · 物理 p14 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-ndguard.md#f14) · [原文](https://arxiv.org/pdf/2612.40881v1#page=14)*

**先看图：** 蓝色NPU模型结果是否能直接改变plant state？gate是否等同重新推理？

<details><summary>核对答案与画法</summary>

附录C/F14：灰框为确定性程序，唯一蓝框是模型重排。gate检查引用事实是否由代码生成，merge限制模型调整排名的幅度；plant state与escalation只由事实决定。不是硬件流水线、不是对模型正确性的证明。与F12的逐层差异计数对读才能观察隔离效果。

**选图建议：** 用色区别不确定模块与确定模块；核心是画清旁路、输出范围与合并边界，别把事实验证画成硬件流水线。

</details>

<a id="case-stimforge"></a>
## 164. StimForge：把模拟器反馈闭环、训练树和推理路径分开

F1左侧是单个覆盖闭合run，中央为训练阶段停滞触发的分支树，右侧为归一化后信用分配；[F2](../docs/experimental-distributed-verification.md#stimforge-f2)才是实测训练耗时组成。

### F1：覆盖闭合RL：模拟器反馈、训练轨迹分支与奖励更新

[![三栏policy/coverage grader循环、停滞节点分支树、leaf reward归一及训练反馈，底部明确推理无树](../gallery/assets/arxiv-2026-stimforge-F1-058a8f436140e7d9.png)](../gallery/papers/arxiv-2026-stimforge.md#f1)

*样本外原图 · StimForge · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-stimforge.md#f1) · [原文](https://arxiv.org/pdf/2612.40530v1#page=3)*

**先看图：** 红虚线是把低覆盖testbench作为新起点继续执行吗？22个叶和≤66次模拟是不是推理成本？

<details><summary>核对答案与画法</summary>

§III：输入设计提示，policy写完整testbench，grader只收集DUT的block/expression/toggle/FSM覆盖；C为存在指标的均值。最多初始一次＋两次refine，只有最后testbench的reward。训练M=10独立run、L=2轮，每轮优先选覆盖最低的K=6停滞点，C<1且增益≤.01；不足6个时从非停滞点随机补齐。C<1用于分支，而reward分段阈值γ=.9，不是同一条件。分支从同Sk重写当前testbench，共享此前前缀；不是把失败testbench再追加为第四轮。22=10+2×6条run，每条至多3次模拟，66是保守上界，共享前缀可省调用。叶reward在完整树归一，共享prefix累计经过它的run advantage；推理仅单run，无树或训练奖励。示例60/85/70等数字非实验。

**选图建议：** 左面板表达闭环及观测，中央用树画共享前缀，右面板才画更新；明确每阶段重复次数和训练/推理边界，不混入硬件性能数据。

</details>

<a id="case-heterogeneity-dse"></a>
## 165. Heterogeneity DSE：搜索、合法性检查与目标体系结构评估的边界

F1把搜索策略、硬件配置合法性检查、等功率资源配置、模型中的计算和互连约束分开；[F2–F4](../experimental/credits-arxiv-2026-heterogeneity.md)展示解析模型得分、敏感性和搜索结果，而不是采购后集群实测。

### F1：异构AI/HPC解析设计空间探索框架与约束反馈

[![左搜索基线或LLM团队，中validator及解析器，右得分与方法学，拒绝和合法反馈路径](../gallery/assets/arxiv-2026-heterogeneity-F1-b8c04f31064eb8ff.png)](../gallery/papers/arxiv-2026-heterogeneity.md#f1)

*样本外原图 · HeterogeneityDSE · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-heterogeneity.md#f1) · [原文](https://arxiv.org/pdf/2612.39325v1#page=3)*

**先看图：** 图里planner、device specialist就是硬件设备吗？被拒绝的候选是否也消耗评估预算？

<details><summary>核对答案与画法</summary>

§III–VI：随机、hill climb、BO或LLM planner产生设计JSON；agent role是搜索程序，不是目标硬件。validator检查device/fabric、附着、功率，拒绝返回错误但计一次evaluation；合法进入等1MW provisioning及训练/serving/FP64/coupled的解析模型。Result含相对H100加权几何得分及各工作负载、瓶颈等；agent有更丰富反馈，随机基线只获标量分数。不同于目标模拟时序，校准范围有限。

**选图建议：** 用虚线标失败返回和计数，用分区图区别软件探索流程与待评估系统参数；如需硬件抽象还要另画真实partition、设备与fabric连接。

</details>

<a id="case-dertl"></a>
## 167. DeRTL：同一契约如何贯穿生成、测试与故障定位

F1总流程，F2明确模块级三契约和依赖，F3放大多级静态门及可执行IR验证；[实验F4](../experimental/credits-arxiv-2026-dertl.md#dertl-f4)比较完整度、token、修复和估计PPA。

### F1：契约驱动RTL生成、SMT测试与IR故障定位总览

[![左三契约，中RTL coder与SMT测试流，右候选RTL/IR trace对照及回放修复](../gallery/assets/arxiv-2026-dertl-F1-3b0ac44642c75b3c.png)](../gallery/papers/arxiv-2026-dertl.md#f1)

*样本外原图 · DeRTL · 物理 p2 · CC BY-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-dertl.md#f1) · [原文](https://arxiv.org/pdf/2612.40697v1#page=2)*

**先看图：** 绿色IR trace与橙色RTL trace是否由独立规格编写？失配后一律重新生成整个RTL吗？

<details><summary>核对答案与画法</summary>

§III：先从NL spec派生结构、协议、功能契约；静态lint后冻结，child先于parent生成。契约编译成可执行IR，既生成测试也输出参考行为；RTL与IR对同测试trace比较，失配定位到具体实例或连接后至多一次behavioral repair/candidate。共同契约可能共享语义错误，最终通过测试harness/等价校验需独立证据，图中RTL accepted只是本流程的接受。不是目标硬件结构。

**选图建议：** 用颜色分工具阶段，把并行的RTL执行和契约执行画到显式比较节点，区别内部接受与独立验证。

</details>

### F2：目标模块M的三契约共享标识及依赖上下文

[![左模块树与三种契约，右M局部结构/协议/功能、child summaries及文件索引至RTL](../gallery/assets/arxiv-2026-dertl-F2-43b6f6acd542b751.png)](../gallery/papers/arxiv-2026-dertl.md#f2)

*样本外原图 · DeRTL · 物理 p3 · CC BY-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-dertl.md#f2) · [原文](https://arxiv.org/pdf/2612.40697v1#page=3)*

**先看图：** 模块树的箭头是cycle级数据流吗？每个parent是否得到完整子模块实现作为固定上下文？

<details><summary>核对答案与画法</summary>

§III-B/C：SM指定端口与连接、实例及类型；PM约束输入接受、稳定、取消及顺序/延迟；FM指定计算、状态更新、输出，引用SM/PM事件及类型。共享identifier供静态checker核对。child先生成，目标M获得其验证契约、直接child summaries和依赖文件索引，必要时再查细节；不是多层硬件流水线或全量上下文拼接。

**选图建议：** 把逻辑依赖树和局部上下文并排，使用颜色保留跨文档标识符对应关系，区分可检索索引和已进入prompt的内容。

</details>

### F3：多IR静态门、SMT覆盖测试与实例回放修复图

[![三面板测试构造、行为检查、故障定位；共享test vector、契约执行与RTL仿真](../gallery/assets/arxiv-2026-dertl-F3-89f4f304819ba3ee.png)](../gallery/papers/arxiv-2026-dertl.md#f3)

*样本外原图 · DeRTL · 物理 p4 · CC BY-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-dertl.md#f3) · [原文](https://arxiv.org/pdf/2612.40697v1#page=4)*

**先看图：** SMT的SAT证明整个RTL正确吗？回放相符就能认定子模块没有任何问题？

<details><summary>核对答案与画法</summary>

§III-C/D/E、§IV-A：三契约静态lint及跨ID一致性检查后编译word-level transition IR；对覆盖目标用协议约束及B=8周期有界可达性生成SAT测试，8周期不满足计unsolved而非永远不可达。候选RTL再做静态门（至多一次静态repair）；RTL与IR同输入比较。当子实例输出被追踪到，记录完整输入历史并重放，如差异仍现则向child继续定位，若相符追parent连接/逻辑。若回放不确定则退出；至多一次行为修复并重新测试。非完整等价证明。

**选图建议：** 分测试构造、双执行验证、故障归因三个粒度，标注bounded条件和失败分支；不要用SAT或绿色接受箭头暗示规格证明。

</details>

<a id="case-gyres"></a>
## 170. Gyres：把文件系统模块依赖和证明抽象分别画出

先看[F1三种生成流程](https://arxiv.org/pdf/2612.32969v1#page=1)与[F2框架](https://arxiv.org/pdf/2612.32969v1#page=4)，再看[F3三栏插入操作代码](https://arxiv.org/pdf/2612.32969v1#page=6)及F4文件系统的实际模块层级。F1/F2图中人物图标来源未单独核实，F3为代码示例，三图仅链接原文。F5/F6置于[实验轨](../experimental/credits-arxiv-2026-gyres.md)。

### F4：验证模块依赖与五层抽象对照

[![memory/disk到block、WAL、page、file/dir、fs_ops模块及L1至L5抽象对齐](../gallery/assets/arxiv-2026-gyres-F4-40d7ade39ccc9668.png)](../gallery/papers/arxiv-2026-gyres.md#f4)

*样本外原图 · Gyres · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-gyres.md#f4) · [原文](https://arxiv.org/pdf/2612.32969v1#page=7)*

**先看图：** 图中memory与disk分支是否代表每次I/O都会同时访问二者？为何不画从fs_ops直达物理块？

<details><summary>核对答案与画法</summary>

§4.2/F4：上行一排概括模块组成，下面L1块设备、L2 WAL、L3逻辑页、L4 inode、L5系统接口是证明抽象。模块可依赖本层及更低层且无环；上层通过公开操作和保证复用下层证明，disk和memory图示不等于每次请求并行I/O。opaque隐藏表示但保留类型，internal不向上层公开；硬件原子块写、host I/O等环境假设仍需声明。该图不是时序图，也不能单独证明端到端正确性。

**选图建议：** 把模块框与抽象层标签对齐，标清箭头语义和公开接口边界；验证输入与运行时对象另图表达。

</details>

<a id="case-snapweave"></a>
## 171. SnapWeave：区分共享磁盘块、缓存页与私有映射

用相同层级对比基线与方案，再展开缺页路由、逆向索引回收，以及快照谱系。配合[实验轨八图](../experimental/credits-arxiv-2026-snapweave.md)判断共享机会与实际节省是否一致。

### F1：基线与跨快照页缓存共享层级对照

[![同一磁盘extent上两不同inode的重复page cache与canonical source共享](../gallery/assets/arxiv-2026-snapweave-F1-0bb22cc585ef3b16.png)](../gallery/papers/arxiv-2026-snapweave.md#f1)

*样本外原图 · SnapWeave · 物理 p1 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-snapweave.md#f1) · [原文](https://arxiv.org/pdf/2612.30388v1#page=1)*

**先看图：** 两快照在磁盘已共享extent，为什么左侧还需要两个p？右侧两个VM会互相看到写入吗？

<details><summary>核对答案与画法</summary>

§1/§2：Linux缓存按文件inode与offset索引，磁盘extent共用不等于缓存项共用。不可变快照的私有映射把缺页路由到相同来源S0的offset以共享干净页；guest写入通过MAP_PRIVATE CoW隔离，而不是开放共享可写内存。两个p是重复缓存，不代表磁盘块也重复；图没有量化节省。

**选图建议：** 同一对象粒度分四层画VM、page cache、文件和磁盘，保持颜色/标识一致；明确读共享与写隔离。

</details>

### F2：单VMA多来源manifest与缺页路由

[![两个VM的X1/X2默认快照，Y通过override指向共同S0](../gallery/assets/arxiv-2026-snapweave-F2-45bd6ae35de7507f.png)](../gallery/papers/arxiv-2026-snapweave.md#f2)

*样本外原图 · SnapWeave · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-snapweave.md#f2) · [原文](https://arxiv.org/pdf/2612.30388v1#page=5)*

**先看图：** Y和私有X1/X2是否必须每段建立一个VMA？图中是否做了实际内存复制？

<details><summary>核对答案与画法</summary>

§4.2–4.4：每guest memory region一个私有VMA；manifest默认snapshot file/base offset，override为区间与来源ID/offset。区间lookup路由读fault至对应source+offset，Y共用S0，X1/X2默认各自S1/S2。不是复制diff，也不要求每run独立VMA。readahead/fault-around必须限制在当前source run的边界，写入仍正常CoW。

**选图建议：** 画输入虚拟地址范围、默认/覆盖分支与共享底层资源；只画必要映射，不把箭头画成复制。

</details>

### F3：文件页回收的逆向索引与CoW分支

[![source S0 reverse index、布局复用、VMA A B C逐PTE确认](../gallery/assets/arxiv-2026-snapweave-F3-88ccd8c622b332c2.png)](../gallery/papers/arxiv-2026-snapweave.md#f3)

*样本外原图 · SnapWeave · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-snapweave.md#f3) · [原文](https://arxiv.org/pdf/2612.30388v1#page=6)*

**先看图：** 为什么C也注册了同一run却不能一起unmap？共享layout等同共享PTE吗？

<details><summary>核对答案与画法</summary>

§4.5：source file reverse index按file offset查matching runs，定位layout和各成员VMA中的候选地址；比较实际PTE是否仍指向被回收folio P。A/B还映射P所以清除PTE；C已变为CoW P′故跳过。相同layout只复用映射元数据，非相同PTE，CoW由匿名rmap处理。

**选图建议：** 把候选集合与最终状态检查分层画；用一个反例分支表达条件，不能把登记关系等同当前物理页关系。

</details>

### F8：快照谱系和实验分叉拓扑

[![根P分三支，A1进一步分叉D1/E1，A2/A3延续](../gallery/assets/arxiv-2026-snapweave-F8-d7e0c32c8b1d5c28.png)](../gallery/papers/arxiv-2026-snapweave.md#f8)

*样本外原图 · SnapWeave · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-snapweave.md#f8) · [原文](https://arxiv.org/pdf/2612.30388v1#page=9)*

**先看图：** Siblings、mixed progress、further branching对应哪些节点？箭头长度能解释耗时吗？

<details><summary>核对答案与画法</summary>

§6.2.2：siblings A1/B1/C1；mixed A1/B2/C1；further D1/E1/B2。新continuations从A1/A2/A3的20/40/60 calls或steps各自生成。D1/E1从A1分支，并非从A3。拓扑是实验成员的谱系而非性能时间线；Django与FreeCAD共用拓扑但重放长度分别十commands和二十steps。

**选图建议：** 实验分组依赖历史状态时先画谱系、再给数据分面，列精确节点组合；不以箭头长度编码未定义时长。

</details>

<a id="case-heterogeneous-diloco"></a>
## 172. Heterogeneous DiLoCo：异构集群的局部与全局通信分层

F1机制图描述leader收集完整pseudo-gradient，F2/F3把实验资源配置单独画出来。配合[实验轨](../experimental/credits-arxiv-2026-heterogeneous-diloco.md)区分收敛步数与实际训练时间。

### F1：不等规模集群的同步DiLoCo与leader收集

[![两层local optimizer组、500 steps后外层交换，右侧同步流程框](../gallery/assets/arxiv-2026-heterogeneous-diloco-F1-34d559e009fe6a36.png)](../gallery/papers/arxiv-2026-heterogeneous-diloco.md#f1)

*样本外原图 · HeteroDiLoCo · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-heterogeneous-diloco.md#f1) · [原文](https://arxiv.org/pdf/2612.39911v1#page=4)*

**先看图：** 组内GPU数量不同为何还能做全局all-reduce？图中一个outer optimizer是否说明由单台中央服务器执行？

<details><summary>核对答案与画法</summary>

§4.2–4.3：原Prime按相同shard的rank跨组同步，需要每组相同GPU数；新方案每组leader收集完整pseudo-gradient，与其他leader TCP all-reduce并向本组广播，局部FSDP与outer optimizer在组内执行。每500 inner steps一次跨组同步，组内仍有快速P2P通信。右框为逻辑流程而非单中央服务器，leader是组内单点失败。按GPU数缩放数据是吞吐近似，非任意不同GPU同速保证。

**选图建议：** 绘制本地/全局两种组边界，标outer周期和完整梯度对比shard，补充单点失败限制。

</details>

### F2：相同GPU数三种训练拓扑配置

[![FSDP八GPU、单组DiLoCo八GPU、双组DiLoCo四加四MI300](../gallery/assets/arxiv-2026-heterogeneous-diloco-F2-a8a83b78e2e27782.png)](../gallery/papers/arxiv-2026-heterogeneous-diloco.md#f2)

*样本外原图 · HeteroDiLoCo · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-heterogeneous-diloco.md#f2) · [原文](https://arxiv.org/pdf/2612.39911v1#page=6)*

**先看图：** 三配置GPU总数相同是否外部通信、优化器和训练条件也相同？

<details><summary>核对答案与画法</summary>

§5/F4：三组配置均8 GPU，FSDP每步组内同步，单组有local/outer优化，双组每500 inner steps交换pseudo-gradient（FP32/UINT8）。模型同类但算法结构不同；同节点容器模拟地理隔离，internet标注不是实测WAN。F4横轴是inner steps不是wall time。

**选图建议：** 配置图保持资源总数、组粒度和分面一致，另列通信/优化器差异与网络仿真条件。

</details>

### F3：跨vendor的同类型GPU组拓扑

[![AMD MI250四GPU与NVIDIA V100四GPU、500步同步](../gallery/assets/arxiv-2026-heterogeneous-diloco-F3-9044472aba50e6cb.png)](../gallery/papers/arxiv-2026-heterogeneous-diloco.md#f3)

*样本外原图 · HeteroDiLoCo · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-heterogeneous-diloco.md#f3) · [原文](https://arxiv.org/pdf/2612.39911v1#page=6)*

**先看图：** 能否从图推断单个FSDP组可以混合MI250/V100？

<details><summary>核对答案与画法</summary>

§4.1/§5：每组内部同一种GPU，组间交换pseudo-gradient实现vendor异构；在单FSDP组混合vendor仍需要兼容的通信原语和互连，本文不支持。图简化通信组，不给实测跨站带宽或墙钟速度。F5比较跨vendor与全AMD收敛，不能单靠拓扑证明速度。

**选图建议：** 在实验配置图标vendor和组边界而不是只标GPU数；区分跨组可互操作与组内混用。

</details>

<a id="case-moe-suika"></a>
## 173. MoE-Suika：压缩残差驻留与原生权重恢复的系统边界

[F1动机](https://arxiv.org/pdf/2612.32217v1#page=1)和[F6位域/解码示例](https://arxiv.org/pdf/2612.32217v1#page=5)混合了设计与量化bpw结果，暂留原文链接。F5拆分GPU/CPU边界，F8聚焦KV状态推进；[实验轨](../experimental/credits-arxiv-2026-moe-suika.md)已收录F2–F4/F7/F9–F16。

### F5：条件专家卸载的CPU/GPU系统架构

[![draft model预测、prefetch/slot管理、CPU sidecar bank、GPU cache/QS/恢复scratch与target](../gallery/assets/arxiv-2026-moe-suika-F5-a5a6bd31d9d10e3b.png)](../gallery/papers/arxiv-2026-moe-suika.md#f5)

*样本外原图 · MoESuika · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-moe-suika.md#f5) · [原文](https://arxiv.org/pdf/2612.32217v1#page=4)*

**先看图：** GPU cache命中是否就能直接用native expert？图中两种CPU bank是不是同时加载到RAM？

<details><summary>核对答案与画法</summary>

§3.1/3.4/§4：W4 draft预测候选；CPU离线构建两种布局，启动依据PCIe、cache slots与restore latency单选并pin一个bank。miss才H2D上传sidecar，hit仍从缓存sidecar与live Q,S恢复native scratch，每次调用都恢复。slot_free在restore完成、mlp_done在MLP读完成，因此两缓冲可不同步复用。lower bandwidth偏compact，高恢复需求偏parallel，具体需F4等数据验证。不是直接共享target MLP权重。

**选图建议：** 按CPU/GPU边界区分常驻draft、传输payload、缓存对象与暂态scratch；把选择策略的条件箭头与数据方向分开。

</details>

### F8：混合精度KV镜像增量同步

[![两轮token位置，target BF16 prefix、新delta与draft FP16 mirror/复用尾段](../gallery/assets/arxiv-2026-moe-suika-F8-a3f0a13ab4ad129e.png)](../gallery/papers/arxiv-2026-moe-suika.md#f8)

*样本外原图 · MoESuika · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-moe-suika.md#f8) · [原文](https://arxiv.org/pdf/2612.32217v1#page=7)*

**先看图：** 每轮是否把整段BF16 KV转换为FP16？虚线tail是不是已经验证提交的token？

<details><summary>核对答案与画法</summary>

§4：target BF16 KV、draft FP16 mirror已预分配（Qwen3 batch1 96KiB/token）；每轮verify只cast/appends m个新committed positions，丢弃拒绝tail，避免整段n_ctx重cast。O(m)指该项同步，不是模型推理复杂度；未提交的可复用tail不等同已提交prefix。横轴token position而非墙钟时间。

**选图建议：** 用前后状态条带标有效前缀、修改区域与可复用空间，箭头注明增量边界；实际显存与耗时另图。

</details>

<a id="case-perfguard"></a>
## 174. PerfGuard：把监控信号、目标策略和修复闭环分开

F1–F4先用反例说明监控、回退和采样权衡，F5界定PerfGuard概念，F6展开用户态/内核态运行时；F7/F8回到实验。参见[实验轨](../experimental/credits-arxiv-2026-perfguard.md)，F9–F19亦已全部收录。

### F5：运行时策略监控与修复的概念边界

[![kernel内其他策略、target policy及环境，PerfGuard property评估与repair反馈](../gallery/assets/arxiv-2026-perfguard-F5-1f914e5e91fa222a.png)](../gallery/papers/arxiv-2026-perfguard.md#f5)

*样本外原图 · PerfGuard · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-perfguard.md#f5) · [原文](https://arxiv.org/pdf/2612.29785v1#page=4)*

**先看图：** Property读取的是应用所有端到端延迟吗？箭头指向target policy是否意味着检测到问题必然切换到默认？

<details><summary>核对答案与画法</summary>

§3–4：G=(π,P,R)，P由OS-visible witness与阈值评估，目标是归因于target policy，而非只看应用端到端性能。R探索候选配置/实现，用同witness评价，若无改善保留原策略；attribution要求固定target输入/动作时witness独立于其他策略，correlation要求其他策略正常时witness改善不恶化端到端性能。非降级结论依赖stationary工作负载等条件，图只是概念接口。

**选图建议：** 画清被监控对象、信号源、判断及修复反馈、环境边界；另用故障反例与阈值图佐证归因。

</details>

### F6：PerfGuard编译、eBPF采样与运行时修复架构

[![PDL编译器、MonitorPlan IR、kernel eBPF probes/statistics store、daemon/store及repair](../gallery/assets/arxiv-2026-perfguard-F6-53a2a549a5d5c1b6.png)](../gallery/papers/arxiv-2026-perfguard.md#f6)

*样本外原图 · PerfGuard · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-perfguard.md#f6) · [原文](https://arxiv.org/pdf/2612.29785v1#page=7)*

**先看图：** 编号1–4是否是每次请求必经四级流水？用户态评估和内核采样为何分开？

<details><summary>核对答案与画法</summary>

§5.1–5.2：PDL经编译器生成monitor plan，附模板eBPF probes至kernel函数/tracepoints。采样统计在内核聚合，用户态daemon按eval period drain windows并结合procfs/sysfs写入store，P评估和R读取复用数据。R被violation触发，而非每个应用请求执行；采样window与eval period独立（示例2s窗/6s评估），平衡信息粒度与传输/评估开销。

**选图建议：** 用水平分界表示kernel/user-space，编号表示设计组件而非请求时序；标采样与评估两个时间粒度和条件触发。

</details>

<a id="case-mia-advisor"></a>
## 176. MIA：缓存移动时序、模型语义建议与运行时最终控制

F1用同一到达轨迹说明缓存移动的早晚风险，F2对比信息路径，F3举例调用语义，F4展示软提示融合和调度闭环。配合[实验轨](../experimental/credits-arxiv-2026-mia-advisor.md)F5–F13核对重放延迟、稳定性、实际事件、有限trace吞吐和容量反例。

### F1：分层KV cache共享替换与早晚迁移对照

[![HBM/RAM A/B/C三快照，offload/prefetch及时、过早、过晚六时间线](../gallery/assets/arxiv-2026-mia-advisor-F1-a37b54aec62cf331.png)](../gallery/papers/arxiv-2026-mia-advisor.md#f1)

*样本外原图 · MIA · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-mia-advisor.md#f1) · [原文](https://arxiv.org/pdf/2612.33167v1#page=2)*

**先看图：** 预取越早越好吗？颜色块宽度能直接用来估计传输毫秒数？

<details><summary>核对答案与画法</summary>

§2.2：HBM两个槽、RAM一个槽示意，C到达时offload B，再预测B将返回时offload A/prefetch B。相同Request1/2事件对齐，offload太早使cold hit、太晚占用HBM；prefetch太早抢驻留、太晚暴露restore stall。时间线无刻度，是条件示意，不是容量实测或stall统计。

**选图建议：** 同时画跨会话共享状态与同到达事件下迁移时序；对齐请求边界，区分transfers、resident、浪费驻留和真实stall。

</details>

### F2：KV控制的四种信息接口对照

[![runtime状态、工具统计、应用可编程KV接口、模型语义Hint四架构并排](../gallery/assets/arxiv-2026-mia-advisor-F2-842f42a7b263bfe4.png)](../gallery/papers/arxiv-2026-mia-advisor.md#f2)

*样本外原图 · MIA · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-mia-advisor.md#f2) · [原文](https://arxiv.org/pdf/2612.33167v1#page=3)*

**先看图：** 模型语义建议是否允许模型直接选物理缓存块或无条件驱逐？

<details><summary>核对答案与画法</summary>

§1–2.3：runtime only依赖本地state；statistical加入工具统计；programmable由harness传KV preferences到API；semantic advice则LLM输出结构化Hint经runtime statistics/calibration，最终KV scheduler仍管理HBM/RAM，非模型直接控制缓存。图表示信息路径，不是四方法共享同一测量。

**选图建议：** 同层级对比固定harness/model/infra框，突出新增信息方向和谁最终作决策。

</details>

### F3：同一工具的调用语义与性能特征映射

[![Bash示例status query、selected tests、full rebuild，对应Immediate/Short/Long](../gallery/assets/arxiv-2026-mia-advisor-F3-5b8cac4475c1e6d6.png)](../gallery/papers/arxiv-2026-mia-advisor.md#f3)

*样本外原图 · MIA · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-mia-advisor.md#f3) · [原文](https://arxiv.org/pdf/2612.33167v1#page=4)*

**先看图：** Immediate是不是所有git status都保证毫秒级完成？同tool名称能否作为完整预测？

<details><summary>核对答案与画法</summary>

§2.3/§3.2：三种命令仅是语义差异示例，并非实测时长；LLM描述op/scope/mode、soft window、confidence，whole build和后台handle返回语义不同。窗口是从dispatch起的总等待软预测而非确定界限。运行时融合历史与校准，故不以工具名字/LLM标签直接做物理调度。

**选图建议：** 用少量具体调用场景让抽象字段可理解，预估类别不应当作实际延迟或绝对保证。

</details>

### F4：模型提示-统计融合-在线校准-缓存调度闭环

[![generation grammar hint、tool statistics、feature fusion、return distribution和HBM/RAM](../gallery/assets/arxiv-2026-mia-advisor-F4-0e28fd3d9694b227.png)](../gallery/papers/arxiv-2026-mia-advisor.md#f4)

*样本外原图 · MIA · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-mia-advisor.md#f4) · [原文](https://arxiv.org/pdf/2612.33167v1#page=5)*

**先看图：** F_i(t)是剩余等待还是总等待？[10,120]是硬性超时吗？

<details><summary>核对答案与画法</summary>

§3.2–3.4 Eq1–3：Hint soft window从dispatch总wait，calibrated F_i是total-wait CDF，按已等待a且尚未返回条件化为G(r|a)=[F(a+r)−F(a)]/[1−F(a)]，未有效Hint或残差历史回统计prior；尾部分布仍可超窗口，不是[10,120]硬限。在线校准由completed wait误差更新。调度结合HBM usage、KV state与latency cost，只在收益超过其他session损害且通过安全检查时改变native行动。

**选图建议：** 用虚实箭头表示反馈/数据流程，标输出是总等待分布且运行时需条件化；物理offload/prefetch与提示本身分开。

</details>

<a id="case-rampmeter"></a>
## 177. RampMeter：从有限KV驻留画到亚稳态反馈与会话准入

[F1动机混合图](https://arxiv.org/pdf/2612.38927v1#page=2)保留原文链接。F2区分活跃和idle KV，F10解释positive feedback，F15给出会话准入机制。[实验轨](../experimental/credits-arxiv-2026-rampmeter.md)已收录F3–F9/F11–F14/F16–F23，共19张实验原图。

### F2：GPU KV准入约束与空闲会话host缓存

[![左A/B/C占据GPU KV、D等待；右A offload至host且返回reuse](../gallery/assets/arxiv-2026-rampmeter-F2-f6051aab8e8e1a55.png)](../gallery/papers/arxiv-2026-rampmeter.md#f2)

*样本外原图 · RampMeter · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-rampmeter.md#f2) · [原文](https://arxiv.org/pdf/2612.38927v1#page=2)*

**先看图：** A转移至host是否意味着其KV被丢弃？D何时才可进入？

<details><summary>核对答案与画法</summary>

§2.2–2.3：活跃请求增长占用HBM KV budget，D等活跃请求完成释放空间再准入。agentic session A工具等待时可从GPU offload到host，下一调用若仍缓存则restore复用而非重算；host pool满时才可能驱逐。图块宽高只示意时间和容量，未给绝对GB或延迟；独立call和跨call session不是同一资源生命周期。

**选图建议：** 绘制GPU/host分层、等待及恢复的状态条带，标清缓存迁移而非丢弃，并把请求与会话准入区分。

</details>

### F10：KV驱逐重算的亚稳态正反馈示意

[![new sessions burst进入环：活跃竞争、prefix evict、recompute、延迟、寿命延长](../gallery/assets/arxiv-2026-rampmeter-F10-fed7a00920488a73.png)](../gallery/papers/arxiv-2026-rampmeter.md#f10)

*样本外原图 · RampMeter · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-rampmeter.md#f10) · [原文](https://arxiv.org/pdf/2612.38927v1#page=7)*

**先看图：** 为何负载回落后仍可能不恢复？这个环是否意味着所有过载都必然永久崩溃？

<details><summary>核对答案与画法</summary>

§5.2：burst增加open sessions，当未来会复用的prefix被驱逐，后续call需prefill重算，GPU时间上升、latency延长、session更久不结束，进一步竞争pool并增加驱逐。负载回落后反馈可持续；依赖burst强度/持续、缓存大小与trace，F11–F14/F23量化不同条件，环本身不是永久或普遍崩溃的证明。

**选图建议：** 正反馈图让外部触发与内部持续循环分开，标变量方向与额外工作来源；用事件时间线和反例另行验证。

</details>

### F15：RampMeter会话准入和KV pressure估计架构

[![offline trace profile、open sessions KV×P(return)、新session gate、scheduler/engine/GPU+CPU KV](../gallery/assets/arxiv-2026-rampmeter-F15-09d4cf2f68cf7f0d.png)](../gallery/papers/arxiv-2026-rampmeter.md#f15)

*样本外原图 · RampMeter · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-rampmeter.md#f15) · [原文](https://arxiv.org/pdf/2612.38927v1#page=9)*

**先看图：** later calls为何绕过gate？KV pressure model是当前物理占用还是预测未来复用需求？

<details><summary>核对答案与画法</summary>

§5.3/§6 Eq1：S(t)=Σw_s(t)v_s；active/waiting calls权重1，idle用给定idle time未来24h内返回概率；v_s含最长已见prompt及预期增长，离线用与评估分离trace拟合。S+new demand>C_pool时仅延迟新session首call，later calls已计入需求且直接进scheduler，避免延长存量会话。add/remove instance是可向autoscaler发信号的扩展，非本文实测自动扩缩容保证；示意曲线不是真实概率数值。

**选图建议：** 在系统架构图明确估计量与观测量、准入边界（new vs later call）、反馈路径及执行器；实测保护能力另图。

</details>

<a id="case-short-prompts"></a>
## 179. ShortPrompts：缓存失效示意与三种负载生成契约

F1将亚稳态过程表示为四个KV池快照（作者明确注明机制示意，不是数据）；F3以一条会话举例三种turn释放规则。配合[五张实验原图](../experimental/credits-arxiv-2026-short-prompts.md)检查真实服务器的缓存冷却、恢复、统计分母，以及不同到达契约的反例。

### F1：KV池四状态与反馈失效示意

[![暖态、180s burst、原负载冷态、降载恢复；灰运行、绿idle cache、红burst、白空闲](../gallery/assets/arxiv-2026-short-prompts-F1-cede98514030f3b4.png)](../gallery/papers/arxiv-2026-short-prompts.md#f1)

*样本外原图 · ShortPrompts · 物理 p1 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-short-prompts.md#f1) · [原文](https://arxiv.org/pdf/2612.37815v1#page=1)*

**先看图：** 彩色块宽度能计算任一时刻的真实KV百分比？该图是否直接证明反馈链所有箭头？

<details><summary>核对答案与画法</summary>

图注明确 schematic, not data：条宽仅示意，step3约95%来自运行观测。§4.2 steps1/2/4总结观察，§5.2 step3/4的idle prefix寿命约0.9s是作者事后解释而非单变量控制机制模型。三分钟burst过去后原负载仍冷，降到λ=1后排空恢复；不能把初始/最终示意条宽或0.9s当普遍常数。

**选图建议：** 用同尺寸资源池状态快照表达占用、驱逐与恢复；标实测值来源和哪些/为何只是示意，另配时间序列F2。

</details>

### F3：三种session turn释放时序示例

[![第一reply灰条、计划turn2时间和reply结束虚线，对比closed loop/open loop/held](../gallery/assets/arxiv-2026-short-prompts-F3-b40c4f07df2a0ae7.png)](../gallery/papers/arxiv-2026-short-prompts.md#f3)

*样本外原图 · ShortPrompts · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-short-prompts.md#f3) · [原文](https://arxiv.org/pdf/2612.37815v1#page=6)*

**先看图：** 如果上一条回复比计划思考间隔更长，三种规则的turn2什么时候释放？open loop可表示真实代理吗？

<details><summary>核对答案与画法</summary>

§3.2/F3：closed等待reply结束再think gap；open按预定时刻释放，可能与前turn重叠；held取计划时刻和reply结束两者较晚，不再补think gap。横轴为说明用秒，非一次实测请求延迟。真实代理须读上一reply；open loop可使prefix仍在用从而命中，与closed不共享实际释放轨迹。TTFT从release计会漏掉尚未release的等待，须结合backlog。

**选图建议：** 把计划到达、依赖完成、实际release画成可比事件，区分等待/执行和测量起点；同一标称λ不代表等价依赖工作负载。

</details>

### 对读 RampMeter：同一个反馈故事，测量契约可以不同

**先看：** [RampMeter F13](experimental-inference-serving.md#rampmeter-f13)、[ShortPrompts F2](experimental-inference-serving.md#shortprompts-f2) 均画长时间KV与命中/失效指标。能直接对比两者「KV occupancy百分比」作为同一阈值吗？

<details><summary>核对答案</summary>

不能。RampMeter F13的物理GPU/CPU tier占用含保留的idle cache，即使健康也近满；open-session未来需求估计另画为pool比值。ShortPrompts §3.4/F2 的vLLM usage指标只计运行请求占池，idle cached prefix位于free-block queue，未计入usage。后者TTFT从释放时起算还遗漏依赖导致的release前等待；RampMeter F16/F18将准入等待计入TTFT。两篇一前一后绘出相似失效故事，但包含对象、时间原点与服务器、load regime不同，不构成相同容量边界的直接复现。

</details>

<a id="case-rushhour"></a>
## 180. RushHour：故障上下文、修复授权与执行正确性

F1画出login node、compute nodes与外部推理服务的结构及权限边界；F2用真实P-001案例说明future如何跨故障保持未完成、修复如何进入原allocation。配合[实验轨](../experimental/credits-arxiv-2026-rushhour.md)的四类失败终点和条件延迟分布。

### F1：工作流修复控制面与执行节点的结构图

[![login node上的workflow、router/WMS/records/policy/context/correctness checker/repairer，compute nodes的workers与environment reader，LLM外部服务](../gallery/assets/arxiv-2026-rushhour-F1-da4eaffec7c116cf.png)](../gallery/papers/arxiv-2026-rushhour.md#f1)

*样本外原图 · RushHour · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-rushhour.md#f1) · [原文](https://arxiv.org/pdf/2612.38027v1#page=3)*

**先看图：** LLM在图中能直接修改正在运行的WMS及共享集群状态吗？policy checker和correctness checker是否是同一验证？

<details><summary>核对答案与画法</summary>

§III：router包装Dask/Parsl/Ray的提交入口，返回future，失败时截获且不resolve。repairer由失败上下文生成提案，site+user policy checker逐项准入才提交；shell变体仅在私有副本及临时目录测试。执行后correctness checker依据固定输入、科学任务、输出校验、allocation和policy记录检查。worker可替换而pilot allocation可仍在，新资源超现allocation则重提；图为逻辑/部署边界非时延数据。

**选图建议：** 区分应用、调度控制与计算节点，提案箭头不同于批准动作，前置授权和事后正确性画为两个独立检查点。

</details>

### F2：真实P-001故障的修复序列和future依赖

[![LLM、workflow script、RushHour、WMS、workers、environment reader六泳道，failure/repair/recovery三阶段](../gallery/assets/arxiv-2026-rushhour-F2-0b412e875fe4fb3e.png)](../gallery/papers/arxiv-2026-rushhour.md#f2)

*样本外原图 · RushHour · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-rushhour.md#f2) · [原文](https://arxiv.org/pdf/2612.38027v1#page=4)*

**先看图：** 为什么worker失败之后trsm()保持等待？红reject回路、stop和approve会不会一起发生？

<details><summary>核对答案与画法</summary>

§III/IV-B：potrf失败而future未resolve，依赖它的trsm持有；诊断为TMPDIR路径过长，repairer提出替代环境设置，经policy checker批准后WMS在同pilot job内拉起workers并重提potrf，收到结果才resolve downstream。拒绝仅转下一轮，停止/预算耗尽为另一路径；不是同时发生。图有真实故障出处但无时间刻度，不能据竖直位置估修复时长。

**选图建议：** 用泳道分别标请求/返回、错误、分支和依赖future，明确allocation持续边界；时刻/耗时须另用测量图。

</details>

<a id="case-lpfid"></a>
## 181. LPFid：从补丁加载成功到修复一致性检查

F1用已公开、作者称厂商已修复的案例区分补丁模块含有代码与内核实际使用代码；F2把研究问题与证据位置映射到生成、交付、加载和独立参照链；F3画scope check的三次编译和候选分流。F5含机制和运行count混合，保留[原文物理p17](https://arxiv.org/pdf/2612.30076v1#page=17)链接。实验轨F4/F6/F7给分母、置信区间与工具链敏感性。

### F1：已修正公开案例的模块／内核关系示意

[![运行内核与已加载模块双栏，wrapper/clone及replacement表，红未使用/绿重定向](../gallery/assets/arxiv-2026-lpfid-F1-f47d373ca306690b.png)](../gallery/papers/arxiv-2026-lpfid.md#f1)

*样本外原图 · LPFid · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-lpfid.md#f1) · [原文](https://arxiv.org/pdf/2612.30076v1#page=2)*

**先看图：** 模块里包含修复代码且显示enabled，是否意味着运行路径必然已修复？

<details><summary>核对答案与画法</summary>

引言/F1：作者描述一个已公开并被厂商修正案例；左运行内核、右补丁模块，模块中有修正后的函数体但实际路由不使用，与另一个已正确重定向的函数对照。图表明模块存在不等于运行时实际调用；红/绿箭头表示此案例的语义，不是故障率或所有架构的表现。

**选图建议：** 把正在运行的实现和候选替代实现分栏，用同一入口和重定向表说明差异；状态成功标志另作证据。

</details>

### F2：修复生命周期与独立一致性检查结构图

[![source fix→生成器→module→shipped→running kernel，上游独立compile和kernel image进入LPFid检查，RQ标记](../gallery/assets/arxiv-2026-lpfid-F2-70385a6a1a6a5ad7.png)](../gallery/papers/arxiv-2026-lpfid.md#f2)

*样本外原图 · LPFid · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-lpfid.md#f2) · [原文](https://arxiv.org/pdf/2612.30076v1#page=3)*

**先看图：** 为什么先生成再加载的顺序不能代替独立参考？图内RQ1–RQ4是四个必须执行的阶段吗？

<details><summary>核对答案与画法</summary>

§1/§3：主链描述交付流程，副链用独立编译的patched source与目标kernel image校对module；scope/binding/position/immediate等是静态检查维度，输出每函数一致/差异而非安全性全部证明。RQ标签标研究问题所观察位置，非顺序阶段；加载确认仅说明accepted。不同工具链引入的差异可能导致误报（F7）。

**选图建议：** 主链和独立证据支路使用不同颜色，区分输入版本与运行状态，并明确check输出粒度。

</details>

### F3：三份编译产物计算变更范围的检查流程

[![O未修补、P修补、L保留行号修补，FΔ与Fm集合，line check和候选分类](../gallery/assets/arxiv-2026-lpfid-F3-58afc8d29148c73c.png)](../gallery/papers/arxiv-2026-lpfid.md#f3)

*样本外原图 · LPFid · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-lpfid.md#f3) · [原文](https://arxiv.org/pdf/2612.30076v1#page=9)*

**先看图：** FΔ不属于Fm的函数是否都是一个独立已确认缺陷？为什么要第三份编译？

<details><summary>核对答案与画法</summary>

§3.4.1/F3：O与行号保持的L用于比较代码差异，P检查移除line directives后与L等价，避免行号宏等构建差异干扰；FΔ是改动函数集合，Fm为模块替换表。FΔ∖Fm还需分类为不能替换的init/exit函数、notrace、规则排除或候选，后者人工和运行内核进一步核查。scope complete不说明binding正确，反之亦然；作者明确不覆盖特定side tables、patch state或LTO。

**选图建议：** 用可辨别的集合符号、编译版本与候选分支说明检查范围，不把候选筛选等同最终缺陷或完整证明。

</details>

### 原文对读：Async RL 中分配节点和权重版本间隙（仅原文）

[Asynchronous RL Done Right: Balance the Nodes Before Bounding Staleness](https://arxiv.org/abs/2612.39594v1) · [F1 p1](https://arxiv.org/pdf/2612.39594v1#page=1) · [F2 p5](https://arxiv.org/pdf/2612.39594v1#page=5) · [F3 p9](https://arxiv.org/pdf/2612.39594v1#page=9) · [F5 p11](https://arxiv.org/pdf/2612.39594v1#page=11) · [F7 p13](https://arxiv.org/pdf/2612.39594v1#page=13)。Kazuki Fujii 等，arXiv 2612.39594v1，PDF 38页、1,320,156字节、SHA-256 `1e90d67972cbe3c88aa18051c37446291513fe002b8f37fa75652e20ca2b1e5b`。版本页CC BY 4.0，但精确PDF首页含 NVIDIA © 2026 All rights reserved，许可文字冲突，因此仅原文链接，未复制图像或计入收录原图。

**先看图：** F2为什么FIFO中较老的数据可能被送回rollout，而不是更新trainer？F1/F5的maximum weight staleness相同，意味着实际训练样本年龄与每步耗时相同吗？

<details><summary>核对答案</summary>

§3/F2：rollout独立节点生成并评分prompt groups，trainer从FIFO取有效batch；权重版本差 S 超过Wmax的group重新生成。训练端每optimizer update广播权重。Eq2每步耗时近似训练和rollout阶段（含各自非重叠开销）两者的最大值，不是简单相加。F3用固定8节点改变train:rollout数量，Qwen3-4B 1:7 train-bound平均338s到2:6约157s（2.15×更新速率），3:5则rollout-bound约167s；标注的近似balance point由两时间曲线取得，并非另一个实测配置。Qwen3-30B-A3B未开R3时2:6和3:5约268s但前者更旧，R3改变rollout时间导致平衡点改变。

§5.2/F5：1:7中增Wmax，trainer速率仍是瓶颈，mean step time近似不变而实际训练数据staleness上升至有限buffer边界；2:6在Wmax≥4后约2.8–3.2，Wmax=2时约17% group被丢回重生成，耗时升至201s。误差棒为±1σ、shade为p10–p90，不是95%置信区间。F7用sample-level/token-level loss切换说明同数据staleness可出现不同准确率结果，乃所测配置的稳定性边界而非通用阈值。F4训练到目标的墙钟速度还取决于每步准确率改善，不只更新吞吐。

这与[HiVa-GRPO的训练预算对读](design-specialized-continued.md#case-hiva-grpo)共同说明：标称训练步数、采样rollout数量、分组有效性、实际版本间隙和墙钟时间彼此不同。画跨节点训练流水线应同时标物理节点比、FIFO/丢弃反馈、各阶段服务时间、实际数据年龄及独立收敛结果。两篇论文工作负载和任务不同，不作绝对性能比较。

</details>

<a id="case-macs-ssd"></a>
## 186. MACS：从SSD查询卸载到可编程片内数据通路

F1用同一查询对比传统计算存储与多site方法；F2说明逻辑查询依赖；F3展开实际设备内部抽象、RISC-V控制和带宽配置。F4为单site Helvara原型板照片，[原文p9](https://arxiv.org/pdf/2612.35765v1#page=9)仅链接，不入图库。

### F1：同Parquet-to-Arrow查询的传统计算SSD与MACS比较

[![host/device/flash 双图、f1/f2/f3位置、原始与处理数据、虚线控制流](../gallery/assets/arxiv-2026-macs-ssd-F1-e759659cfbf645fc.png)](../gallery/papers/arxiv-2026-macs-ssd.md#f1)

*样本外原图 · MACS · 物理 p1 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-macs-ssd.md#f1) · [原文](https://arxiv.org/pdf/2612.35765v1#page=1)*

**先看图：** 两个系统都在存储端处理数据，为什么MACS说能减少host介入？是否图里每条箭头都是一次PCIe DMA？

<details><summary>核对答案与画法</summary>

§1：同一查询f2读取Parquet metadata并协调，标准设备由host控制读取和卸载，f1/f3离线/firmware运行；MACS把f2移到Aggregation site，并让f1（过滤）靠近flash、f3（格式转换）靠近DMA沿数据路径处理。颜色区分raw/processed data、虚线是control；数字步骤是查询示例，不是每箭头一次实际DMA或测量字节。

**选图建议：** 固定应用与物理组件，比较控制放置和data path变化；保留图例、操作编号以及host/device边界，不将路径数量直接变成性能倍数。

</details>

### F2：Parquet筛选与Arrow生成的逻辑依赖

[![f2读footer与选择page，f1过滤值，f3向host写array；右Parquet row group及metadata](../gallery/assets/arxiv-2026-macs-ssd-F2-2722078be436db08.png)](../gallery/papers/arxiv-2026-macs-ssd.md#f2)

*样本外原图 · MACS · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-macs-ssd.md#f2) · [原文](https://arxiv.org/pdf/2612.35765v1#page=2)*

**先看图：** f2与f1/f3的虚线是数据在DRAM里的拷贝吗？处理的位置是否已由此图规定？

<details><summary>核对答案与画法</summary>

§2.1：f2读footer/page index判断哪些row group可能命中，f1读取/解码/过滤列a并识别匹配行，f3读取列b保留匹配行并写host Arrow buffers。紫色数据箭头与虚控制分开，图以逻辑依赖说明为何协调者也应靠近数据；F3才给硬件site映射。方框大小和连线不意味着必然一次内存读取或物理存储容量。

**选图建议：** 逻辑查询先明确元数据依赖、索引和输出格式，再在硬件图映射职责，防止把控制流和数据复制混画。

</details>

### F3：MACS多site硬件抽象与相对带宽配置

[![DMA、Aggregation、Interconnect、Flash、Device memory及PCIe；可编程core、configurable和fixed-function单元](../gallery/assets/arxiv-2026-macs-ssd-F3-d4a8f2afc9fa8f48.png)](../gallery/papers/arxiv-2026-macs-ssd.md#f3)

*样本外原图 · MACS · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-macs-ssd.md#f3) · [原文](https://arxiv.org/pdf/2612.35765v1#page=4)*

**先看图：** 图中1×、n×、≥3n×是否是实测链路Gb/s？Interconnect运行同样的RISC-V程序吗？

<details><summary>核对答案与画法</summary>

§3：PCIe前端设为1×，后端flash总能力n×，各site到device memory至少n×，连接Flash/Aggregation/memory的NoC cross-bandwidth至少3n×（设计尺寸关系）。DMA/Aggregation/Flash采用按site角色定制RISC-V控制及辅助固定/可配单元；Interconnect无这类core，为NoC路由。默认NVMe可沿存储路径转发，offload可在内部经过Aggregation或循环而不达host。§7仍需集成各site原型，不把这张结构图及标称比率说成完整可用SSD测得带宽。

**选图建议：** 架构图把计算放置、存储和连接画在一条实际I/O路径上，标带宽的相对参考；不同site是否可编程及设计目标和原型验证分别表达。

</details>

<a id="case-sisyphus"></a>
## 187. Sisyphus：live agent轨迹和CPU性能计数的可重复回放

F2以同一CPU执行框图叠加live与replay两种模式，突出模型网络替换与CPU实际执行。与[实验轨](../experimental/credits-arxiv-2026-sisyphus.md)F1动机、F3回放验证与F4–F6前端/微架构诊断对读，F7–F11补齐内存层级、地址转换、进程域、核数与跨ISA分析。

### F2：live与replay执行架构、域边界和验收

[![蓝live run、橙replay、Trajectory Recorder、Model Gateway、CPU harness/tool domain、Replay Engine/Profiler](../gallery/assets/arxiv-2026-sisyphus-F2-12d788054d021c5e.png)](../gallery/papers/arxiv-2026-sisyphus.md#f2)

*样本外原图 · Sisyphus · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-sisyphus.md#f2) · [原文](https://arxiv.org/pdf/2612.31724v1#page=4)*

**先看图：** Replay是否把CPU工具也模拟掉了？两种颜色的1–4编号是否指同一次连续的8步？

<details><summary>核对答案与画法</summary>

§5：live Model Gateway转发LLM调用并记录响应与完整响应延迟，同时CPU实际执行harness及工具；replay在无外部网络的新容器中返回录制响应并保留延迟、工具仍在真实CPU执行。流程编号分别属于两种运行，非连续8步。验收最终代码patch与官方测试evaluation result都等于live run；不控制工具自身时序波动。此外harness代码域、tool calls（含in-process）与profiling分开，不代表独立硬件。

**选图建议：** 记录/回放图用同一硬件边界、不同线型或颜色标替换的外部依赖，并画结果验收和测量入口；不要把软件recorder当周期精确硬件模拟。

</details>

<a id="case-loop-xpu"></a>
## 189. Loop.xpu：从循环模型的硬件抽象到跨循环批处理与共享内存运行时

F1以三组冲突提出问题，F2将模型、token时间序列与移动SoC硬件边界并排，F6逐项映射设计机会，F7汇合成生成主路径和系统支持。对读[实验轨 F3/F5/F11–F18](../experimental/credits-arxiv-2026-loop-xpu.md)；F4 混合内存示意与测量，仅保留[原文 p4](https://arxiv.org/pdf/2612.32117v1#page=4)。下方 F8–F10 展开细节；实验轨 F11–F14 整体性能与分解、F15–F18 消融及参数扫描均已整理。

### F1：跨循环投机的三种瓶颈问题图

[![三段挑战：错误候选、NPU变批成本、重复前缀和workspace、GPU/NPU共享LPDDR](../gallery/assets/arxiv-2026-loop-xpu-F1-c3a82bf1249420aa.png)](../gallery/papers/arxiv-2026-loop-xpu.md#f1)

*样本外原图 · LoopXPU · 物理 p1 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-loop-xpu.md#f1) · [原文](https://arxiv.org/pdf/2612.32117v1#page=1)*

**先看图：** 为什么候选接受率高也可能不加速？图中的idle workspace是否代表真的并行执行？

<details><summary>核对答案与画法</summary>

§1/§3：C1 draft匹配最终预测才有用，NPU batch 4→5与5→6的增量成本不同；C2候选共享已提交前缀、动态graph各自预留workspace造成容量冗余，但串行graph不同时使用scratch；C3每loop各KV历史，NPU decoding和GPU KV selection竞争共享LPDDR带宽。条带与箭头是问题示意，不是容量、时延或实测带宽（实证F3–F5）。

**选图建议：** 动机图在同一系统对象上把具体冲突、代价及发生条件可视化，后续每个设计模块应能对应一项证据；不要在示意条长度上读数。

</details>

### F2：LoopLM 共享权重、跨循环token调度与异构SoC抽象

[![(a)共享Transformer权重/各loop KV；(b)loop×step对齐及reject/flush；(c)CPU/GPU/NPU/LPDDR/UFS/VTCM](../gallery/assets/arxiv-2026-loop-xpu-F2-ce7010eb7a779eb3.png)](../gallery/papers/arxiv-2026-loop-xpu.md#f2)

*样本外原图 · LoopXPU · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-loop-xpu.md#f2) · [原文](https://arxiv.org/pdf/2612.32117v1#page=3)*

**先看图：** 共享权重是否表示KV cache也共享？(b) s3三行是三个独立输入并行吗？

<details><summary>核对答案与画法</summary>

§2：同一stack反复执行R个loop，中间hidden state与每loop KV不同，计算RL个逻辑block却只存L个物理layer权重。早loop draft先执行后续token，final loop核验；同一步batch含不同token、不同loop深度，同权重共享投影但各行因果mask/KV独立。例s3三行，s5 reject后flush衍生draft，正确token hot后两步无commit；最终按顺序提交。图(c)抽象共享DRAM/Flash与Hexagon HVX、HMX、VTCM、DMA，不是板级拓扑和峰值硬件带宽；CPU/GPU/NPU图标表示计算资源。lossless保持serial greedy输出要求已保留状态与verified prefix一致、相同计算和attention context，数值差异除外。

**选图建议：** 背景图把数学抽象、时序和物理资源并排并让同一token读者可追踪；明确何物共享、何物独立、何时回滚，不把step编号当ns。

</details>

### F6：三类异构执行机会的对应图

[![CPU反馈/时延profile、graph与KV复用、GPU/NPU流量和近似早层筛选](../gallery/assets/arxiv-2026-loop-xpu-F6-72a8e85ad3d4eedd.png)](../gallery/papers/arxiv-2026-loop-xpu.md#f6)

*样本外原图 · LoopXPU · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-loop-xpu.md#f6) · [原文](https://arxiv.org/pdf/2612.32117v1#page=5)*

**先看图：** 异构机会图是否已经给出完整软件架构？早期筛选KV后verification还用同一子集吗？

<details><summary>核对答案与画法</summary>

§3.4：CPU依据verification feedback和NPU profile择候选深度/分支；NPU recurring shape支持graph缓存，顺序执行允许共workspace，分支共享前缀且各loop预填合法区域；GPU异步用recent keys评分，近似模式在早loop选择KV block，verification仍用完整上下文。图未说明反馈阈值、缓存key、同步发布、回滚，F7–F10展开。流量条仅示意，不代表重叠百分比。

**选图建议：** 让每项机会对应前面的瓶颈图与实测证据，再汇到统一架构；不把设计机会当已验证性能结论。

</details>

### F7：Loop.xpu 整体生成路径与系统支持架构

[![上层CPU admission / NPU batch-shared stack/readout，下层shape plan/KV bank和GPU bitmap，反馈及profile](../gallery/assets/arxiv-2026-loop-xpu-F7-e6aa65dec25ef395.png)](../gallery/papers/arxiv-2026-loop-xpu.md#f7)

*样本外原图 · LoopXPU · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-loop-xpu.md#f7) · [原文](https://arxiv.org/pdf/2612.32117v1#page=6)*

**先看图：** 哪些是每步主路径，哪些是异步支持？Loop2 promote是否就等于final commit？

<details><summary>核对答案与画法</summary>

§4：CPU先组required ready rows再选draft，NPU从形状相关graph执行共享Transformer，早期输出可promote候选，final-loop才commit verified prefix。下层缓存plan共享临时workspace，speculative state保存在各loop已有KV bank预留槽；prefill local view。GPU仅近似模式异步评分历史KV（recent keys代理、sampled layers），发布有效bitmap供早loop；deeper verification仍full-context。但早loop裁剪可改变hidden state，全量verification不能保证等同serial greedy；GPU可禁用而其他两机制保留。图中profile、mask和verification feedback是不同类型控制/状态边，不是全部物理总线。

**选图建议：** 系统总览要分主生成流与资源/状态支持层，标CPU/NPU/GPU角色、异步发布、候选promote和commit差异；用虚实线区分反馈及条件路径。

</details>

### F8：草稿接纳深度、宽度与暂时提升状态流程

[![上方required/optional batch rows及profile，中部depth copy/width branch，下方provisional promotion与commit](../gallery/assets/arxiv-2026-loop-xpu-F8-18921923fd78bf52.png)](../gallery/papers/arxiv-2026-loop-xpu.md#f8)

*样本外原图 · LoopXPU · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-loop-xpu.md#f8) · [原文](https://arxiv.org/pdf/2612.32117v1#page=7)*

**先看图：** Loop2选中alternative是否可以马上提交？生成多个候选后是否一定把下一批填满？

<details><summary>核对答案与画法</summary>

§4.1：先required rows，依据profile Δ(B)=T(B+1)−T(B)和反馈考虑可选draft；depth取prompt、已提交或provisional路径中最近一次最长suffix match，匹配≥g且copy不超Ls等约束；loop1 mismatch截断依赖后续，但copy仍要final-loop验证。没有copy时才考虑breadth，logit-gap阈值按batch成本区域，并分别积累promotion反馈/cooldown；alternative仅一batch，≥3 loops时parent loop2可选、2 loops在final验证选；promotion只暂定，最终按序commit。默认g=2，可变3，图中的cost line不是测量曲线。

**选图建议：** 流程图同时画资源占位、决策边界、失败回退和最终验收；把不同反馈回路分颜色，不把中间确认写成提交。

</details>

### F9：缓存plan、共用workspace及每loop KV地址状态

[![签名κs与compatibility；plan hit/miss、共享arena/offset；reserved tail membership、prefill局部view与readout](../gallery/assets/arxiv-2026-loop-xpu-F9-aa879988eb1cf2dd.png)](../gallery/papers/arxiv-2026-loop-xpu.md#f9)

*样本外原图 · LoopXPU · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-loop-xpu.md#f9) · [原文](https://arxiv.org/pdf/2612.32117v1#page=7)*

**先看图：** 为什么工作区可由ΣWi降到maxWi，是否意味着所有KV也共享？在tail满、plan不兼容时如何回退？

<details><summary>核对答案与画法</summary>

§4.2：κs=(B,U,O,b)分别batch大小、逻辑序列数、需词表投影行数、KV view base；还核对input/KV extent/readout。兼容plan顺序执行，独立scheduler与offset但临时物理buffer可按maxWi；持久KV及metadata不在该workspace，buffer类型/数/容量不匹配则slot invalid、退主scheduler。KV按R个C槽bank，首bank尾部δ暂存alternative，所有loop普通context上限C−δ；membership共享parent历史，reject清transient并free，promote迁到普通槽但仍暂定，tail full动态placement。prefill逐chunk做完R loops，兼容单loop view按G粒度对齐，mixed loop保留general；readout仅需要的行。

**选图建议：** 用地址映射、槽位占用、状态生命周期与回退共同描述存储设计；共享临时空间与持久状态分画，不用共享框声称容量零成本。

</details>

### F10：近似KV异步评分、位图双缓冲与回滚

[![顶部NPU/GPU重叠示意和触发规则，下方64-token block summary、recent-key proxy、top-K与双缓冲atomic swap](../gallery/assets/arxiv-2026-loop-xpu-F10-b697a642af7faab2.png)](../gallery/papers/arxiv-2026-loop-xpu.md#f10)

*样本外原图 · LoopXPU · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-loop-xpu.md#f10) · [原文](https://arxiv.org/pdf/2612.32117v1#page=9)*

**先看图：** bitmap 0是否删除KV？rollback时如果GPU旧结果还没回来，NPU必须等待吗？

<details><summary>核对答案与画法</summary>

§4.3：GPU只读sampled layers的cached keys，64连续token block完成后求dequant key均值并缓存summary；最近至多16 keys均值作query proxy，不等待真实query；score含非负对齐和λ幅值，保留sink/recent/top-K中段。inactive buffer生成后atomic swap，NPU读latest valid，刚附加位置可见；bitmap 0仅mask，KV仍存。rollback使相关summary和bitmap失效、弃旧待处理请求/结果、重算refresh；无valid bitmap先full attention不等待。budget内skip/stride或block completion refresh限制共享DRAM访问；仅approximate mode早loop，verification full context但不能保证数值或greedy等价。

**选图建议：** 异步图画生产者/消费者、实际存储与可见mask、发布原子边界、回滚失效和fallback；重叠时间示意不写实测百分比。

</details>

<a id="case-edge-loop-spec"></a>
## 190. EdgeLoopSpec：跨循环共享 KV 和流水线的 DRAM 访问边界

F2在同一4-LI模型上比较pipeline与draft-then-verify，F4把硬件数据路径同测量链分面，F5展开early exit、proposal/copy和共享page selection。与[实验轨 F1/F6–F12](../experimental/credits-arxiv-2026-edge-loop-spec.md)对读。F3仅公式图，[原文 p3](https://arxiv.org/pdf/2612.34918v1#page=3)；F7–F12能耗、容量与质量取舍均已整理。

### F2：共享权重与 per-LI/共享KV的流水线访存对照

[![上24层堆栈复用4LI；下LoopSpec和DtV八步相同一错draft示例、访问数/accepted tokens](../gallery/assets/arxiv-2026-edge-loop-spec-F2-a7d04c7aaf1fe66d.png)](../gallery/papers/arxiv-2026-edge-loop-spec.md#f2)

*样本外原图 · EdgeLoopSpec · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-edge-loop-spec.md#f2) · [原文](https://arxiv.org/pdf/2612.34918v1#page=2)*

**先看图：** LoopSpec共享权重后是否天然减少所有DRAM访问？8步对应8个接受token吗？

<details><summary>核对答案与画法</summary>

§II/III-A：LoopSpec每step上不同token位于不同LI，例八步权重8次/5接受=1.6，per-LI KV读取26/5=5.2，若共享则8/5=1.6；wrong draft重启流水线。DtV先LI1拟5个draft、其余LI验证，八次weight/4=2，KV 8/4=2（共享前后均读1 cache/step）。共享KV减少两者存储，但只在pipelined schedule中减少每step重复读多个cache；最后LI KV跨loop读需微调恢复准确性，首部及最近敏感token仍per-LI。数字是示意访问次数/已接受token，不是GB/s、周期或实际trace均值。

**选图建议：** 固定LI数、统一decode step横轴和相同错误事件，列各step资源访问数与接受token数，区别平均访存次数、存储容量和实际测量。

</details>

### F4：目标边缘SoC硬件映射与测量/分析流程

[![左LPDDR5X内权重/页minmax/KV高低位、CPU controller与GPU SM/L2；右输入矩阵及计数、时延、整板功耗、accuracy汇合](../gallery/assets/arxiv-2026-edge-loop-spec-F4-a328418873e4dbd6.png)](../gallery/papers/arxiv-2026-edge-loop-spec.md#f4)

*样本外原图 · EdgeLoopSpec · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-edge-loop-spec.md#f4) · [原文](https://arxiv.org/pdf/2612.34918v1#page=4)*

**先看图：** CPU speculation controller和GPU CUDA/Tensor cores的分工是什么？右图board power是GPU kernel energy吗？

<details><summary>核对答案与画法</summary>

§IV：Jetson AGX Thor共享128GB LPDDR5X、峰值273GB/s，CPU14 cores做speculation controller，GPU20 SM做CUDA kernels。图示首4与末128 per-LI敏感token、其他共享，4高bit与2低bit分置；页min/max供页评分。右侧输入模型、方法、context、precision；同GPU batch1，LongBench decode phase循环至少30s、至少3 runs平均，每100ms读整板输入功率（含28.4W idle），吞吐=accepted tokens/run duration，J/token=mean power/throughput。DRAM accesses由访问量计数，accuracy另7 benchmarks；Eq(1)连接分析而非实际hardware wire。MAXN且GPU固定1575MHz。

**选图建议：** 硬件抽象图标存储、数据流和计算单元；相邻分面画测量输入、计数器与分析口径，别把整板功耗误写GPU局部功耗。

</details>

### F5：共享KV的早退、提议复用、分页选择联合机制

[![上pipeline含early exit和queued final-LI pass、proposal/copies；下per-LI分页并集与shared selection](../gallery/assets/arxiv-2026-edge-loop-spec-F5-10e7581b0d4ec14a.png)](../gallery/papers/arxiv-2026-edge-loop-spec.md#f5)

*样本外原图 · EdgeLoopSpec · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-edge-loop-spec.md#f5) · [原文](https://arxiv.org/pdf/2612.34918v1#page=4)*

**先看图：** early exit跳最后LI后该token最后LI的KV也不再计算吗？每LI选3/6 pages为何总读5/6？

<details><summary>核对答案与画法</summary>

§III-B–D：早退需LI2/3预测相同且LI3 top1概率≥阈值，敏感token保6-bit；不做最后LI即时验证可改变输出，但该token最后LI K/V仍入队，在另一token到最后LI时补算，正好已经读6-bit。仅无token到last LI的step才以低bit节省访存。图(a)proposal “is”避免重启，copies “Red Sea”延长，8 step接受10 token，weight8/10=.8；KV用6-bit等价读量6.7/10=.67，不是GB。图(b)每LI各自选3页，读4组并集5/6；(c)按各query汇总score统一3/6页，每LI看同一子集。页为16 token、KV仍存在DRAM，不是eviction；静态offline选择有净能效的draft sets，不是每step动态最优。

**选图建议：** 把跳过计算、延期补状态和避免额外访存分别画；页选择用同一页阵列与查询连线显示并集，不把每query固定比例当总读比例。

</details>

### 对读：同样写“共享 KV”，究竟共享谁的状态？

**先看图：** 将 [Loop.xpu F9](../gallery/papers/arxiv-2026-loop-xpu.md#f9) 与 [EdgeLoopSpec F2](../gallery/papers/arxiv-2026-edge-loop-spec.md#f2)、[F4](../gallery/papers/arxiv-2026-edge-loop-spec.md#f4) 放在一起。两个系统是否都是把 4 个 loop 的 KV bank 合并成一个？如果只看术语“共享”，会错读哪个实验的内存分母？

<details><summary>核对答案和原文</summary>

- Loop.xpu §4.2 [物理 p8](https://arxiv.org/pdf/2612.32117v1#page=8)：KV 依然按 loop 划分 bank，相同 loop 的 fork 共享已提交的 prefix；compatible graph 顺序复用临时 workspace。Full 在受测输入比较 serial greedy，Sparse 额外裁早期 loop 的注意力。
- EdgeLoopSpec §III-A [物理 p3](https://arxiv.org/pdf/2612.34918v1#page=3)：通常让全部 LI 使用末 LI 的历史 K/V，通过蒸馏微调恢复准确性，敏感首尾位置保留 per-LI entries；early exit 可影响输出。F3 的 C 表示每步读取的 cache 数，不是 runtime workspace 数。
- 由此，Loop.xpu [F14](../docs/experimental-inference-serving-continued.md#loopxpu-f14) 的三类 runtime buffer allocation（MiB），与本篇 [F1](../docs/experimental-inference-serving-continued.md#edgeloopspec-f1) 的每 accepted token 流量和驻留权重/KV（GB）不是同一分母。也不是同一芯片、相同上下文或相同精度设置的直接比拼。

**画法：** 先明确状态所有者（loop、token、branch、graph），再画何物真正共用、何物仍分离、何时验证和释放。相同词汇不能替代状态映射。

</details>
