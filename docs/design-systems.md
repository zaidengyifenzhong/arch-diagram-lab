# 系统边界、协议与资源表示

[设计精选总览](design-figures.md) · [按问题扫图](design-browse.md#browse-design)

<a id="overview"></a>
<a id="1-架构总览位置映射搬运分开画"></a><!-- legacy heading -->
## 1. 架构总览：位置、映射、搬运分开画

[![PIPM · ASPLOS 2026 · 样本外补充 F6：点击查看完整图、来源和许可](../gallery/assets/asplos-2026-pipm-F6-4ba81c7e9fa7bba7.png)](../gallery/papers/asplos-2026-pipm.md#f6)

*已显示原图 · CC BY 4.0 · [署名、来源与修改说明](../gallery/papers/asplos-2026-pipm.md#f6)*

<a id="pipm-topology-evidence"></a>
<a id="先定位内存再选择要数的事件"></a><!-- legacy heading -->
### 先定位内存，再选择要数的事件

[![PIPM F1：主机本地 DRAM 与 CXL 共享内存节点的硬件边界](../gallery/assets/asplos-2026-pipm-F1-fd20fca07ac1a5b5.png)](../gallery/papers/asplos-2026-pipm.md#f1)

*复用原图 · 16 页 ASPLOS 2026 作者稿，物理 p2 · CC BY 4.0 · [署名、精确来源与裁切说明](../gallery/papers/asplos-2026-pipm.md#f1)*

F1 先区分主机本地 DRAM 与 CXL 共享池；双向箭头表示链路，不是一次请求的先后或实测带宽。画这类论文时，先给资源命名，再用下列不同数据图回答不同问题：

| 想知道什么 | 直接看原图 | 不能混读 |
|---|---|---|
| 多少迁移反而增加整体执行时间？ | [F5：有害迁移占比，p4](experimental-components.md#pipm-f5) | 分母是迁移事件，不是耗时或请求数 |
| 访问有多少命中本地主机内存？ | [F11：模拟本地命中率，p10](experimental-components.md#pipm-f11) | 未命中还可能去另一主机；不是 F5 的互补比例 |
| 总时间及其组成怎样变化？ | [F4：归一化执行时间，p4](experimental-components.md#pipm-f4) | 不能由上面两个百分比推算时间损失 |

F5 与 F11 比较的方案和统计事件不同；同名工作负载不保证访问量、迁移量或配置相同，不能逐柱相减。

**原图：** PIPM，16页 ASPLOS 2026 作者固定 Git 稿，[F6 p5](../gallery/papers/asplos-2026-pipm.md#f6) → [F7 p6](../gallery/papers/asplos-2026-pipm.md#f7) → [F9 p8](../gallery/papers/asplos-2026-pipm.md#f9)。F6 全局表选目的主机，局部表给本地地址；F7 更新映射不等于搬完一页，F9 才以条件化事件解释缓存行移动。

**画法：** 先圈主机与 CXL 节点的归属，给表项和应用数据不同的名称；为查询、映射更新、实际迁移标不同动词。总览只保留跨边界接口，具体条件放到 F9 式局部机制图；大量字段用表格，不把每一位挤进总览。

**反例：** 把更新目录的箭头画成整页传输，会误导读者以为选择主机就立即迁移。框是目标系统组件，不应混入运行模拟器的宿主进程。

<a id="pipm-resource-events"></a>
<a id="对读原图资源位置与迁移事件不能共用一种箭头"></a><!-- legacy heading -->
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
<a id="2-pipeline数据与反馈不共用一个模糊箭头"></a><!-- legacy heading -->
## 2. Pipeline：数据与反馈不共用一个模糊箭头

<a id="chiplet-boundaries"></a>
[![DICE PHY F1：封装视图放大为 CCD、IOD、PHY 与 Mem Ctrl 的连接](../gallery/assets/isca-2026-dicephy-F1-d575c7e9879a13b4.png)](../gallery/papers/isca-2026-dicephy.md#f1)

*固定样本既有原图 · arXiv:2607.24221v2，物理 p1 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/isca-2026-dicephy.md#f1) · [原文页](https://arxiv.org/pdf/2607.24221v2#page=1)。*

**可借鉴的标注：** 先画封装范围，再放大 CCD 内的核心／缓存、IOD 上的 Mem Ctrl，并在两端都标 PHY，让资源归属与跨芯粒边界一眼可查。F1 的连接说明目标体系结构，不是宿主 gem5 的线程或进程；线长不表示延迟，四个 CCD 也不是性能验证。下方 F4 再展开一次传输的数据与反馈，避免在总览里堆满逐拍步骤。

[![DICE PHY · ISCA 2026 / arXiv v2 F4：点击查看完整图、来源和许可](../gallery/assets/isca-2026-dicephy-F4-25eb5384717827f2.png)](../gallery/papers/isca-2026-dicephy.md#f4)

*已显示原图 · CC BY 4.0 · [署名、来源与修改说明](../gallery/papers/isca-2026-dicephy.md#f4)*

<a id="dice-model-parameters"></a>
<a id="模型总览数据表示与参数依赖分开画"></a><!-- legacy heading -->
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

<a id="3-时序协议消息顺序与状态分支分两张"></a><!-- legacy heading -->
## 3. 时序／协议：消息顺序与状态分支分两张

<a id="bridge-synthesis-panels"></a>
<a id="先分开怎样构造与构造出了什么"></a><!-- legacy heading -->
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
<a id="对读原图从消息泳道转到状态分支"></a><!-- legacy heading -->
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
<a id="4-局部机制与表示不要让字段图冒充完整预算"></a><!-- legacy heading -->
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
<a id="模型与访问硬件把存放边界画出来"></a><!-- legacy heading -->
### 模型与访问硬件：把存放边界画出来

[![LVM F7：处理器核心与主存之间的硬件部件、模型和页表项](../gallery/assets/micro-2025-lvm-F7-07ace1bb2e10e1a8.png)](../gallery/papers/micro-2025-lvm.md#f7)

*固定样本既有原图 · Kaiyang Zhao 等 · 留存的 MICRO 2025 历史精确稿，物理 p9 · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/micro-2025-lvm.md#f7) · [原文页](https://www.pdl.cmu.edu/PDL-FTP/BigLearning/kzhao-MICRO25.pdf#page=9)*

Processor Core 外框内先列 Exec Units 与 I/D Caches，再在 MMU 内区分 L1／L2 TLB、LVM Walk Cache 和 LVM Page Table Walker。Main Memory 另有自己的外框：右列是 Data Page、Model Page、GPT Page，左侧放大 model 与 PTE 的表示，并用虚线与页面对应。模型中的 `a`、`b` 与 `M` 标签不能因为画成小框，就当成处理器内新增的执行单元。

解释一种表示怎样落到系统中时，可先用这种“部件容器＋存储页面＋局部放大”的组合，再连接[同文 F4／F8 的地址关系与字段](#representation)：字段图回答存什么，本图回答位于哪一侧、由哪些具名部件连接。①–③可以帮助定位图中连线，却没有时间刻度；本卡不据编号补写缓存命中条件、完整访问序列、内存请求数或时延，也不把框的面积当成芯片面积或页容量。

[返回硬件结构缩略图](design-browse.md#browse-structure)

<a id="lvm-insertion-before-after"></a>
<a id="前后对照保留对象身份再标改变的位置"></a><!-- legacy heading -->
### 前后对照：保留对象身份，再标改变的位置

[![LVM F5：Before 与 Out-of-bounds Insertion 的完整双面板](../gallery/assets/micro-2025-lvm-F5-0bdcf9b856116199.png)](../gallery/papers/micro-2025-lvm.md#f5)

*固定样本既有原图 · Kaiyang Zhao 等 · 已登记精确 MICRO 2025 作者稿，物理 p8 · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/micro-2025-lvm.md#f5) · [原文页](https://www.pdl.cmu.edu/PDL-FTP/BigLearning/kzhao-MICRO25.pdf#page=8)*

两面板保留 Virtual Address Space、Model₀、M 与底部条目阵列；(a) 标 500／1000，(b) 另用橙色标出 1030 和 Insert，并保留 Minimal Insertion Distance 括注、Expanded GPT 与编号①②③。需要同时说明“输入范围哪里变了”和“相关结构哪里扩展”时，可固定这些共同参照，再以局部颜色和标签突出差异，不必把整个结构重新画成另一套系统。

与[同文 F4／F8](#representation)的地址映射、字段表示分开读：本图是一个插入前后示例。线长、块宽及编号不能给出复制字节数、真实内存地址、执行周期或插入代价；也不能仅凭图证明所有越界插入采用同样处理。本卡只解释可见变化，不补写最小距离的计算规则或物理搬移过程。

[返回状态与表示缩略图](design-browse-runtime.md#browse-state-cards)

<a id="workflow"></a>
<a id="5-方法工作流抽样对象与测量边界另画"></a><!-- legacy heading -->
## 5. 方法工作流：抽样对象与测量边界另画

[![LoopPoint · TACO 2026 · 样本外补充 F2：点击查看完整图、来源和许可](../gallery/assets/taco-2026-looppoint-F2-b5924a78d7c491e0.png)](../gallery/papers/taco-2026-looppoint.md#f2)

*已显示原图 · CC BY 4.0 · [署名、来源与修改说明](../gallery/papers/taco-2026-looppoint.md#f2)*

**原图：** LoopPoint，25页 TACO 2026 扩展作者稿，[F2 p5](../gallery/papers/taco-2026-looppoint.md#f2) → [F4 p13](../gallery/papers/taco-2026-looppoint.md#f4)。前者沿循环限定区段选择代表性工作，后者用 ROIperf 描述真机测量的起止边界，不是结果曲线。

**画法：** 工作流框写输入产物、选择动作和去向；用不同标签区分真实执行、trace 与详细模拟。测量边界在单独时序图写出程序起止、ROI 起止和计数器读出，别让“选择区间”隐含测量已完成。

**再看评估：** [F9 完整实验原图](experimental-validation.md#looppoint-f9)把少模拟的指令量（Theoretical，排除自旋指令）与相对全应用模拟的实际耗时缩减（Actual）并列；二者不等同，也不是目标硬件提速。[同一扩展稿 §7.2，物理 p18–19](https://raw.githubusercontent.com/alenks/alenks.github.io/027cf9c84a73616667a9c349c733a39cd4e334da/pdf/looppoint_taco2026.pdf#page=18)定义这些口径。F2 解释区间如何进入模拟，F4 解释真机计数边界，F9 不验证 F4 的区间对齐是否正确。

**反例：** 将宿主执行步骤画成目标硬件拓扑，或把时间线的宽度读成实测。若关心样本权重和汇总公式，用表格／公式补证据，不把数字全塞入流程框。

<a id="simulator-vs-rtl"></a>

[F5 原图：阵列 → 单个 PE → 阶段函数与顶层连接](../gallery/papers/isca-2025-assassyn.md#f5)用同名端口对应硬件数据流与高层表示；这些面板不是执行时间轴，也不是性能验证。


[新增 F7 原图：阶段调用怎样降低到 FIFO 与事件](../gallery/papers/isca-2025-assassyn.md#f7)补足工具总览到运行实现的一步：transform/lower 箭头是编译改写，不是硬件连线或周期时间轴。

<a id="6-仿真工具与硬件实现同一语义不是同一个结构"></a><!-- legacy heading -->
## 6. 仿真工具与硬件实现：同一语义，不是同一个结构

**先看图回答：** 哪一张解释“这一周期先做什么”，哪一张解释“信号连到哪里”？`wait_until` 未满足时，事件是否已被消费？

<a id="assassyn-target-and-tool"></a>
<a id="先看-f2目标流水线怎样对应到两种表达"></a><!-- legacy heading -->
### 先看 F2：目标流水线怎样对应到两种表达

[![Assassyn F2：目标五级流水线与事件模型、RTL、周期轨迹的对应](../gallery/assets/isca-2025-assassyn-F2-f8f1595bc593dab5.png)](../gallery/papers/isca-2025-assassyn.md#f2)

*复用已发布原图 · 16 页 ISCA 2025 作者固定 Git 稿，物理 p3 · CC BY 4.0 · [完整署名、来源与裁切说明](../gallery/papers/isca-2025-assassyn.md#f2)*

(a)/(a.1) 先固定 IF→ID→EX→MA→WB 的目标流水线，分别标 `data` 与 `valid/ready`；(b)/(c) 用同名 stage 对齐事件推进和 RTL 事件监听，(d) 再按周期对应轨迹与波形。借鉴的是保留对象名、将硬件路径与执行表达分面，而不是把每种箭头都画成数据传输；RTL 面板明确省略 FIFO 实现及握手细节，示意周期也不是宿主耗时。

<a id="再看-f3从语言到两个后端"></a><!-- legacy heading -->
### 再看 F3：从语言到两个后端

[![Assassyn F3：语言前端、编译重写与仿真／RTL 双后端工作流](../gallery/assets/isca-2025-assassyn-F3-4c249b7e781d32ba.png)](../gallery/papers/isca-2025-assassyn.md#f3)

*新增原图 · 作者固定 Git 稿物理 p3 · CC BY 4.0 · [署名与完整来源](../gallery/papers/isca-2025-assassyn.md#f3)*

先追 `Prog IR` 到 `Sim`／`Impl`：这里是工具生成流程，不是芯片内数据通路。下方 F9/F10 分别展开输出的仿真调度与 RTL 支持；[F17 实验原图](experimental-cost.md#assassyn-f17)另回答 CPU 配置收益与综合面积成本，不能从流程箭头直接推出性能。

<a id="f9生成的周期精确仿真器"></a><!-- legacy heading -->
### F9：生成的周期精确仿真器

[![Assassyn F9：事件驱动的周期精确仿真调度，stage 执行与寄存器提交分为两阶段](../gallery/assets/isca-2025-assassyn-F9-23bf8e60dca171d9.png)](../gallery/papers/isca-2025-assassyn.md#f9)

*已显示原图 · CC BY 4.0 · [完整署名、来源与裁切说明](../gallery/papers/isca-2025-assassyn.md#f9)*

<a id="f10生成-rtl-所需的微架构支持"></a><!-- legacy heading -->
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
<a id="f5阵列层级与代码映射"></a><!-- legacy heading -->
### F5：阵列层级与代码映射

[![Assassyn F5：阵列层级与代码映射](../gallery/assets/isca-2025-assassyn-F5-ec7810a7283415a1.png)](../gallery/papers/isca-2025-assassyn.md#f5)

*复用已发布原图 · 16 页精确作者稿，物理 p6 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/isca-2025-assassyn.md#f5) · [正文 §3.6–3.10，物理 p5–6](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=5)*

以相同的 north／west／east／south 名称把阵列、单个 PE 数据通路、阶段函数与顶层实例连接起来；需要解释重复单元如何由代码生成时，这种分面比只放一张代码截图清楚。数据箭头与局部放大引线各有用途，不是调用耗时；图没有测量吞吐或面积，保留原代码大小写，不把示例当作已执行程序。

<a id="assassyn-call-lowering"></a>
<a id="同一小例子逐步显露隐藏的实现"></a><!-- legacy heading -->
### 同一小例子，逐步显露隐藏的实现

[![Assassyn F7：阶段调用到 FIFO 与事件订阅的编译变换](../gallery/assets/isca-2025-assassyn-F7-93b62c9d8ab8083d.png)](../gallery/papers/isca-2025-assassyn.md#f7)

*16 页 ISCA 2025 作者 Git 稿，物理 p7 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/isca-2025-assassyn.md#f7) · [§4.2–4.3](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=7)*

需要解释抽象如何落到实现时，像 F7 一样固定 inc/adder 例子，左右分开消费者的有效性等待与 FIFO pop、生产者的 bind 与 FIFO push／subscribe；在粗箭头上写 transform／lower，并保留省略注记。箭头表示编译改写，不是硬件连线、运行时消息或每步一个周期；(b.2) 的 `wait_until omitted` 也不表示等待被取消。对照 [F5 的阵列及阶段映射](#assassyn-array-mapping)，本图展开隐藏的实现动作；下方 F8 则针对多个调用者增加仲裁，不是这一例子的下一时刻。

<a id="assassyn-arbiter-rewrite"></a>
<a id="f8共享资源与编译改写"></a><!-- legacy heading -->
### F8：共享资源与编译改写

[![Assassyn F8：共享资源与编译改写](../gallery/assets/isca-2025-assassyn-F8-2caa9b9c001e7371.png)](../gallery/papers/isca-2025-assassyn.md#f8)

*复用已发布原图 · 16 页精确作者稿，物理 p7 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/isca-2025-assassyn.md#f8) · [正文 §4.2，物理 p7](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=7)*

保留 EX／MA／WB 名称，用同色 reg-id/result 对齐硬件路径、原始调用与改写后的操作数槽；虚线边界单独标出 Compiler Rewritten，适合说明工具增加了什么。§4.2 说明两路可能在同周期激活 WB，需仲裁；图中 MA 优先是本例策略，不是通用公平保证，也不能从箭头长度读等待周期。

F5 画多来源输入怎样绑定到各 PE，F8 画多调用者争用同一阶段怎样被改写；二者不是同一电路的前后步骤。回看 [F3 工具总览](#assassyn-target-and-tool)定位这些构造与变换，不把后端流程当作硬件数据通路。

<a id="cache-placement"></a>
<a id="7-缓存分层逻辑池与物理落点分开"></a><!-- legacy heading -->
## 7. 缓存分层：逻辑池与物理落点分开

[![LDC F1：独立缓存与经 RDMA 访问的逻辑缓存池，保留三个副本的边界](../gallery/assets/eurosys-2026-ldc-F1-fb0a7d432fae664f.png)](../gallery/papers/eurosys-2026-ldc.md#f1)

*既有原图 · EuroSys 2026，18 页作者固定 Git 稿，物理 p2 · CC BY 4.0 · [完整署名、来源与裁切说明](../gallery/papers/eurosys-2026-ldc.md#f1)。*

**借鉴标注：** F1 用副本外框保留缓存与磁盘的部署边界，RDMA 标记跨副本访问关系；下方 F4 再用图例和对象名 A／E／F 区分一次读写的路径。画自己的图时，把“资源连接”与“本次传输”分开标注；橙色逻辑池不能读成单台硬件，RDMA 虚线也没有给出网卡、交换机或端口布线，不能据它推断物理网络拓扑。

[![LDC F4：三个副本上的本地读、RDMA 读与主缓存／tiny queue 写路径](../gallery/assets/eurosys-2026-ldc-F4-22562e616ccd60b3.png)](../gallery/papers/eurosys-2026-ldc.md#f4)

*既有原图 · EuroSys 2026，18 页作者固定 Git 稿，物理 p6 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/eurosys-2026-ldc.md#f4) · 样本外补充。*

**先问：** 橙色范围是否表示缓存集中在一台机器？写 F 的绿色路径为何分成两类？

<details><summary>追落点，再选验证问题</summary>

逻辑池仍分布在 R1–R3。A 从 R1 本地缓存读，E 经 RDMA 从 R3 读；图例区分这两种读箭头。写前 F 已在 R3 主缓存中，所以更新该副本主缓存；R1/R2 没有 F，写入各自 tiny queue。箭头说明数据路径，不能把几何长度当时延，也不能仅凭橙色范围推断缓存永远无冗余。

**画法：** 先保留副本边界，再叠加逻辑共享范围；箭头标读／写及目的存储层，状态条件放在旁注。若要比较“相同吞吐需要多少缓存”，另看 [LDC F10 实验原图](experimental-sensitivity.md#ldc-f10)：它扫描 OrigCache 的容量，对照固定 20% 缓存的 LDC 吞吐。F10 不能单独分离 tiny queue 或 RDMA 各自的贡献，也不是 F4 的一次请求回放。

</details>

<a id="metadata-structure"></a>

[新增 HMFS F4 原图：字段和索引键如何摆放](../gallery/papers/socc-2025-hmfs.md#f4)补足创建流程 F5 的布局依据；字节偏移不是时间轴，布局本身不证明崩溃一致性。

<a id="8-元数据服务系统分工与局部结构分两层"></a><!-- legacy heading -->
## 8. 元数据服务：系统分工与局部结构分两层

[![HMFS F3：左侧客户端、数据服务器与元数据服务器；右侧展开哈希表和元数据对象](../gallery/assets/socc-2025-hmfs-F3-746a3cf5aea89e93.png)](../gallery/papers/socc-2025-hmfs.md#f3)

*既有原图 · SoCC 2025，14 页作者固定 Git 稿，物理 p4 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/socc-2025-hmfs.md#f3) · 样本外补充。*

**先问：** 哪个框负责文件数据？右侧的 Hash Table 和 Meta Object 是否代表整份文件内容？

<details><summary>追结构，再选规模实验</summary>

左侧 Data Servers 与 Metadata Server 分工不同；右侧是元数据服务的局部展开，哈希表定位元数据对象，对象之间另有链接。可回 [F1](../gallery/papers/socc-2025-hmfs.md#f1) 区分单项查找与目录枚举；不能把元数据索引画成文件内容仓库，或把右侧两个 CPU 当成左侧两个服务器的对应展开。

**画法：** 总览保留客户端、分区与服务边界，放大框只展开要解释的结构；图中章节标签可以引向并行枚举、分配器和并发控制，避免将全部实现细节挤进总览。随后看 [HMFS F9 实验原图](experimental-sensitivity.md#hmfs-f9)：一幅增加服务器，另一幅固定四服务器增加文件总量。二者检验不同扩展性问题；近线性或平坦曲线都不能单独证明哈希表是唯一原因，更不能替代崩溃一致性证据。

</details>

<a id="optical-mapping"></a>
<a id="9-光电计算算子映射与物理反馈分层表达"></a><!-- legacy heading -->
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
<a id="误差来源先画作用对象再谈数值大小"></a><!-- legacy heading -->
### 误差来源：先画作用对象，再谈数值大小

[![ReDON F13：三种误差来源与作用位置的完整示意](../gallery/assets/todaes-2026-redon-F13-de39ca94e106c8f5.png)](../gallery/papers/todaes-2026-redon.md#f13)

*样本外既有原图 · Ziang Yin、Qi Jing、Raktim Sarma、Zhaoran Rena Huang、Yu Yao、Jiaqi Gu · 18 页 ACM TODAES 2026 作者期刊稿，固定提交 `f5836099359bb3f1341c54efbd1751620590049f`，物理 p15 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/todaes-2026-redon.md#f13)*

三面板的标题分别是 Misalignment、Random Noise on Readout、Metasurface Fabrication Error。左侧用 E/W/N/S 与 δx 箭头标示平面错位；中间把 Sensor noise 和 System noise (Input noise, etc) 放在读出示意的不同位置；右侧用 Designed／Fabricated 和 Meta-atom size variation 对照元原子形状及 Φ 标签。它们回答的是“扰动在哪里”，不是同一统计量的三组测量。

介绍非理想因素时，可按受影响对象分面并保留位置标记，避免把不同来源压成一条无标签噪声箭头。图中的曲线没有时间／幅度刻度，位移箭头也没有可用于读数的标尺；不能从图形大小判断哪种误差最严重、精度下降多少或真实加工偏差。右侧是示意对照，不是显微照片。

先看 [F2 光电路径](../gallery/papers/todaes-2026-redon.md#f2)定位器件，再看本图区分误差来源；具体分布、强度与评估配置留给[已有同版方法及 Table 3 指引](../gallery/papers/todaes-2026-redon.md#f13)。本图不表达训练或逆向设计流程，也不补齐该研究对象的覆盖缺口。

<a id="xtra-coordination"></a>

<a id="10-共享内存协调元数据与应用数据分开"></a><!-- legacy heading -->
## 10. 共享内存：协调元数据与应用数据分开

[![XTRA F3：主机上的并发控制与缓存一致性，共享池中的 Coordination Directory 与非硬件一致性数据区](../gallery/assets/sosp-2026-xtra-F3-8a43d513a34f2413.png)](../gallery/papers/sosp-2026-xtra.md#f3)

*既有原图 · SOSP 2026，17 页作者固定 Git 稿，物理 p5 · CC BY 4.0 · [完整署名、精确版本与裁切说明](../gallery/papers/sosp-2026-xtra.md#f3) · 样本外补充。*

新增 [F6：Shadow Directory 与三类访问分支完整原图](../gallery/papers/sosp-2026-xtra.md#f6)（物理 p8）：用槽布局放大图补足缓存校验条件，不能由容器位置或箭头长度推断硬件拓扑和延迟。

[![XTRA F4：共享对象到协调目录槽的映射与 64 位字段展开](../gallery/assets/sosp-2026-xtra-F4-34e7fed99bb5a5df.png)](../gallery/papers/sosp-2026-xtra.md#f4)

*既有原图 · 同版物理 p5 · CC BY 4.0 · [完整署名、来源与裁切说明](../gallery/papers/sosp-2026-xtra.md#f4)。*

[![XTRA F5：同一事务在主机缓存、目录槽与数据区之间执行、验证和提交](../gallery/assets/sosp-2026-xtra-F5-f074d5f522d8a5eb.png)](../gallery/papers/sosp-2026-xtra.md#f5)

*既有原图 · 同版物理 p6 · CC BY 4.0 · [完整署名、来源与裁切说明](../gallery/papers/sosp-2026-xtra.md#f5)。*

**F3 → F4 → F5 → [F9 结果原图](experimental-sensitivity.md#xtra-f9)：** F3 回答资源放在哪里；F4 的粉色箭头表示对象到槽的确定性映射，虚线放大槽内字段，不是消息或时间轴；F5 用 Execution／Validation／Commit 展开事务生命周期，圆形目录槽与方形数据分开编码，箭头间距不是耗时。F9 则在工作负载条件变化时量吞吐与 P99，不能由这些汇总结果反推某一次事务走了哪条路径。

**先问：** `Lock & Version` 与 `Data Table` 放在同一个一致性区域吗？F9 的 P99 曲线能证明图中的整套目标硬件已在八台实体主机上验证吗？

<details><summary>先认存储边界，再看验证平台</summary>

F3 将同步元数据集中到 Coordination Directory；应用数据、索引与 redo log 则放在标为 `Non-hardware-cache-coherent memory` 的区域。主机上的版本变化分别用于识别读写冲突与过期缓存，不能把共享池一概画成由硬件保持一致的内存。这里描述目标系统的组织与访问边界，不是实验机器清单。

再看 [XTRA F9 实验原图与平台条件](experimental-sensitivity.md#xtra-f9)：吞吐与 P99 分别回答处理能力和一个尾部分位数，P99 曲线不是 CDF。该实验在一台实体机器上用八个 VM 模拟八主机 pod，共享 CXL 2.0 设备并借助机器内一致性；不能据此称已验证实体八主机 CXL 3.0 系统，也不能从结果单独归因于目录分离。

<a id="xtra-structure-scaling"></a>
**F3 → F10：共享点在哪里，规模变化又测到了什么？** [打开 F3 完整结构图](../gallery/papers/sosp-2026-xtra.md#f3) → [打开 F10 完整规模实验与读法](experimental-sensitivity.md#xtra-f10)。F3 先定位主机共同访问的 Coordination Directory，以及与它分离的应用数据区；图中连接说明访问关系，不表示路径时延或容量已经测定。F10 则在 1–8 主机、每主机数据量固定的条件下比较吞吐，总数据量也在增加；不是固定总负载的强扩展，也不支持外推到更大实体部署。

读 KVS／SmallBank 的下降时，§5.4 给出的是 Tigon／Sundial-CXL 的元数据工作集超出 HCC 容量的解释，不能把它误写成 XTRA 的 Coordination Directory 已达到同一瓶颈。要将下降独立归因于某条链路，还需要控制容量与路径的额外对照；F3 的箭头和 F10 的曲线本身并不足够。

**画法：** 先画主机与共享池边界，再将协调状态和应用数据分区，箭头旁写清版本变化服务的不同目的。部署数量、设备代际和资源匹配另列实验设置；不要把测试平台框直接替换成设计总览的主机框。若要解释消息先后与等待条件，转到 [vCXLGen 的时序／状态对读](#protocol)，不能用 F3 的双向关联箭头推断完整协议。

</details>


<a id="cxlclustersim-target-boundary"></a>
## 57. 联合仿真：先画目标硬件，再叠加模拟器分工

[![CXL-ClusterSim F1：本地多核缓存与 DDR、CXL 类互连及远端 DDR 控制器；叠加 gem5 和 SST 的模拟责任边界。](../gallery/assets/iiswc-2026-cxlclustersim-F1-d02c4daa194e1c81.png)](../gallery/papers/iiswc-2026-cxlclustersim.md#f1)

*样本外新原图 · CXL-ClusterSim，IISWC 2026／arXiv:2605.27745v1，物理 p4 · CC BY 4.0 · [版本、署名与裁切说明](../gallery/papers/iiswc-2026-cxlclustersim.md#f1) · [原文图](https://arxiv.org/pdf/2605.27745v1#page=4)*

**先看图：** 把 SST/gem5 标志和红色虚线遮住，你还能识别主机、本地内存、互连和远端内存吗？恢复虚线后，各模拟器负责哪一侧？虚线是否是一条真实 CXL 链路？

<details><summary>答案与可复用画法</summary>

F1 先画被模拟的硬件：多个计算节点带本地 DDR、核心及缓存，CXL 类互连连接远端内存节点及四个 DDR 控制器；左下展开一个节点的核心与缓存层次，其他节点压缩为 Multicore & local caches。红色虚线与 SST/gem5 标识叠加模拟器分工。§3（物理p3–4）说明 gem5 模拟各主机的完整系统，SST 模拟互连和远端内存并承担并行主事件队列。一个框不是一个宿主线程；图中四个远端控制器也是示意配置，不能读出所有实验的节点数、链路宽度、延迟、实际带宽或协议时序。正文 §1 明确该框架不绑定 PCIe 或链路级细节，不能把 CXL-like 抽象声称为完整 CXL 物理层实现。

**画法：** 先用硬件名画出可独立阅读的目标架构，展开一个代表节点，重复的节点用统一框简化；再叠加清楚的模拟器分界。避免只有软件模块图而读者不知道目标硬件，也不要将两个工具的内部事件调度画成目标互连。与 [Assassyn F2/F3 的目标硬件与工具流程](#assassyn-target-and-tool) 以及 [gem5 镜像准备/运行工作流](design-execution.md#gem5-image-boot-workflow) 对读：这里的核心是被模拟的集群边界，后者才是构造软件输入和执行流程。

</details>

[返回硬件与工具缩略入口](design-browse.md#browse-hardware-tool)

<a id="cxlclustersim-roi-timeline"></a>
### 从理想时序到可实现时序：一个切换点为何变成两个？

[![CXL-ClusterSim F3：理想流程在 ROI 起点全局同步并从功能快进切换到计时精确模式。](../gallery/assets/iiswc-2026-cxlclustersim-F3-589469f8c8f23a66.png)](../gallery/papers/iiswc-2026-cxlclustersim.md#f3)

*同版新原图 · CXL-ClusterSim F3，arXiv:2605.27745v1，物理 p5 · CC BY 4.0 · [署名、裁切](../gallery/papers/iiswc-2026-cxlclustersim.md#f3) · [原文页](https://arxiv.org/pdf/2605.27745v1#page=5)*

[![CXL-ClusterSim F4：gem5 功能初始化写检查点，恢复到 gem5/SST 后开始计时精确 ROI。](../gallery/assets/iiswc-2026-cxlclustersim-F4-1bd8c2fd05a004e8.png)](../gallery/papers/iiswc-2026-cxlclustersim.md#f4)

*同版新原图 · CXL-ClusterSim F4，arXiv:2605.27745v1，物理 p5 · CC BY 4.0 · [署名、裁切](../gallery/papers/iiswc-2026-cxlclustersim.md#f4) · [原文页](https://arxiv.org/pdf/2605.27745v1#page=5)*

**先看图：** F3 的动作 ② 对应 F4 的哪两个动作？第二张图比第一张多了一段横向间距，是否等于目标硬件多执行了一段时间？

<details><summary>答案与可复用画法</summary>

F3 表示理想流程：从 t0 开始功能快进，在 t1 一次全局同步并切换至计时精确模式，直到 ROI 结束 t2。§3.1.2（物理p4–5）说明其前提是跨节点观察到一致的共享内存状态。双向箭头标出 ROI 区间，并非通信消息方向；横轴未规定比例或单位。该图不是性能测量，也不是当前 CXL-ClusterSim 已直接实现的切换。

F4 将 F3 的一次模式切换展开为 t1′ 写内存检查点与 t2′ 恢复两个事件，再开始 gem5/SST 的计时精确 ROI。§3.1.2（物理p4–5）说明分布式 SST 缺少共享功能 backing store，故先逐节点以 gem5 AtomicSimpleCPU 或 KVM 快进，再在集成环境恢复 N 个检查点并切换为 O3 计时模型。t1′–t2′ 是两个标记，图中间距不能量化检查点开销，也不是目标程序额外执行的周期；不能把功能快进、宿主执行耗时与 ROI 模拟周期混为一谈。

**画法：** 保持两张图的开始、ROI、结束锚点位置和含义一致，将实现引入的额外同步事件单独标注。理想动作编号可以和实现编号不同，但要明确对应关系。如果要报告实际开销，应另外画带单位和测量边界的数据图。先读 [F1 目标硬件与模拟器分工](#cxlclustersim-target-boundary)，再与 [LoopPoint F2 的模拟抽样](#workflow) 对照，区分 ROI 的选择方法与到达 ROI 的执行机制。

</details>

[返回仿真缩略入口](design-browse-runtime.md#browse-simulation-cards)

<a id="opencxd-target-vs-hybrid"></a>
## 58. OpenCXD：目标 CXL-SSD 与真正运行的混合平台是两张图

[![OpenCXD F1：虚拟地址映射至主机 DRAM 或 CXL 内存区域，展开 SSD 控制器、DRAM 与 NAND。](../gallery/assets/mascots-2025-opencxd-F1-7c64a8a604f11270.png)](../gallery/papers/mascots-2025-opencxd.md#f1)

*样本外新原图 · OpenCXD F1，MASCOTS 2025 / arXiv:2508.11477v1，物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/mascots-2025-opencxd.md#f1) · [原文页](https://arxiv.org/pdf/2508.11477v1#page=2)*

[![OpenCXD F7：x86 模拟器执行 trace，LLC miss 经封装的 NVMe 命令触发实物 SSD 固件，再返回设备时延。](../gallery/assets/mascots-2025-opencxd-F7-506556b845b48fec.png)](../gallery/papers/mascots-2025-opencxd.md#f7)

*样本外新原图 · OpenCXD F7，MASCOTS 2025 / arXiv:2508.11477v1，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/mascots-2025-opencxd.md#f7) · [原文页](https://arxiv.org/pdf/2508.11477v1#page=5)*

**先看图：** F1 的 CXL.mem 请求和 F7 的紫色 NVMe CMD 是不是同一条实体链路？哪张图显示目标硬件的 64 B/16 KB 粒度？F7 的哪些组件是真设备，哪些只是模型？④ 返回的是什么？

<details><summary>答案与可复用画法</summary>

F1 是目标 CXL-SSD 硬件抽象：应用虚拟地址映射到主机 DRAM 或 CXL 内存区域；CXL driver 经 CXL.mem 语义访问设备 HIL，紫色箭头标出控制器与 DRAM 间 64 B cacheline，以及经 FTL/FIL 到 NAND 的 16 KB page 粒度。正文 §II-A 指出这些是典型粒度、非所有 CXL-SSD 固定参数；图中地址关联线不代表实际物理连线，也不代表时延或保证每次写立即刷到 NAND。F1 是目标体系结构，不是 OpenCXD 实际实验装置。

F7 是评估框架的实现而非 F1 的目标连线。§IV-A/B：x86 模拟器重放 trace，① LLC miss 判断地址是否落在 CXL-SSD 映射区，② 用定制 NVMe 命令封装操作码与地址并经 PCIe 送至实物 OpenSSD，③ 设备固件执行时暂停 x86 模拟周期推进，④ CQE 返回测得的设备操作时延，⑤ 模拟器加入 CXL.mem 接口开销并恢复计时。正文说明 NVMe 数据负载搬运禁用；紫色箭头承载命令或时延反馈，不等于真实 CXL.mem 数据传输，也不能把宿主等待时间当目标延迟。编号是操作顺序，不是周期标尺。

**画法：** F1 先交代目标硬件的地址映射和跨层粒度，F7 再画研究工具的宿主/实物设备边界。在箭头上标明抽象访问、命令封装、时延反馈三种不同信息；编号说明步骤，不填入未经测量的周期数字。与 [CXL-ClusterSim F1](#cxlclustersim-target-boundary) 对比：后者全系统节点和内存网络分别由 gem5/SST 模拟，OpenCXD 则把真实 SSD 固件接入模型。再看 [F6 的真实 NAND I/O CDF](experimental-sensitivity.md#opencxd-f6)：它是 NAND I/O 请求而非 CXL.mem 整条路径的实测分布，因此不能将该分布直接标到 F1 的 CXL 连线上。

</details>

[返回硬件与工具缩略入口](design-browse.md#browse-hardware-tool)

<a id="deepserve-executor-hierarchy"></a>
## 59. DeepServe：先画服务角色和资源层，再展开一个任务引擎

[![DeepServe F1：Frontend、JE/TE、RTC 群组、预热池、集群管理器与三代 NPU 资源形态。](../gallery/assets/atc-2025-deepserve-F1-dc4a65a36530d511.png)](../gallery/papers/atc-2025-deepserve.md#f1)

*样本外新原图 · DeepServe F1，USENIX ATC 2025 / arXiv:2501.14417v3，物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/atc-2025-deepserve.md#f1) · [原文页](https://arxiv.org/pdf/2501.14417v3#page=3)*

[![DeepServe F2：左侧 FlowServe Master/Executor 组件层次，右侧 KV cache 预取与模型执行的异步泳道。](../gallery/assets/atc-2025-deepserve-F2-78608d6c9114bdb4.png)](../gallery/papers/atc-2025-deepserve.md#f2)

*样本外新原图 · DeepServe F2，USENIX ATC 2025 / arXiv:2501.14417v3，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/atc-2025-deepserve.md#f2) · [原文页](https://arxiv.org/pdf/2501.14417v3#page=5)*

**先看图：** F1 的三个 Gen 都是论文已部署的硬件吗？F2 的左图和右图分别回答哪类问题？右图的横向区段长度能反推出每批推理的实际耗时吗？

<details><summary>答案与可复用画法</summary>

F1 从 request/job/task/actor 抽象把服务层与物理资源层分开：Frontend 接收 HTTP 请求，JE 按请求类型组织任务并调度 TE，TE group 的成员经 RTC/DistFlow 交换张量；Cluster Manager、Prewarm Pool 与底层 AI Cluster 分列。正文说明共置推理可拆成一个 task，PD 分离可拆成两个。图注尤其指出当前支持 Gen1（scale-out）及 Gen2（scale-up SuperPod），Gen3 分离 NPU/DRAM/CPU/DPU 池是规划，不能把绘出的三代都当已测量部署。叠框表示多实例概念，不是 NPU 计数；右侧 request/job/task/actors 是抽象层次，不是固定时序。

F2(a) 将 F1 的 TE 继续展开：外部 TE Shell 与 FlowServe Engine 分界，Master 有 Scheduler 与 RTC 元数据，下面 per-NPU Executor 有 model generator、RTC Executor 和 DistFlow，广播 IPC 连接相关组件。F2(b) 换成 sched-enqueue、RTC、DistFlow、sched-loop、Model Generators 五条异步执行泳道；§4.2 说明先查缓存位置、用成本模型决定是否预取，再异步 populate/transfer，完成后请求进入就绪状态，调度与模型计算并行。Launch 与 Batch/Sample 的编号用于表达安排和重叠，不是实测耗时，右图没有时间单位。图注说明 FlowServe 可不依赖 TE Shell 部署；模型生成模块支持不同后端，不能把框当成每块 NPU 的硬件电路。

**画法：** 先保留读者问题所需的角色和实体边界（服务/调度/实例/集群），再把一类 TE 展开为模块与数据接口，用第二面板的泳道解释异步预取与计算重叠。总览中的未来硬件不能与已实现部署共用无条件结论，图内或图注注明状态；异步动作间隔仅是示意，需要单独实验测量。再对读 [F6 实验热图](experimental-sensitivity.md#deepserve-f6)：PD 共置和分离恰是调度选择，但热图不能验证图中全部组件或规划的 Gen3，也不能直接推出实际异步流水线的时间。

</details>

[返回系统结构缩略入口](design-browse.md#browse-structure) · [流水线缩略入口](design-browse.md#browse-flow)

<a id="muchisim-target-hierarchy"></a>
## 60. MuchiSim：一张图如何展开从 Tile 到 Cluster 的目标硬件？

[![MuchiSim F1：Tile 内部、计算芯粒、封装、节点与集群五层目标硬件抽象。](../gallery/assets/ispass-2024-muchisim-F1-94156231bf1be12c.png)](../gallery/papers/ispass-2024-muchisim.md#f1)

*样本外新原图 · MuchiSim F1，ISPASS 2024 / arXiv:2312.10244v2，物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/ispass-2024-muchisim.md#f1) · [原文页](https://arxiv.org/pdf/2312.10244v2#page=4)*

**先看图：** Tile 与芯粒之间的虚线是否是网络链路？每个封装必须放 DRAM 芯粒吗？能从画出的矩形数量算出一次模拟的处理器总数吗？

<details><summary>答案与可复用画法</summary>

F1 由 Tile→Compute chiplet→Chip Package→Node→Cluster 五层展开。Tile 包括一个或多个 PU、TSU、路由器 R 和私有本地存储 PLM，任务队列映射至 PLM；计算芯粒内部是 X×Y tile 网格，PHY 位于边缘；芯粒形成封装，DRAM 芯粒是可选配置，并非每个 tile 都附有 DRAM。封装进入节点 PCB，再由节点组成集群。虚线表示跨层局部对应与层次嵌套，实线箭头表示概念性的互连，图中省略号、框尺寸和示例芯粒数不能当固定硬件配置或实际物理尺寸。§III-A 说明 PLM 可作为 cache 或 scratchpad、NoC 及链路可配置。图是被模拟对象 DUT，不画宿主线程、软件调用、模拟算法或周期。

**画法：** 在总览图上为每一级组件明确单位及数量参数（例如 X×Y Tile），让局部展开线和互连方向采用不同编码；可选资源用图注说明，省略号与框大小不作为数量或几何尺寸。与 [CXL-ClusterSim F1](#cxlclustersim-target-boundary) 对比：MuchiSim F1 只给 DUT 层次，CXL-ClusterSim F1 还叠加 gem5 与 SST 的求解责任域。另看 [MuchiSim F2](experimental-sensitivity.md#muchisim-f2)：F2 的 Tile 网格活动百分比来自目标硬件模拟，在 F1 的 Tile 概念上建立空间对应；F1 不提供该实验每层参数，F2 也不能显示所有芯粒／封装／集群的物理状态。再读 [MuchiSim F3](experimental-cost.md#muchisim-f3) 与 [F4](experimental-cost.md#muchisim-f4)：宿主线程是模拟并行资源，不是 F1 的目标 Tile；宿主秒与 DUT 时间不同。

</details>

[返回硬件与工具缩略入口](design-browse.md#browse-hardware-tool)

<a id="gnn-stream-pipeline"></a>
## 61. GNN Stream：怎样把递归图计算展开为无环流式推理？

[![GNN Stream F3：两跳邻居采样、特征检索、子图组装、异步模型推理及 Kafka 输出。](../gallery/assets/grades-nda-2025-gnn-stream-F3-e2ef3edac867247f.png)](../gallery/papers/grades-nda-2025-gnn-stream.md#f3)

*样本外原图 · GRADES-NDA 2025 F3，含封面物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/grades-nda-2025-gnn-stream.md#f3) · [原文页](https://cs-people.bu.edu/vkalavri/assets/pdf/grades-nda25.pdf#page=6)*

**先看图：** 三个 RocksDB 框是否表示三台独立机器？一条请求经过两个采样框，能否直接判断第二跳耗时？模型返回以后还有什么步骤？

<details><summary>答案与可复用画法</summary>

F3 从带时间戳的目标节点 ID 出发，依次画 FirstHop Sampling、SecondHop Sampling、Feature Retrieval、Subgraph Constructor、异步 TorchServe 推理与 Kafka Sink；邻居采样和特征检索下方分别画 RocksDB 状态。§4 说明将递归的两跳遍历展开为两个无环算子，并通过重分键读取不同节点的状态；各阶段初始化时复制所需状态，DataLoader 预置图状态，Inference job 从 savepoint 恢复。组装子图由事件时间 watermark 与 timer 决定；JSON 传给 GraphSAGE，返回目标节点 embedding 后才发布到 Kafka。图中的箭头是数据／调用依赖，未给出各阶段耗时、状态容量或并发度，不能据框宽判断瓶颈。

**画法：** 一条主线画请求携带的数据对象，阶段上方用小例子说明输出表示，阶段下方画本阶段可访问的持久状态；请求／响应对与主线区分，输出边界单独设框。F3 并没有在图中画 DataLoader 的独立工作流或 watermark 的触发细节，若论文贡献是完整性机制，就需要另图展开条件与事件。不把相似的三个状态框读成三台物理服务器。

对读 [F6 邻域配置箱线图](experimental-sensitivity.md#gnn-stream-f6) 与 [F8 端到端时延 CDF](experimental-sensitivity.md#gnn-stream-f8)：F8 测量从 ID 进入 Flink 到模型 embedding 返回，**不包括图末 Kafka sink 的发布／消费**；F3 只能定位逻辑路径，不能拆解 F8 的时延或单独证明哪一阶段瓶颈。F6 与 F8 的输入率不同。

</details>

[返回流水线缩略入口](design-browse.md#browse-flow)

<a id="blockllm-block-zoo"></a>
## 62. BlockLLM：先画离线块库与在线角色，再展开请求状态为何难以协调

**先看图：** 等价候选表是上线时的硬件连接吗？同一颜色的请求经过下一轮生成，换一个功能相同的块实例就一定有 KV cache 吗？

### F1 · 离线块库与在线服务系统双域总览

[![BlockLLM F1：离线 block zoo、等价关系与 stitch，在线 scheduler、agent、请求与 KV cache。](../gallery/assets/arxiv-2024-blockllm-F1-203a03d7ce9afbf3.png)](../gallery/papers/arxiv-2024-blockllm.md#f1)

*样本外原图 · arXiv:2404.18322v2，物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2024-blockllm.md#f1) · [原文页](https://arxiv.org/pdf/2404.18322v2#page=2)*

### F6 · 按模型与按块部署的请求状态协调问题对照

[![BlockLLM F6：整模型独立部署与块部署，两种请求跨实例时 KV cache 可用性。](../gallery/assets/arxiv-2024-blockllm-F6-e602866e85cbb38a.png)](../gallery/papers/arxiv-2024-blockllm.md#f6)

*样本外原图 · arXiv:2404.18322v2，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2024-blockllm.md#f6) · [原文页](https://arxiv.org/pdf/2404.18322v2#page=5)*

<details><summary>答案与可复用画法</summary>

图左为离线准备域：从模型评估等价性、惰性切块、profiling、建立关系，另训练不同 embedding 尺寸的 stitch 层；等价关系表是模型块的候选替换关系，不是在线网络路由表。右侧为在线服务域：scheduler 给请求组织 block chain，并分发至 agent；各 agent 管理块实例队列、KV cache，Sb3 是 b3 的 surrogate。图中 R 为请求，b1…b7 是块标识（非GPU编号），虚线外框划分离线与在线职责。块链是逻辑执行依赖，不承诺所有请求使用图中同一链、三台 agent 就是三台物理服务器、或等价候选具有完全相同精度。

F6(a) 两种颜色代表不同请求，分别由整模型实例处理，循环箭头表示自回归后续迭代沿原实例；(b) 细粒度部署把 Block A1/A2 作为不同实例，A1 与 B 可以同时处理两种请求，但蓝色请求若改派 A2，图中标明 No KV cache。§3 C2 说明每个块被独立配置、可处理不同批次，后续迭代却需要此前请求的 KV cache。颜色区分请求及缺失状态情形，红线不是实测慢路径耗时，也不等于已执行迁移；后续的重算、传输、调度选择需另读正文。

**画法：** 将离线生成的块、候选等价关系、stitch 训练产物与在线 scheduler/agent/状态分框；用一个局部对比图说明改派请求会缺哪个状态。F1 解释功能职责，F6 解释为何有状态协调成本，而不是已测速度。再看 [F17 请求流](experimental-time.md#blockllm-f17) 与 [F18 完成时延 CDF](experimental-sensitivity.md#blockllm-f18)：总览与局部机制不能证明尾部时延收益，需在实验中对齐工作负载与基线；F18 也不定位某一 cache 缺失事件。

</details>

[返回软件接口缩略入口](design-browse-runtime.md#browse-software-cards) · [返回状态图缩略入口](design-browse-runtime.md#browse-state-cards)

<a id="caraserve-cpu-gpu"></a>
## 64. CaraServe：从在线服务系统边界到 CPU/GPU 机制和示意时序

**先看图：** 全局注册表里面放实际 GPU 权重还是描述信息？适配器未驻留时，哪些 tensor 经过共享内存？时序图省略了哪个过程？红色省时区域能否直接换算成毫秒？

### F6 · 集群调度、服务节点与 CPU/GPU 资源边界

[![CaraServe F6：调度器、请求队列、GPU 基础模型、CPU/GPU LoRA、共享内存与全局注册表。](../gallery/assets/arxiv-2024-caraserve-F6-20f024150a2da06a.png)](../gallery/papers/arxiv-2024-caraserve.md#f6)

*样本外原图 · arXiv:2401.11240v1，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2024-caraserve.md#f6) · [原文页](https://arxiv.org/pdf/2401.11240v1#page=5)*

### F7 · Transformer 局部数据流与适配器驻留分支

[![CaraServe F7：单层 Transformer、LoRA on GPU? 分支、共享内存和隔离的 CPU LoRA 进程。](../gallery/assets/arxiv-2024-caraserve-F7-84c6180f0920d7e9.png)](../gallery/papers/arxiv-2024-caraserve.md#f7)

*样本外原图 · arXiv:2401.11240v1，物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2024-caraserve.md#f7) · [原文页](https://arxiv.org/pdf/2401.11240v1#page=6)*

### F8 · CPU 发起与 GPU 执行的两方案示意时序

[![CaraServe F8：Native 和 CaraServe 的 CPU/GPU 泳道、CUDA kernel、MemCpy、Signal 与同步等待块。](../gallery/assets/arxiv-2024-caraserve-F8-ea01cddc0cdb516b.png)](../gallery/papers/arxiv-2024-caraserve.md#f8)

*样本外原图 · arXiv:2401.11240v1，物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2024-caraserve.md#f8) · [原文页](https://arxiv.org/pdf/2401.11240v1#page=6)*

<details><summary>答案与可复用画法</summary>

F6 用叠框表示多个推理 server；①调度器接收、②派发请求、③队列取请求、④推理、⑤流式返回。Global LoRA Registry 保存 rank 和权重文件路径等元数据；Local LoRA Repository 保留节点内存中的适配器。Base LLM 固定在 GPU，CPU/GPU LoRA 共同服务；共享内存框是 CPU/GPU 协调的数据交换抽象，不是具体总线拓扑。图中注册表未画出全部控制路径，不能数 GPU 图标得出实际部署数量。

**画法：** 先画集群职责和节点内算力/存储边界，编号是请求事件，不是硬件周期。

F7 虚线划分基础 LLM 进程与 CPU LoRA 进程。输入 x 经过归一化并进入 WQ/WK/WV 与适配器分支。适配器在 GPU 时使用 GPU LoRA；否则经共享内存发送 x，CPU 计算 xAB 后传回基础模型 attention。§4.1 说明 GPU 侧 xW 可同时计算；加载完成由 GPU LoRA 接替后续 prefill 和 decode。框与箭头说明数据依赖、条件分支和进程边界，四个 CPU LoRA 框不是四个固定核，也没有实测时间。

**画法：** 展开总览中的一个具体 tensor 与返回路径，区分进程边界、分支条件及数据依赖。

F8 CPU 泳道是基础模型进程发起操作，GPU 泳道是执行顺序；Native F1 产生 x 后通过 F2 拷贝到 host，显式同步等待结束才发信号 F3 并发起 F4。CaraServe 把异步复制和信号接合为 F2′/F3′，按 §4.2 设备队列 FIFO 保留数据依赖，而非取消正确性约束。图注和脚注明确省略 CPU LoRA 的 xAB 计算。红斜纹 Time Saved 是示意，不含数值尺度，不可用框宽估算总请求时延；看 F11 的可见加载开销，但不能把 F8 的局部省时量等同 F11 的差值。

**画法：** 同一类事件分泳道对齐，显式画等待与省略对象；示意红区不是定量数据。

从 [F10 请求级的三个 CDF](experimental-sensitivity.md#caraserve-f10) 与 [F11 加载/迭代分解](experimental-components.md#caraserve-f11) 再核对：两张实验图可以说明该工作负载下的观察，但不能从三张设计图尺寸推导分布或单独归因。

</details>

[返回系统边界缩略入口](design-browse.md#browse-structure) · [返回流水线缩略入口](design-browse.md#browse-flow)

<a id="evolving-workloads-state"></a>
## 65. Evolving Workloads：为什么同样的请求数量仍会引起同步等待？

**先看图：** 三个 worker 都有两个请求，为什么 A 与 C 要等待？横向宽度代表毫秒吗？F3 两列之间哪些请求消失，为什么右侧不是下一轮接纳后状态？

### F2 · 同步解码组总览及屏障等待示意

[![Evolving Workloads F2：Prefill、Router、三个 decode worker 和同一 decode step 内按 KV token 负载绘制的屏障等待。](../gallery/assets/arxiv-2026-evolving-workloads-F2-7b07b04fddc03783.png)](../gallery/papers/arxiv-2026-evolving-workloads.md#f2)

*样本外原图 · arXiv:2601.17855v3，物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-evolving-workloads.md#f2) · [原文页](https://arxiv.org/pdf/2601.17855v3#page=6)*

### F3 · 一次解码迭代前后的请求缓存状态变化

[![Evolving Workloads F3：k 接纳后与 k+1 接纳前四个 worker 的请求段、Load 和 Count 两列。](../gallery/assets/arxiv-2026-evolving-workloads-F3-5dfb20360689aa95.png)](../gallery/papers/arxiv-2026-evolving-workloads.md#f3)

*样本外原图 · arXiv:2601.17855v3，物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-evolving-workloads.md#f3) · [原文页](https://arxiv.org/pdf/2601.17855v3#page=7)*

<details><summary>答案与可复用画法</summary>

上半部以 Prefill 建好 KV cache 后交给 Router，按请求分到 A/B/C 三个 decode worker；下半部同一 decode step 中每个 worker 都有两个请求，但图示请求负载总和为 2,000、4,500、3,000 KV token。灰色斜纹为等待最大负载 worker 的示意。图例明确 Width ∝ KV load，数值是示意的 token 计数，不是测量的毫秒、缓存字节或带宽。§2.1–2.2 讨论共享模型组件造成同步的一组 worker，每个 worker 可是一或多个设备，不是三块物理 GPU 的拓扑；模型假定请求接纳后固定在该 worker 直到完成。

**画法：** 总览单独画接纳/路由边界，再用同一 decode step 的颜色、负载与屏障线解释问题；不要把示意宽度当实测时间。

左为迭代 k 接纳后，右为 k+1 接纳前，R2/R4 完成并释放，其他请求负载各加 1；A/B/C/D 的 Load 从 (7,7,9,8) 变为 (5,6,12,11)，Count 从 (2,2,3,3) 到 (1,1,3,3)。图中既没有新接纳也没有迁移；段宽表示请求工作量。左右相同颜色与 ID 可追踪存活状态。按正文的 I(k)=G×max Lg−ΣLg，左状态的示意聚合差额为 5，右状态为 14，但右侧还未接纳新请求，不能当作下一轮接纳后的 I(k+1)；这不是实验轨迹或时间尺度。

**画法：** 用事件前后快照保持同一请求 ID 与顺序，另列 Load/Count，显式标记退出、增长、未接纳边界。

继续 [F4 多 worker 负载轨迹](experimental-time.md#evolving-workloads-f4) 与 [F5 资源规模比较](experimental-cost.md#evolving-workloads-f5)：F2/F3 的示意工作量不是实测毫秒，F4 的实际预测策略也不是 F5 的 oracle。

</details>

[返回系统边界缩略入口](design-browse.md#browse-structure) · [返回状态缩略入口](design-browse-runtime.md#browse-state-cards)

<a id="coaxial-target-architecture"></a>
## 66. CoaXiaL：将内存接口从 DDR 换成 CXL 时，目标硬件图如何控制对照？

[![CoaXiaL F4：上图直接连接 DDR，下面以多个 CXL 接口连接 Type-3 设备及其 DDR 内存，芯片内部保留 cores/caches/NoC 抽象。](../gallery/assets/arxiv-2023-coaxial-F4-a17ea20a2eed311e.png)](../gallery/papers/arxiv-2023-coaxial.md#f4)

*样本外原图 · arXiv:2305.05033v1，F4，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2023-coaxial.md#f4) · [原文页](https://arxiv.org/pdf/2305.05033v1#page=5)*

**先看图：** 下图的 DIMM 消失了吗？虚线内部改变了哪一部分？图能否证明同面积、同 LLC 的 4× 带宽性能？

<details><summary>答案与可复用画法</summary>

F4(a) 上半幅为 DDR 基线：芯片边缘 DDR 控制器/接口连到 DIMM；(b) 为 CoaXiaL：相同内部 cores、caches、NoC 的功能抽象外侧换成更密集的 CXL 接口，通过 Type-3 设备访问 DDR 内存。§4 指出普通 Type-3 每通道背后仍由内存控制器管理 DDR5；CPU 实现 CXL.mem，核心缓存功能保持 64B cache line。不是把内存芯片本体改成 CXL，也不是多主机共享池或 CXL switch 拓扑。图中重复框、三点和断边说明接口可扩展，不是确切端口数、引脚配线或芯片面积。§4.2 表2 的 144核／12 DDR 通道产业规模设计点，与§5 表3 的 12核／1 DDR 通道缩小仿真区分；4× 方案为面积约束将 LLC 从 2MB/core 降到 1MB/core，不能称纯接口替换的同缓存容量对照。§4.3 非对称方案另有 Type-3 后接两个 DDR 控制器等假设，不能由这张普通接口图推导。

**画法：** 结构对照保持同一内部抽象，突出替换发生在芯片边缘，并明确设备背后的内存对象；数量与面积约束另列。

与 [F2 排队动机](experimental-components.md#coaxial-f2) 和 [F6 时延分布](experimental-sensitivity.md#coaxial-f6) 对读。目标硬件图回答结构替换在哪里；实验图用仿真数据回答排队及分布，不能把芯片图上的框数量当真实 CXL 链路带宽或模拟器本身的模块。

</details>

[返回系统边界缩略入口](design-browse.md#browse-structure)

<a id="keyformer-attention-state"></a>
## 67. Keyformer：先对齐策略的 token 状态，再展开解码反馈机制

**先看图：** F2 的绿色能否当作更大的注意力权重？F6 中标号③是第三次解码还是局部放大？F2 和 F6 里的 k 是否同义？

### F2 · 四种注意力选择方式的迭代状态矩阵

[![Keyformer F2：四面板三次 token 生成迭代，蓝色、绿色和白色方格及选择箭头。](../gallery/assets/arxiv-2024-keyformer-F2-bfc47cd17227e62d.png)](../gallery/papers/arxiv-2024-keyformer.md#f2)

*样本外原图 · arXiv:2403.09054v2，物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2024-keyformer.md#f2) · [原文页](https://arxiv.org/pdf/2403.09054v2#page=2)*

### F6 · 从两次解码快照展开单层评分与缓存更新数据流

[![Keyformer F6：两次 Decoding Step 的 key/recent window、被删 token、分数累积与右侧单个 decoder layer 的 KV 更新路径。](../gallery/assets/arxiv-2024-keyformer-F6-47997cae7f0f0037.png)](../gallery/papers/arxiv-2024-keyformer.md#f6)

*样本外原图 · arXiv:2403.09054v2，物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2024-keyformer.md#f6) · [原文页](https://arxiv.org/pdf/2403.09054v2#page=6)*

<details><summary>答案与可复用画法</summary>

四幅图统一按 t−1、t、t+1 三个连续生成迭代画 token 位置：蓝色代表关注、白色代表不关注、绿色标记 Keyformer 的关键 token 与相应注意力；不是热图。Full Attention 行宽随新 token 增长，Window Attention 保持最近窗口，Dilated Window Attention 用间隔选取，Keyformer 同时保留近期及较早的重要 token。图注 F2 用 w=2、k=2 标注两类 token，而 §3.4 和 F6 中 k 表示总缓存预算（关键 token 数 k−w）；不能将两处 k 直接等同。这是离散机制示例，颜色不表示具体注意力权重、实际内存地址或时间尺度。

**画法：** 保持相同 token 槽位和连续事件，把策略差异压缩成离散色块与窗口边界，另外解释颜色语义，避免把示意色块误读成热图。

左两个面板用相同下标追踪两次解码迭代，初始 n 个 cached token 选出 w 个近期 token 和 k−w 个关键 token；红叉标移除项目，右移窗口，新 token n+1 加入，分数从上一轮累计。右面板标号③放大单个 decoder layer 的逻辑：QKᵀ logits 分流到原注意力 softmax 与引入 Gumbel 噪声的评分分支，后者累积 fθ 并选择 token 更新 KV cache。不是第三次解码、也不是三个硬件流水级。§3.3.2–3.4 与 p7 Algorithm 1 确认 k 是总预算、每层/头累计评分；红叉代表移除而非实际物理擦除地址，删去的 key/value 若要重新使用需重算。图不能证明缓存节省、latency、算子并行或周期时序；实证另看 F10。

**画法：** 用两张前后快照交代同一状态如何演化，再独立画内部算子及跨迭代反馈；局部编号与时间步不要混用。接上 [F10 的访存与额外开销](experimental-components.md#keyformer-f10)，图示的 k 与实证缓存缩减比例不能直接代换。

</details>

[返回状态缩略入口](design-browse-runtime.md#browse-state-cards) · [返回数据流缩略入口](design-browse.md#browse-flow)

<a id="beyond-binary-scheduler-migration"></a>
## 68. Beyond Binary Priorities：全局调度图怎么接到一次运行中迁移？

**先看图：** F1 三类箭头是不是相同请求的往返？F4 的三段等宽是否说明迁移延迟相同？

### F1 · 全局调度与副本局部调度的双层逻辑图

[![Beyond Binary F1：带优先级的请求流、全局 scheduler、多个 Llumlet 与三种箭头。](../gallery/assets/arxiv-2026-beyond-binary-F1-4698fe63b9b95bcf.png)](../gallery/papers/arxiv-2026-beyond-binary.md#f1)

*样本外原图 · arXiv:2608.16336v1，物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-beyond-binary.md#f1) · [原文页](https://arxiv.org/pdf/2608.16336v1#page=4)*

### F4 · 运行中请求的分段 KV 迁移与提交边界示意

[![Beyond Binary F4：A/B 两实例泳道，两个标注复制阶段、最终 commit、切换后在 B 执行。](../gallery/assets/arxiv-2026-beyond-binary-F4-7f258eb568faceca.png)](../gallery/papers/arxiv-2026-beyond-binary.md#f4)

*样本外原图 · arXiv:2608.16336v1，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-beyond-binary.md#f4) · [原文页](https://arxiv.org/pdf/2608.16336v1#page=5)*

<details><summary>答案与可复用画法</summary>

输入 P0 至 P(K−1) 表示优先级标签而非独立物理网卡，蓝色实线由全局调度器向 Llumlet dispatch，橙虚线回报 freeness，绿色双向虚线代表副本之间的迁移。三种箭头是不同语义，并非同一请求往返。N 是逻辑 replica 数，图中省略号不限定真实拓扑、GPU 数或链路带宽。§3.4 的 Ffull 含 headroom 用于派发和迁移目标，Fnormal 排除 headroom 用于扩缩容；§4.1 说明该实现运行在 Vidur 模拟器中的调度策略，不应把图理解成 Vidur 事件引擎模块或已经部署的物理集群。

**画法：** 把全局策略与局部执行责任放不同层，用图例说明箭头各自代表派发、汇报、迁移。不要用一条双向线同时代替所有交互。

源 A 的执行色块横跨 Stage 1–3，前两个橙色箭头写明分块 copy，第三个红箭头与 commit 标记对应，完成后 B 的执行块开始，A 标记 freed；这是一条请求的逻辑状态切换，图中未画每 token 事件。§3.5 正文称运行中请求每 stage 复制固定 KV 块，最终阶段提交到 B，交接有短暂重新入队。示意三个 stage 不是所有请求固定三次复制，正文按 ceil(Br/Bstage) 计算阶段数；图的横轴 time 无数值刻度，因此不能从宽度读毫秒、复制带宽或证明零中断。等待、实际通信量与吞吐须由另图测量。

**画法：** 画源/目的两泳道，单独标源执行、复制、提交、目的执行；无时刻数据时保持示意，不宣称固定阶段时长或零开销。接着看 [F5 按 SLA 档位的 TTFT/TBT CDF 与 E2E 小提琴图](experimental-sensitivity.md#beyond-binary-f5)，区分结构机制和模拟数据。

</details>

[返回系统边界缩略入口](design-browse.md#browse-structure) · [返回数据流缩略入口](design-browse.md#browse-flow)

<a id="sdr-rdma-stack-offload"></a>
## 69. SDR-RDMA：怎么从软件可靠性分层连到 NIC 卸载结构？

**先看图：** F1 的绿色 Zero-copy 箭头是否也涵盖所有 CQE / bitmap 操作？F7 的两个 Thread 可以直接当 2 块网卡吗？

### F1 · RDMA 可靠性软件堆栈与直接写入数据通路

[![SDR-RDMA F1：左侧从 RDMA 引擎、SDR SDK 到 MPI/CCL 分层，右侧 packet、CQE、bitmap 与应用 buffer。](../gallery/assets/arxiv-2025-sdr-rdma-F1-d4db0f0d7e947d0f.png)](../gallery/papers/arxiv-2025-sdr-rdma.md#f1)

*样本外原图 · arXiv:2505.05366v2，物理 p1 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-sdr-rdma.md#f1) · [原文页](https://arxiv.org/pdf/2505.05366v2#page=1)*

### F7 · 多通道连接到 DPA 工作线程与 host bitmap 的局部展开

[![SDR-RDMA F7：sender SDR QP/UC QP、Inter-DC channel、接收端 DPA 线程、packet bitmap 与 host memory window。](../gallery/assets/arxiv-2025-sdr-rdma-F7-2ee1a250dc8438a1.png)](../gallery/papers/arxiv-2025-sdr-rdma.md#f7)

*样本外原图 · arXiv:2505.05366v2，物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-sdr-rdma.md#f7) · [原文页](https://arxiv.org/pdf/2505.05366v2#page=6)*

<details><summary>答案与可复用画法</summary>

左图堆栈把 RDMA Engine、SDR SDK/Message Bitmap、应用感知可靠性和 MPI/CCL 分层；右侧示例中丢失一个包后 Chunk 3 标 0，其他已完成 chunk 标 1，可靠性层轮询 bitmap 决定处理。图注明确绿色硬件相关、蓝色软件相关，不是性能热图。绿色 Zero-copy Datapath 指 payload 直接写入应用缓冲区；CQE、bitmap 更新及可靠性控制路径仍需要工作，不能将 zero-copy 当作零开销。纵向 Current Hardware/Future Hardware/Software 区分现有部件和可能的未来硬件，并非论文已制造全部硬件；§3.4 的实现使用可编程 DPA 卸载 backend。四个 chunk 是例子，不代表固定消息长度或丢包率。

**画法：** 用左侧分层与右侧具体数据事件配对，图例明确软件/硬件颜色和 current/future 边界；不要因 payload 直接写入就删掉控制路径。

Sender 将同一 message 的 packet 按 Round Robin 分布至多个内部 transport UC QP；§3.4.1 说明不同 channel 绑定独立 completion queue，由不同 receive DPA worker 轮询。接收端的 CQE 箭头是完成事件路径，Thread 经 AMO 更新 DPA 中 packet bitmap，在 chunk 完成时通过 host memory window 更新 host 侧 chunk bitmap；不是 payload 向 CPU 复制。ST/AMO 是不同操作标签。图中双线程、两组 SDR QP 是示意，不等于实测配置或 2 条物理网络线，也不由线宽推带宽；对应 F15/F16 的硬件包速率须看实验。

**画法：** 多通道与局部卸载用边界框、完成事件标签和状态所在内存区表达，而不是把每条线都当实际传输通道。接着看 [F15 理论风险与实际包速率](experimental-cost.md#sdr-rdma-f15)、[F16 资源扩展与链路参考](experimental-cost.md#sdr-rdma-f16)，分清真实测量与理论换算。

</details>

[返回系统边界缩略入口](design-browse.md#browse-structure) · [返回数据流缩略入口](design-browse.md#browse-flow)

<a id="straw-read-reclaim"></a>
## 70. STRAW：如何把判定算例与实际回收流程拆开？

**先看图：** F6 的编号 ①–⑤ 是五个硬件周期吗？F7 是否表示每次读都复制有效页？

### F6 · 跨表查值与有效读计数的五步机制示例

[![STRAW F6：REC 计数表、相邻/非相邻读取数计算、RPT 参数表与阈值判断。](../gallery/assets/arxiv-2025-straw-F6-626cfb0e6c85ca1a.png)](../gallery/papers/arxiv-2025-straw.md#f6)

*样本外原图 · arXiv:2501.02517v1，物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-straw.md#f6) · [原文页](https://arxiv.org/pdf/2501.02517v1#page=3)*

### F7 · 字线级回收与块擦除的条件流程

[![STRAW F7：读请求更新计数，达到检查间隔后逐有效字线判断、复制、空块时擦除与重置。](../gallery/assets/arxiv-2025-straw-F7-7abe8de6272737a8.png)](../gallery/papers/arxiv-2025-straw.md#f7)

*样本外原图 · arXiv:2501.02517v1，物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-straw.md#f7) · [原文页](https://arxiv.org/pdf/2501.02517v1#page=3)*

<details><summary>答案与可复用画法</summary>

左侧 REC 记录相邻 WL、目标 WL 与块的计数，②算邻接 67K 与非邻接 872K；③从 RPT 的 0.5K PEC / Good 行取 α=7.9、ERCMAX=1521K；④计算 ERC≈1401K，⑤另计下一检查区间可能的读扰，例示 1401K+8K 未超过 1521K。数值是机制中的算例，不是 RBER 分布、真实硬件周期或容量。§III-B 指 REC 可使用近似计数，故不能把示例当每条字线的精确计数。

**画法：** 把状态表、选择的行和计算写在同一示例，用编号连接依赖关系，不把编号称作时钟。

左侧每次读增加块与目标字线计数；只有达到检查间隔才检查块中的有效字线，在重扰时复制该字线有效页。检查完且块已无有效页才擦除、重置相关计数。正文 §III-B 说明可能在下一间隔前超限也应迁移；图省略若干否分支，不能用箭头数推读延迟或断言每次读必做迁移。颜色区分流程节点，不是实测开销。

**画法：** 另用决策图标记每请求更新、周期检查、条件回收和块擦除，保留省略的分支含义。对照 [F2 的真机字线 RBER](experimental-validation.md#straw-f2)，从问题证据到机制而非从算例推导实测改善。

</details>

[返回协议与状态缩略入口](design-browse-runtime.md#browse-state-cards)

<a id="optical-sensing-bottleneck"></a>
## 71. Optical image sensing：光学模型拓扑和逐层训练流程为什么不是一张图？

**先看图：** 6×6 网格是光学模式数还是已证实的物理核心数量？Measure and digitize 之后是否仍属于光学计算？

### F1(b) · 光学线性层、非线性激活与光电转换边界（机制子区域，非整图）

[![Optical image sensing F1(b) 子区域：1600 个输入神经元、36 个隐藏神经元、光学非线性、4 个或更少输出神经元及数字后端。](../gallery/assets/arxiv-2022-optical-sensing-F1-b-1934a9c78409b861.png)](../gallery/papers/arxiv-2022-optical-sensing.md#f1)

*样本外原图子区域 · arXiv:2207.14293v1，物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2022-optical-sensing.md#f1) · [原文整图](https://arxiv.org/pdf/2207.14293v1#page=4)。排除含曲线的 (d)，不宣称此图为完整 F1。*

<details><summary>答案与可复用画法</summary>

F1(b) 为光学编码器及数字后端的机制示意；以 40×40 等效输入、6×6 隐藏模式、2×2 或更少输出为例，按 W₁x、σ(W₁x)、W₂σ(W₁x)、数字后端函数展示层间变换。Measure and digitize 明示光电接口；图中网格是逻辑空间模式数，不是芯片实际执行单元阵列。原图 F1(d) 含输入输出曲线，未收录；仅保留 b 面板，不称为整图。F4 模拟使用 100×100 输入，与 F1(b) 的 40×40 算例不能混算。

正文与 Supplementary Note 5 另描述训练：先在数字模拟中联合训练、写入第一光学层；采集该层经过图像增强器后的真实非线性激活，重新训练第二层和数字后端；写入第二层并采集整个编码器输出，再微调数字后端。图示是前向数据通路，不表示这些反复训练与测量步骤，也不代表所有权重在器件中在线反向传播。

**画法：** 用逻辑层的张量尺寸、数学映射和数模边界说明推理；如研究贡献是物理感知训练，另以流程图标清模拟优化、写入参数、真实测量及再次训练。对照 [F4 资源预算与模拟精度](experimental-cost.md#optical-sensing-f4)，不能把模型预测当真机量测。

</details>

[返回数据流缩略入口](design-browse.md#browse-flow)

<a id="photofourier-pfcu"></a>
## 72. PhotoFourier：如何连起光子流水、数字控制与双芯粒物理抽象？

**先看图：** F4 两段链路和 F5 两个芯粒是一回事吗？625 MHz 与 10 GHz 两种标注能直接当作整机实测频率吗？


### F3 · 二维卷积到一维行切片的有效区与边界错误

[![PhotoFourier F3：5×5 输入、3×3 核，经行展开与零填充映射到 20 元素的一维卷积，并标出无效输出。](../gallery/assets/arxiv-2022-photofourier-F3-b816479466bddbc1.png)](../gallery/papers/arxiv-2022-photofourier.md#f3)

*样本外原图 · arXiv:2211.05276v1，物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2022-photofourier.md#f3) · [原文页](https://arxiv.org/pdf/2211.05276v1#page=4)*

### F4 · 光子计算单元的两段流水与 Sample & Hold 边界

[![PhotoFourier F4：MRR、Lens、PD 两组计算链，中间 S/H 缓冲。](../gallery/assets/arxiv-2022-photofourier-F4-7877d1c706bd1c98.png)](../gallery/papers/arxiv-2022-photofourier.md#f4)

*样本外原图 · arXiv:2211.05276v1，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2022-photofourier.md#f4) · [原文页](https://arxiv.org/pdf/2211.05276v1#page=5)*

### F5 · CMOS/PIC 分芯粒、PFCU 布局及局部电路展开

[![PhotoFourier F5：左 CMOS 输入/输出电路、中 8 个 PFCU 的双芯粒、右 MRR/PD 器件布局。](../gallery/assets/arxiv-2022-photofourier-F5-64fd701e9a3a7f3f.png)](../gallery/papers/arxiv-2022-photofourier.md#f5)

*样本外原图 · arXiv:2211.05276v1，物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2022-photofourier.md#f5) · [原文页](https://arxiv.org/pdf/2211.05276v1#page=7)*


### F9 · 激活 SRAM 连续通道、跨频域缓冲与输出映射

[![PhotoFourier F9：IT2 的输入通道连续读取至 Data Buffer，各 PFCU 分别处理 filter，输出通道积累后写回 SRAM。](../gallery/assets/arxiv-2022-photofourier-F9-e03e81df59290c15.png)](../gallery/papers/arxiv-2022-photofourier.md#f9)

*样本外原图 · arXiv:2211.05276v1，物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2022-photofourier.md#f9) · [原文页](https://arxiv.org/pdf/2211.05276v1#page=9)*

<details><summary>答案与可复用画法</summary>

输入五行以五色表示行身份，(b) 在一维容量 20 下仅展开前四行，15×1 卷积核由每行三个权重加两个零得到。(c) 对照二维滑窗，(d) 一维核移位至第三输出行时超出当前 tile；(e) 红框标明跨行时二维零填充和一维卷积得到不同结果，(f) 标出该 tile 输出可保留和无效的段。颜色是行来源而非值大小，红色不是测得的误差率；格数只对应这个小算例，不是硬件并行度或存储器规格。

**画法：** 同时画正常算子与受容量限制的变换，保留元素标识与无效区；避免用普通流水箭头把数据线性化误画成物理连线。

两组 MRR（微环谐振器）、Lens、PD（光探测器）之间插入 S/H（采样保持）；§IV-A 指它缓冲 Fourier 平面上的 PD 输出以重叠两段计算。图上 Input 2、Input 1 标示示意，在未提供周期刻度时不能直接读出流水延迟；“同时处理两个 convolution/吞吐翻倍”是设计分析，不是该图所测的吞吐。

**画法：** 用缓存位置而非框数说明两段流水。

(a) 一块 CMOS processing tile 的权重生成与输出处理，625 MHz SRAM 与 10 GHz DAC 经 Data Buffer 衔接；(b) PhotoFourier-CG 的 CMOS 激活 SRAM、8 个 Tile/WS 和光子芯粒的 8 PFCU，红色分发路径是共享 activation MRR 到各 PFCU 的连接，非实测数据流速；(c) PFCU 内部 MRR/PD 按每组 32 器件示意，DAC/ADC 接 CMOS；§V-A 说明 CG 是 2.5D 双芯粒设想，NG 则使用更先进集成技术，两者不可混作同一实物或已测频率。虚线是局部展开，不能计为额外通信链路。

**画法：** 总览画芯粒连接，微观展开区分器件阵列和转换电路；不同频域显式标出缓冲。流水图并非物理芯片剖面，也非时钟测量。

§V-F.2 以 tile 2、16 输入通道为例：同一 tile 的通道在 Activation SRAM 连续存放，一次慢时钟读入 Data Buffer，快域每周期取一个通道广播，作者描述 16 个 filter 并行、组内光探测器积累、跨组 CMOS 积累。右图 OT2OC1 至 OT2OC16 写回相应位置；图中颜色区分通道示例，箭头说明数据依赖，不是实际波形或存储地址数值。原图(a) PFCU16 下标 F3，而(b) 是 F16；正文明确每 PFCU 独立 filter，保留此标签冲突不擅改。F9 的 16 路例子与 F5 的 CG 8 路布局并非同一配置。

**画法：** 在硬件结构图之后另画逻辑连续性、缓冲、广播、累加和写回；若要证明重叠与每周期吞吐，另添带刻度的时间图。

对读 [F6 单元基线功耗](experimental-components.md#photofourier-f6)、[F12 版本功耗](experimental-components.md#photofourier-f12) 与 [F13 跨论文比较](experimental-cost.md#photofourier-f13)，模型结果不等于物理实现验证。

</details>

[返回数据流缩略入口](design-browse.md#browse-flow) · [返回结构缩略入口](design-browse.md#browse-structure)

<a id="openrdma-gpu-nic"></a>
## 73. OpenRDMA：绕开 CPU 的 GPU 提交，究竟绕开的是哪条路径？

**先看图：** F1 三色箭头是在画三套物理硬件还是三套控制路径？F2 中 CPU 仍在，为何称 GPU-native？

### F1 · 同一 GPU/NIC 端点上的三种每操作控制路径比较

[![OpenRDMA F1：传统 CPU proxy、IBGDA、OpenRDMA 用三色及编号表示控制路径，共用网络与负载传输。](../gallery/assets/arxiv-2026-openrdma-F1-dc30ef2c06fe7774.png)](../gallery/papers/arxiv-2026-openrdma.md#f1)

*样本外原图 · arXiv:2611.07559v1，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-openrdma.md#f1) · [原文页](https://arxiv.org/pdf/2611.07559v1#page=5)*

### F2 · GPU/CPU 软件层、NIC 多路径引擎与四通道网络传输层

[![OpenRDMA F2：上 GPU HBM/kernel 和 CPU，中 TX、重传、RX，底部四个 FTile Channel。](../gallery/assets/arxiv-2026-openrdma-F2-0cf3239e69acc966.png)](../gallery/papers/arxiv-2026-openrdma.md#f2)

*样本外原图 · arXiv:2611.07559v1，物理 p10 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-openrdma.md#f2) · [原文页](https://arxiv.org/pdf/2611.07559v1#page=10)*

<details><summary>答案与可复用画法</summary>

§2 在同样的本端和远端 GPU/NIC 布局上，橙色走 CPU proxy，浅蓝 IBGDA 由 GPU 生成完整 WQE 并通知，深蓝 OpenRDMA 每请求写 8-byte token，NIC 生成请求；虚线步骤 0 是 CPU/runtime 预配 QP、Slot、credit，不属于每次发送。三个方案均借 NIC 直接移动 GPU payload，不能把数据通路直连当作控制路径都无 CPU。图上的 9/7/5 个步骤为作者抽象的控制事件，不是测得的周期或延迟。

**画法：** 保持同一端点拓扑，用颜色及编号表示变化的控制责任；把初始化画为独立虚线，不把步骤数当速度。

§3 三条端到端路径：GPU doorbell 触发 NIC 组装 WQE、DMA 取负载并散射包；接收端 packet buffer、parser、RQ Bitmap、DMA placement 和 Ordered Queue Manager 生成可消费 flag；重传方向由 ACK/SACK/NAK、WQE record/scoreboard/Timer 反馈到发送路径。红实线为软件协调重传逻辑，红虚框标可替换部分，不意味着每个发包都过 CPU，也不能把两个虚框视为两片 NIC。四个 FTile 通道各画 100GE MAC 是架构参数，从图不能推出实际 400 Gbps。摘要写 FPGA 原型正在开发，不等同已落地真机。

**画法：** 分层列组件、分区画 TX/RX 与重传反馈，图例区分普通硬件、软件协同、可替换逻辑；明确 flag 是完成条件。

</details>

[返回数据流缩略入口](design-browse.md#browse-flow) · [返回结构缩略入口](design-browse.md#browse-structure)
