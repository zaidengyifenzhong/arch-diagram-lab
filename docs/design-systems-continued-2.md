# 系统边界、协议与资源表示（第三册）

[设计精选总览](design-figures.md) · [按问题扫图](design-browse.md#browse-design) · [上一册](design-systems-continued.md)

<a id="case-lightspeed"></a>
## 192. Lightspeed：优化器的搜索流程、验收证据和并行编辑后的合并

F1将搜索主线和测量/隔离基座分层；F2把单lane诊断、预测与重新规划画成证据回路；F3明确组件代码所有者与合并边界。与[实验轨 F4–F6](../experimental/credits-arxiv-2026-lightspeed.md)对读，尤其注意论文承认后期batch与主协议不一致。

### F1：优化搜索主流程与测量隔离基座

[![round0 seed lines、每轮LLM控制、focus workload、lane、stitch与record；底部配对验收和隔离](../gallery/assets/arxiv-2026-lightspeed-F1-900afb28f81574ad.png)](../gallery/papers/arxiv-2026-lightspeed.md#f1)

*样本外原图 · Lightspeed · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-lightspeed.md#f1) · [原文](https://arxiv.org/pdf/2612.37458v1#page=2)*

**先看图：** 并行三个lane是否意味着同时用GPU测三个候选？候选局部加速就会更新全局record吗？

<details><summary>核对答案与画法</summary>

§3–7：round0根据reference profile提出K种seed，隔离agents各生成独立分支；每轮选择一个tree node，以parent相对reference最慢的workload作focus，用nsys/host/NCU证据选1–3 lanes，分别写/修/测并按code ownership stitch再重新judge。生成并行但GPU工作串行；局部lane收益需focus/whole task不显著变慢才可局部胜出，图示record需全局paired win；§4.3还允许独立score超margin，跨seed再配对计时、结束差异超margin报告不一致。底层是pinned clocks、同process交错父/子、precision float64 check、device-state guard、sandbox及ancestry-only prompts。图的计时协议不代表后期§8.7每点遵守：该batch按最高观测值选best且两winner违规。

**选图建议：** 框架图把搜索算法与测量/验收基座分开画，标局部winner、全局record和GPU资源互斥；不要把设计原则当全部报告结果已实现。

</details>

### F2：单lane从瓶颈假设到实证重规划

[![hypothesize→test→narrow→locate→plan→write benchmark；两种返工路径和条件](../gallery/assets/arxiv-2026-lightspeed-F2-2834f24aed5af605.png)](../gallery/papers/arxiv-2026-lightspeed.md#f2)

*样本外原图 · Lightspeed · 物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-lightspeed.md#f2) · [原文](https://arxiv.org/pdf/2612.37458v1#page=8)*

**先看图：** 这是一条必经的固定profiler流水线吗？每次失败都会无限诊断和重试？

<details><summary>核对答案与画法</summary>

§6.4：从GPU Speed Of Light/Scheduler Stats猜compute、memory、latency或underfilled，先声明确认/反证条件；证据否定则测试下一种，确认则粗到细定位unit/level/launch及工作/字节是否必要，找到瓶颈即可提前停，最多一份cached source NCU pass。planner提出一种机制、NCU证据、预测指标，writer scope check并对parent做paired verdict；初次失败且lane占≥50% GPU time时可基于现有分析与已测attempt重新规划、最多3次；不是所有lane重试，也不是3次硬件测量。灰框host/工具相关步骤，GPU串行。

**选图建议：** 诊断流程明确可证伪条件、早停、返工触发与预算边界；将测量证据和修改计划分开，避免把固定每步必经的流水线画法误导读者。

</details>

### F3：按代码所有权并行编辑与合并后复验

[![四列parent、conv lane、GroupNorm lane、stitched；颜色owner、粗边changed blocks](../gallery/assets/arxiv-2026-lightspeed-F3-baa33f34afb80865.png)](../gallery/papers/arxiv-2026-lightspeed.md#f3)

*样本外原图 · Lightspeed · 物理 p10 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-lightspeed.md#f3) · [原文](https://arxiv.org/pdf/2612.37458v1#page=10)*

**先看图：** stitched是否把两lane的全部修改机械合并？两边独立赢了即可证明组合赢？

<details><summary>核对答案与画法</summary>

§6.5：颜色表示代码域归属，粗框表示实际修改。只改自有pieces的lane按片段合并，灰色shared buffers及define保留parent；若lane修改共享code则特殊处理，另一lane改动应用到base，超过本lane变更两倍的冲突diff拒绝；合并后照新candidate重新benchmark和judge。两局部winner可能因交互而组合失败；图是代码所有权与编辑范围，不是不同硬件执行周期。

**选图建议：** 并排同结构的parent和多个变体，颜色标归属、边框标差异；明确shared code、冲突处理和合并后独立复验。

</details>

<a id="case-shine"></a>
## 193. SHINE：断电恢复不能恢复已经错过的传感输入

[F1（原文p2）](https://arxiv.org/pdf/2612.35729v1#page=2) 用电力、数据和电压监督三类箭头分隔节点边界；含未核实来源的小图标，保留原文链接，不复制。F2状态机与[实验轨F3](../experimental/credits-arxiv-2026-shine.md#shine-f3)及Table I–II对读，区分计划、实际输入、发布与准确率。

### F2：能量受限的执行状态机与恢复条件

[![正常选择、输入采集、块级HDC搜索、发布或临时推理；低能量、检查点、待机、断电和唤醒的不同颜色路径](../gallery/assets/arxiv-2026-shine-F2-146d5d615dda03c9.png)](../gallery/papers/arxiv-2026-shine.md#f2)

*样本外原图 · SHINE · 物理 p2 · CC BY-NC-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-shine.md#f2) · [原文](https://arxiv.org/pdf/2612.35729v1#page=2)*

**先看图：** 恢复检查点后，断电时漏掉的输入是否还能重新采集？低电量时必定写检查点吗？

<details><summary>核对答案与画法</summary>

§II-B–D：每输入开始按可用电容能量比例选择计划且中途固定；F2中的HDC搜索按256维原子块推进，d≥dmin可由置信度早停，低能量可发布临时结果；只有脏状态投入有用能量Eprog≥βEckpt时才提交，新预测绕过门槛。若不足下一任务能量进入Standby；掉电后电压达Vresume恢复最新检查点，但错过样本永远丢失，窗口过期不恢复采集；若新观察改变特征，搜索从d=0重启。箭头为条件状态迁移不是等时间执行路径。

**选图建议：** 状态机用不同箭头区分正常进度、能量等待和恢复；给每种阈值精确定义，明确物理输入与可恢复程序状态边界。

</details>

<a id="case-endure"></a>
## 194. ENDURE：从固定硬件故障到逻辑MAC再到训练异常的抽象边界

F1提供目标阵列的数据流与绑定，F2对照固定位置与随机位置的误差传播，F3同时用硬件时空视图与张量视图跟踪一个MAC。F4为[原文循环代码（p7）](https://arxiv.org/pdf/2612.32094v1#page=7)，仅原文链接。结合[实验F5–F10](../experimental/credits-arxiv-2026-endure.md)看注入简化如何改变检测结论。

### F1：Weight-stationary 目标阵列与张量索引

[![PE坐标、B各元素、Input SRAM送A、累加方向向下、C写回Accumulator SRAM](../gallery/assets/arxiv-2026-endure-F1-bc6fa748a6480268.png)](../gallery/papers/arxiv-2026-endure.md#f1)

*样本外原图 · ENDURE · 物理 p3 · CC BY-NC-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-endure.md#f1) · [原文](https://arxiv.org/pdf/2612.32094v1#page=3)*

**先看图：** 3×3阵列是否就是论文实验的实际芯片大小？同一个PE只计算一个固定MAC吗？

<details><summary>核对答案与画法</summary>

§II-A/V-C/VI：F1只是WS数据流例子，权重B预装，A从左流入，各列部分和向下，PE空间坐标绑定k1,n1，时间循环遍历m及k/n tile；固定映射下同PE对应重复张量坐标但不是单一MAC。实验模拟128×128阵列，BF16乘法器；F1并非实测芯片。

**选图建议：** 硬件抽象画PE坐标、张量索引、数据移动和输出累加；分清示例阵列尺寸与实际配置，保留时空绑定的入口。

</details>

### F2：固定故障PE与随机位置误差传播示意

[![同样三个GEMM、上固定对角PE并反复使用d列、下随机位置、红渐深及注入点](../gallery/assets/arxiv-2026-endure-F2-02d39fe32972f891.png)](../gallery/papers/arxiv-2026-endure.md#f2)

*样本外原图 · ENDURE · 物理 p5 · CC BY-NC-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-endure.md#f2) · [原文](https://arxiv.org/pdf/2612.32094v1#page=5)*

**先看图：** 红色渐深是否是按实测PPL或固定误差数值映射的热力图？随机注入的点更分散是否一定更严重？

<details><summary>核对答案与画法</summary>

§IV-B：F2为机制例，非测量。固定PE(d,d)使列d的部分和反复受到同一缺陷，下一GEMM将已有误差作为流式A操作数，再作用在对角PE；可能放大，也受掩蔽、分块、操作数和活跃时段影响。随机位置版本保持示例误差但破坏相关性，不等于真实同一物理故障。实际训练差异见F10及§VIII-B。

**选图建议：** 对照图保持同一运算序列、张量形状和误差标记，突出单一改变的映射条件；定性颜色不当成量化热力图。

</details>

### F3：硬件时空与张量坐标对齐的四阶段注入框架

[![上方PE×逻辑time格、下方A/B/C，M、A、ΔC三次中间量，黑框追踪同一MAC](../gallery/assets/arxiv-2026-endure-F3-001abf2790cd485e.png)](../gallery/papers/arxiv-2026-endure.md#f3)

*样本外原图 · ENDURE · 物理 p7 · CC BY-NC-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-endure.md#f3) · [原文](https://arxiv.org/pdf/2612.32094v1#page=7)*

**先看图：** 所有经过缺陷PE的MAC是否都会得到非零错误？四阶段框是目标阵列每个周期都执行的硬件电路吗？

<details><summary>核对答案与画法</summary>

§V：先按反向绑定取得缺陷PE的全部MAC集合M，再用间歇活跃过程筛出A⊆M；活跃不保证输出被破坏（电路掩蔽）。离线由网表得到操作数相关误差模式LUT，运行时对当前操作数查得数值误差δ，按输出坐标累积ΔC，软件算出Cfaulty；图示2×2和两个k/n tile，时间是映射逻辑步而非实测ns。每次训练前后向GEMM执行这套抽象，不是在目标PE上新增四段硬件pipeline。F4循环定义与公式2说明空间/时间绑定；实际尺寸补齐后跳过越界坐标。

**选图建议：** 同一颜色贯穿硬件事件、语义坐标和数值更新；分别标缺陷绑定、活跃子集和实际误差，不将软件注入过程误画成硬件执行周期。

</details>

<a id="case-coordflow"></a>
## 195. CoordFlow：先画清GPU–Host物理路径，再解释端口时间共享

先对读F1和F2以明确不同拓扑的共享资源，再看F8如何把物理边界变为调度边界。与[实验F3–F7](../experimental/credits-arxiv-2026-coordflow.md)对读。再读F10–F13调度机制。[F9（p5）](https://arxiv.org/pdf/2612.33453v1#page=5)同时有机制与数值对照，仅链接；[实验 F14–F20](../experimental/credits-arxiv-2026-coordflow.md#coordflow-f14) 说明端到端、链路带宽和消融中的不同基准。

### F1：三种PCIe连接拓扑及CPU–GPU／GPU–GPU路径

[![PIX单级共享switch、PXB多switch、NODE不同host bridge；橙/蓝分流](../gallery/assets/arxiv-2026-coordflow-F1-662c6e3ae436ecb2.png)](../gallery/papers/arxiv-2026-coordflow.md#f1)

*样本外原图 · CoordFlow · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-coordflow.md#f1) · [原文](https://arxiv.org/pdf/2612.33453v1#page=2)*

**先看图：** 同样两个GPU是否意味着相同D2D路径和Host拷贝争用？橙色与蓝色是否代表两条独立专用物理链路？

<details><summary>核对答案与画法</summary>

§2.2：PIX经单共享switch直达peer，PXB经级联switch直达peer，两种的host流仍共享上行并与同GPU peer流竞争本地端口；NODE同一NUMA node下不同host bridge，D2D经CPU内部互连，而非所有GPU跨socket。颜色区分流路径不是专用线路；双向PCIe入/出端口，H2D DMA读请求走out、completion data走in，所以不能仅凭数据方向判断无冲突。示意不表示实际链路速率或带宽。

**选图建议：** 用同一组GPU、CPU和颜色规范并排对比拓扑，只改变桥/switch路径；在后续图给每种路径的实测带宽。

</details>

### F2：四GPU混合PIX/PXB拓扑及共享上行

[![Root switch与三个下游switch、GPU2/3同leaf、其他跨leaf；CPU-GPU/GPU-GPU路经](../gallery/assets/arxiv-2026-coordflow-F2-5ac9aaef583c6b6c.png)](../gallery/papers/arxiv-2026-coordflow.md#f2)

*样本外原图 · CoordFlow · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-coordflow.md#f2) · [原文](https://arxiv.org/pdf/2612.33453v1#page=3)*

**先看图：** 是否应该把这个节点称为四个GPU都属于PIX？GPU2与GPU3的局部D2D路径是否必须经过root switch？

<details><summary>核对答案与画法</summary>

§2.2/F2：GPU2和GPU3通过同一个下游switch是PIX，其余通过多个switch的组合路径为PXB；CPU–GPU流共享root uplink，跨switch的D2D可能还和host流共享子树上行。nvidia-smi连接类型为GPU对属性，不是所有GPU统一标签。这里只表示路径，不能按箭头数量计算带宽。

**选图建议：** 实际系统常混合多种pair拓扑，用根/叶switch和局部连接类型标清，不只写PCIe互联。

</details>

### F8：离线拓扑感知规划与在线chunk级调度架构

[![模型/拓扑→planner与round模板；服务框架D2D/host流两队列→gate/priority/zero-idle→PCIe设备](../gallery/assets/arxiv-2026-coordflow-F8-8bc7f15f8da058f3.png)](../gallery/papers/arxiv-2026-coordflow.md#f8)

*样本外原图 · CoordFlow · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-coordflow.md#f8) · [原文](https://arxiv.org/pdf/2612.33453v1#page=5)*

**先看图：** 离线规划是否固定运行时所有传输顺序？图中的三个模块是三段串联PCIe硬件流水线吗？

<details><summary>核对答案与画法</summary>

§4.2：离线profiling端口方向、pair带宽并构造冲突免除round模板；静态模式可固定，动态MoE或迁移产生偏斜矩阵需在线实例化bytes分配。在线high queue承载同步临界D2D，low queue包含host copy及后台D2D；gate对活跃collective排他，interval profiler与adaptive chunk按间隙/截止时间调度，zero-idle依赖每round计算和传输。三个机制是协调策略，不是物理硬件三级pipeline。底部CPU、Host memory、PCIe、GPU是真正目标资源抽象。

**选图建议：** 系统图将软件角色与硬件资源分层，清楚标注offline模板与online动态分配，队列对应不同流及优先级。

</details>

### F9：从同流端口匹配到不同流的互斥（仅 [原文 p5](https://arxiv.org/pdf/2612.33453v1#page=5)）

**先看图：** a中GPU之间的彩色箭头和b中Gate的含义是否相同？2.7/18.1GB/s是否就是所有拓扑的可预测值？

<details><summary>核对答案与读法</summary>

§5.1：a中三个D2D round的matching约束为每个out/in port分别唯一peer；b中因H2D读请求也占out、D2H可阻塞D2D，在线gate对同GPU的两个方向端口实施host copy与collective互斥。二者分别解决同流、跨流问题。图a标注带宽示例并非普适pair速率，实验见F3–F5。原图含机制及带宽数值，仅提供原文链接。

</details>

### F10：偏斜流量的固定轮转与分块匹配

[![同4个source GPU，两种配对时间排程，Idle灰块与peer目的列](../gallery/assets/arxiv-2026-coordflow-F10-674c27301568977e.png)](../gallery/papers/arxiv-2026-coordflow.md#f10)

*样本外原图 · CoordFlow · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-coordflow.md#f10) · [原文](https://arxiv.org/pdf/2612.33453v1#page=6)*

**先看图：** 右图没有灰块是否证明任意流量和拓扑都可完全利用所有PCIe端口？

<details><summary>核对答案与画法</summary>

§5.1.1：均匀流量同pair速率的循环轮转可达到最忙port负载下界L；不均匀时一round完成取最长pair，短传输等待。以实测独立pair速率b换算chunk时长Q、补齐dummy idle到最忙port负载Lq，再按matching提取round，长传输可分段。图只演示特定四GPU偏斜矩阵，不代表所有port永不空闲；若负载不均或受共享root路径、launch和实际并发带宽限制，还会有空闲。无量化时间坐标。

**选图建议：** 并列同一流量与资源泳道，标明确Idle、peer与round边界；理论下界依赖独立pair rate及端口排他模型，不能把示意长短当实测毫秒。

</details>

### F11：整块host copy与分块后抢占的时间关系

[![GPU计算/等待/collective和PCIe Host copy/Comm两泳道，蓝红依赖箭头](../gallery/assets/arxiv-2026-coordflow-F11-db95c3f394f7e53d.png)](../gallery/papers/arxiv-2026-coordflow.md#f11)

*样本外原图 · CoordFlow · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-coordflow.md#f11) · [原文](https://arxiv.org/pdf/2612.33453v1#page=7)*

**先看图：** Early stop host copy是否允许硬件中途暂停一个在飞DMA descriptor？

<details><summary>核对答案与画法</summary>

§5.2.1：GPU下层collective阻塞下一层；整块异步host copy服务更晚消费者但占住PCIe使集体通信等待。切分成多个descriptor后，优先级高的D2D等当前一个chunk完成即可开始（抢占只在chunk边界），余下host chunks到之后gap恢复。蓝红箭头是不同consumer deadline，不是实际传输时长或DMA取消指令。

**选图建议：** 示意调度图用独立GPU/PCIe泳道，标明消费者依赖与抢占粒度，尤其注明当前descriptor不可抢占。

</details>

### F12：优先队列、间隙估计、分块与适配判断

[![框架D2D/CPU-GPU、high queue直达PCIe、low queue经adaptive chunk、interval profiler、fitness checker](../gallery/assets/arxiv-2026-coordflow-F12-b56cbd06cfade74b.png)](../gallery/papers/arxiv-2026-coordflow.md#f12)

*样本外原图 · CoordFlow · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-coordflow.md#f12) · [原文](https://arxiv.org/pdf/2612.33453v1#page=7)*

**先看图：** low queue能否被持续高优先级请求无限饿死？适配判断是否等于实际完成时间保证？

<details><summary>核对答案与画法</summary>

§5.2.1：高优先同步D2D在当前chunk完成后优先，低优先包括H2D/D2H和异步D2D migration；interval profiler估计collective间隙，适配决定发送或延期；过大chunk可能阻塞下一个collective，太小有DMA launch开销。EDF按consumer deadline排序，每间隙有remaining bytes／remaining intervals的最低份额，可覆盖fitness判断；deadline到时残余任务提升为realtime，在消费者kernel前推进。图本身未画这个例外，需正文补足；测量gap的估计不保证实际deadline全部命中。

**选图建议：** 队列流程图把测量反馈、fit/不fit分支与截止期例外分开；明确图中省略的防饥饿策略，以免误读绝对优先级。

</details>

### F13：三种隔离／重叠方案的端口和计算并行时间线

[![三面板各In port、GPU、Out port；dispatch peer G1–G3、GPU tile与return；Idle阴影](../gallery/assets/arxiv-2026-coordflow-F13-0a9e8805865dd8c7.png)](../gallery/papers/arxiv-2026-coordflow.md#f13)

*样本外原图 · CoordFlow · 物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-coordflow.md#f13) · [原文](https://arxiv.org/pdf/2612.33453v1#page=8)*

**先看图：** Zero-idle 是否完全消除了GPU wait？in和out能否在同一方向叠加多peer？

<details><summary>核对答案与画法</summary>

§5.2.2：隔离版round→全部compute→return有stage barrier；仅重叠版出阶段并发dispatch且整个dispatch完成后才能计算，return与计算重叠；zero-idle用专用copy engine按conflict-free dispatch round交付数据、逐source completion触发对应expert计算，输出就绪后out端口可stream return，剩余空隙给ready低优先chunk。不同方向端口可独立，但同方向每轮最多一个peer；图仍有初始GPU wait与资源先后约束。横轴是示意顺序而非真实trace，定量对照F7。

**选图建议：** 拆开入向端口、GPU SM与出向端口，显式画生产者完成和消费者启动，三方案用相同任务规模示意；保留未消除的等待。

</details>

<a id="case-starinfer"></a>
## 196. StarInfer：机架级副本与内存资源边界，先解释为什么跨GPU重取

F1/F8抽象机架级资源和router/directory，F12/F14解释复用边界、权重驻留与路由。对读[实验原图](../experimental/credits-arxiv-2026-starinfer.md)，理解带宽、等待、缓存及并发干扰。F1不同资源组织示意→F2–F7带宽、缓存机会及干扰→F8全局目录与设备副本→F9–F11传输冲突及chunk时序→F12分布式复用边界→F13驱逐策略效果→F14权重驻留与路由。F15–F19端到端比较、分块消融、缓存容量及并行部署；F20–F24请求长度、路由不均、基础引擎、扩展性与tail折中；F25–F28驱逐打分、撤销、分块成本及固定分块反例。

### F1：副本本地驱逐、共享慢层与机架内GPU池化对照

[![a两副本各自完整weights与KV、b卸载到共享host/SSD、c跨GPU共享KV和部分weights及chunk调度](../gallery/assets/arxiv-2026-starinfer-F1-60af30569a900c74.png)](../gallery/papers/arxiv-2026-starinfer.md#f1)

*样本外原图 · StarInfer · 物理 p1 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-starinfer.md#f1) · [原文](https://arxiv.org/pdf/2612.35240v1#page=1)*

**先看图：** c是否表示整个机架只有一个模型副本，远端KV每一步都从NVLink直接计算？

<details><summary>核对答案与画法</summary>

§1/§3：每replica仍可执行完整模型；a本地eviction无跨replica可见性，b共享慢层但GPU eviction局部，c通过distributed eviction决定保留哪些状态，各副本可fetch其他GPU的KV及缺失权重。§3.2强调远端状态先搬到本地HBM再复用，不为每token反复远读；prefill仅保留子集、decode保留完整weights，illustration两副本是资源比较而非所有节点都有相同角色。无带宽或容量比例信息。

**选图建议：** 先用同构副本图表明本地资源、共享层、变化后的权重／缓存，区分访问发生位置及数据搬运，别用图框大小量化容量。

</details>

### F8：机架router、分布式目录与副本内执行架构

[![全局router含routing/central directory/eviction planner；prefill A与decode B、inventory/local scheduler/copy engine/host memory，五个编号](../gallery/assets/arxiv-2026-starinfer-F8-02348fbc01e6d59d.png)](../gallery/papers/arxiv-2026-starinfer.md#f8)

*样本外原图 · StarInfer · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-starinfer.md#f8) · [原文](https://arxiv.org/pdf/2612.35240v1#page=5)*

**先看图：** 中央目录是否保存完整KV与权重？A的p被驱逐是否意味着全机架p不可再用？

<details><summary>核对答案与画法</summary>

§3.1–3.3：1各replica暴露inventory metadata，router聚合KV/recurrence checkpoint位置；A有p KV但B有checkpoint时只fetch缺失部分，source pin与destination reservation共同保护搬运。2 prefill持有部分weights，fetch缺层；3 copy engine按ready time/deadline分块；4 eviction planner评估跨副本复用边界，移除不会丢失有效前缀的重复状态，如A逐出p而B仍保有；5 routing同时考虑负载、prefix与预期weight stall。目录是元数据而非实际KV存储；host offload亦纳入决策。图编号为示例流程不是必经五步或周期。

**选图建议：** 先画global router与本地数据/控制边界，在同一示例标p跨副本变化、控制元数据与数据传输箭头，标注非每步必经。

</details>

### F12：混合注意力模型的分布式复用边界

[![Request X token位置、A的保留与驱逐KV/CP、B保留KV、4k→3k边界](../gallery/assets/arxiv-2026-starinfer-F12-e80e715ea23031ee.png)](../gallery/papers/arxiv-2026-starinfer.md#f12)

*样本外原图 · StarInfer · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-starinfer.md#f12) · [原文](https://arxiv.org/pdf/2612.35240v1#page=7)*

**先看图：** A驱逐2k–4k段KV是否意味着全机架前缀复用必降到2k？保有checkpoint是否足以恢复前缀？

<details><summary>核对答案与画法</summary>

§3.2：同一模型与token prefix，每层所需状态在resume位置全部覆盖才有reuse boundary。混合attention需attention KV及recurrent checkpoint，二者可跨replica；B已驱逐0–2k重复KV（A仍有），A驱逐部分KV和4k CP后，其自身局部只能2k，B保有2–3k KV且A保有3k CP，故全局合至3k而非2k。单独CP不带匹配KV亦不能恢复，远端GPU或host state搬入本地后计算。横轴是token位置非时间与容量比例。

**选图建议：** 画同一token坐标轴、两副本各状态和驱逐的交叉标记，再标边界前后；把组合可用性与每副本命中分开。

</details>

### F14：权重驻留率与预取可隐藏性及路由阈值

[![A/B各r=3/4，A从B取4/7/11层；长prefill计算盖过fetch，短tail红等待→r=1](../gallery/assets/arxiv-2026-starinfer-F14-59ddf9580a2dfff9.png)](../gallery/papers/arxiv-2026-starinfer.md#f14)

*样本外原图 · StarInfer · 物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-starinfer.md#f14) · [原文](https://arxiv.org/pdf/2612.35240v1#page=8)*

**先看图：** r=3/4是否表示每个replica只执行75%的层？短tail是否等价于短总上下文？

<details><summary>核对答案与画法</summary>

§3.3：A/B以不同layer集合永久驻留3/4，其余本地暂时fetch，A仍计算所有层（缺层4/7/11从B搬入）。长prefill未缓存tokens多有计算时间隐藏传输，短tail可能是长prompt大量prefix hit后仅少量未缓存tokens；阈值τ比较未缓存tokens而非整个prompt长度，预计短tail路由到全驻留r=1 replica（例如decode）。r选取基于额外cache节省与weights stall时间的权衡，图的宽度为示意，不是性能数据或任意模型最优3/4。

**选图建议：** 用一组同层编号连通资源驻留与时间排程，在长短tail对照中用同样fetch路径，仅改计算间隙并明确路由条件。

</details>

<a id="case-sandglass"></a>
## 197. Sandglass：GPU资源上限、调度策略与执行边界是三个不同层次

先看[原文F1 p1](https://arxiv.org/pdf/2612.31910v1#page=1)、[F2 p2](https://arxiv.org/pdf/2612.31910v1#page=2)、[F4 p4](https://arxiv.org/pdf/2612.31910v1#page=4)，含图标先保留链接；[F6 p7 为代码](https://arxiv.org/pdf/2612.31910v1#page=7)。F3/F5对读[实验原图](../experimental/credits-arxiv-2026-sandglass.md)，理解资源窗口和执行机制。F1策略重配置对照(链接)→F2分层架构(链接)→F3资源窗口→F4信号与回收workflow(链接)→F5三种yield边界→F6策略模块代码(链接)→F7–9性能折中。F10–13实际分配、在线更新及同政策机制消融；F14–17粒度取舍、异常恢复、开销与kernel覆盖。

### F3：GPU资源窗口：空闲上限、紧迫触发与响应目标

[![SM数量-时间示意，132/16 SMs、触发100us、响应50us内](../gallery/assets/arxiv-2026-sandglass-F3-02286a1a71da93ff.png)](../gallery/papers/arxiv-2026-sandglass.md#f3)

*样本外原图 · Sandglass · 物理 p3 · CC BY-NC-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-sandglass.md#f3) · [原文](https://arxiv.org/pdf/2612.31910v1#page=3)*

**先看图：** pressed bound=16是否保证背景kernel立即抢占至16 SM？蓝色面积是实测GPU利用率吗？

<details><summary>核对答案与画法</summary>

§3.1/§3.2：H100 NVL空闲时背景kernel上限132 SMs，前景紧迫信号令pressed bound=16，示例目标在50µs内完成回收，信号解除恢复free bound。上限为允许驻留compute unit、每单元active program数量约束，不保证全占满；reaction bound是best-effort目标，取决于kernel可用yield点、开销预算、硬件调度。图中阶梯和数值即示例策略，不是实测回收轨迹。

**选图建议：** 画清资源上限的时间变化、触发前后、响应窗口；用不同图例标资源可用范围和实际执行，不能从示意面积推算利用率。

</details>

### F5：launch、tile与tile内span三种可回收粒度

[![两SM、tile编号、前景到达虚线、launch/yield/check标记，三个等待区间](../gallery/assets/arxiv-2026-sandglass-F5-cc18e9c95d2738a3.png)](../gallery/papers/arxiv-2026-sandglass.md#f5)

*样本外原图 · Sandglass · 物理 p5 · CC BY-NC-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-sandglass.md#f5) · [原文](https://arxiv.org/pdf/2612.31910v1#page=5)*

**先看图：** 同样前景在tile2附近到达，为什么三种反应上界不同？tile3被abandon是否意味着丢弃其计算结果或将两次写回？

<details><summary>核对答案与画法</summary>

§4.2/§4.3：原kernel只能launch边界控制，已经下发工作不能任意抢占；rewrite持久tile循环可在tile边界让出，进一步在tile内span边界检查可缩短反应，但产生恢复开销。未产生可见store且输入immutable的tile可按相同算术顺序重算；可恢复kernel保存部分状态或进度，避免重复可见副作用。退出CTA不能直接重返旧launch，continuation launch按新window重纳工作。三图为两SM例子，等待括号对应不同执行边界而非固定硬件时间或通用严格deadline。

**选图建议：** 保持相同SM和tile编号、相同前景到达时刻，三行对照边界及遗弃恢复箭头；说明重计算与恢复条件，不把示意宽度当精确延迟。

</details>

<a id="case-opsstencil"></a>
## 198. OPSStencil：从源代码到GPU launch，再到MPI边界通信的两层选择

F1将源程序、后端代码和运行时block shape选择区别；F2固定一次MPI域划分，与每次loop的halo交换/kernel计时建立边界。对读[实验F3–F8](../experimental/credits-arxiv-2026-ops-stencil.md)，理解为什么在线搜索与重放不同、改变域划分也改变本地kernel。F5含几何示意和实测速度，归实验轨而非纯机制。

### F1：DSL源程序到并行后端与GPU launch选择流程

[![Fortran/C/C++、共同Loop表示、三类代码生成模板、conventional compiler、二进制、MPI decomposition、OPS runtime selector三模式](../gallery/assets/arxiv-2026-ops-stencil-F1-5a646573b1a27e7f.png)](../gallery/papers/arxiv-2026-ops-stencil.md#f1)

*样本外原图 · OPSStencil · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-ops-stencil.md#f1) · [原文](https://arxiv.org/pdf/2612.33690v1#page=5)*

**先看图：** 图中MPI分解是否是每个kernel重新选择？Mode 1的探测是否会让用户kernel编译出新的计算语义？

<details><summary>核对答案与画法</summary>

§3.1–3.4/§4：源程序经parser形成loop表示，模板生成各语言/backend并编译为平台binary；本工作在既有GPU wrapper launch前插入block shape selector。MPI_Dims_create给初始域划分，决定本地range R；block B选后按ceil(R/B)逐维算grid，仍调用原kernel。Mode 0默认32×4×1；Mode 1每次调用测一个合法candidate；Mode 2按kernel、GPU/backend、维数及local range键取历史最佳，无匹配回退默认。三模式是可选执行路径，非每次顺序跑三遍；不改变数据模型、user kernel或ops_par_loop。

**选图建议：** 用颜色/边界区分编译模板、产物与运行时，图的三种模式标互斥选择；明确域划分与block shape不同层级。

</details>

### F2：一次MPI域划分与每loop的halo-计算流程和时间口径

[![MPI decomposition虚线框once、application、gather、sendrecv、scatter、kernel及halo exchange/kernel两组括号](../gallery/assets/arxiv-2026-ops-stencil-F2-1e31926436cdbeec.png)](../gallery/papers/arxiv-2026-ops-stencil.md#f2)

*样本外原图 · OPSStencil · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-ops-stencil.md#f2) · [原文](https://arxiv.org/pdf/2612.33690v1#page=7)*

**先看图：** MPI decomposition是否每个loop都计入halo time？sendrecv是否只表示跨节点NIC传输？

<details><summary>核对答案与画法</summary>

§3.3/§5.1：启动时ops_partition、MPI_Cart_create只一次，loop请求邻域时pack(gather)、MPI_Isend/Irecv与Waitall(sendrecv)、unpack(scatter)，随后GPU kernel。邻居同节点也可走内存传输，sendrecv不仅NIC；halo时间含三阶段；kernel time单列，不等于端到端wall time。图为逻辑阶段不是实测时间长度。每rank日志累加方向字节和时间；后续F7按rank/node映射拆通信量，不能按同一比例拆transfer time。

**选图建议：** 流程图可直接服务评价，给每阶段真实函数、括号画清计时归属，一次性与重复操作分开；留出阶段外开销，避免把两计时器当完整wall time。

</details>

<a id="case-hepscore-energy"></a>
## 199. HEPscore：从物理计量边界、软件接口到可用性决策

F1画外部参考计量链路，F2说明统一接口与后端实现，F7说明选择条件；对读[实验F3–F6](../experimental/credits-arxiv-2026-hepscore-energy.md)，特别适合看“高度相关”与“数值一致”为什么不是一回事。

### F1：整机参考计量与采集回传的物理边界

[![Load、供电线、电流电压ADC、能量计算模块、UART隔离、Arduino与USB回传](../gallery/assets/arxiv-2026-hepscore-energy-F1-daa1222c84e15281.png)](../gallery/papers/arxiv-2026-hepscore-energy.md#f1)

*样本外原图 · HEPscore · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-hepscore-energy.md#f1) · [原文](https://arxiv.org/pdf/2612.30449v1#page=5)*

**先看图：** 橙色USB箭头是否是被测供电路径？此图为何不足以证明RAPL测量准确？

<details><summary>核对答案与画法</summary>

§2.1–2.2：外部PZEM在供电线路测整机，Arduino经USB回传；被测电脑同时运行HEPscore并收集RAPL数据。图画参考仪器链路而非CPU/GPU微架构，RAPL内部计数器未展开。软件与外表每秒采集用于对齐，但计量域不同（RAPL文中为CPU/内存，PZEM含电源损耗、外围设备等）；单靠连线图无法验证同步精度或计量一致性。

**选图建议：** 测量架构宜用不同线型区分供电、传感、数字回传，明确参考系统与受测系统边界，并在图中标出第二种测量域；不要仅靠颜色表示语义。

</details>

### F2：统一能量测量接口与三类后端的类关系图

[![EnergyMeasurement uses EnergyReader，MSR/Powercap/Perf与Future Readers，方法签名](../gallery/assets/arxiv-2026-hepscore-energy-F2-b88b89b729e08be9.png)](../gallery/papers/arxiv-2026-hepscore-energy.md#f2)

*样本外原图 · HEPscore · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-hepscore-energy.md#f2) · [原文](https://arxiv.org/pdf/2612.30449v1#page=7)*

**先看图：** Future Readers是否已经实现？四条箭头表示四路同时测量吗？

<details><summary>核对答案与画法</summary>

§2.3/§3.1：EnergyMeasurement封装统一start/stop/get_energy/is_supported；三个具体reader访问同一底层RAPL计数器，选择可用后端而不是把三个传感值相加。MSR需root，powercap/perf可在适当配置下非管理员使用。Future Readers是PMC及ARM扩展占位，不是现有实现或已验证设备。

**选图建议：** 类图可表达接口、方法签名和实现边界；用虚线/独立标注区分尚未实现的扩展点，选择顺序另用流程图；不用类继承箭头表达数据时序。

</details>

### F7：计量接口可用性与优先级流程图

[![START、MSR/PCAP/perf三次菱形判断、三个Reader、Apply selected method](../gallery/assets/arxiv-2026-hepscore-energy-F7-1e5f91ea23b442a9.png)](../gallery/papers/arxiv-2026-hepscore-energy.md#f7)

*样本外原图 · HEPscore · 物理 p14 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-hepscore-energy.md#f7) · [原文](https://arxiv.org/pdf/2612.30449v1#page=14)*

**先看图：** 三个接口全不可用时图中明确显示什么结果？三个yes分支有无清楚的汇合边？

<details><summary>核对答案与画法</summary>

§3.4规定依次检查MSR、powercap、perf，前一项不可用才继续；§3.1强调权限/配置要求。原图三个yes分支端到reader，未明确画出reader到Apply的汇合，perf全不可用的no分支也未画；不能由此推得必有可用接口、更不能将Future Readers视为自动实现。原图保留该缺口，提醒需核源码或明确异常路径。

**选图建议：** 条件流程宜标每个yes/no、失败终点和成功汇合，权限不可用与传感器本身缺失分开表达；把逻辑优先级与运行时间区分。

</details>

<a id="case-mobidraft"></a>
## 200. MobiDraft-DiT：真实移动SoC抽象与三阶段GPU/NPU去噪机制

先看F5目标硬件（CPU/GPU/NPU/NoC/共享DRAM），再看F6算法和运行时如何映射到三个处理器。对读[实验图](../experimental/credits-arxiv-2026-mobidraft.md)，区别机制图与测得的分阶段耗时。F1 baseline冗余与GPU idle→F2接受率→F3估计/实测draft选择→F4缓存年龄与block error→F5硬件抽象→F6算法和系统映射→F7选择性验证及回退→F8预算与配额→F9调度对照时序→F10共享DRAM格式转换→F11/F12实测时间→F13质量指标→F14样本链接→F15验证调用与选择→F16系统消融→F17额定功率估算。[F14原文 p10](https://arxiv.org/pdf/2612.32061v1#page=10)。

### F5：移动SoC硬件与统一物理内存的抽象图

[![Kryo CPU、Adreno GPU、Hexagon NPU、Scalar/HVX/HMX、VTCM、NoC、DRAM controller、共享graph buffers](../gallery/assets/arxiv-2026-mobidraft-F5-744a98b3cf42fc15.png)](../gallery/papers/arxiv-2026-mobidraft.md#f5)

*样本外原图 · MobiDraft · 物理 p3 · CC0 1.0 · [署名与裁切](../gallery/papers/arxiv-2026-mobidraft.md#f5) · [原文](https://arxiv.org/pdf/2612.32061v1#page=3)*

**先看图：** 下面的Shared DRAM是否表示三处理器共享同一个L2？一个B4 graph与四个B1 graph在硬件上等效吗？

<details><summary>核对答案与画法</summary>

§II-B：CPU提交graph；CPU/GPU/NPU通过片上互连访问共享DRAM，有各自cache，NPU还包含scalar/vector/matrix单位、VTCM与DMA。共享graph buffers承载latent和hidden states，不意味着共享L2或自动零同步。F5虚线为一个B4 target graph的提交关系，Table I报告B4与B1乘法事件及用时非线性增长；同四输入的四个独立B1顺序执行是另一个比较，不把逻辑MAC数直接当时间。图示为作者抽象，不能推断芯片布线或真实面积比例。

**选图建议：** 面向异构系统画一张真实硬件抽象，按资源、局部存储、互连、共享内存和数据对象分层；调度路径与硬件连接用不同线型。

</details>

### F6：算法选择与GPU/NPU运行时的总览分层图

[![Offline profiling、风险mask和residual cache、三阶段、GPU/NPU/CPU泳道、commit/recovery、shared buffers与Q16→FP16](../gallery/assets/arxiv-2026-mobidraft-F6-2cb9e33274bb9d34.png)](../gallery/papers/arxiv-2026-mobidraft.md#f6)

*样本外原图 · MobiDraft · 物理 p4 · CC0 1.0 · [署名与裁切](../gallery/papers/arxiv-2026-mobidraft.md#f6) · [原文](https://arxiv.org/pdf/2612.32061v1#page=4)*

**先看图：** 上半部分风险选择、特征缓存、三阶段是否分别是三个独立硬件模块？橙色虚线draft能否立即commit？

<details><summary>核对答案与画法</summary>

§III-A–D：offline profiling用校准风险和实机计时选择边界S1/S2；Phase1 DDPM公式草拟按风险预算检查，Phase2 prediction head使用每refresh固定检查数，Phase3直接cached sampling不草拟。T全模型在refresh更新residual，V普通步只做prefix/suffix，W准备缓存。下半CPU负责接受/回退，NPU运行T/V，GPU在Phase2验证或refresh时并行draft；lookahead为pending，只有当前草稿接受后才可复用，否则丢弃并恢复。Q16/FP16转换发生GPU，不能由泳道长度计算实测总时间。

**选图建议：** 总览将算法决策、运行时资源映射、错误恢复、数据交换分区，并用一致D/V/T/W编号串联；offline和online明确边界，pending与committed区分。

</details>

### F7：待提交草稿的选择性验证与拒绝恢复

[![d1/d2 first visit skip、V3验证d3，accept commits d1–d3、reject从d1开始](../gallery/assets/arxiv-2026-mobidraft-F7-3b6b951f2afd89a6.png)](../gallery/papers/arxiv-2026-mobidraft.md#f7)

*样本外原图 · MobiDraft · 物理 p5 · CC0 1.0 · [署名与裁切](../gallery/papers/arxiv-2026-mobidraft.md#f7) · [原文](https://arxiv.org/pdf/2612.32061v1#page=5)*

**先看图：** d3被接受是否表示d1/d2已经逐个通过V？若d2在恢复中失败，是否还能直接保留d3？

<details><summary>核对答案与画法</summary>

§III-B1：首次访问1/2跳过验证但保留输入状态及pending draft；V3与D3从x3预测，接受d3时算法一起commit三个draft，不等于d1/d2各自实测验证通过。若d3拒绝则自d1按顺序补验；d1通过而d2拒绝时保留d1、纠正d2并丢弃d3，因为后续输入已变化。此机制图不能证明零错误或无需恢复。

**选图建议：** 用虚线表示尚未进行的验证，颜色区分pending/committed，画全accept与reject转移，还原从首个待提交状态重放而非只修末尾。

</details>

### F8：同四步不同阶段的验证预算/固定配额对比

[![四步risk、Phase1二检查超预算三检查满足、Phase2固定两检查加adjacent skips惩罚](../gallery/assets/arxiv-2026-mobidraft-F8-276403d089b935f8.png)](../gallery/papers/arxiv-2026-mobidraft.md#f8)

*样本外原图 · MobiDraft · 物理 p5 · CC0 1.0 · [署名与裁切](../gallery/papers/arxiv-2026-mobidraft.md#f8) · [原文](https://arxiv.org/pdf/2612.32061v1#page=5)*

**先看图：** Phase1和Phase2都在做固定两次检查吗？为什么Phase2选2、4，而不是1、4？

<details><summary>核对答案与画法</summary>

§III-B1：两阶段最后ordinary step必查，最多连续skip两步。Phase1最小有效检查数，使未查步的估计拒绝风险和≤ρ×普通步数，二检查最佳仍超预算故用三。Phase2固定quota=2，在可行集合最大化所查风险总和减相邻skip风险乘积；2/4使1/3分开，避免连续跳两高风险步。风险是基于校准log acceptance和请求draw估计；恢复及重访不计first-visit budget，例图不是统计性能数据。

**选图建议：** 同一输入在上下分面展示不同约束与目标，定量指标若来自实测另列，不把illustrative score当拒绝率观测；验证/跳过及强制条件统一编码。

</details>

### F9：三种去噪执行调度的NPU/GPU泳道对照

[![A直接cached sampling，B NPU-only speculation，C GPU–NPU speculation，V3/T4/V7，橙虚线lookahead](../gallery/assets/arxiv-2026-mobidraft-F9-c28e41bc72e4d3a1.png)](../gallery/papers/arxiv-2026-mobidraft.md#f9)

*样本外原图 · MobiDraft · 物理 p7 · CC0 1.0 · [署名与裁切](../gallery/papers/arxiv-2026-mobidraft.md#f9) · [原文](https://arxiv.org/pdf/2612.32061v1#page=7)*

**先看图：** B和C是否通过改变验证mask获得差异？如果D4被拒绝，C中哪些draft不可复用？

<details><summary>核对答案与画法</summary>

§III-C1/F9：A逐步cached sampling，B/C同Phase2 first-visit mask及恢复规则，T4后下次V7（F6另例V6，不能按位置误配）。C让D3与V3读同x3并行；T4基于已提交x4运行时D5–D7用当前draft d4及hidden state预草拟，d4接受才复用，拒绝则丢弃后续，T4预测可纠正d4并保留cache。横向bar用代表性graph time的统一比例帮助理解critical path，不是一次完整trace或平均去噪时间实验。

**选图建议：** 同一逻辑输入及mask用泳道对照，仅改变调度设备；注明条宽是示意/代表值或实测，标依赖数据、pending状态、资源idle与CPU决策点。

</details>

### F10：共享DRAM与隐藏状态跨处理器格式转换时序

[![NPU D4→T4，Q16 hidden状态shared DRAM，GPU dequantize FP16→D5，CPU verify d4](../gallery/assets/arxiv-2026-mobidraft-F10-9f3ba4485f5b6e5d.png)](../gallery/papers/arxiv-2026-mobidraft.md#f10)

*样本外原图 · MobiDraft · 物理 p7 · CC0 1.0 · [署名与裁切](../gallery/papers/arxiv-2026-mobidraft.md#f10) · [原文](https://arxiv.org/pdf/2612.32061v1#page=7)*

**先看图：** 共享DRAM是否让后续GPU draft立即启动？转换和验证必须串行吗？

<details><summary>核对答案与画法</summary>

§III-C2：D4输出Q16 hidden存共享DRAM，D5还需draft d4；GPU提前准备，kernel直接读shared buffer反量化写FP16输入，减少CPU readback。T4执行期间可准备/运行D5，但d4尚待接受；CPU verify后方决定保留后续draft，失败则弃用。转换仍有时间/同步依赖，GPU→NPU时还需GPU重新量化Q16，图只画NPU→GPU方向。条宽示意而非实测时间比例。

**选图建议：** 跨设备handoff时序用泳道加单独共享buffer，标格式、读写方向、等待条件和可重叠工作；零CPU读回不等于无转换成本。

</details>

<a id="case-copack-agents"></a>
## 201. CoPack-Agents：沙箱回收、KV层级与请求调度之间的共享元数据

先看F1：两类资源管理通过共享phase表和NVMe门控相连。随后对读[实验F2–F5](../experimental/credits-arxiv-2026-copack-agents.md)，区分内存容量、调度性能和真实负载回放的不同证据。

### F1：沙箱回收与KV调度系统抽象图

[![agent沙箱、PhaseMapSHM共享状态、vLLM KV offload/scheduler与共享NVMe门控](../gallery/assets/arxiv-2026-copack-agents-F1-3a3b06f42407bea8.png)](../gallery/papers/arxiv-2026-copack-agents.md#f1)

*样本外原图 · CoPack · 物理 p3 · CC0 1.0 · [署名与裁切](../gallery/papers/arxiv-2026-copack-agents.md#f1) · [原文](https://arxiv.org/pdf/2612.35695v1#page=3)*

**先看图：** 沙箱和vLLM之间是直接传输全部KV内容，还是交换agent生命周期元数据？图中的组件是否在一台机器同时被实测？

<details><summary>核对答案与画法</summary>

§2–3及§4：沙箱状态为CLOSED、IDLE、THINKING、ACTING；共享内存PhaseMapSHM传递状态，不是将所有KV复制到沙箱。冷沙箱保存dirty page delta后退出VM进程，使原有不可交换的内核元数据可释放；按需恢复。KV驱逐、虚拟完成时间请求优先级及NVMe门控相连。Firecracker KVM密度和vLLM+L4共置因L4主机缺乏嵌套KVM在不同机器评估，组件示意不能当同一实机集成性能证据。

**选图建议：** 把操作系统回收和推理引擎策略分别画在边界内，共享状态接口、物理存储和请求路径分别标注，区分实现替代方案及验证平台。

</details>

<a id="case-pallasbench"></a>
## 202. PallasBench：目标TPU内核数据流、评测基线与工具迭代三层

先从F2的目标TPU数据流读真实硬件资源和数据对象，然后对读F1的评测任务定义、F5的优化工具工作流；继续[实验与数据表征F3/F4/F6/F7](../experimental/credits-arxiv-2026-pallasbench.md)，避免把工具流程或理论FLOP量当硬件执行性能。

### F1：新旧基准任务与验证管线对比图

[![JAXBench与PallasBench各自输入、Agent、Harness、基线转换、聚合方式](../gallery/assets/arxiv-2026-pallasbench-F1-61d82aedc2331ee9.png)](../gallery/papers/arxiv-2026-pallasbench.md#f1)

*样本外原图 · PallasBench · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-pallasbench.md#f1) · [原文](https://arxiv.org/pdf/2612.31396v1#page=2)*

**先看图：** 旧基准中的8个Tokamax内核担任何角色？升级后速度比分母和正确性门槛怎样变化？

<details><summary>核对答案与画法</summary>

§1–3：JAXBench用XLA编译的JAX工作负载作分母，50任务各一配置，8个手调Pallas参考仅作上界；PallasBench把8个参考纳入基线，扩为23任务84配置，提交Pallas源码，compile→全声明配置正确→profile；先对配置算几何平均，再对工作负载聚合。§8另明确65p FP8 splash参考不是专家Pallas内核。上下框是评测定义变化而非同任务硬件加速的直接实测。

**选图建议：** 基准演进图并列固定接口与改动处，突出改变的分母、配置覆盖和验收门槛；基线例外单独标注。

</details>

### F2：DeepSeek-V4单层目标数据流与TPU计算资源映射图

[![KV compressor、CSA/indexer/HCA cache、StreamIndex top-k、MLA-SWA、CSA、Masked-dense MLA、HCA、mHC；TensorCore/SparseCore/HBM图例](../gallery/assets/arxiv-2026-pallasbench-F2-871b96ac8ac2cc8e.png)](../gallery/papers/arxiv-2026-pallasbench.md#f2)

*样本外原图 · PallasBench · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-pallasbench.md#f2) · [原文](https://arxiv.org/pdf/2612.31396v1#page=7)*

**先看图：** 蓝、蓝橙双色与灰框分别是什么？虚线SWA合并分支和实线top-k索引是否一定代表相同硬件通道？

<details><summary>核对答案与画法</summary>

§3.2 B：这是DeepSeek-V4层在TPU推理时的数据流和基准覆盖，方框颜色区分TensorCore、TensorCore+SparseCore（两次launch）和HBM页式cache。58p压缩写入，55p用TC计算分数及SC精确top-k，51p/54p分别执行稀疏读取与mask路径，53p未压缩滑窗，52p高度压缩分支，56p残差混合；蓝虚线为softmax域与attention sinks合并，不等于top-k索引传输。图按算子和缓存表示，不是芯片物理布线、并发时间或单次推理固定执行全部七个独立工作负载的证明。

**选图建议：** 画真实计算对象时在框内保留算子职责、数据格式与缓存尺度，按执行资源标色，分别用线型标数据流及数学合并；避免把benchmark覆盖图画成软件工具执行时间。

</details>

### F5：Agent优化循环与主机—TPU作业队列机制图

[![Orchestrator/state.json、worker六阶段、compile修复上限、TPU job queue和知识库](../gallery/assets/arxiv-2026-pallasbench-F5-7083fc7239022da8.png)](../gallery/papers/arxiv-2026-pallasbench.md#f5)

*样本外原图 · PallasBench · 物理 p13 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-pallasbench.md#f5) · [原文](https://arxiv.org/pdf/2612.31396v1#page=13)*

**先看图：** 这张图的六阶段是目标芯片流水级还是工具循环？是否每个方框均在TPU上运行？

<details><summary>核对答案与画法</summary>

§4：orchestrator按持久状态逐迭代调度worker，不写kernel；worker每轮新上下文，plan→implement→compile→test→autotune→profile，compile最多6次修复。编译、正确性/配对计时、调优及profiling通过host tpu_client到TPU VM tpu_server作业队列。规划与实现从知识库获取信息，XProf反馈下轮计划；默认5轮并保留通过正确性的最快candidate，并非芯片数据流水，也不是每轮必定加速。

**选图建议：** 工具架构把控制者、可持久化状态、迭代边界及远端执行设备分开；真实GPU/TPU目标图另外画，反馈箭头标清artifact而非时钟。

</details>

<a id="case-lmsysdojo-fleet-hashing"></a>
## 203. LMSysDojo：训练集群角色与前缀哈希优化需要不同视角

F19展示一个实验/训练集群的控制、GPU分工及CPU席位；F30聚焦优化对象的块级哈希工作量。一个是工具运行资源，另一个是工具优化目标。对读[实验轨](../experimental/credits-arxiv-2026-lmsysdojo.md)，尤其F20–F22与对应F19；别把机制图当端到端测量。

### F19：资源角色与弹性节点分配示意图

[![driver与node agent/pool holder、policy服务器、trainer、measure pool、CPU worker seats，蓝虚框借入节点](../gallery/assets/arxiv-2026-lmsysdojo-F19-5864994bc15c67a6.png)](../gallery/papers/arxiv-2026-lmsysdojo.md#f19)

*样本外原图 · LMSysDojo · 物理 p33 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-lmsysdojo.md#f19) · [原文](https://arxiv.org/pdf/2612.31405v1#page=33)*

**先看图：** 蓝虚框代表网络链路还是临时角色？右上CPU worker圆点是不是GPU？

<details><summary>核对答案与画法</summary>

附录C.2/F19：112 GPU分布14节点，长期保留allocation。S1/S2各8个GPU replicas，T1–T3各8卡；虚蓝边框标记来自测量pool的借入节点，排空后可切换角色且不释放allocation。右侧384 seats是12 CPU worker×32席位，圆点分析/构建/空闲；不是GPU、也不是网络连接。左侧driver与文件控制协议分别对应node agent/pool holder；47.5小时是预约交接描述，图本身不统计动态吞吐。F20–F22另有阶段耗时/队列及训练吞吐。

**选图建议：** 绘集群架构须用不同图元区分物理GPU、CPU并发席位、控制协议及可迁移角色，用虚框表达借入而非连线；实测利用率用独立实验图。

</details>

### F30：算法机制前后工作量阶数对照图

[![逐块重复哈希灰条随前缀增长，对照链式缓存蓝色固定块及前驱hash箭头](../gallery/assets/arxiv-2026-lmsysdojo-F30-d044e6568c928014.png)](../gallery/papers/arxiv-2026-lmsysdojo.md#f30)

*样本外原图 · LMSysDojo · 物理 p43 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-lmsysdojo.md#f30) · [原文](https://arxiv.org/pdf/2612.31405v1#page=43)*

**先看图：** 左条越长是实测时延吗？右侧箭头表示传输token还是递推hash？

<details><summary>核对答案与画法</summary>

§E.2/F30：vLLM 4696，原每块重哈希整个前缀（每块16 token），总工作量随L平方增长；改进以hi=hash(hi-1,block_i)并memoize不可变满块，递推上一块hash，总工作随L线性增长。条长度示意每块哈希输入工作，约7M→15k token/request为论文该案例工作量估计，不是时延或吞吐。原文明确同前缀相同链键仍受hash碰撞限制；§E.2及表18另给实测E2E 1.65×、专家1.29×（均基于相同sealed baseline），不能将token-work比例当实测加速；作者也不排除对既有后续vLLM机制的记忆。

**选图建议：** 前后对比保持相同块粒度、显示重复计算范围与新依赖方向，复杂度/工作量与实测端到端分开，说明适用前提和冲突风险。

</details>

<a id="case-portbench-evaluation"></a>
## 204. PortBench：隔离生成与正确性、计时验证的评测边界

F1把CPU生成端和H100评测端分开；实验图F2再把通过功能检查与超过直接GPU参考的性能分开。该图不是目标H100内部结构，不能据此推断一个CUDA程序的实际GPU计算路径。

### F1：评测架构与生成验证隔离图

[![CPU sandbox公开任务与agent，main.cu边界，H100 verifier隐藏任务、compile、hidden checks、paired timing及三类结果](../gallery/assets/arxiv-2026-portbench-F1-82348ae4c091c64e.png)](../gallery/papers/arxiv-2026-portbench.md#f1)

*样本外原图 · PortBench · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-portbench.md#f1) · [原文](https://arxiv.org/pdf/2612.31395v1#page=3)*

**先看图：** 虚线两侧为何一边没有CUDA编译器而另一边有H100？main.cu箭头是否表示CPU-GPU硬件互连？

<details><summary>核对答案与画法</summary>

§3.1/3.4/4.1/F1：生成端8 CPU core/16GB、无GPU/CUDA编译器，仅可见CPU程序、任务描述和公开示例；收集最终main.cu。独立H100 80GB verifier拥有隐藏种子、direct GPU reference、比较器，先编译、通过有限输入检查，再做8轮交替顺序配对计时；CPU定义语义，部署后可用经验证的GPU reference作为oracle。每次计时包含main()内host work、生成数据、传输及GPU work，不含之前的context创建。正确率、效率比、生成时间与API等价成本不是同一指标；虚线隔离环境，不是硬件总线。

**选图建议：** 基准工具图明确可见/隐藏输入、生成产物、验证流程、目标设备及输出指标。若研究物理H100拓扑或微架构，应另画真实目标抽象。

</details>

<a id="case-cubesat-dpu"></a>
## 205. CubeSat-DPU：处理器映射与上板验证是两种不同的图

F2区分DPU和APU分工及已经执行与尚未整合的路径；F3描述地面部署的双重准入检查，不是模块物理互连。对读F7的端上测量，区分模块上的内核所得与整链证明。

### F2：模块处理流程与处理器映射图

[![图中不同颜色表示DPU/APU，实线与虚线标明已在模块测量或尚未联合运行](../gallery/assets/arxiv-2026-cubesat-dpu-F2-5d6af3d28f38d7a5.png)](../gallery/papers/arxiv-2026-cubesat-dpu.md#f2)

*样本外原图 · CubeSat-DPU · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-cubesat-dpu.md#f2) · [原文](https://arxiv.org/pdf/2612.40572v1#page=4)*

**先看图：** 颜色是跨节点连线还是处理器归属？虚线部分可否算成整链已验证？

<details><summary>核对答案与画法</summary>

§3/F2：紫色DPU计算、绿色APU计算；图例区分虚框尚未在模块运行、虚线箭头尚未联动。五个编号为处理阶段/功能，不是每个输入必经五阶段的单一同步硬件流水。文中使用保存的影像以及模块外形成的SAR输入；不能把部署计划当成在轨真实采集或端到端已验证。

**选图建议：** 模块示意图用颜色表示运行位置，用线型表示实证状态，明确输入来源；多条可选路径不要误画成所有请求必经的五级硬件流水。

</details>

### F3：部署准入条件与验证反馈流程图

[![候选模型、训练量化编译、上板、双条件及失败反馈](../gallery/assets/arxiv-2026-cubesat-dpu-F3-59735d70c040414b.png)](../gallery/papers/arxiv-2026-cubesat-dpu.md#f3)

*样本外原图 · CubeSat-DPU · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-cubesat-dpu.md#f3) · [原文](https://arxiv.org/pdf/2612.40572v1#page=5)*

**先看图：** 一项条件通过就能确认模型正确跑在加速器上吗？两个菱形验证什么？

<details><summary>核对答案与画法</summary>

§3/F3：先在目标匹配的编译产物运行模块，要求板上统计为单个DPU子图；即使这个条件满足，仍需板上输出与量化器模拟一致。这是论文针对自身样机的双准入验证，单个子图不是数值正确证明，有限用例一致也不是对所有输入的形式证明。两个No回路对应回到不同阶段，不是硬件执行时序。

**选图建议：** 验证流程图将资源或结构约束与输出行为判据并列为独立关卡，标出失败回路、核验对象、数据范围，而不把编译成功等同实机正确。

</details>

<a id="case-openmp-offload"></a>
## 206. OpenMP Offload：数据域、目标节点和通信测量场景三个层面

F1解释边界数据的逻辑布局；F2对不同实机连接规格建模；F5解释测试场景的host thread与数据方向。三图不能在没有映射证据时合并为GPU片内微架构。F3/F4另给性能与带宽实证，F6/F7/F8说明基线加速、辅助线程增益与模型误差。详见[实验轨](../experimental/credits-arxiv-2026-openmp-offloading.md)。 附录F9–F12沿用初始化、时间步循环、时间推进和收尾阶段，可对读同步、中转、异步依赖、主机线程与直接P2P路径的变化。全12图均已分轨。

### F1：逻辑域分解与halo内存布局图

[![3D域四GPU层、interior/halo/ghost plane及固定k平面展平](../gallery/assets/arxiv-2026-openmp-offloading-F1-770d8bb8d36c083c.png)](../gallery/papers/arxiv-2026-openmp-offloading.md#f1)

*样本外原图 · OpenMP-Offload · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-openmp-offloading.md#f1) · [原文](https://arxiv.org/pdf/2608.11882v1#page=6)*

**先看图：** 左图叠加GPU块是否意味着物理堆叠芯片？ghost与halo如何区分？

<details><summary>核对答案与画法</summary>

§4/F1：沿z(k)将3D网格分段，GPU0–3基于相邻数据域的halo通信，颜色区分原有内部点、发送的边界plane和接收ghost plane。右图为单GPU局部逻辑内存地址顺序，固定k的(i,j)单元按i最快连续排列，不是DRAM物理行/Bank，也不证明任意GPU实际拓扑连接。F2才对照测量节点的硬件连接。

**选图建议：** 域分解图分清逻辑相邻、发送/接收ghost与地址布局；另画目标设备互连，避免把网格空间层次误作物理芯片。

</details>

### F2：三类多GPU平台理论连接拓扑比较图

[![H100、MI250X、Intel Max 1550三分面，host与GPU链接、包内GCD/tile、理论带宽](../gallery/assets/arxiv-2026-openmp-offloading-F2-f2b3393d2c829d21.png)](../gallery/papers/arxiv-2026-openmp-offloading.md#f2)

*样本外原图 · OpenMP-Offload · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-openmp-offloading.md#f2) · [原文](https://arxiv.org/pdf/2608.11882v1#page=7)*

**先看图：** GPU方框数量相同是否意味着逻辑设备粒度和每对链路带宽相同？箭头值可否当作应用吞吐？

<details><summary>核对答案与画法</summary>

§5/F2与表1：三个面板呈现不同测试节点（BSC H100、LUMI-G MI250X、SuperMUC-NG Intel Max 1550），NVIDIA NVLink、AMD Infinity Fabric、Intel Xe Link以及host连接；中右GPU package框内标出双GCD/tile。带宽是理论规格，注意每方向与双向、per-link/per-pair不同，不能据线条数量直接比较应用吞吐或推算实际transfer；F4实际测量另给。

**选图建议：** 平台目标抽象保持相同层次，但标出package与GCD/tile的差别、每链路方向/聚合单位，以及理论/实测/推测来源。

</details>

### F5：主机到设备与设备互传测试场景示意图

[![一host线程与两线程条件、host DRAM、两GPU VRAM、HtoD/DtoH/P2P方向](../gallery/assets/arxiv-2026-openmp-offloading-F5-96d597fb9e47eba2.png)](../gallery/papers/arxiv-2026-openmp-offloading.md#f5)

*样本外原图 · OpenMP-Offload · 物理 p20 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-openmp-offloading.md#f5) · [原文](https://arxiv.org/pdf/2608.11882v1#page=20)*

**先看图：** F5(a)称1 GPU，为什么仍然画GPU 1？右图是否测量同时所有三类传输？

<details><summary>核对答案与画法</summary>

§6.3/F5：1 GPU模式的host→device及device→host用单host线程和一个目标GPU，P2P需要另一设备作为另一端；2 GPU模式用两个host线程并行传输；P2P在两端独立方向。图是多种测量情形的示意，不意味着同一时刻把每种箭头都同时执行，也非芯片内部拓扑。F4按方向、同步/异步及P2P模式分统计。

**选图建议：** 带宽微基准的设计图明确端点、拷贝方向、并发线程及独立测试情景；避免把主机参与的拷贝同直接设备互传混为一个量。

</details>

### F9：同步host-staged halo交换工作流

[![双GPU、主机halo缓冲、初始化、循环、同步等待、两方向边界拷贝与时间推进](../gallery/assets/arxiv-2026-openmp-offloading-F9-2c6f38e66a7a9e3c.png)](../gallery/papers/arxiv-2026-openmp-offloading.md#f9)

*样本外原图 · OpenMP-Offload · 物理 p33 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-openmp-offloading.md#f9) · [原文](https://arxiv.org/pdf/2608.11882v1#page=33)*

**先看图：** F9 GPU0→GPU1的halo箭头是否表示直接P2P？两个GPU何时推进time level？

<details><summary>核对答案与画法</summary>

附录F9：单host线程控制同步host-staged Version 1。初始划分域D0/D1并分配H0/H1；每步GPU interior/boundary计算后taskwait，再GPU0→host→GPU1、GPU1→host→GPU0两方向经主机缓冲交换；SWAP推进时间层，最后收回局部解。顺序/依赖而非实测经过时间；箭头未给可量化带宽。对照F10看同步等待的位置变化。

**选图建议：** 先用共享的初始化/循环/更新/收尾骨架画基线，清楚标注中转缓冲、等待边界和双向复制。

</details>

### F10：单主机线程异步依赖链工作流

[![两GPU、host缓冲、异步halo链及依赖标记、taskwait后advance time level](../gallery/assets/arxiv-2026-openmp-offloading-F10-8998077675080499.png)](../gallery/papers/arxiv-2026-openmp-offloading.md#f10)

*样本外原图 · OpenMP-Offload · 物理 p34 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-openmp-offloading.md#f10) · [原文](https://arxiv.org/pdf/2608.11882v1#page=34)*

**先看图：** 虚线箭头意味着两块GPU直接交换数据吗？taskwait被删除了吗？

<details><summary>核对答案与画法</summary>

附录F10：Version 2仍由一个host thread控制，主机H0/H1缓冲和D2H/H2D两段仍在；虚线表示异步入队或依赖控制。两条halo链由各自boundary和依赖标记约束，最后taskwait完成两条链和interior kernel才换时间层。与F9相比改变提交/等待方式而不是互连。允许重叠不代表任意时刻都重叠，更无耗时刻度。

**选图建议：** 异步流程要把依赖的来源、数据实际拷贝路径、最终同步分开标识；固定两GPU及阶段骨架便于与同步基线对读。

</details>

### F11：双主机线程异步主机中转工作流

[![双host线程并行区域，两条GPU计算与host staging链，barrier及omp single](../gallery/assets/arxiv-2026-openmp-offloading-F11-3c003509dfc4df35.png)](../gallery/papers/arxiv-2026-openmp-offloading.md#f11)

*样本外原图 · OpenMP-Offload · 物理 p35 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-openmp-offloading.md#f11) · [原文](https://arxiv.org/pdf/2608.11882v1#page=35)*

**先看图：** 两个host线程分别控制GPU，是否已经不需要主机中转？为何还有barrier与single？

<details><summary>核对答案与画法</summary>

附录F11：Version 3用omp parallel num_threads(2)，host thread 0/1分别提交对应GPU计算和出向halo链；H0/H1仍host staging，图中并行窗口允许边界计算/拷贝与interior计算重叠。omp barrier等待两lane完成工作，然后omp single推进两个GPU时间层。与F10相比新增真正分开的提交线程，但floorplan、消息带宽与实测重叠长度均不由图给出。

**选图建议：** 双泳道画不同执行者、局部依赖、跨lane屏障和单次更新；保留和前版相同阶段标题以凸显真正变化。原图重叠窗口文字与边线拥挤，实际排版时应另留标签空位、在双栏原尺寸检查。

</details>

### F12：双主机线程直接P2P交换工作流

[![双host线程、GPU间直接设备传输、边界/ghost区域、同步屏障和时间推进](../gallery/assets/arxiv-2026-openmp-offloading-F12-c683196682b639e7.png)](../gallery/papers/arxiv-2026-openmp-offloading.md#f12)

*样本外原图 · OpenMP-Offload · 物理 p36 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-openmp-offloading.md#f12) · [原文](https://arxiv.org/pdf/2608.11882v1#page=36)*

**先看图：** Version 4删除的是哪一段传输？是否把CPU完全移出了算法？

<details><summary>核对答案与画法</summary>

附录F12：两个host线程仍分别控制各GPU；边界B0/B1经direct P2P拷入peer ghost G1/G0，去掉host halo buffer及两段host staging，仍保留初始化、提交、barrier、single推进、最终拷回。可能把边界计算与P2P藏在interior计算后，但图非定量时序。F2才给目标平台连接，F4带宽、F3/F6耗时及加速、F8模型与实测验证。

**选图建议：** 同一绘图骨架对比两版物理数据拷贝路径，删除的中间环节和仍保留的同步要同时可见；机制图与量化验证分轨。原图中间cross-lane箭头与文字略挤；可把重复初始化/收尾放共享子图，在对比图中集中呈现变化窗口。

</details>

<a id="case-spinnaker2-chip"></a>
## 207. SpiNNaker2：互连拓扑、芯片布局与单PE低层抽象

F1画芯片间事件路由拓扑，F2画物理布局及组件位置，F3画处理单元内功能/地址空间关系。跨层抽象并非同一平面或同一套连线。F4–F6进一步区分芯片内两个NoC、事件路由器功能与芯片外部接口；F13展开F5内部选择、缓冲与输出冲突条件。F7/F8区分单核心数值加速与多PE矩阵运算实证，F9/F11分别展示每核容量与绝对阶段耗时/占比；[实验轨](../experimental/credits-arxiv-2026-spinnaker2-chip.md)已完整归档4张。F10/F12为[原文定位](../gallery/papers/arxiv-2026-spinnaker2-chip.md#source-only)，不将混合整图与照片计入两轨。

### F1：多芯片六邻居事件通信拓扑图

[![多个SpiNNaker2芯片、片间event link、中心event router、绿色示例路线](../gallery/assets/arxiv-2026-spinnaker2-chip-F1-a689b3712c5c8468.png)](../gallery/papers/arxiv-2026-spinnaker2-chip.md#f1)

*样本外原图 · SpiNNaker2 · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-spinnaker2-chip.md#f1) · [原文](https://arxiv.org/pdf/2607.24396v1#page=3)*

**先看图：** 紫色框是芯片还是PE？绿色多分支是否表示所有数据包都按此路径广播？

<details><summary>核对答案与画法</summary>

§II/F1：每个紫色块代表一个芯片，中心event router、六个event link支持六邻居的路由网；绿色仅举例某源地址的路径，包含多目标分支，不是全流量、实测拥塞图或任意消息都泛洪的证据。F2另画单芯片布局，F4画片内NoC。

**选图建议：** 系统拓扑图先建立节点粒度、接口与示例路径；区分片间网格、片内网格和数据包的条件映射。

</details>

### F2：芯片物理布局及组件标注图

[![152 PE区域、Quad/四个PE、中心event router、DRAM/Event/Ethernet等外缘接口](../gallery/assets/arxiv-2026-spinnaker2-chip-F2-fa5b8a3a4dc6eaf1.png)](../gallery/papers/arxiv-2026-spinnaker2-chip.md#f2)

*样本外原图 · SpiNNaker2 · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-spinnaker2-chip.md#f2) · [原文](https://arxiv.org/pdf/2607.24396v1#page=3)*

**先看图：** 彩图各区面积能否直接换算性能或功耗？152个PE如何与Quad对应？

<details><summary>核对答案与画法</summary>

§III-A/B/F2：作者给出实际芯片layout并标注中心事件路由器、152 PE区域、左侧两个DRAM接口、外围事件/以太网/Periphery等。一个Quad物理逻辑包含4 PE（见F3与§III-B），不是每个方块均独立芯片或路由器。位置有助理解接口/中心路由的布置动机；彩图不是逐模块面积数据、性能热图或显微照片。

**选图建议：** 如果物理位置是研究重点，用带组件名的真实layout补充逻辑框图；无比例尺和面积表时不由彩色像素估算成本。

</details>

### F3：单处理单元PE功能与接口框图

[![ARM M4F、数值/舍入/随机数模块、ML MAC、128KB SRAM、AHB/APB及NoC接口](../gallery/assets/arxiv-2026-spinnaker2-chip-F3-0b80faa7cae2e78e.png)](../gallery/papers/arxiv-2026-spinnaker2-chip.md#f3)

*样本外原图 · SpiNNaker2 · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-spinnaker2-chip.md#f3) · [原文](https://arxiv.org/pdf/2607.24396v1#page=4)*

**先看图：** NoC可以独立访问本地SRAM吗？右侧叠层SRAM图标是否表示3D堆叠存储器？

<details><summary>核对答案与画法</summary>

§III-B/F3：PE含ARM M4F、定时/中断、随机数与数值加速、ML MAC、DMA/event handler和本地AHB/APB，总共128 KB本地SRAM；加速器映射进共同地址空间，NoC接口与加速器可独立运行。右侧SRAM叠层表示存储功能块，底部箭头注明Quad内直接邻居同步访问，不能据此推断物理堆叠或任意PE同延迟共享。F2定位PE，F4另画芯片内网。

**选图建议：** 用单PE展开图把执行、存储、控制/数据接口区分开；为外部箭头明确是全局NoC还是Quad内同步访问。

</details>

### F4：芯片内双NoC网格与组件连接图

[![Quad/PE、双NoC (128bit与32bit)、NoC Router、事件/DRAM/Ethernet接口及中心event router](../gallery/assets/arxiv-2026-spinnaker2-chip-F4-5f1c3cdf6dea7285.png)](../gallery/papers/arxiv-2026-spinnaker2-chip.md#f4)

*样本外原图 · SpiNNaker2 · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-spinnaker2-chip.md#f4) · [原文](https://arxiv.org/pdf/2607.24396v1#page=5)*

**先看图：** 橙线蓝线是同一网络的数据方向吗？每个灰色圆都是同一个中心Event Router吗？

<details><summary>核对答案与画法</summary>

§III-B3/F4：橙色为128bit数据路径的DNoC，蓝色为32bit配置CNoC，均与不同组件/Quad接口连接，Quad单元内通过bridge使配置可达另一网。DNoC flit 192位、载荷128位的一次传输与图中128bit标识要区分；灰圆散布为NoC Router，中央另有Event Router。片内2D mesh不同于F1片间六邻居。图未显示固定逐跳消息时间或应用通信负载。

**选图建议：** 在同一物理/逻辑拓扑叠画两张具有不同用途和宽度的网络，明确边/节点图例，勿将颜色误用为流向或性能高低。

</details>

### F5：事件路由器的并行引擎与crossbar抽象

[![NoC ports、前后crossbar、Multicast/Core-to-core/Nearest Neighbour引擎](../gallery/assets/arxiv-2026-spinnaker2-chip-F5-2ad3f2668d996269.png)](../gallery/papers/arxiv-2026-spinnaker2-chip.md#f5)

*样本外原图 · SpiNNaker2 · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-spinnaker2-chip.md#f5) · [原文](https://arxiv.org/pdf/2607.24396v1#page=5)*

**先看图：** 报文是否必经三个引擎？左到右三条颜色是否表示三级流水？

<details><summary>核对答案与画法</summary>

§III-B4/F5：前端交叉开关解码/仲裁不同报文并分发给三个可并行的路由引擎，后端连接输出端口。MC按源地址匹配和目标集合转发，C2C、NN分别针对指定核和邻居等访问情形。不是MC→C2C→NN顺序执行；并行不同类型不是保证输出无冲突，F13才展开各引擎/端口和缓冲细节。

**选图建议：** 概览图用平行路径和共同输入/输出区分功能选择与串行流水，另给内部细节图解释仲裁和阻塞。

</details>

### F6：单芯片外部接口及内部通信边界图

[![SpiNNaker2 chip轮廓、NoC、重复PE、Event Router、六事件链路、DRAM、以太网和外设](../gallery/assets/arxiv-2026-spinnaker2-chip-F6-6e9eb21977456920.png)](../gallery/papers/arxiv-2026-spinnaker2-chip.md#f6)

*样本外原图 · SpiNNaker2 · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-spinnaker2-chip.md#f6) · [原文](https://arxiv.org/pdf/2607.24396v1#page=5)*

**先看图：** 六个event link与LPDDR4和Ethernet是否都是同一种协议？PE与外部PC直接连接吗？

<details><summary>核对答案与画法</summary>

§III-B5/F6：芯片外部可连邻居SpiNNaker2、2× external DRAM、通用外设接口及PC。F6中粉色NoC背景组织PE、Event Router和各接口；短/长距event link是两种可互斥启用的物理选择，不是12条同时工作的独立链路；以太网为主机连接，与F1事件网络不同。上下左右是在画通信边界，不是等位宽或统一坐标的物理floorplan。

**选图建议：** 接口图把系统边界、芯片内NoC、外部设备及协议类型并列，保留数量与互斥条件；位置布局另由F2支撑。

</details>

### F13：事件路由器详细内部数据路径及并发引擎图

[![NoC/Link输入输出、寄存器、Dropped packet buffer、MC及OoOBuffer、C2C、NN和彩色复用通路](../gallery/assets/arxiv-2026-spinnaker2-chip-F13-bfb4f3be21f98418.png)](../gallery/papers/arxiv-2026-spinnaker2-chip.md#f13)

*样本外原图 · SpiNNaker2 · 物理 p16 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-spinnaker2-chip.md#f13) · [原文](https://arxiv.org/pdf/2607.24396v1#page=16)*

**先看图：** F13每条并行引擎能否保证一个周期发送任意两条报文？Dropped packet buffer是否与MC OoOBuffer同一种缓冲？

<details><summary>核对答案与画法</summary>

附录§VI-A/F13：六个双向NoC端口，经输入crossbar仲裁向不同路由引擎分发，配置报文可直接送register file。多个引擎在无相同输出冲突时才可同周期发送；MC四级查询（TCAM优先选择、link目标、PE目标）及out-of-order issue buffer见正文说明，后者暂留阻塞输出报文，使其他可发送报文先出，不等同Dropped packet buffer。彩线区分路径，不是周期精确时序，也不能从线数得实际吞吐。

**选图建议：** 同一机制用概览F5与详细F13两层展开；通过功能块/颜色区分引擎与例外路径，画清缓冲放置、输入选择和输出冲突，避免在总览里塞进所有微观连线。

</details>

<a id="case-unseen-delta"></a>
## 208. TDiff：先辨别性能现象，再定位微架构事件与代码

F1用假设性执行图说明指令数不等同于迭代吞吐；F4以示例中的层级指标和事件采样建立定位链，F13展示通过替换对应函数重新汇编进行性能确认的概念流。F3总体工具流程保留原文定位；结果表见原文，不能把示意数字当作实验测量。

### F1：简化乱序执行时序与指令依赖对比图

[![两种编译器生成小循环及红色依赖标注，对应的绿执行灰停顿时序，循环迭代间隔](../gallery/assets/arxiv-2026-unseen-delta-F1-4ff15f770a3e05d7.png)](../gallery/papers/arxiv-2026-unseen-delta.md#f1)

*样本外原图 · TDiff · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-unseen-delta.md#f1) · [原文](https://arxiv.org/pdf/2608.09530v2#page=3)*

**先看图：** (a)有更多指令与更长依赖链，是否因此稳态吞吐一定低？绿色块和1 cycle标记可以当某款CPU实测吗？

<details><summary>核对答案与画法</summary>

§1/F1：两段循环（a GCC、b Clang）在(c/d)的简化超标量乱序流水示意中出现不同执行/暂停安排。作者用假设性示例说明两迭代间隔可均为1 cycle，不能将执行长度相加得到稳态吞吐，也未给特定CPU参数、测量配置或周期精确验证。与F4的实际指标定位思路区别；不将示例结论推广到所有依赖/端口压力。

**选图建议：** 将单迭代延时、跨迭代启动间隔和指令时序分开；对示意时间标明假设，与性能计数器或真实运行验证分开。

</details>

### F4：层级微架构指标下钻与采样定位示例图

[![Backend→Memory→L3 Cache层级，示例百分比，L3_CACHE_MISS采样对应代码行及关键指令](../gallery/assets/arxiv-2026-unseen-delta-F4-bef9a4105cd43fb2.png)](../gallery/papers/arxiv-2026-unseen-delta.md#f4)

*样本外原图 · TDiff · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-unseen-delta.md#f4) · [原文](https://arxiv.org/pdf/2608.09530v2#page=9)*

**先看图：** 从Backend 20%/28%到L3 Cache 5%/14%，能把差值直接相加成性能差吗？2.2k与4.5k是实测L3请求延时吗？

<details><summary>核对答案与画法</summary>

§4.1/F4：作者以示例演示GCC与Clang二进制的top-level slot分类，选有差异的backend、memory、L3指标进一步下钻；在对应事件上做硬件采样，通过debug信息定位源码行及汇编片段。比例按层级定义，不是可以重复相加的独立时间分量；事件命中计数也非延迟，图内为illustrative example不应作为实际benchmark结果。总体方法在F3，采样后仍需人工诊断及真实验证。

**选图建议：** 把层级指标树、选择理由、事件采样与代码位置分栏对齐；标示示意数据与实测，不能用相关定位本身冒充因果证明。

</details>

### F13：性能差异二进制验证工作流

[![二进制A/B、差异定位、反汇编、对应函数修改替换、只读数据附加与重新汇编A′](../gallery/assets/arxiv-2026-unseen-delta-F13-766d2ab20752aad3.png)](../gallery/papers/arxiv-2026-unseen-delta.md#f13)

*样本外原图 · TDiff · 物理 p18 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-unseen-delta.md#f13) · [原文](https://arxiv.org/pdf/2608.09530v2#page=18)*

**先看图：** 从性能诊断得到可替换的函数后，是否证明任何在两个编译器中同源的函数都能安全互换？

<details><summary>核对答案与画法</summary>

§5/F13：概念流程从TDiff定位目标A中有差异的函数，与B对应函数比较，通过可重汇编反汇编得到对应代码，可能要调整引用的只读数据，然后重新汇编生成A′对原A比较性能。此图展示验证方法，非通用兼容性或正确性证明；文中限制为无call的函数，复杂情况无法轻易替换，表8/9性能改善只适用于可报告的benchmark条件。图中箭头是工作流，不是运行CPU的数据流或性能量。

**选图建议：** 验证工作流图标注输入工件、各变更及生成输出；失败边界/正确性检查须来自正文或独立实证，不能用流程图代替表中量化验证。

</details>

<a id="case-gem5-riscv-h"></a>
## 209. gem5-RISC-V-H：把 ISA 地址翻译、模拟器实现和实证边界分开

F1 指出新增功能范畴，F2 画软件调用和运行特权模式变化，F3 则解释目标 ISA 的单次 Sv39 页表走查。两阶段客户地址翻译需要核对正文，不能把 F3 自动认作完整 G-stage+VS-stage 硬件结构。

### F1：ISA功能类别抽象图

[![Hypervisor (H) 与 Registers、VM Load/Store Instructions、Memory Management Fence Instructions 的三个分支](../gallery/assets/carrv-2024-gem5-riscv-h-F1-e502ba9d3de398f2.png)](../gallery/papers/carrv-2024-gem5-riscv-h.md#f1)

*样本外原图 · gem5-RISC-V-H · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/carrv-2024-gem5-riscv-h.md#f1) · [原文](https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf#page=2)*

**先看图：** 三个分支是模拟器执行时依次经过的流水线阶段吗？

<details><summary>核对答案与画法</summary>

§2.1/F1：图按 RISC-V H 扩展所需功能类型分组，三个下游框是寄存器、新增访存指令与内存管理 fence 指令，不是时序、物理模块放置或三个执行阶段。具体实现另见 §3 的寄存器、中断／异常、两阶段地址翻译。

**选图建议：** 分类树用来建立功能范围；若要画实际硬件模块和相互连接，应再标出资源、接口与地址／控制关系。

</details>

### F2：中断处理调用与特权模式切换示意图

[![HS/VU 两条模式域、Interrupt 触发及 CPU Tick、CheckInterrupts、Fault Invoke、Trap Handler、返回 Tick](../gallery/assets/carrv-2024-gem5-riscv-h-F2-2e9f9824102295c9.png)](../gallery/papers/carrv-2024-gem5-riscv-h.md#f2)

*样本外原图 · gem5-RISC-V-H · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/carrv-2024-gem5-riscv-h.md#f2) · [原文](https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf#page=4)*

**先看图：** F2 的 CPU::Tick 和 Fault::Invoke 是硬件电路流水级吗？箭头长度表示中断延迟吗？

<details><summary>核对答案与画法</summary>

§3.2/F2：图以 VU/HS 模式边界描述 gem5 的中断处理行为，先检测中断并调用 fault handler，进入 HS 中的 trap handler，随后回到 VU。方框是模拟器软件逻辑而非真实流水级，图无时间量纲；不能从箭头或水平间距得到陷入开销。具体路由条件见正文及寄存器说明。

**选图建议：** 将运行模式域、事件触发和函数调用分别编码，注明模拟器代码路径；若测量开销，独立给出定义、单位及实验配置。

</details>

### F3：Sv39 单次页表走查抽象图

[![39-bit Virtual Address 分段、satp、三级页表项与最终物理地址 PA](../gallery/assets/carrv-2024-gem5-riscv-h-F3-03bef184f1bd064a.png)](../gallery/papers/carrv-2024-gem5-riscv-h.md#f3)

*样本外原图 · gem5-RISC-V-H · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/carrv-2024-gem5-riscv-h.md#f3) · [原文](https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf#page=4)*

**先看图：** F3 是否已经展示 guest virtual → guest physical → host physical 的完整两阶段地址翻译？图中第三个 VPN 下标要怎样核对？

<details><summary>核对答案与画法</summary>

§3.3/F3：图以 satp 为起点画 Sv39 的三级页表走查，字段每级9位及4KB页内偏移。正文另述虚拟化的 vsatp 控制 VS-stage，hgatp 控制 G-stage，客户页表中间地址也需要转换；这不是把两个 F3 简单串接的硬件实现图。图内第三个 VPN 显示为 VPN1，与正文 VPN2、VPN1、VPN0 的三个字段不一致；保留原图，仅注明此处标签差异。

**选图建议：** 先画清地址域与字段，再画查表依赖；如果讨论嵌套翻译，必须区分 GVA、GPA、HPA 和中间页表访问，不能把单阶段背景图当成完整目标模型。

</details>

<a id="case-concorde"></a>
## 210. Concorde：把目标微架构资源抽象、性能预测数学关系与离线流程分开

F2 把程序与架构参数分别映射到每个资源的解析性能特征，再由轻量回归模型输出 CPI；F3 在工具实现中拆解轨迹分析、预计算、输入选取和预测。F1 的模拟器输出与资源上界对读，以及 F4–F17 的误差/开销等实验才是判断有效性的证据，不能由结构图推出精度或速度。

### F2：解析资源模型与机器学习组合预测结构

[![程序x、架构参数p、各资源分析模型A、性能分布特征z′ 与轻量ML输出CPI](../gallery/assets/arxiv-2025-concorde-F2-782fa4a015b1b50a.png)](../gallery/papers/arxiv-2025-concorde.md#f2)

*样本外原图 · Concorde · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-concorde.md#f2) · [原文](https://arxiv.org/pdf/2503.23076v1#page=3)*

**先看图：** 图中多条曲线是对真实 CPU 各时钟周期的逐条执行轨迹吗？为什么 p 有一条绕过解析模块直接进入 ML 的路径？

<details><summary>核对答案与画法</summary>

§2/F2：每个解析模型 A_i 针对一个资源生成吞吐上界并转换为分布特征，架构参数 p 与这些性能特征共同输入 ML 模型，输出 CPI。§2明确分布特征丢失跨时间序列联合行为；独立上界也忽略资源相互作用。图内曲线是特征的概念表示，无定量轴，不是实机时间线或精度证据。F1 才展示有数据的两个示例，参考值来自作者模拟器而非硬件测量。

**选图建议：** 把目标资源相关参数、可解释的解析特征、学习补偿和输出单位分别画清；注明哪些关系是数学上的独立近似，不拿示意曲线代替模型校验。

</details>

### F3：模拟器近似预测流程的离线预计算与在线选择

[![DynamoRIO轨迹、Concorde trace、离线解析模型和性能分布、在线选择与ML CPI](../gallery/assets/arxiv-2025-concorde-F3-de5658fe96495041.png)](../gallery/papers/arxiv-2025-concorde.md#f3)

*样本外原图 · Concorde · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-concorde.md#f3) · [原文](https://arxiv.org/pdf/2503.23076v1#page=4)*

**先看图：** 右侧回到左侧的箭头是芯片里的反馈环还是在线数据选择？即便单次ML查询非常快，是否等于整个设计空间探索没有离线成本？

<details><summary>核对答案与画法</summary>

§3/F3：虚线框标记一次性离线处理，DynamoRIO trace先补齐分析信息，逐资源模型预计算分布；在线根据目标架构参数选择对应分布，再与参数一起输入ML模型预测CPI。向左箭头是从已计算特征库取出相应条目而非 CPU 的物理回馈网络。文中具体参考为 proprietary gem5-based cycle-level trace-driven simulator，Table 1 的20项设计参数界定适用空间；查询成本并不包括捕获轨迹和预计算成本，后续 F10 必须分开解读不同阶段。

**选图建议：** 以清晰边界区分离线工件与在线查询，给出输入/输出和数据选择条件；性能图另列一次性成本与重复查询摊销，不把ML推理快等同于整个工作流快。

</details>

<a id="case-gpgpu-parallel"></a>
## 211. GPGPU-Parallel：先读目标GPU层次，再理解宿主SIMT cluster并行

这篇研究为加速 GPGPU-Sim/ClusterSim 的宿主运行，选择最耗时的 CORE-clock 操作；F1 先告诉读者被模拟 GPU 的硬件层次，F2/F3 才展示并行速度、目标周期偏差与线程扩展，不把目标GPU内部SIMT并行当作宿主并行化本身。

### F1：目标GPU GPC、SIMT cluster、共享互连及存储分区抽象图

[![两组GPC内含SM-to-SM网络及多个SIMT core clusters，向下连接共享互连与内存分区](../gallery/assets/parma-ditam-2026-gpgpu-parallel-F1-61c4575f092749e8.png)](../gallery/papers/parma-ditam-2026-gpgpu-parallel.md#f1)

*样本外原图 · GPGPU-Parallel · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2026-gpgpu-parallel.md#f1) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.6/OASIcs.PARMA-DITAM.2026.6.pdf#page=3)*

**先看图：** 这张图是宿主CPU线程池的执行图吗？Cluster与SIMT core哪个层面决定并行工作单元？粗箭头代表链路时延或通信量吗？

<details><summary>核对答案与画法</summary>

§2.1/F1：SIMT core 对应 SM，多个 core 形成共享互连接口的 cluster（与TPC组织层次相当），多个 cluster 组成 GPC，GPC 内部具备 SM-to-SM network；全局互连连接 cluster 与 memory partition（通常包含 DRAM 与 L2 slice）。这是模拟器的目标硬件层次示意，图中省略号不确定数量，箭头不提供时延或带宽。§3 的宿主热点是 cluster 的 core_cycle()，并行的是该工作单元的模拟而非让实体目标GPU增加核心。共享 cache、网络或时钟的顺序影响是后文验证问题。

**选图建议：** 目标抽象图宜用嵌套框与显式共享连接，局部网络/全局互连分层；另用宿主执行示意与时间/误差实验证明并行化，不把简图当成厂商实际物理floorplan。

</details>

<a id="case-vector-cgra"></a>
## 212. Vector-CGRA：用目标硬件层次解释矩阵向量化的映射方式

先看[F1 目标CGRA架构](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.8/OASIcs.PARMA-DITAM.2026.8.pdf#page=4)：各异构FU由指令解码器控制，局部存储及外部AXI访问不同；向量单元的ID可控制多个同类FU；蓝/红为两个二维mesh NoC，原文说明分别承担指令和数据转移。F3 解释W和x怎样分组在向量单元上执行同一操作与累加；不是完整CGRA流水线时序。F2/F4/F5 分别验证工作负载热点、建模周期偏差及综合后代价。

### F3：矩阵向量乘的每行向量分组与结果归约

[![按N分组的权重矩阵W与激活x，跨循环逐元素乘累加到Row Buffer，输出行向量再归约](../gallery/assets/parma-ditam-2026-vectorized-cgra-F3-3ec431bd10e336fe.png)](../gallery/papers/parma-ditam-2026-vectorized-cgra.md#f3)

*样本外原图 · Vector-CGRA · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2026-vectorized-cgra.md#f3) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.8/OASIcs.PARMA-DITAM.2026.8.pdf#page=7)*

**先看图：** 虚线的Loop Iteration代表必须每个单元一个硬件时钟吗？彩色W行、Row Buffer及Output块各自代表什么？

<details><summary>核对答案与画法</summary>

§4.2/F3：每个权重行和输入向量沿k方向按N分组；每次循环逐元素乘法并累加到长度N的行buffer，完成k/N次循环再对N个累加分量归约成一行输出。颜色区分权重矩阵行/对应结果；虚线为算法循环边界而非时钟边沿。§4.2说明同类FU可由同一ID控制，RF/LM支持并行访问；F1实际资源配置另查原文，图本身没有给出执行cycle或证明N倍提速，F4包含加宽后的归约开销和INT8组缩放条件。

**选图建议：** 映射图同时标明操作数维度、分组宽度、局部积累状态及最终归约；不要用箭头长度或循环框数表示流水线延迟；实测周期须另图。

</details>

<a id="case-daat-mcs"></a>
## 216. DAAT-MCS：共享LLC抽象、地址映射、同步测量与配置选择

F1 从四核共享LLC下钻到set/way与物理地址的字段关系；F2 用实机响应时间分布和PMU计数说明缓存着色无法独立消除所有内存子系统干扰；F3 展示hypervisor如何采集可比较的每核checkpoint记录。F4单独测量采集代价，F5–F7从数据分布到逐配置筛选，说明自动调参结果的边界。

### F1：共享末级缓存和物理地址set/way映射

[![左四核私有L1与共享LLC/主存，右两路组相联缓存与主存块，下方7位地址分段](../gallery/assets/ecrts-2026-daat-mcs-F1-9d8fc2da495156ed.png)](../gallery/papers/ecrts-2026-daat-mcs.md#f1)

*样本外原图 · DAAT-MCS · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2026-daat-mcs.md#f1) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf#page=4)*

**先看图：** 左边四核是硬件层级，右边是什么？能否根据图中7bit地址、4sets和2ways直接推算后续实机缓存大小？

<details><summary>核对答案与画法</summary>

§2.1/F1：左是核、私有L1与共享LLC/主存的物理层次；右侧放大toy cache，4 sets×2 ways，地址按tag、index、offset划分，主存不同块映射相应set。页着色利用物理页号和set-index重叠来限制可达sets。本文实际评估是§5.1 Cortex-A53四核、私有L1、共享1MiB L2作为LLC，采用8色配置以免切分L1；图中的7位地址及4组只是教学简化，不是板上真实容量。

**选图建议：** 从系统边界放大共享部件时保持图例、映射箭头与字段语义；用正文补充真实平台规格及toy示例的区别，避免把示意大小当容量。

</details>

### F3：Hypervisor checkpoint同步、异步记录与导出时序

[![master profiler与两个workload VM时间线、五处编号、控制和checkpoint记录](../gallery/assets/ecrts-2026-daat-mcs-F3-4cff63803231d4b7.png)](../gallery/papers/ecrts-2026-daat-mcs.md#f3)

*样本外原图 · DAAT-MCS · 物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2026-daat-mcs.md#f3) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf#page=8)*

**先看图：** 为何master先于其他CPU启动？标号4和5都写Profiling Session End，是同一个动作吗？记录数量能等同各VM吞吐率吗？

<details><summary>核对答案与画法</summary>

§3/F3：1 profiler启动就绪后其他核启动，2 每个VM就绪hypercall，3 全部参与VM过同步屏障才开始；guest在开发者选择的事件发checkpoint，master异步向每核独立buffer记录；4 由指定VM发PROFILE_STOP结束，5 导出至host（原图4与5标题相同，依图注与正文区分）。评估用高关键VM固定工作量结束而非固定时间，非关键VM checkpoint数是该窗口内完成的工作，不等于独立每秒吞吐。专用profiler核仅为采集期间部署选择，不是最终系统必需。

**选图建议：** 为测量工作流画角色泳道、启动屏障、记录事件、停止条件及导出边界；编号对应正文，若窗口依赖关键任务耗时，不能把采集计数默认为速率。

</details>
