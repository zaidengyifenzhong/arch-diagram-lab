# 动手练习：从机制文字到能被别人读懂的图

配套阅读：[learning-path.md](learning-path.md)。先用下面两张论文原图做 5 分钟读图练习；后面的 AsterSim 是可选的原创教学设定，不是论文结论，也不代表唯一合法布局。

每次修订保留前一版，用一句话写明“改了什么，防止哪种误读”。不要只记录“更美观”。

<a id="assassyn-first-look"></a>
## 5 分钟原图入门：画目标硬件，还是画工具？

先看同版 Assassyn 的 [F2：目标流水线与表示](../gallery/papers/isca-2025-assassyn.md#f2) 和 [F3：工具输入、转换与产物](../gallery/papers/isca-2025-assassyn.md#f3)（物理 p3，原图、署名及许可在图卡）。

| F2：目标系统 | F3：工具流程 |
|---|---|
| [<img src="../gallery/assets/isca-2025-assassyn-F2-f8f1595bc593dab5.png" alt="Assassyn F2：目标流水线、FIFO握手和多种表示" width="280">](../gallery/papers/isca-2025-assassyn.md#f2) | [<img src="../gallery/assets/isca-2025-assassyn-F3-4c249b7e781d32ba.png" alt="Assassyn F3：语言前端、IR与Sim和Impl后端" width="280">](../gallery/papers/isca-2025-assassyn.md#f3) |

先写两句话，再展开答案：

1. **图内可见：** F2(a.1) 的 `ready` 反向箭头与数据箭头是什么关系？F3 分岔之前的一个方框叫什么？仅凭末端标签能认定它们是芯片上的数据通路吗？
2. **需要查正文：** 两张图是否足以证明生成的仿真执行与 RTL 按周期一致？到哪里找这一主张的证据？

<details>
<summary>看不清原图？展开文字线索（不含答案）</summary>

F2(a.1)：FIFO 边界可见 `push.data`、`pop.data`、`valid` 和 `pop.ready`；`pop.ready` 的箭头与相应的数据箭头方向相反。F3：沿语言前端和中间表示往后读，图中分出 Sim 与 Impl 两路；另有 `Naturally aligned` 标注。

</details>

<details>
<summary>展开答案与证据位置</summary>

F2(a.1) 将 FIFO 数据与反向 ready 握手分开；ready 反向不表示数据逆行。F3 分岔前的方框是 (b) Compiler Opt. & Rewrite（编译器优化与重写）；Sim／Impl 是工具的两个输出方向，不是芯片上的两条数据路径。画图时先给箭头命名，再明确方框属于目标系统还是生成工具。

图上的对应关系和 Naturally aligned 标注不等于一致性证明。[§2.1（物理 p3–4）](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=3)说明抽象；生成执行的对齐还需核对 [§7 Q5 Alignment（物理 p11）](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=11) 的方法和验证范围，不能仅凭箭头或性能均值作结论。可继续已有的 [F2／F3 自测](../gallery/papers/isca-2025-assassyn.md#f3)。

</details>

<a id="three-return-arrows"></a>
## 3 分钟原图对照：三种回箭头，是同一种循环吗？

三张均复用已收录完整原图，不新增图片资产或精选计数。点击查看大图与逐图署名许可；Chassis 为 arXiv:2410.14025v3 作者稿，DICE 为 arXiv:2607.24221v2 作者稿，均为 CC BY 4.0，不混作出版社 PDF。

| A：Chassis F4 · p6 | B：Chassis F1 · p3 | C：DICE PHY F11 · p8 |
|---|---|---|
| [<img src="../gallery/assets/asplos-2025-chassis-F4-2c2d5a895e7fae37.png" alt="Chassis F4：混合精度表示图的分组与回边" width="260">](../gallery/papers/asplos-2025-chassis.md#f4) | [<img src="../gallery/assets/asplos-2025-chassis-F1-e7b88dea69c3ccdb.png" alt="Chassis F1：Variants 与 Heuristics、ISel、Evaluate 回路" width="260">](../gallery/papers/asplos-2025-chassis.md#f1) | [<img src="../gallery/assets/isca-2026-dicephy-F11-22986ba083898424.png" alt="DICE PHY F11：Router A/B 内的数据路径和 ACK/NACK 反馈" width="260">](../gallery/papers/isca-2026-dicephy.md#f11) |

**先作答：** 将 A／B／C 分别归到“候选表示关系”“工具处理回路”“目标系统控制反馈”。每张找一个节点名称和一条边的终点作为依据。哪张能仅凭回箭头确定迭代次数或耗时？

<details><summary>展开答案：读对象和边标签，不靠回线形状</summary>

- **A：候选表示关系。** 已核验图卡登记为混合精度等价图；节点有算子、f32／f64 标记和变量，虚线分组中包含多项。回边不单独证明生成程序会循环执行这些算子。
- **B：工具处理回路。** 从 Variants 经 Heuristics、ISel、Evaluate 返回 Variants，主路径另通向 Regimes 和 C；返回的是工具图中的候选处理关系，不是芯片数据反馈。
- **C：目标系统控制反馈。** Router A／B 边界内，红色 NACK、绿色 ACK 回到发送侧缓冲位置，绿色线还接向接收侧 VA；反馈终点和消息名不同于正向 Serial Link。这里只辨认图内连接，完整触发、重试和终止规则不能由颜色补出。

**三张都不能仅凭回线确定次数或耗时。** B 的 Evaluate 不自动等于硬件实测，C 是目标路由器示意而非实物测量；A 的等价表示也不意味着各种浮点实现逐位相同。对应已核验读法：[A](design-execution.md#chassis-representation-cycles) · [B](design-execution.md#chassis-candidate-loop) · [C](design-systems.md#dice-router-feedback)。

</details>

**画法选择：** 表示候选时标清节点类型与分组；表达工具改进时标回到哪个产物；表达系统反馈时标消息及发送／接收边界。若还要给执行次数或延迟，另提供相应证据，不能让回线形状代替。

<a id="three-number-meanings"></a>
## 2 分钟原图对照：相似的数字，为什么不是同一种语义？

先看三张完整原图，再展开答案。均复用已发布资产，点击进入同版图卡、署名与许可；本练习不新增原图或精选计数。

| A：Cxlalloc F2 · p4 | B：LVM F7 · p9 | C：HMFS F5 · p6 |
|---|---|---|
| [<img src="../gallery/assets/asplos-2026-cxlalloc-F2-54aca3dc2225a853.png" alt="Cxlalloc F2：描述符与数据区重复出现 S0、L0 等对象编号" width="260">](../gallery/papers/asplos-2026-cxlalloc.md#f2) | [<img src="../gallery/assets/micro-2025-lvm-F7-07ace1bb2e10e1a8.png" alt="LVM F7：Walk Cache、Walker 与主存模型和 PTE 之间的①②③" width="260">](../gallery/papers/micro-2025-lvm.md#f7) | [<img src="../gallery/assets/socc-2025-hmfs-F5-75b2e6c621de6087.png" alt="HMFS F5：元数据创建过程中①插入、②父目录更新、③状态更新" width="260">](../gallery/papers/socc-2025-hmfs.md#f5) |

**先作答：** 哪张数字是对象索引，哪张是操作步骤，哪张的①②不必连续发生？每张指出一处图内证据，再指出一个必须查正文的条件；重复编号能证明复制吗，步骤号能给出耗时吗？

<details><summary>展开答案：索引、条件路径与操作顺序</summary>

- **A：对象索引。** 图内 S0／L0 等标签在描述符区和 App Memory 数据区重复，且由 Small／Large、Desc／Data 分组；这是跨区域定位对象，不是先做 S0 再做 S1。重复标签不证明数据复制或搬移，具体描述符关系仍需[同版物理 p4](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=4)，不能从框的重复猜实现。
- **B：带条件的路径。** 图内①在 LVM Walk Cache 附近，②连接主存模型与缓存，③连接 PTE 与 Walker；但命中条件没有靠编号本身写全。[已有同版正文核验（§4.6.2，物理 p9）](../gallery/papers/micro-2025-lvm.md#lvm-entry-text-check)确认：对同一次模型 lookup，①为 LWC 命中，②为未命中时从主存取模型，是备选路径；③为到达叶节点后访问 PTE。完整 walk 可能包含多次 lookup，不能扩大成整次 walk 中①②必然互斥，也不能把①②③一律排成三个连续周期。
- **C：操作顺序。** 图内①落在新元数据插入处，②突出父目录 child 指针与 mtime，③将 SC 改为 SN；图例给出 StatusCreating／StatusNormal。[同版 create 正文与 F5（物理 p5–6）](https://raw.githubusercontent.com/kurodes/SoCC25-HMFS/f9b0759f32aaa4b0f64c3667eb25a4134c754492/Accelerating_Distributed_Filesystem_Metadata_Service_via_Decoupling_Directory_Semantics_from_Metadata_Indexing.pdf#page=5)确认先插入 StatusCreating 元数据，再更新父目录 child 与 mtime，最后设为 StatusNormal。这里的步骤号确实表示设计操作顺序，但没有实测时间；child／parent／sibling 连线是元数据引用，不是网络消息。

</details>

**画法选择：** 索引贴对象，分支写条件，顺序才用步骤号。同形标记可以有不同语义，但每张图的图例或图注必须讲清；可见位置帮助定位，触发条件与顺序依据仍要能追溯到正文。[返回设计选图入口](design-browse.md#browse-design)。

<a id="color-meaning-evidence"></a>
## 2 分钟原图对照：有渐变或色阶，就是定量热图吗？

| A：Quartz F4 · 物理 p4 | B：Revelator F6 · 物理 p7 |
|---|---|
| [<img src="../gallery/assets/micro-2025-quartz-F4-2af0f268959dcd7b.png" alt="Quartz F4：操作颜色在分区与组合任务中保留" width="360">](../gallery/papers/micro-2025-quartz.md#f4) | [<img src="../gallery/assets/arxiv-2508.02007v2-revelator-F6-45f9d830f0301332.png" alt="Revelator F6：候选的绿色1和红色0、0至4色阶及单个过滤结果" width="360">](../gallery/papers/isca-2026-revelator.md#f6) |

两张均复用已发布完整原图，点击查看版本与署名；A 为 MICRO 2025 作者稿、CC BY 4.0，B 为 arXiv:2508.02007v2、CC0 1.0。

**先作答：** A 的渐变表示什么？B 同时出现颜色、小数和 0–4 刻度，是否就能称为实测性能热图？要把颜色真正用来比较实验数值，图注至少还应说明什么？

<details><summary>展开答案：身份、决策示例与观测数值分开</summary>

- **A：操作身份。** 图例明确 `colors = different Einsums`。最终任务中的渐变保留前面操作的颜色，不是耗时从低到高；没有数值色条，不按深浅给任务排名。参见[已有 F4 对读](design-organization.md#quartz-task-composition)。
- **B：候选标记与机制状态。** 图上绿色 1／红色 0 区分候选，旁边的小数属于 Hash-Based Allocation Ratios；0–4 色阶位于带宽监视器中，示例注释只允许推测度到 1。已有[同版图卡](../gallery/papers/isca-2026-revelator.md#f6)将数值登记为工作示例。它可以展示数值或等级，却没有一组实验观测的行列坐标、采样条件和统计量，不能把颜色改称成功率、测量带宽或性能热图。
- **定量对照另看已核验的原文链接：** [ModServe F18，arXiv:2502.00937v2 作者预印本，物理 p11／§5.3](https://haoran-qiu.com/pdf/modserve-preprint.pdf#page=11)以 Text:Image 实例分配和图文请求比例为两个配置轴，格内数值与色条编码 P99 TTFT（秒），两个模型分面。颜色对应什么统计量、单位、配置以及各面板色标范围都需明确；缺失格不能当零。这是**原文链接，未转载／未收录原图**，详见[实验选型表](experimental-selection.md#choose-by-data)。不将它与 A／B 视作同场性能比较。

</details>

**画法选择：** 类别用离散图例，身份跨面板保持一致；候选标记写出判定含义；定量色图写清每格对象、统计量、单位与色标范围。色阶本身不能证明数据来自实测，模拟或示例也必须标明。此练习不增加图片、精选数量或热图覆盖。

## 可选：AsterSim 文字到图练习

以下保留原有练习与编号，AsterSim 部分用于语义整理与布局训练；无需完成它们才能浏览真实论文图。

## 练习 1：不画图，先划清知道与不知道（15–20 分钟）

### 题目

教学设定：

> Trace input 向 Event queue 提供事件；队列把 next event 交给 Execution engine。Scheduler 向执行引擎发送 select 控制，选择依据包含 Policy state 提供的 policy。执行引擎向 Resource model 发出 resource request；资源模型向调度器返回 completion feedback。

交付：

1. 用一句话写这张总览图回答的问题。
2. 列六个实体及六条有向关系，关系写明内容。
3. 把下面六句话标成“设定支持 / 不足以判断”：
   - 队列容量为 64。
   - 调度器控制执行引擎的选择。
   - 资源模型是一颗独立芯片。
   - 资源模型的完成反馈到达调度器。
   - 每个事件需要 10 ns。
   - Policy state 如何更新已由这段话说明。

### 参考答案

- 问题可写：“事件数据、调度决策和资源完成反馈如何连接？”不要写“该系统能加速多少”。
- 六个实体就是设定中的六个命名对象。
- 六条边：输入 → 队列（events）；队列 → 执行引擎（next event）；调度器 → 执行引擎（select）；策略状态 → 调度器（policy）；执行引擎 → 资源模型（resource request）；资源模型 → 调度器（completion feedback）。
- 六句话依次：不足以判断、支持、不足以判断、支持、不足以判断、不足以判断。

**修订门槛：**少一条边、反向一条边或把未知细节当事实，都先回改语义表。暂不评分配色与位置。

## 练习 2：决定论文需要哪些图（20 分钟）

### 题目

假设你要介绍这个教学系统的三件事：系统职责、一次成功调度的步骤、把调度策略从整体模拟器中分离出来的设计变化。请设计三张“图卡”：

```text
图型：
读者问题（一句）：
看完应带走的结论（一句）：
必画实体 / 关系：
明确省略：
不能靠这张图证明：
```

### 参考答案与判分点

| 图卡 | 问题与核心结论 | 省略 / 不能证明 |
|---|---|---|
| 总览 | 数据路径、选择控制、反馈在哪里相遇？三种关系应区分 | 不展开策略算法；不能证明吞吐量 |
| 机制 | 一次成功执行前后经历什么？入队 → 选择 → 预留 → 执行 → 释放 | 暂不画失败重试；不能把横向距离读为时间 |
| 前后对比 | 策略分离改变了哪项职责边界？策略成为显式模块 | 不画所有系统组件；不能证明加速或开销降低 |

不要求措辞相同。若三张图都只列模块、没有步骤或变化，就是重复信息，应重做图卡。

## 练习 3：总览灰稿与“只改布局”挑战（30–40 分钟）

### 题目

用练习 1 的语义表画总览，仅使用黑、白、灰；每条箭头带标签。先不要看生成图。

再画第二版：把主路径从横向改成纵向，保留所有实体、方向和标签。两版必须表达同一系统。最后找一位同学，或自己遮住设定，只看图回答：

1. 谁发出 select？
2. completion feedback 回到哪里？
3. policy 与 events 是同一种信息吗？
4. 哪些对象的物理位置仍未知？

### 参考答案

1. Scheduler。
2. Scheduler，不是直接回到 Event queue。
3. 这张教学图把它们分别作为控制信息与事件数据表达；不要只用颜色说明差异。
4. 全部对象的物理部署位置都未由该总览确定。

可以采用“输入—队列—执行—资源”主路径，另放“策略状态—调度器”，用外围回线连接资源反馈。纵向版同样正确。**答案不在盒子的坐标里。**核对来源：`examples/01-overview.json`。

**修订门槛：**两版边集合一致；无穿过文字的边；箭头终点明确；改变位置未改变“包含于哪个边界”。如果删边才能画整齐，说明需要重新路由或拆面板，而不是删机制。

## 练习 4：机制顺序不等于时间测量（30 分钟）

### 题目

新增教学设定：

> 一次成功调度依次经过 Enqueue、Select、Reserve、Execute、Release。Enqueue 向 Select 传递 ready event；Select 向 Reserve 传递 selection（选择控制）；Reserve 获得 Capacity state 的 available slots 信息，并在成功后向 Execute 给出 grant；Execute 向 Release 传递 completion；Release 向 Capacity state 返回 return slot。

交付：

- 画五个编号阶段和 Capacity state。
- 给每条边写标签；图注写明“成功路径、概念顺序，非按时间比例”。
- 找出两项设定没有解释、但完整实现可能需要说明的事项。
- 回答：如果 Reserve 得不到资源，能否直接从图中断言它会丢弃事件？

### 参考答案

主链是五个阶段，另有 Capacity state → Reserve（available slots）与 Release → Capacity state（return slot）。这些盒子表示阶段与状态，不是五颗处理器。

两个合理的缺口：预留成功如何更新 / 扣减容量状态；资源不足时等待、重试或其他处理如何执行。原始教学图没有完整描述这些细节；把缺口标出来比自行补出“真实实现”更好。

不能断言会丢弃事件；设定只描述成功路径。若你要扩展成含失败分支的图，必须先新增并显式标注教学假设，例如“资源不足则等待后重试”，而不是声称原示例已经如此定义。

核对来源：`examples/02-mechanism.json`。边角色也要看载荷：`selection` 在本示例表示选择控制；边的类别应按关系含义判断，而不是按两个端点的左右位置判断。

**修订门槛：**成功顺序、授权条件及释放反馈可读；不写未经给出的持续时间；读者知道没有展示完整状态机。

## 练习 5：前后对比，克制你的结论（25 分钟）

### 题目

Before：Events → Monolithic simulator。

After：Events → Execution engine；Scheduling policy → Execution engine（select event）。

画两面板对比，让共同输入容易对应，新增显式策略模块容易找到。禁止加入加速比、延迟曲线或“更快”标签。写两句话图注：一句结论，一句范围限制。

### 参考答案

可用同名、相近位置的 Events 帮助对应；After 中显式标出 Scheduling policy 的职责，而不是只让它变成另一种颜色。示例答案：

> 策略职责从整体模拟器中分离为显式的 Scheduling policy 模块，由其向 Execution engine 发出选择控制。此图只比较职责分解，不表示完整接口集合或测得的性能收益。

生成图将新出现的显式模块标为 `Scheduling policy [NEW]`；`[NEW]` 指这里的职责分解变化，不声称新增调度能力或物理硬件。

Before 中没有独立策略盒子，**不等于 Before 没有调度策略**；可能只是职责耦合在整体模块内。After 多了一个盒子，也不意味着多了一台机器。核对来源：`examples/03-before-after.json`。

**修订门槛：**读者能指出“改变的是什么”和“不变的是什么”；左右面板没有借助不一致的输入名或缩放制造误导。

## 练习 6：核对编码、精调样式，但不改变语义（20–30 分钟）

### 题目

选择练习 3 或 4，检查并补齐在语义阶段确定的、仅用于本图的视觉字典。若之前没有确定，请先修订语义方案，再渲染；不要把有技术含义的颜色或线宽视为事后装饰：

```text
实体形状表示：
边界表示（若没有，写无）：
数据边：
控制边：
反馈边：
强调色表示：
交叉线是否连接：
```

先做灰度版本，再加最多少量强调色；不要求固定颜色数量。将图缩到实际使用宽度，看文字与线条。检查去掉所有颜色后，能否仍回答前三题。

### 参考答案

一种可行方案：实体用矩形并用文字区分职责；数据用实线加载荷标签，控制用虚线加控制标签，反馈沿外围并标 completion / return slot；强调色只突出本图讨论的对象。也可以用其他组合，条件是图例定义、逐边一致、黑白仍可读。

这不是通用标准：虚线在其他论文中可能表示可选路径、逻辑边界或尚未发生的操作。不得在阅读陌生图时套用本题字典。

**修订门槛：**样式前后关系表完全不变；每种非装饰性视觉编码能被解释；图例与图中实际使用一致。仅把所有盒子涂成不同颜色，不算完成。

## 练习 7：评审一张“漂亮但错了”的图（20 分钟）

### 题目

假设某图有如下问题，按“先修语义，再修阅读，再修装饰”排序，并写具体修改：

- A. completion feedback 被画到 Event queue。
- B. 紫色用于三个互不相关的含义，没有图例。
- C. 图下写着“阶段等宽，所以耗时相等”。
- D. 一个箭头穿过 Scheduler 的文字。
- E. 总览标题只是“Architecture”。
- F. AFTER 面板标着“2× faster”，却没有实验或依据。

### 参考答案

先处理 A、C、F：A 改回 Resource model → Scheduler；C 删除错误解释，注明概念顺序不按时间比例；F 删除无依据性能结论。B 若已导致关系含义歧义，也属语义优先级，应重新定义编码。随后修 D 的路由、改 E 为具体问题或核心主题。A/C/F 内部的先后顺序不是考试重点；不能为了配色先忽视错误机制。

## 练习 8：把方法迁移到一张真实论文图（30–45 分钟）

从项目 `corpus/` 中选择**已有原图来源和核验定位**的一张图。只读它的原图、图注和对应正文，填写学习路线中的阅读卡。不要用本文的合成例子答案替代原论文。

交付：一张阅读卡、一份实体关系表、一个不冒充原图的“我自己的理解草图”，以及至少一个回查正文后修正的误解。如果没有发生误解，可写一个经过核实的疑点，不要编造学习经历。

**验收：**原文事实与个人推测分栏；每项关键解释可回到图注或正文；记录图号、页码与来源；未解释的符号明确留作未知。没有核验材料时，先完成前七题，不猜论文图内容。

## 进阶练习：像作者一样做取舍，而不是像描图员一样复制

以下 A–D 题基于已核验的九图种子记录。当前项目还增加了 Eyeriss、RowClone、Plasticine 三篇九图，合计六篇十八图；见 [架构论文对照](../corpus/expert-comparisons.md) 与 [跨组复核](../corpus/synthesis-review.md)。这是有目的的样本，不是行业统计规范。打开原图及相邻正文后作答；来源、页码与逐图证据见 [corpus/README.md](../corpus/README.md) 和 `corpus/figures.json`。这些题目评估设计判断，不要求逐像素重绘。

### A. FireSim 图1与图2：能否合并？

**任务：**写出合并后的收益，以及至少两个可能的误读；再说明你会保留哪些边界、标记。

**参考判断：**合并可能减少来回对照，但容易混淆目标系统与宿主执行资源，也可能混淆目标网络连接与宿主 / 模型连接。若必须合并，需要明确目标与宿主两层、映射关系以及重复实例的数量表达。若一张图塞不下这些信息，分图并非不够高级，而是合理的解释安排。不能只因“少一张图”就删掉层次。

### B. Ray 图4与图6：哪些“统一风格”会破坏意义？

**任务：**有人建议所有边都改成同样的蓝色、同样的细实线，使全篇更统一。请分别指出两图会丢失什么，并提出可行替代方案。

**参考判断：**图4需要保留数据、控制与状态依赖的区分；图6有提交、调度、负载信息的编码，且图注明确线宽表达请求率。统一线条会抹掉信息。可以统一字体、标签密度和边框处理，但保留必要的关系区别；重新编码时必须同步更新图例，不能删掉原语义。图6无数值比例尺，保留线宽含义也不允许从像素宽度估算吞吐量。

### C. AIFM 图4与图5：为什么不全部改成流程图？

**任务：**分别写出必须保留的三项信息，并说出一种错误箭头会暗示的错误事实。

**参考判断：**图4应保留本地 / 远端状态区分、位号或字段边界、字段与标志位解释；其核心是表示格式，不是执行先后。图5应保留全局 / 每核层次、日志类别和对象内部放大的关联；把放大引线改成执行箭头可能误导读者认为对象字段是后续处理阶段。对图5而言，所有箭头强行套用单一“数据流”图例也会混淆链表、指针关联和细节引出。

### D. 用一句“删除理由”证明你真的理解

每张图各选一个候选删减，填写：

```text
我想删除 / 合并：
图的核心主张：
删除后仍能回答的问题：
删除后不能再回答的问题：
因此保留 / 删除 / 移到另一个面板：
需要同步修改的正文或图注：
```

**验收：**不能只说“更简洁”。例如压缩重复对象可以保留层级主张，但必须维持重复范围的表达；删掉边类型图例则可能直接损害依赖解释。允许两种相反决策都通过，前提是清楚交代读者问题与代价，并且没有扭曲原机制。

### E. 用新增真实图反驳自己的“画图规矩”

从 [架构论文对照](../corpus/expert-comparisons.md) 的原论文链接读取对应图与图注，任选两条判断进行反驳，再写一个有前提的新版本：

- “论文一定先总览后细节。”参考反例：Plasticine 图3、4是局部图，图5才到芯片级。修正版：顺序应配合正文论证，不是固定图序。
- “一张图不能有两层抽象。”参考反例：Eyeriss 图1、RowClone 图1使用有关联的局部放大。修正版：避免的是不说明关系的混层，而不是所有多尺度图。
- “框和线越少越好。”参考反例：Plasticine 图3、4保留局部实现细节，RowClone 图4需要状态与电路细节。修正版：检查删后是否还能解释机制，不用固定框数评价。
- “所有新意都要用 NEW 盒子标出来。”参考反例：Eyeriss 图6用数据关系，RowClone 图4用操作和状态变化解释机制。修正版：新意可能在关系、状态或映射，不一定是新增部件。AsterSim 的 `[NEW]` 只是练习5的一种局部表达。

**验收：**指出具体图号和被推翻的绝对措辞；提出保留适用范围的判断。不要把反例再倒过来变成“所以总览必须最后放”之类的新死规矩。

## 统一评分与修订出口

每项 0–2 分：0 = 缺失 / 错误，1 = 部分做到但需口头补充，2 = 独立读者可正确理解。

| 维度 | 2 分的表现 |
|---|---|
| 问题与结论 | 一句话说明读者问题，结论没有超出图和设定 |
| 实体与抽象 | 名称、职责、边界清楚；没有把逻辑模块冒充物理部件 |
| 关系与方向 | 必要关系完整，标签准确，方向与设定一致 |
| 范围与诚实 | 省略、假设、概念顺序或性能限制被明确交代 |
| 可读性 | 标签不被遮挡，起终点明确，最终尺寸可读 |
| 视觉一致性 | 同义同形，图例匹配，去色后核心信息仍在 |

总分只帮助定位问题，不代替语义审查。建议达到 10/12 再整理终稿；**关系方向错误、无依据事实或伪性能结论存在时，无论总分多少都先修订。**“参考答案坐标不同”不扣分；信息正确但布局不同，往往正说明你在理解而非描摹。

<a id="orca-sarathi-pipeline-bubbles"></a>
## 草灰蛇线：两篇论文的 F8，后一篇改变了什么假设？

这次沿着一条明确引用的边查图，不是仅凭图形相似推断思想传承。以下均为**原文链接**，不新增图片、固定样本或精选计数，也不运行论文实验。

| 当年示意 | 后来提出的问题 | 后来提供的实证 |
|---|---|---|
| [Orca · OSDI 2022 F8（物理 p10）](https://www.usenix.org/system/files/osdi22-yu.pdf#page=10) | [Sarathi-Serve · OSDI 2024 F8（物理 p8）](https://www.usenix.org/system/files/osdi24-agrawal.pdf#page=8) | [Sarathi-Serve F13（物理 p13）](https://www.usenix.org/system/files/osdi24-agrawal.pdf#page=13) |

**先看图再作答（5分钟）：**

1. Orca F8(a) 和 (b) 的空白有什么不同？下一批何时可以进入流水线？
2. Sarathi-Serve F8 上半图已经有多个批次在途，为什么仍然出现气泡？下半图较窄的差异能直接换算为减少了多少毫秒吗？
3. F13(a) 的柱子和 F13(b) 的柱子各测什么？它们是否直接数出了 F8 的气泡？

<details><summary>展开答案：沿着图号找到后来改变的假设，再定位实验</summary>

**第一步，辨认早期图的解释对象。** Orca F8(a) 用三个 Worker、AB/CD/EF 三批请求的迭代排布说明调度器可以让多批在途；F8(b) 展示按请求调度时，当前批结束前不能接纳下一批，还需要拆为更小的 microbatch 来填流水线。图中横轴只有 Time 指示，示意的相等块宽没有给出时长或采样记录。原文 p10 的 Pipeline parallelism 段是核对入场规则的地方。

**第二步，找到后文明确引用的旧图。** Sarathi-Serve §3.3（物理 p8）直接引用 Orca [75] 的 Figure 8，并在自己的 F8 用两路 GPU 流水线展示不均匀计算时间引起的气泡。正文列出三个来源：相邻批的 prefill token 数不同，prefill 与 decode 算量差异，以及 decode 的上下文长度差异。上图标出前两类；正文补充第三类。下图用分块 prefill 和组合批次说明减少气泡的设计意图，并非可从像素长度换算毫秒的同次运行日志。两张 F8 的 worker 数和请求例子也不同，不能作数值前后对比。

**第三步，回到独立实验。** Sarathi-Serve §5.3 / F13（物理 p13）使用 Falcon-180B，两节点各四块 A100，经 100 Gbps Ethernet 互连；(a) 是仅 decode 批的中位 inter-token latency/TBT，对照跨节点 TP8 与节点内 TP4、跨节点 PP2；(b) 是给定严格或宽松延迟 SLO 下的系统容量，比较 vLLM TP8、vLLM TP4:PP2、Sarathi-Serve TP4:PP2。前者涉及通信安排，后者同时考察调度/并行配置和约束下容量；两者都不是直接测量 F8 所画的气泡宽度或个数。不要从图示推断 GPU 利用率数值，也不要把另一篇论文不同环境的性能数值当作共同基线。

**画图时能迁移的原则：** 同一种流水线问题，可以先画请求入场约束，再画执行时长不均匀的反例，最后用独立数据图回答性能问题。保留时间单位、样本/工作负载及基线身份；无定量轴的机制图只负责解释因果路径，不负责给出性能证明。

**复现边界：** Sarathi-Serve 的[论文 artifact 附录（物理 p19）](https://www.usenix.org/system/files/osdi24-agrawal.pdf#page=19)指向历史 `osdi-sarathi-serve` 分支，并说明 CUDA 12.1、A100/A40 和逐图 README；不能把当前仓库主页配置自动当作 F13 的实验条件。本次未运行代码或确认该历史分支当前状态。

</details>

来源定位：两份 USENIX PDF 均为 19 页，已核对上述物理页、图注、正文及图的视觉内容。Orca PDF SHA-256 `b8038438ad8ff99bb131c1a6e16f7df10cf2f962aeb1bf4f1c00cc37e70658ca`；Sarathi-Serve PDF SHA-256 `2416e51f584230107739783e5995d3dea3efad93f189e2c3119434d62a31412c`。仅链接，不分发 PDF 或图片。

<a id="spectrasim-model-vs-tool"></a>
## 5分钟原文对读：SpectraSim 的工具、目标硬件抽象与验证

来源：Wenbin Liao、Zengshi Wang、Zhuoyuan Yang、Chao Fu、Jun Han，*SpectraSim: Characterizing and Modeling Modern GPU Ray-Tracing Architectures*，[arXiv 2612.40742v1](https://arxiv.org/abs/2612.40742v1)，18页。精确版本的 PDF SHA-256 `12deac0d72d833d53bbe812a867386a2a027c960c72ed4fbe9e55ada18320737`。已核对图面和对应正文；本版本页面为 arXiv 非独占分发许可，因此仅保留原文链接，不发布图片、PDF，也不计原图或固定样本覆盖。

先打开 [F11 · p9](https://arxiv.org/pdf/2612.40742v1#page=9)、[F12 · p10](https://arxiv.org/pdf/2612.40742v1#page=10)、[F14 · p12](https://arxiv.org/pdf/2612.40742v1#page=12) 和 [F18 · p14](https://arxiv.org/pdf/2612.40742v1#page=14)，再用自己的话回答：

1. F11 的最上排和中间的方框分别属于什么层面？两组往返箭头说明为什么不能把所有工作都固定为一次性的指令轨迹吗？
2. F12 和 F14 哪张解释核心内部任务，哪张解释目标存储层次？F14 中 base 与 +RT-Hier 是否是两种独立的实体芯片？
3. F18(a) 和 F18(b) 的纵轴分别对谁计时？一张结果图中的准确度和模拟运行速度能否相互推出？

<details><summary>核对答案与原文证据</summary>

- **工具边界（§5.1 / F11）：** 顶排为被捕获的原生 shader 路径、ray records 和 GPU 构建后的场景快照，而非芯片上的三个存储器。模拟器将 trace-driven SM 与 execution-driven traversal 连接起来；遍历提出 shader 测试，返回决定和距离，可能改变后续待处理工作，2/3 可以发生多次，最后完成查询。C++ 和 RTL 是同一次模拟二选一的后端，不是目标 GPU 内两套硬件同时计算。
- **目标抽象（§5.2/F12，§5.4/F14）：** F12 展开 C++ RT core 模型，两个 SM 共用 admission 管理，图画出一个局部 endpoint；橙色标示命中反馈对剪枝边界的更新。F14 则展开配对 SM 的 traversal memory hierarchy：base 的 issuer-private L0/issuer L1 与 +RT-Hier 的共享 L0、按地址选择 home L1 是模拟器里的两套模型条件，不是对两块不同芯片拍摄的物理拓扑。可对照 [F10 · p8](https://arxiv.org/pdf/2612.40742v1#page=8) 看作者如何从受控探针排查竞争假设，而非从 F14 的图形外观推断真实厂商微架构。
- **验证边界（§6.1–6.2 / F18）：** (a) 是目标 L40 warm dispatch timing 的相对误差，七场景×三分辨率21点，±15%是参考带；论文在不含WKND的六场景18点报告6.72% MAPE，含WKND后为9.54%，WKND最高分辨率偏差+63.71%。(b) 是256²分辨率模拟两个dispatch的宿主机 wall time（对数轴）；斜纹柱为超过2小时截止的基线，不是精确完成时间。输出hit/miss一致、遍历工作序列一致、目标计时精度及宿主仿真速度是不同验证问题；不能由其中一个推断其他三个。

**可以迁移的画法：** 同一模拟器论文可以先画工具边界和捕获输入，再画被建模的目标资源和相互影响，最后让独立实验回答准确度及运行成本。区分图示、竞争假设、探针结果和模型验证；不把模拟器内的字段或流程自动当成厂商公布的物理拓扑。本次未运行模拟器或复现实验。

</details>

<a id="orbit-symmetry-time"></a>
## 5分钟原文对读：ORBIT 的网络放置反例、精确性与缩减规模

来源：Zhan Song、Bahar Asgari、Cunxi Yu，*ORBIT: Exact Symmetry Reduction for Distributed Training Simulation*，[arXiv 2612.36121v1](https://arxiv.org/abs/2612.36121v1)，4页，239,994字节；PDF SHA-256 `0a77ad1f43bcb577262921acf78f81b09bb4102a7118b89120d21ed9a458bef2`。该精确版本为 arXiv 非独占分发许可，仅提供原文定位，不分发图或 PDF，不计入原图及固定样本覆盖。

先看 [F2 · p2](https://arxiv.org/pdf/2612.36121v1#page=2)，再看 [F1 · p1](https://arxiv.org/pdf/2612.36121v1#page=1) 和 [F3／表 II · p4](https://arxiv.org/pdf/2612.36121v1#page=4)。

1. F2(a/b) 的 8 个 rank 与 F2(c/d) 的 4、8 个网络节点有何区别？为什么同一阶段执行相同程序并不足以保证只模拟一个 rank？
2. F1 的 21 根位置对应什么设计组合，误差测量的是宿主机仿真时间，还是模拟目标训练作业时间？
3. F3 两条等宽的分段柱是否表示两种规则的仿真速度相同？哪里能找到宿主运行开销与拥塞条件下的反例？

<details><summary>核对答案与原文证据</summary>

- **目标与缩减抽象（§III/F2）：** (a) 的两级流水线各含四个 rank，(b) 只保留 0 和 4，省略的发送者的到达事件依赖当前保留 rank 的发送时刻与固定延迟。后两子图比较同一通信阶段在不同物理网络放置上的示意：四节点环内各消息一跳，阶段同步；在八节点环占用相邻四节点时，3→0 为三跳、其他为一跳，假定发送时刻不再成立。图中同样的前三个阶段，full run 的 rank 0 在 5 个 hop-time 结束而错误缩减在 9 结束。这是给定单位跳延迟的概念反例，不是实机网络测量。省略模拟对象也不等于移除目标系统的实体设备。
- **目标误差（§I/F1）：** 128 个 rank、两级 pipeline、ring collective，枚举 128 节点的二维和三维 torus 共 21 种；每条链路条件为 960 GB/s、936.25 ns，采用默认延迟规则。柱子表达朴素缩减的目标训练作业完成时间误差，8 种无误差，13 种结果偏长 22.5%–82.0%；并不是 ORBIT 的宿主运行加速比。
- **适用性（§IV/F3、表 II）：** 两行都是相同数量的 468 个设计、每设计 4096 rank，分段表示实际保留 rank 数量所属区间，而非时间或吞吐。默认规则只有 3 个设计不能缩减，sum-of-hops 规则有 144 个不能缩减。表 II 单独比较宿主 EPYC 9334 上三次运行的均值：8192 rank 默认规则工作流从 379.55 s 到 4.59 s，而不能缩减的 1024 rank 条件反而从 15.41 s 到 17.29 s。不能把保留 rank 的比例直接换算成宿主速度。
- **精确性的边界（§III、§IV／Table I、Congestion）：** 形式证明对应确定性事件模型及 A1–A6 假设，尤其网络延迟不随其他流量变化。作者另在拥塞感知后端报告反例：58 个环网络的比较中全部出现不一致，保留 rank 完成时间最大差异达 76.1%。因此不能把无拥塞模型的精确性等同于对真实有拥塞网络的无条件准确预测。

**画图时的迁移：** 先用同样的程序、不同网络放置构造最小成立／不成立反例，再分别画目标误差、适用范围或缩减比例，并以独立表格记录宿主开销；避免一张加速图承担所有验证主张。本次未运行模拟器、未复现实验。

</details>

<a id="omnisim-concorde-speed-boundary"></a>
## 5分钟跨论文练习：两张仿真速度图，计时边界是否相同？

先看 [OmniSim F8 · p11](https://arxiv.org/pdf/2508.19299v1#page=11) 及 [Concorde F10 · p9](https://arxiv.org/pdf/2503.23076v1#page=9)，再看 [OmniSim F2](../gallery/papers/micro-2025-omnisim.md#f2)、[Concorde F3](../gallery/papers/arxiv-2025-concorde.md#f3) 和 [F9](experimental-specialized-performance-continued.md#concorde-f9)。

1. 按图轴写下这两项工作的输出（被模拟量）和输入；两项报告的速度优势能否直接排名？
2. OmniSim F8(c) 中的紫色部分与 Concorde F3 虚线框有什么共同点、又有什么重要区别？是否都已算入主速度对照？
3. 如果用户在相同程序上搜索多个目标配置，而不是只运行一次，哪些阶段可以摊薄？试从原文找出一处复用失败的反例及一处改变搜索空间粒度的代价。

<details><summary>核对答案与制图启发</summary>

- **不同目标、不同参考：** OmniSim 的 HLS 功能输出独立见 Table 3；F8(a) 比较目标时钟周期与 C/RTL co-simulation（正文平均偏差0.09%）；(b) 宿主端到端运行秒数，§8.2.1 在所选 Type B/C 设计上报告几何均值30.7倍；(c) 该工具编译及执行秒数。死锁不是0周期。Concorde 的 F9 是对目标CPU预测的 CPI 误差，参考为作者的 gem5-based 逐周期模拟器；F10 横轴是同一CPU核的实际运行秒数，对单次1M区域预测、100个随机1M区域预测，以及逐周期1M/1B区域分别作CDF。它没有在每条预测中逐周期重放完整1B程序。两个工具的参考、目标、输入粒度和宿主时间边界不同，不能把30.7倍与10^7倍直接排高低。
- **编译和预处理不都是同一栏：** OmniSim F8(b) 包含前端编译；紫色是 F8(c) 的编译分量、可直接核对。Concorde F3 的轨迹分析和解析特征预计算是离线准备，F10的168 µs是在线查询均值；§5.2.3 另报同一1M区域全面参数预处理3959 s（单核，195 s轨迹分析、3764 s解析建模）。正文另外报告100次顺序查询平均1.7 ms，而168 µs×100=16.8 ms，未说明两种聚合／计时为何不同，不宜自行修改数值或用它们进行精确总时长估算。
- **复用的条件：** OmniSim §8.2.3/Table 6 从(2,2)改为(2,100)可增量重模拟（77.86 µs），改为(100,2)违反复用约束，须重模拟，但可保留编译产物（0.31 s）；完整初次运行2.10 s。Concorde §5.2.3 全参数空间约2.2×10^23组合的预计算耗时3959 s，相当于文中约107次相近warmup的逐周期模拟；ROB、LQ、SQ按2的幂离散化后，空间变为约1.8×10^18组合，预处理257 s，相当于文中约7次逐周期模拟。缩小参数空间与免费加速不是一回事。训练与生成标签另有一次性成本（§5.2.4）。如果以一次预处理加N次查询为总成本，只有在输入轨迹或模型特征可合法复用、目标配置在覆盖范围内时，此计量边界才成立。具体摊销阈值须由匹配任务的实测时间算出，而非将107或7当成普遍规律。

**画法选择：** 如果需要逐工作负载显示目标输出误差、端到端宿主时间与阶段分解，可借 OmniSim 用同一工作负载轴的三面板；如果时间跨多个数量级且关注样本分布，用 Concorde 的对数CDF，同时单列输入粒度、预处理和训练成本。加一道对照复用不成立的反例，避免把热启动数字写成冷启动端到端时间。

原文定位：OmniSim arXiv:2508.19299v1，13页，1,133,124字节，SHA-256 `c2dfa06d70004aa1061eaf6aafc2cbfee1f0db3a6ff0942546ced9bcb5a35aa8`，§8.1–8.2 [p11–12](https://arxiv.org/pdf/2508.19299v1#page=11)；Concorde arXiv:2503.23076v1，15页，2,829,870字节，SHA-256 `4a94d9e2a209d036c9278352524c901c712afbec372349e45e72f450e9bd4f0a`，§5.1–5.2 [p9–11](https://arxiv.org/pdf/2503.23076v1#page=9)。重用现有图卡，未生成新图、未运行模拟器或复现实验。

</details>
