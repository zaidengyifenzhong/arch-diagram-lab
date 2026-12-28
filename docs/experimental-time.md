# 时间序列

[实验图鉴总览](experimental-figures.md) · [按数据问题扫图](experimental-browse.md#browse-experiments)

<a id="looppoint-f3"></a>
<a id="原图卡放大后像完整运行就足以代表它吗"></a><!-- legacy heading -->
## 原图卡：放大后像完整运行，就足以代表它吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![LoopPoint F3：上方全运行 IPC 时间序列，下方代表区域放大；横轴均为 cycles，边界为 PC/count](../experimental/assets/taco-2026-looppoint-F3.png)

**LoopPoint，25 页 ACM TACO 2026 扩展作者稿，F3，物理 p8，§3.3–3.5。** [来源与署名](../experimental/credits-taco-2026-looppoint.md#looppoint-f3)。**问题／数据 → 选图：** 要同时看一次应用运行的阶段变化和抽样边界，给出全程曲线与局部放大，并用连接线标清放大范围。

**先问：** 下图 5M 与上图 500M 是否同一时间跨度？局部波形相似能否证明最终误差小？

[与 LDC 参数扫描并排思考](experimental-selection.md#parameter-or-time)：LDC F8/F10 的每个点来自指定条件，不能拼成一次运行的时间轨迹；本图的 cycles 也不能直接换成宿主秒数。

<details><summary>答案与计时边界</summary>

两幅横轴都标 `Time (cycles)`，但尺度不同；纵轴是 IPC。上图是完整应用运行，下图是所选区域，不是两个资源配置的扫描。正文明确这是 `638.imagick_s.1`、train 输入、8 线程的例子；本图不将周期换算为宿主秒数，也不提供请求时延分布。

区域边界用 `(PC, count)` 标记：PC 是边界标记指令地址，count 是该标记的执行计数，不是横轴周期数。图中的放大关联有助于定位区域，但不能代替聚类、区域权重和预测误差验证；可继续看 [F5 的配对误差](experimental-validation.md#looppoint-f5)。不凭图中颜色推断线程身份，也不将这幅示例称为已核验的实体硬件测量。

**可复用画法：** 明示两套横轴刻度、放大范围和边界定义；保留完整运行背景，不只截取“好看”的局部。两图可以共享指标名，但不要复制相同横轴数值造成同尺度错觉。

</details>

<a id="opencxd-f3"></a>
## 原图卡：设备实测波动和静态模拟时延，如何画在一起？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![OpenCXD F3：两种 NAND 在 iodepth=1 的时延序列与模拟参考](../experimental/assets/mascots-2025-opencxd-F3.png)](../experimental/assets/mascots-2025-opencxd-F3.png)

**F3，物理 p3，arXiv:2508.11477v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-mascots-2025-opencxd.md#opencxd-f3) · [原图](https://arxiv.org/pdf/2508.11477v1#page=3) · [实验设置、Table II，p4](https://arxiv.org/pdf/2508.11477v1#page=4)。

**先看图：** (a) 两条接近水平的虚线代表什么？为何 (b) 中没有虚线？纵轴中间的断开标记会影响我们如何比较读与写吗？

<details><summary>展开读法与证据边界</summary>

- 纵轴是 NAND transfer time（µs）；横轴是观测点序号（# of points），不是经过的秒数。(a) SK Hynix、(b) Toshiba 两种 NAND。灰色与紫色为 OpenSSD 实测的读 tR、编程 tProg，红色、绿色虚线为 SimpleSSD 模拟的对应值。
- §III-B 指定 iodepth=1，实物使用 fio 随机读、随机写，I/O 单位匹配 16 KiB NAND page。计时窗从 SSD firmware 发出 NAND 请求到收到 NAND 控制器完成确认；不含完整应用或 CXL.mem 往返。SimpleSSD 使用 NAND (a) 的参数及其内置请求生成器，故 (b) 未画模拟参照，不是零时延或模拟失败。
- 两面板 y 轴均有断轴，刻度并不共享；应依据标注而非像素距离比较读写时延。(b) 约第 8000 点附近的台阶展示短暂 Program 时延波动；单凭图不能判定实际经过多少时间或物理原因。两种平台不是同一批逐请求对齐的输入，不能逐点相减得预测误差 CDF。

**数据 → 画法：** 观察设备行为是否波动以及参数化模型是否遗漏波动，用观测序列对比，标明序号或时间、测量边界、基准平台和操作；断轴必须可见。进一步检查更高并发见 [F4](#opencxd-f4)，阈值比例看 [F6 CDF](experimental-sensitivity.md#opencxd-f6)。F6 有自己的读写与并发设置，不能宣称从 F3 图像直接生成其全部分布。

</details>

<a id="opencxd-f4"></a>
## 原图卡：同样的设备，提高并发后为什么不只比较平均时延？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![OpenCXD F4：两种 NAND 在 iodepth=8 的时延局部序列](../experimental/assets/mascots-2025-opencxd-F4.png)](../experimental/assets/mascots-2025-opencxd-F4.png)

**F4，物理 p4，arXiv:2508.11477v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-mascots-2025-opencxd.md#opencxd-f4) · [原图、图注、§III-B 与 Table II](https://arxiv.org/pdf/2508.11477v1#page=4)。

**先看图：** F4 的 6000–7000 序号是否就是 F3 的同一段数据？与模拟虚线相比，实际延迟的波动幅度透露了什么？

<details><summary>展开读法与证据边界</summary>

- F4 使用 iodepth=8，图注明确仅展示观测序号 6000–7000；这不是 [F3](#opencxd-f3)（iodepth=1）的放大图，而是另一并发设置下的局部数据。两种 NAND 均有实测曲线，只有 NAND (a) 有 SimpleSSD 模拟红／绿虚线。横轴不是时间，不能直接算每秒请求率。
- 真实设备的 tR/tProg 随请求波动，模拟曲线则接近其设定值；Table II 单独报告标准差（µs），例如 NAND (a) 的 tR 从深度 1 的 1.1 增至深度 8 的 974.16，SimpleSSD 对应为 0 与 11.1。图上波动的存在与正文统计一致，但表中标准差不应从这一千点窗口的线条高度倒推。
- 作者将模型偏差与 NAND 控制器及 firmware 开销联系起来；图本身不是逐请求校准实验，也不能单独归因某一个固件阶段。两实验不同深度、不同观测集合，不求逐点误差或测量真实 CXL 链路。对两种 NAND 的任意阈值比较可看 [F6](experimental-sensitivity.md#opencxd-f6)，其他负载的频数分布看 [F11](experimental-sensitivity.md#opencxd-f11)。

**数据 → 画法：** 用同指标的两组并发设置比较动态波动时，分别图示、写清并发深度、局部范围和源数据计时边界；可在相旁增加标准差表或分布图，而不把均值、区间频数和序列混为一谈。若要验证逐请求预测误差，需要明确匹配相同输入和事件，不能只叠加两条独立序列。

</details>

<a id="blockllm-f17"></a>
## 原图卡：请求序号与到达时间：如何画出多应用负载

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BlockLLM F17：多条不同颜色的请求到达时间曲线，横轴请求序号，纵轴到达时间。](../experimental/assets/arxiv-2024-blockllm-F17.png)](../experimental/assets/arxiv-2024-blockllm-F17.png)

**BlockLLM F17，arXiv:2404.18322v2（2024-09-23），物理 p11，样本外预印本。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2024-blockllm.md#blockllm-f17) · [原图与图注](https://arxiv.org/pdf/2404.18322v2#page=11) · [§7.1 实验设置](https://arxiv.org/pdf/2404.18322v2#page=10)。

横轴 No. of Request 是请求序号，纵轴 Arrival Time 到 1200；图注称 20 分钟 workload，因此纵轴应为秒（图内没有写出单位）。不同颜色的采样点随序号向右上方累积，代表不同请求流的到达时刻；图例未标每种颜色对应哪一个应用，不能凭颜色指认某个模型。§7.1 的合成负载先用均匀分布确定各应用平均速率，再按其权重分配请求，应用内部用 Poisson 过程生成到达时刻；全 trace 20 分钟、400 请求。生产 Twitter trace 另用于波动到达率下的精度研究，不能与这里的 20 分钟合成 workload 混为一谈。

**数据 → 画法：** 如果手头是各请求流的时间戳，可以按请求序号展示累计到达时刻，保留流身份和时间单位；斜率反映邻近到达间隔的变化，不是单次请求执行时延。如果要直接比较每秒请求率，应另按相同时间窗口统计请求数。该图本身没有完成时刻、token 序列或请求服务时延，无法恢复 [F18 完成时延 CDF](experimental-sensitivity.md#blockllm-f18)。

<a id="evolving-workloads-f4"></a>
## 原图卡：多 Worker 的 KV 负载随迭代改变，怎样比较调度后的历史轨迹？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Evolving Workloads F4：Random、JSQ、BR-0、BR-H predicted ExactMatch 四面板，各八条 KV workload 随 decode step 变化的轨迹。](../experimental/assets/arxiv-2026-evolving-workloads-F4.png)](../experimental/assets/arxiv-2026-evolving-workloads-F4.png)

**F4，物理 p21，arXiv:2601.17855v3，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-evolving-workloads.md#evolving-workloads-f4) · [原文](https://arxiv.org/pdf/2601.17855v3#page=21) · §6。

**数据 → 画法：** 要同时检查多个参与同步的 worker 是否均衡，按策略分面，画每个 worker 的迭代序列，保留颜色与原始坐标。

**先问：** 下方曲线彼此更靠近，是否代表各自耗时更短？四个纵轴相同吗？

<details><summary>答案与统计边界</summary>

F4 四面板为同一 30002 trace 的 1,500 个 decode step 区段，八色对应八个 worker；横轴不是秒，纵轴为瞬时 KV workload（正文以 token 计数），各面板纵轴范围不同。§6.1 为 4P1D、96 Atlas 910C NPU、DeepSeek-V3 671B W8A8，G=8；一个 worker 不等于一个物理 NPU。BR-H 本图为实际 ExactMatch 预测，不是已知真实完成时间的 oracle。图中负载接近只说明同一步的状态差更小；正文的聚合差额 I(k)=G×max Lg(k)−Σ Lg(k) 以 token 为单位，不能直接当等待毫秒；也不能仅从区段视觉推导整个 trace 的 throughput。§6 说明实验来自 Bu 等人的系统研究，§6.4 每个性能单元为一次 trace replay；30002 原始私有 trace 不在图鉴分发。

**可复用画法：** 分面标清同一观测窗口、worker 身份及各自刻度；步号不是时间，负载差不是等待秒数。

</details>

<a id="pcm-f7"></a>
## 原图卡：真实网络分阶段加减发送端，怎样同时呈现速率、公平性和合并事件？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PCM F7：三发送端 goodput 和 pacer rate 随时间变化、公平性时间线及 ACK 合并 ECDF。](../experimental/assets/arxiv-2026-pcm-F7.png)](../experimental/assets/arxiv-2026-pcm-F7.png)

**F7，物理 p10，arXiv:2610.13130v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-pcm.md#pcm-f7) · [原文](https://arxiv.org/pdf/2610.13130v1#page=10) · §7.3。

**先看图：** (a) goodput 与 (b) pacer rate 同用 Gbit/s，是同一个量吗？(d) 的 CDF 是否为请求完成时间？

<details><summary>读法与证据边界</summary>

§7.3 Step 4 为 ConnectX-8 live 3:1 incast，三叶到一根 NIC，单独100 Gbit/s 端口平面（所在端口800 Gbit/s），两层交换、RTT约15 µs，发送64 KiB RDMA Write。各发送端间隔30 s启动，按顺序结束，五段负载活跃度不同；(a) 是有效传输速率，(b) 是 NIC pacing 控制输出，不是同一条测量。 (c) 是 pacer rate 的 Jain 公平性，正文每阶段均值排除首末各1秒、goodput/pacer均≥0.99，不意味着瞬时始终一致。 (d) 是每次调用的 ACK 数 ECDF，单发送端中位110–129、双63、三42，非请求时延分布。诊断模式每次调用后记录并刷新，增加多个 DPA-host PCIe RTT 且引入事件合并；生产 shell 去掉逐调用诊断，不应把该 ECDF 当生产每次调用分布。与 F6 模拟的 8:1、毫秒级 incast 不同，不能逐时间点拼合。

**数据 → 画法：** 动态系统以共同时间轴、同一身份颜色及阶段分界呈现输入变化与控制响应，另外以 ECDF 描述事件批量；指标虽同单位也必须分别命名。 对读 [F3/F4 策略与工具边界](design-specialized.md#pcm-handler-shell) 和 [F6 模拟与算术验证](experimental-validation.md#pcm-f6)。

</details>

<a id="laser-onn-f32"></a>
## 原图卡：同一训练收敛曲线，用 epoch 和真实时间为何得出不同排序？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Laser ONN F32：选定 LA-VCSEL 的 SPSA、CMA-ES、PEPG 收敛 MSE 随时间和 epoch 变化。](../experimental/assets/arxiv-2025-laser-onn-training-F32.png)](../experimental/assets/arxiv-2025-laser-onn-training-F32.png)

**F32，物理 p46，arXiv:2503.16943v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-laser-onn-training.md#laser-onn-f32) · [原文](https://arxiv.org/pdf/2503.16943v1#page=46) · §7。

**先看图：** 前100个 epoch 的误差更低，是否必然代表训练更快？

<details><summary>读法与证据边界</summary>

§7 的同一个选定 LA-VCSEL 比较优化器，两个面板的纵轴均为 MSE、横轴对数刻度，左为物理训练时间秒，右为优化步数 epoch。不同算法更新所需测量数量、数字计算开销不同，一个 epoch 不是相同时间或能量。正文给出达到 MSE 0.4 的例子：PEPG 约140 epoch/1900 s，CMA-ES 约200 epoch/6240 s，时间比约3.3×；仅用迭代数低估差异。固定时间预算下 SPSA 在所测任务的部分范围优于 CMA-ES，不能只读右图给全局排名。左上小图为所选器件的可视标识，不是第四条数据系列。曲线的起伏是误差序列，不等于置信区间；这不是所有任务的普遍最优算法。

**数据 → 画法：** 配对画同一目标函数随迭代数与墙钟时间的变化，保留同一颜色/误差轴；以达到共同阈值的时间比较，另说明训练运行条件。 对读 [F17 光路与训练反馈](design-specialized.md#laser-onn-training-loop) 和 [F33 单步开销](experimental-components.md#laser-onn-f33)。

</details>


<a id="hbf-eventlab-f11"></a>
## 原图卡：同一请求的窗口等待和 Bank 忙期如何画？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![HBF-EventLab F11：FCFS 与 Read-priority 在三种窗口等待下的仿真时间线，含写收集、读窗口、等待与 Bank E/P/S。](../experimental/assets/arxiv-2026-hbf-eventlab-F11.png)](../experimental/assets/arxiv-2026-hbf-eventlab-F11.png)

**F11，物理 p12，arXiv:2611.19861v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-hbf-eventlab.md#hbf-eventlab-f11) · [原文](https://arxiv.org/pdf/2611.19861v1#page=12)。

**先看图：** 六个子图的读延迟箭头与写程序结束数字有相同计时起点和终点吗？增加 50 ns 窗口会使读延迟变长吗？

<details><summary>读法与证据边界</summary>

§4.4 四页预初始化，测量 t=0 对应绝对模拟时间10 µs；4 KiB 写在 t=0 释放，64 B 读在 t=0.2 µs 释放，访问同一 Bank 但无数据依赖。固定 FCFS Host 发送，N=0 禁用数量触发窗口释放，Regular hints；E/P/S 分别1/0.5/0.1 µs。横轴为从测量起点的模拟时间，读双箭头从 Host release 到 Host completion，写标数字从 t=0 到 program end，不含响应交付。0/50 ns 在 erase 内完成窗口等待，Read-priority 可在 erase 后先 sense，使读延迟1.403534→0.903534 µs，但写 program end 1.501767→1.601767 µs。1000 ns 窗口释放时 program 已进入非抢占执行，两个策略结果相同。图中时间不是物理 HBF 延迟，也不证明所有读负载均获益。

**数据 → 画法：** 用共享模拟时间轴的多泳道表明请求、资源占用、窗口事件，配对相同输入；每个标注独立声明起止事件，突出非抢占反例。 对读 [F1/F2 目标硬件与模拟功能](design-specialized.md#hbf-eventlab-target-model)。

</details>


<a id="hbf-eventlab-f10"></a>
## 原图卡：优化一个请求的完成时间，为什么整个任务不一定变快？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![HBF-EventLab F10：FCFS 与 Fill-open 的 Host handoff、DLU A/B 组装及共享 Bank 操作对照。](../experimental/assets/arxiv-2026-hbf-eventlab-F10.png)](../experimental/assets/arxiv-2026-hbf-eventlab-F10.png)

**F10，物理 p11，arXiv:2611.19861v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-hbf-eventlab.md#hbf-eventlab-f10) · [原文](https://arxiv.org/pdf/2611.19861v1#page=11)。

**先看图：** 两条时间线中 A 的完成与整体最后一个完成事件是否同时前移？蓝色短条、蓝色斜纹与蓝色实心的含义相同吗？

<details><summary>读法与证据边界</summary>

§4.3 共两个4 KiB DLU A/B，写同 Bank 内不同 Block 的 page0，各64片段；表3 A 前半在0 µs，B 前半与 A 后半在2 µs 同时释放且 B 排前，B 后半在4 µs。Host 选择 FCFS 或 Fill-open，NAND 调度均 FCFS；1 µs erase、0.5 µs program，禁用重试与故障注入。Fill-open 使 A assembly 2.106788→2.053444 µs，A program end 3.501767→2.553444 µs；正文报告 A 最终 Host 响应约提前0.948 µs，平均片段 release→completion 2.039→1.564 µs（降23.3%），但 B 后半固定4 µs，最终任务终点同为4.574920 µs。前两个数字为 A 的组装结束和 program 结束，第三个为整体完成，不是三个独立 latency；图上横轴从首个 Host release 计时。模型模拟时长，不是硬件实测。

**数据 → 画法：** 用共享起点与刻度的请求/资源多泳道关联调度和依赖，把局部延迟与任务 makespan 分开标注；保持输入与下游策略对照一致。 对读 [F4 三类资源寿命](design-specialized.md#hbf-eventlab-address-lifetimes) · [F11 NAND 调度](experimental-time.md#hbf-eventlab-f11)。

</details>


<a id="itersim-f3"></a>
## 原图卡：计算和通信重叠，怎样从时间线验证模拟器是否保留争用？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![IterSim F3：64 H200 的 overlap off/on 和一 GPU 模拟 on 的 Comp/Comm Nsight 轨迹。](../experimental/assets/arxiv-2026-itersim-F3.png)](../experimental/assets/arxiv-2026-itersim-F3.png)

**F3，物理 p5，arXiv:2612.21875v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-itersim.md#itersim-f3) · [原文](https://arxiv.org/pdf/2612.21875v1#page=5)。

**先看图：** 中、下两组重叠期间 GEMM 被拉长，哪组是真实集群？777 µs 与 12 ms 指的是同一个量吗？

<details><summary>读法与证据边界</summary>

图注与 §4.2、§8.4：目标为64卡 H200 NSA-27B（EP=16），上/中为真实集群关闭/启用 EP overlap 的轨迹，下为 IterSim 一物理 GPU 启用 overlap 的回放轨迹。横轴是 steady-state MoE layer 内的相对 ms，标题 GEMM 777→1125 µs(1.45×)，一 GPU 得1109 µs(1.44×) 是局部 GEMM 段而非整层/全 step 延迟。色块区分 Grouped GEMM、Flash/NSA Attention、Dense GEMM、Permute/Norm、DeepEP Dispatch/Combine；上下对齐显示重叠关系，不直接给出完整物理资源占用。正文说明24 通信 CTA 各占227/228 KiB SM shared memory，留下108/132 SM给 persistent 132-CTA GEMM，产生两波与 HBM 带宽争用。这才是局部变慢的机制证据；不能凭颜色面积得到 SM 数或保证所有层/布局同样准确。

**数据 → 画法：** 以相同时间刻度画受控真实 off/on 与模型 on 的多泳道，标注局部 kernel 与整体窗口的不同单位；另给解释机制所需的资源计数和实测条件。 对读 [F2/F4 单 GPU 与分布式时间重建](design-specialized.md#itersim-single-gpu-boundary) · [F8](experimental-validation.md#itersim-f8)。

</details>


<a id="uniference-f2"></a>
## 原图卡：计算与集合通信重叠的轨迹，如何证明并行关系而不是读出加速比？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![UNIFERENCE F2：Voltage 与 Kilovolts 的 trace，all-gather 与 xq 计算由串行改为重叠。](../experimental/assets/arxiv-2026-uniference-F2.png)](../experimental/assets/arxiv-2026-uniference-F2.png)

**F2，物理 p5，arXiv:2603.26469v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-uniference.md#uniference-f2) · [原文](https://arxiv.org/pdf/2603.26469v1#page=5)。

**先看图：** 上下两张 trace 的 all-gather 与 xq 何处重叠？能否依据两张截图的条长得出 16.1% 加速？

<details><summary>读法与证据边界</summary>

图内上方是 Voltage 的 trace：局部计算完成后，all-gather 对应条带出现，随后 xq 计算开始；下方 Kilovolts 把 xq 移到部分 all-gather 尚未结束的区间。§V 解释其依赖关系：本 rank 已有本地分区 xp，查询投影 xpWQ 不必等待远端分区；完整 x 才需要 all-gather。截图纵向嵌套的 device_run、ffn、aten::linear 等是调用/活动层次，不能按泳道数推断物理设备数或硬件模块数量。没有可见统一的数字时间刻度，且上、下 all-gather 标签来自两种调用路径，因此图可展示局部事件关系，却不能给整次推理的加速比或确认是同一实际时长窗口。原文没有给 F2 截图的单独设备与网络配置；§V 另报告模拟中的 1%–10% 潜在收益及四台 Jetson Orin 的独立部署实验。表VII 的最高 16.1% 是输入长度1002、1000 Mbps、1 ms 条件下报告区间的上端，同一行下端为 −19.1%；不代表每次都加速，也不能将该区间擅自定义为置信区间。§VI 提醒静态设备 slowdown factor 未必保留异构硬件行为。

**一个理想化自检（不是原文实验数据）：** 若通信 8 ms、独立查询投影 3 ms，二者同时开始且运行时间不因争用改变，则串行 11 ms、完全重叠后 8 ms，节约 3 ms，投影结束后还剩 5 ms 通信。§V 把 max(0, Ttransfer − Tprojection) 称为节约时间；在这里明确的理想假设下，它是投影结束后仍需等待的通信时间，而相对串行的节约为 min(Ttransfer, Tprojection)。这一区分不是对论文实验公式用法的推断，实际资源争用或依赖会改变结果。 对读 [F1 的逻辑时间轴](design-specialized.md#uniference-logical-time)。

**数据 → 画法：** 用成对事件轨迹显示依赖重排和重叠，注明同一时间尺度、实验/模拟来源及窗口边界；另图或表给端到端收益及离散条件、重复分布，不靠截图长度代替测量。 对读 [IterSim F3 的真实与模型争用轨迹](experimental-time.md#itersim-f3)。

</details>


<a id="kis-s-f3"></a>
## 原图卡：滚动平均奖励提高，是否表示每类负载都学得更好？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![KIS-S F3：100 episodes 原始及10点滚动奖励、按负载分组的奖励点与水平参照、7次 update 的策略和价值损失。](../experimental/assets/arxiv-2025-kis-s-F3.png)](../experimental/assets/arxiv-2025-kis-s-F3.png)

**F3，物理 p6，arXiv:2507.07932v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-kis-s.md#kis-s-f3) · [原文](https://arxiv.org/pdf/2507.07932v1#page=6)。

**先看图：** 哪条曲线的最高值是2.10？为什么条件分组之后的点看起来平稳？最下方的 Update 能否与 Episode 直接对齐？

<details><summary>读法与证据边界</summary>

§IV-C、§V-B、§VI：训练100 episodes，每次300 s，四种合成流量轮替、每20轮评价。F3(a) 浅蓝单轮 reward 起伏明显，红线是10轮滚动平均；1.05、1.84、2.10 标的是滚动系列的起、末、峰，非全部原始单轮的极值。75.2%=(1.84−1.05)/1.05，是复合 reward 的相对变化，并非推理性能提高75.2%。(b) 按 Ramp/Periodic/Random/Spike 分列点和各组水平参照2.69/2.10/1.71/0.50；不能把组间长期水平差异当作每组的学习提升，未画重复训练区间。(c) 横轴只有7次 Update，不是100 episodes；两种损失同轴，value loss 大会压缩 policy loss 的视觉变化，无法单凭两条线的高度判断后者已收敛。§VI 明示单 RTX3080 仅能同时调度一个 GPU pod，训练采用合成反馈；reward 不是多 GPU 生产系统的真实性能。

**数据 → 画法：** 保留逐轮观测与明示窗口的滚动线，按负载分层防止把混合成分变化当趋势；损失以实际更新步为横轴，独立训练重复与外部评价另报。

</details>


<a id="kis-s-f2"></a>
## 原图卡：双轴时序图怎样保持用户负载与 P95 延迟的不同单位？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![KIS-S F2：Ramp/Periodic/Random/Spike 四组用户数与 P95 响应时间双轴曲线。](../experimental/assets/arxiv-2025-kis-s-F2.png)](../experimental/assets/arxiv-2025-kis-s-F2.png)

**F2，物理 p5，arXiv:2507.07932v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-kis-s.md#kis-s-f2) · [原文](https://arxiv.org/pdf/2507.07932v1#page=5)。

**先看图：** 四个面板的红色线含义是否都相同？两条线交叉代表同一数值吗？横轴0到60的周期负载是否代表60秒？

<details><summary>读法与证据边界</summary>

§IV-A/B：Locust 产生四种合成请求模式，图中左轴为 User Count，右轴 P95 Response Time (ms)，0K 表示0 ms，2K 为2000 ms；两个量纲的高度和交点不可作数值等同。用户数指并发/生成负载用户数，不是每秒完成请求数；右轴是请求延迟分位数而非单次请求或平均值。尽管正文概括 user load 为蓝色，原图 (a) 用户数绿色、(b) 橙色、(c) 蓝色、(d) 红色；延迟线用深红交叉标记，尤其(d) 两序列都偏红，需看图例与轴的匹配。(a)/(d) 横轴约0–19，(b) 0–59，(c) 0–9，标签 Time Points，未定义每点间隔或共同采样窗口，不能视为统一秒数或比较实际斜率/时长；右轴范围亦不同。(d) 用户数和延迟在高负载区同现上升，不能仅凭图证实因果、伸缩决策发生时间或一个统一阈值。F2 没有逐点明确指定静态 GPU、CPU 或 KIScaler 的部署配置，也未交代每个 P95 窗口请求数；不能将该时间线当作 F4 三种部署的直接对比。

**源代码对读（演示路径，不是论文 F2 的可复现证明）：** [作者公开仓库的固定提交 c8a034f 中 plot_baseline_workloads](https://github.com/GuilinDev/KISim/blob/c8a034f8d036e2f797fb72e3a3a75fdaa5c7d601/analysis/generate_plots.py#L141-L212) 会过滤空值和非正 P95，再按用户数长度尾部补齐或裁截，使用行序号而非时间戳绘制。假设同一三时点原始 P95 为 [100, 缺失, 400]，过滤与尾补可能产生 [100, 400, 400]；第二个 P95 点不再与原始第二时点严格成对。这是代码行为的构造演示，不是 F2 数据；没有固定原始输入和论文生成脚本，不能断言 F2 存在这种错位，也不能用它解释 F4 的1000 ms。

**数据 → 画法：** 优先同 x 轴上下分图或颜色/标记明确对应的双轴图；在每面标注时间单位、采样窗、各序列和分位数定义、固定部署条件；不以两个异量纲曲线的交点暗示阈值或因果。 对读 [F1 控制闭环](design-specialized.md#kis-s-control-loop) · [F4](experimental-cost.md#kis-s-f4)。

</details>


<a id="chiplet-gym-f7"></a>
## 原图卡：回合长度改变时，为何总奖励与平均目标值方向相反？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Chiplet-Gym F7：PPO三种episode length的总奖励与每步成本模型值，含400–500K局部放大。](../experimental/assets/arxiv-2024-chiplet-gym-F7.png)](../experimental/assets/arxiv-2024-chiplet-gym-F7.png)

**F7，物理 p10，arXiv:2406.00858v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2024-chiplet-gym.md#chiplet-gym-f7) · [原文](https://arxiv.org/pdf/2406.00858v1#page=10)。

**先看图：** ep_len=10的黄色曲线在(a)更高，为什么(b)反而较低？

<details><summary>读法与证据边界</summary>

§5.2.1说明每个 timestep 的 cost model value = mean episodic reward / episode length。左图400–500K局部窗，ep_len=10约800/回合，除10约80/步；ep_len=2约300/回合，除2约150/步，所以总奖励排名与每步目标值可能逆转。右图同样为局部放大，纵轴和左图不同；两条度量并不是独立的效果指标。作者选择ep_len=2，并提出长回合可能强化已有正奖励动作的解释，这是作者假设，不是图本身能证明的因果。横轴 Timesteps(K) 是千个训练步，不是秒；未见跨种子误差带，不声称显著性或系统实际吞吐变化。

**数据 → 画法：** 使用相同颜色与横轴的并排折线对照累计量和每步量；显式给出除数和放大窗口，跨不同回合长度先比较同一统计单位。 对读 [F11 多种子最高目标值](experimental-validation.md#chiplet-gym-f11)。

</details>


<a id="chiplet-gym-f8"></a>
## 原图卡：两种搜索算法的超参数，如何比较收敛而不混淆步数？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Chiplet-Gym F8：PPO entropy coefficient 0和0.1的每回合奖励、SA初始温度100和200的目标值。](../experimental/assets/arxiv-2024-chiplet-gym-F8.png)](../experimental/assets/arxiv-2024-chiplet-gym-F8.png)

**F8，物理 p10，arXiv:2406.00858v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2024-chiplet-gym.md#chiplet-gym-f8) · [原文](https://arxiv.org/pdf/2406.00858v1#page=10)。

**先看图：** 右图更平稳，能否据此判断 SA 比 PPO 收敛更快或更优？

<details><summary>读法与证据边界</summary>

§5.2.1–2：左面 PPO 的 ent_coeff 0、0.1 比较 mean episodic reward 随训练 timesteps(K) 的变化，局部窗为400–500K；正文选0.1，理由是最终奖励较高但波动较大。原图橙色图例拼写 ent_cpeff 保留。右面 SA 初始温度100、200，纵轴 cost model value、横轴 Iteration(K)，温度200的目标值较高并呈台阶／平台。PPO每回合总奖励与SA目标值不能直接比较高低，步数也不是同样的计算预算；作者还明确说明未使用标准Metropolis指数接受式。此图为超参数选择实例，不能推广出任意芯粒设计的全局最优温度或从两条曲线证明运行时间。另对照F11的十次运行与正文耗时。

**数据 → 画法：** 分面展示各算法内同一指标的参数对照；明确横轴 timesteps 与 iterations 的不同含义，放大收敛后波动；若要跨算法比较效率，另报告相同预算与运行时间。 对读 [F11 多种子最高目标值](experimental-validation.md#chiplet-gym-f11)。

</details>


<a id="chiplet-gym-f9"></a>
## 原图卡：十次独立搜索的收敛轨迹怎样同时展示？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Chiplet-Gym F9：64芯粒数上限下十次SA与PPO搜索曲线及各自末段放大图。](../experimental/assets/arxiv-2024-chiplet-gym-F9.png)](../experimental/assets/arxiv-2024-chiplet-gym-F9.png)

**F9，物理 p11，arXiv:2406.00858v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2024-chiplet-gym.md#chiplet-gym-f9) · [原文](https://arxiv.org/pdf/2406.00858v1#page=11)。

**先看图：** 两面曲线末段看起来都贴在顶端，是否说明所有种子最终找到同一个设计？

<details><summary>读法与证据边界</summary>

§5.3.1场景(i)：最多64个AI芯粒，十个不同种子分别运行SA/PPO，纵轴为目标值cost model value。左面 Iteration(K)，右面 Timesteps(K)；全图早期大量负值压缩后期差异，嵌入放大图分别覆盖400–500K SA迭代与约150–250K PPO步，显示不同运行的末期目标值与波动。没有明确颜色对应种子编号，也不把不同面板同色当作配对种子。目标值接近并不等于配置相同，正文指出多个配置可能得分相近。F11另比较每次运行达到的最大值，非同一时刻末值；运行预算、单位不相同，不按横轴长短认定谁耗时更少。

**数据 → 画法：** 多随机种子曲线保留所有独立运行、局部放大末期区别；为不同算法分别注明步数和运行预算，最终最大值另以重复运行统计图呈现。 对读 [F11 多种子最高值](experimental-validation.md#chiplet-gym-f11) · [F12 方案多指标](experimental-components.md#chiplet-gym-f12)。

</details>


<a id="chiplet-gym-f10"></a>
## 原图卡：扩大搜索上界后，如何比较训练曲线并避免纵轴错觉？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Chiplet-Gym F10：128芯粒数上限下十次SA与PPO独立搜索及末段局部图。](../experimental/assets/arxiv-2024-chiplet-gym-F10.png)](../experimental/assets/arxiv-2024-chiplet-gym-F10.png)

**F10，物理 p11，arXiv:2406.00858v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2024-chiplet-gym.md#chiplet-gym-f10) · [原文](https://arxiv.org/pdf/2406.00858v1#page=11)。

**先看图：** F10比F9的末段分数更高，是否足以断定128芯粒的系统更实用？

<details><summary>读法与证据边界</summary>

§5.3.1场景(ii)：搜索上界128，十次不同种子SA/PPO；左面到500K迭代，右面到250K训练步，纵轴为同名目标函数，F10全局负值范围不同于F9，嵌入面板也使用不同纵轴。应读带单位的刻度，而非按曲线视觉宽度判断稳定性。正文报告场景(ii)较高目标值，但认为受封装成本影响场景(i)更实用；Table VI的最终选中值为112及60而非128与64，且目标权重固定[1,1,0.1]。这一图不展示真实硬件吞吐或成本细目，F12另给估计值，仍不是物理设备测量。

**数据 → 画法：** 跨场景比较必须检查全局纵轴与局部窗范围；同一目标的多个运行点可另作最大值分布或表格，避免把不同轴尺度的波动说成稳定性提升。 对读 [F11 多种子最高值](experimental-validation.md#chiplet-gym-f11) · [F12 方案多指标](experimental-components.md#chiplet-gym-f12)。

</details>

<a id="bodega-f10"></a>
## 原图卡：干扰事件后的时间序列：为什么横轴不是请求发起时刻？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Bodega F10：一次写干扰的读延迟时序，三种协议及写到达参考线。](../experimental/assets/osdi2026-bodega-F10.png)](../experimental/assets/osdi2026-bodega-F10.png)

**F10，物理 p10，arXiv:2509.07158v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-osdi2026-bodega.md#bodega-f10) · [原文](https://arxiv.org/pdf/2509.07158v1#page=10)。

**先看图：** 红虚线表示写到达，蓝色读延迟点出现在右侧；是否能据此断言蓝色请求是在写到达之后才发出的？

<details><summary>核对答案与选图建议</summary>

图注明确x轴是各读完成时刻。§6.2使用WAN read-only类似设置，开环客户端对一个key以400 req/s发送读，约15秒后某客户端发一次写，监测三个非leader responder的平均读延迟。红色虚线为写到达，图上横坐标不是客户端自启动以来的原始时间，也不是请求触发时刻。两种Quorum Leases退化到约40ms，passive持续较短；Bodega在特定设置下缩短到约25ms的受干扰时间并本地保留读直至可以释放。示例不能推广成任意网络中的固定25ms。

**数据 → 画法：** 以事件标线加按完成时刻绘制的延迟序列展示干扰和恢复，明确观测端点、采样范围、均值口径；不能用完成轴反推请求发起。 对读 [F2/F3租约与分类机制](design-organization.md#bodega-lease-classification)。

</details>

<a id="modern-gpu-f4"></a>
## 原图卡：GPU周期级发射图怎样从实机测量推断调度优先级？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Modern GPU F4：同一sub-core四个warp的三种控制位实验，横轴cycle。](../experimental/assets/micro-2025-modern-gpu-F4.png)](../experimental/assets/micro-2025-modern-gpu-F4.png)

**F4，物理 p6，arXiv:2503.20481v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-modern-gpu.md#modern-gpu-f4) · [原文](https://arxiv.org/pdf/2503.20481v1#page=6)。

**先看图：** 图a的W3为何中途切到W2又回W3？图b末尾的空白格是否代表整个GPU停机？

<details><summary>核对答案与选图建议</summary>

§5.1.2：同一sub-core中四个warp各运行相同32条独立指令，作者用读取GPU CLOCK周期的指令及受控间隔（通常NOP）观察发射选择，不是任意应用的cycle-accurate trace。图a控制位全零，W3遇指令缓存miss时切换W2，W2重用填充后的缓存；图b每warp第二条设置Stall counter=4，早期切换隐藏等待，最后W0无其他warp可切换出现四个bubble。图c第二条设置Yield，切到其余符合条件的最年轻warp；作者命名CGGTY，并明说只在同一CTA的warp中确认该行为，跨CTA未验证。色块是发射选择，不是计算单元全占用、完成时间或整个GPU停机。

**数据 → 画法：** 当验证调度的局部行为时，用共享cycle轴的泳道／色带画受控实验，保留空闲格、事件触发和同一硬件作用域；区分发射、执行与完成。 对读 [F2/F3依赖计数器与目标GPU硬件模型](design-organization.md#modern-gpu-shared-local)。

</details>

<a id="bodega-f13"></a>
## 原图卡：故障恢复图中的空白时间能否理解为零延迟？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Bodega F13：读取与写入，以请求完成秒数为横轴，标明节点失效、心跳超时、常规变更。](../experimental/assets/osdi2026-bodega-F13.png)](../experimental/assets/osdi2026-bodega-F13.png)

**F13，物理 p11，arXiv:2509.07158v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-osdi2026-bodega.md#bodega-f13) · [原文](https://arxiv.org/pdf/2509.07158v1#page=11)。

**先看图：** 约2–4.8秒看不到完成点，是否表示所有请求的延迟降到0？

<details><summary>核对答案与选图建议</summary>

§6.3：WAN近WI开环客户端，50%读、400 req/s、1k keys。约0.8秒让UT响应者失效后写立即受阻，读仍可在本地完成；约1.1秒后检测心跳超时，旧租约无法主动撤销，约2.6秒等待到期才能安全变更。约7.2秒主动发起正常变更，只约75ms。横轴为请求完成时刻，长空白不是零延迟、请求不存在或丢包的直接证据；需要单独记录未完成、超时、进行中请求和采样方式，不能用图高直接判断所有阻塞请求的等待时长。

**数据 → 画法：** 恢复时间图保留故障触发、检测、切换、恢复事件及无完成样本区间；注明请求完成还是到达轴，区分暂停、吞吐缺口和延迟尖峰。 对读 [F2/F3租约及分类机制](design-organization.md#bodega-lease-classification)。

</details>

<a id="dcc-f15"></a>
## 原图卡：在线编译冷启动的序列与局部放大

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DCC F15：Online/Offline DCC随Batch ID的Speedup轨迹，左侧冷启动区域及局部放大框。](../experimental/assets/isca-2026-dcc-F15.png)](../experimental/assets/isca-2026-dcc-F15.png)

**F15，物理 p14，arXiv:2511.15503v5，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dcc.md#dcc-f15) · [原文](https://arxiv.org/pdf/2511.15503v5#page=14)。

**先看图：** 左侧深跌曲线表示系统对所有请求都长期变慢吗？图中Batch ID和正文的queries能直接互换吗？

<details><summary>核对答案与选图建议</summary>

§5.7：作者模拟2000个batch（每批64），MT-NLG-310B输入输出token长度随机取[128,2048]；在线遇到未见tensor shape时增加编译，离线lookup已记录。原图横轴Batch ID，主图可见约0–1200，而正文写2000批、约前160 queries出现惩罚：保留口径差异，不将图中160直接乘64或宣称完整2000批均显示。局部红虚线框及放大窗是同一序列的局部重复，不是第二次实验。两线后期接近1反映本试验下lookup逐步覆盖所遇形状，不证明未来任意分布都无额外编译；图注未明确倍率的全部归一化公式，不推断绝对毫秒。

**数据 → 画法：** 画冷启动或稀疏异常的时间序列时用全程主图+同坐标局部放大、保留下降尖峰；横轴写批次或请求单位并报告总范围，有条件收敛不等于永久稳定。 与[DCC的调度候选与预测反馈](design-execution.md#dcc-draft-trace)以及[F11系统推理时间](experimental-components-continued.md#dcc-f11)对读。

</details>

<a id="chime-f17"></a>
## 原图卡：代表性解码批次：GPU与PIM时间线重叠

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CHIME F17：GPU与CHIME PIM两行，S0/S1子批的Proj/FF、QKV Gen、ATTENTION和传输时间，横轴μs。](../experimental/assets/isca-2026-chime-F17.png)](../experimental/assets/isca-2026-chime-F17.png)

**F17，物理 p13，arXiv:2504.17584v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-chime.md#chime-f17) · [原文](https://arxiv.org/pdf/2504.17584v2#page=13)。

**先看图：** 这张图是预期流水示意，还是来自评价的代表批次？能从它读到单个问题的端到端延迟吗？

<details><summary>核对答案与选图建议</summary>

§VII-D解释从端到端评价执行中抽取一个代表批次做时间分解；§VII-A明确GPU roofline和修改DRAMSim3的模拟器，所以这张μs时间线是模拟评价的单层代表样本，不是GPU+PIM实机的硬件trace。S0/S1交替在GPU及PIM执行，图标注Proj/FF 406.04/404.73 μs、ATTENTION 474.56/485.20 μs及几微秒传输。只能在同一时间轴看重叠、间隙与传输所处位置，不能把两行的所有时长相加成总墙钟或单请求全模型延迟，更不是分布统计。

**数据 → 画法：** 流水评价图按资源分别画横向时间条，统一时间单位，保留空闲和传输边界并注明层/批次的观察范围；若要证明普遍收益，另给完整工作负载统计与对照。 对读 [F6/F7：硬件与流水抽象](design-specialized.md#chime-placement-pipeline) 及 [F13：双资源扩展](experimental-sensitivity-continued.md#chime-f13)。

</details>

<a id="tally-f6"></a>
## 原图卡：Tally F6：负载条件扫描与对齐的运行时间序列

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左侧四个负载扫描面板；右侧按同一秒时间轴对齐请求数、P99 延迟、最佳努力任务吞吐](../experimental/assets/asplos-2025-tally-F6.png)](../experimental/assets/asplos-2025-tally-F6.png)

**F6，物理 p11，arXiv:2410.07381v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-tally.md#tally-f6) · [原文](https://arxiv.org/pdf/2410.07381v3#page=11)。

**先看图：** 左图 10% idle 对应 10% load 吗？右图三个纵轴可以用同一单位读吗？

<details><summary>核对答案与选图建议</summary>

§5.3 左侧 idle time = 100% − load，以两个高优先级推理和三种训练配对比较 Tally/TGS；P99（ms）与系统吞吐（归一化之和）是不同指标，Llama 延迟轴不从零开始。右侧为压缩的 MAF2 轨迹驱动 BERT 推理与训练共置，是真 GPU 上的受控负载评估，不是未改动生产全量记录。请求计数、窗口 P99 毫秒、训练 it/s 按时间对齐；不能将请求数直接换算为请求率（该图未明确统计窗口边界），也不能把窗口 P99 平均后当作全程 P99。右侧吞吐不是左侧累计归一化系统吞吐。

**再看数据来源：** [Microsoft MAF2 发布字段（固定提交）](https://github.com/Azure/AzurePublicDataset/blob/77ed9f007086c68a9780a2091a1259523fef508d/AzureFunctionsInvocationTrace2021.md#schema-and-description) 只列应用ID、应用内函数ID、调用结束时间及调用持续时间，且公开时间戳已调整。§5.1（物理p9）选取调用频繁的函数并适配负载，§5.3（物理p11）说明压缩回放。先区分右侧请求计数（负载输入）和 BERT P99／训练 it/s（本次 GPU 评估输出）；共同时间轴不表示共同原始记录。源表中的函数持续时间不能直接充当本次 BERT 延迟，论文也未给出可唯一还原分桶及压缩的公式。这里只核对字段及论文说明，不下载轨迹或运行实验。

**数据 → 画法：** 参数扫描与随时间变化是两类横轴；同一事件对应多指标时用共享时间轴的纵向分面，明确聚合窗口和单位。 对读 [F3 kernel 执行变换](design-specialized.md#tally-kernel-transform) 与 [F4 调度条件](design-specialized.md#tally-scheduling-conditions)，机制图不能代替隔离效果测量。

</details>

<a id="dicephy-f22"></a>
## 原图卡：DICE PHY F22：采样时间序列、直方图与 IPC 对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![bfs 的采样 flit 延迟、密度直方和三个负载的 IPC 柱](../experimental/assets/isca-2026-dicephy-F22.png)](../experimental/assets/isca-2026-dicephy-F22.png)

**F22，物理 p13，arXiv:2607.24221v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dicephy.md#dicephy-f22) · [原文](https://arxiv.org/pdf/2607.24221v2#page=13)。

**先看图：** 将模拟平均延迟调得接近是否就对齐长尾？bc 缺失 HG+ 柱意味着零 IPC 吗？

<details><summary>核对答案与选图建议</summary>

§IV-D 每50,000个跨片 flit 抽取一次 bfs 访问延迟；横轴是抽样序号，不是墙钟时间。图(a)标注 HG/HG+/DICE 平均32.99/38.25/39.26周期，标准差7.95/9.85/11.74，最大值61/79/104；p13 正文将 HG 与 DICE 的两均值次序写反，此处依原图保留并注明。面板(b)显示密度（%）及采样最大值，不是 CDF 或 P99；面板(c)以 HG 的 IPC 归一化，纵轴从0.85起，bc 的 HG+ 因长积压导致仿真失败，不能当零。三个模型均为仿真；固定均值校准不能说明其分布与性能都吻合。

**数据 → 画法：** 同一负载用顺序采样、分布和系统指标三个视图回答不同问题；显式标出失败值及基线，报告均值和尾部而非仅均值。 对读 [F2 目标物理层模型](design-systems.md#dice-model-parameters) 与 [F11 路由器反馈](design-systems.md#dice-router-feedback)，区分目标系统行为与仿真器宿主机运行代价。

</details>

<a id="bpsf-f14"></a>
## 原图卡：BP-SF：不同负载条件下，均值曲线与估算基线如何分开？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F14，三种物理错误率下六种解码配置平均时间，含CPU与GPU估计。](../experimental/assets/hpca-2026-bpsf-F14.png)](../experimental/assets/hpca-2026-bpsf-F14.png)

**F14，物理 p10，arXiv:2507.00254v3，固定样本论文的独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-bpsf.md#bpsf-f14) · [原文](https://arxiv.org/pdf/2507.00254v3#page=10)。

**先看图：** 六条曲线都表示同等完备的实际部署吗？黑色虚线表示什么？

<details><summary>核对答案与选图建议</summary>

横轴为物理错误率0.001、0.002、0.003，纵轴每校验子平均时间ms。§VI报告测试GPU为Tesla V100-SXM2、CPU为Xeon E5-2698 v4，每个错误率20,000个校验子；黑虚线BP100仅初始解码、不含后处理，是参考下界而非完整对等方案。紫色GPU_Est利用提前获得的CPU统计数据，结合CUDA-Q计时；若初始成功状态不一致，相关结果被丢弃，所以不能读成完整原生GPU部署实测。F15单独标注的0.003 CPU平均值与本图点的位置并不完全一致，不强行视为同一批样本。

**数据 → 画法：** 离散条件扫描用点线图，仅连接已观察条件；将省略阶段的参考线、实测配置和估计配置明确分开。 对读 [F4 的成功返回与失败后续分支](design-execution.md#success-and-fallback)。

</details>

<a id="bpsf-f15"></a>
## 原图卡：BP-SF：小提琴图中均值、离群值与长尾各在哪里？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F15，五种CPU配置水平小提琴、灰色抖动事件点、均值与最大值。](../experimental/assets/hpca-2026-bpsf-F15.png)](../experimental/assets/hpca-2026-bpsf-F15.png)

**F15，物理 p11，arXiv:2507.00254v3，固定样本论文的独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-bpsf.md#bpsf-f15) · [原文](https://arxiv.org/pdf/2507.00254v3#page=11)。

**先看图：** P=8的均值降低，能否说明每次请求都比P=1快？竖线是否是误差条？

<details><summary>核对答案与选图建议</summary>

错误率固定0.003。图注定义横向小提琴为概率密度、灰点为个别事件（竖向抖动仅避遮挡）、竖线为最小值、中位数与最大值；左侧标签才是均值与最大值。红圈是触发OSD后处理的事件标记。横轴以ms对数刻度，P=8平均15.73、最大711.99，串行BP-SF平均28.67、最大4002.08；这是样本极值约5.6×之比，不是P99、确定性最坏界或逐请求配对的收益。§VI说明CPU仅对失败后的候选尝试并行，非输入校验子的跨请求批处理。

**数据 → 画法：** 分布对比可用共用对数轴的水平小提琴，另标均值、极值和后处理事件；小提琴宽度不直接等于原始请求数。 对读 [F4 的成功返回与失败后续分支](design-execution.md#success-and-fallback)。

</details>

<a id="bpsf-f16"></a>
## 原图卡：BP-SF：平均时延更低，却有更差的样本极值怎么办？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F16，GPU版本与GPU_Est版本的小提琴，均值及最大值。](../experimental/assets/hpca-2026-bpsf-F16.png)](../experimental/assets/hpca-2026-bpsf-F16.png)

**F16，物理 p11，arXiv:2507.00254v3，固定样本论文的独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-bpsf.md#bpsf-f16) · [原文](https://arxiv.org/pdf/2507.00254v3#page=11)。

**先看图：** 蓝色估计方案的均值较低，是否意味着尾部也更好？

<details><summary>核对答案与选图建议</summary>

图中GPU BP1000-OSD10均值7.37ms、最大39.76ms；BP-SF GPU_Est均值5.47ms、最大73.74ms。均值方向与最大值方向相反；后者不能视为P99或确定性上限。§VI说明GPU_Est依赖CPU预计算并对后续候选使用CUDA-Q逐个解码，且舍弃初始状态不一致的结果。作者讨论进一步并行的可能性不是图中已测到的加速。与F15对照：F16没有同样的灰色逐事件抖动点，不能从轮廓读出实际样本数。

**数据 → 画法：** 不要只选一个均值柱覆盖尾部退化；并列同单位分布并标明统计量，使用对数轴时保留真实单位和估算标签。 对读 [F4 的成功返回与失败后续分支](design-execution.md#success-and-fallback)。

</details>

<a id="sp2rint-f8"></a>
## 原图卡：学习曲线的横轴是epoch：迁移收益与另一种结构不能混为一谈

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SP2RINT F8：(a)SVHN迁移学习与从头训练；(b)metaline结构在FMNIST上的训练曲线。](../experimental/assets/dac-2026-sp2rint-F8.png)](../experimental/assets/dac-2026-sp2rint-F8.png)

**F8，物理 p11，arXiv:2505.18377v2，固定样本论文独立实验轨，精确长版。** [署名与 CC BY 4.0](../experimental/credits-dac-2026-sp2rint.md#sp2rint-f8) · [原文](https://arxiv.org/pdf/2505.18377v2#page=11)。

**先看图：** 两面板都画epoch，能把右图当作左图迁移学习的第三条结果吗？

<details><summary>核对答案与选图建议</summary>

§IV F：左图metasurface调meta-atom宽度，对SVHN比较从FMNIST迁移与从头训练的test accuracy；右图metaline调高度，纵轴是FMNIST测试准确率，只展示另一结构训练过程，内嵌结构示意并非另一条数据序列。两横轴是训练epoch，不是秒；没有多次运行误差区间，不能用曲线长度或视觉波动定量比较训练墙钟速度或统计显著性。

**数据 → 画法：** 同任务下比较学习策略用共同准确率及epoch轴；跨数据集/结构分面、注明不同任务与范围，需要证明训练加速时另画达到同一目标的墙钟时间。 回到[局部探测F2的原文读图指南](../catalog/README.md#reading-guide-dac-2026-sp2rint)，再看 [F11规模扫描](experimental-cost-continued.md#sp2rint-f11) 和 [F12逐层误差](experimental-sensitivity-reliability.md#sp2rint-f12)。

</details>

<a id="sage-f1"></a>
## 原图卡：SAGe：计算加速后暴露的准备瓶颈

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SAGe F1：三个流水执行配置，准备与分析速率、潜在收益和准备瓶颈。](../experimental/assets/hpca-2026-sage-F1.png)](../experimental/assets/hpca-2026-sage-F1.png)

**F1，物理 p2，arXiv:2504.03732v4，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-sage.md#sage-f1) · [原文](https://arxiv.org/pdf/2504.03732v4#page=2)。

**先看图：** 三个配置中为什么分析从446提高到69200 KRead/s，却不能据此推断端到端快155倍？

<details><summary>核对答案与选图建议</summary>

§1明确使用真实读段集合的读段映射任务，Baseline使用软件分析与软件解压，Acc. Analysis仅替换分析为硬件加速，第三行使用理想数据准备。图例中的2563、446、69200 KRead/s分属阶段，理想准备>69200；流水能够重叠但当准备吞吐低于分析时会形成空闲。横轴无刻度，形状和收益箭头表达相对机制，不能读出实际秒数或精确端到端加速比。§3.1及F4以测量与理想基线继续量化。

**数据 → 画法：** 当一个优化改变流水瓶颈，使用共享时间方向与相同阶段配色，将阶段速率放在图例，并用理想配置说明潜力；若需精确时长，另给带刻度实测图。 对读 [SAGe 编码与硬件边界](design-data-paths.md#sage-encoding-before-hardware)。

</details>

<a id="asterinas-f7"></a>
## 原图卡：Asterinas：实测代码量历史与拟合外推

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Asterinas F7：OSTD TCB与非TCB代码量增长，实线点与虚线预测延伸到2027。](../experimental/assets/atc2025-asterinas-F7.png)](../experimental/assets/atc2025-asterinas-F7.png)

**F7，物理 p12，arXiv:2506.03876v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-atc2025-asterinas.md#asterinas-f7) · [原文](https://arxiv.org/pdf/2506.03876v1#page=12)。

**先看图：** 2027年的绿线是否代表已经测得的代码量？

<details><summary>核对答案与选图建议</summary>

可见实线带点为截至约2025年初的历史样本，之后浅色虚线延伸到2027年。§6.2.2说明曲线拟合用于预期趋势，并没有2027的实测记录；纵轴KLoC为代码量，不是性能或漏洞概率。§6.2.1中表9以Linked Code Size度量运行时TCB，不能从F7两个代码库曲线的比例直接重算表9的14.0%。

**数据 → 画法：** 用标记加实线表示历史记录，虚线区别模型外推；若展示预测，另说明拟合与置信边界（若原文未报告则不擅自补造）。 另见 [正式版的架构图导读](../catalog/README.md#reading-guide-atc2025-asterinas)，其物理页与预印本不同。

</details>

<a id="revelator-f10"></a>
## 原图卡：Revelator F10 · 推测结果到达与PTW解出：有符号时差CDF与条件直方图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![相对PTW解出时刻的CDF，及已入L2数据停留时长直方图](../experimental/assets/isca-2026-revelator-F10.png)](../experimental/assets/isca-2026-revelator-F10.png)

**F10，物理 p9，arXiv:2508.02007v2（2026-06-25，同非实验图），固定样本，实验轨。** [署名与 CC0 1.0](../experimental/credits-isca-2026-revelator.md#revelator-f10) · [原文](https://arxiv.org/pdf/2508.02007v2#page=9)。

**先看图：** 两个面板的样本集合一样吗？左面板零时差如何解释？27ns是所有请求的平均时延吗？

<details><summary>核对答案与选图建议</summary>

§5.1：左面板定义Δt=推测数据到达−PTW解出（ns），负值为推测数据先到、正值为PTW先解出；正文称67%的错误推测请求可在进入L2前取消。右图考察先进入L2的错误推测缓存行，标示平均27ns、中位15ns的短暂存留时间，不是所有内存访问延迟。右轴写 Fraction of Misspeculated Fetches，正文限定为已进入L2的样本；未明确直方分箱和对全部错误推测请求还是条件子集归一，不能把两面板的百分比相乘作为攻击成功率。该图是时间窗口的证据，不证明完全不存在安全风险。

**数据 → 画法：** CDF适合呈现有符号时差及先后顺序阈值，另用直方图描绘条件子集的时间窗口；严格声明样本、分母与零点含义。 同版机制图：[F1推测转换时序与F4/F5/F6机制](../gallery/papers/isca-2026-revelator.md)。

</details>

<a id="q-pilot-f10"></a>
## 原图卡：Q-Pilot F10｜编译后执行时间轴

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三个电路的移动、双量子比特门与单量子比特门执行时间轴](../experimental/assets/dac-2024-qpilot-F10.png)](../experimental/assets/dac-2024-qpilot-F10.png)

**F10，物理 p6，arXiv:2311.16190v3 作者托管扩展稿，固定样本，论文实验轨（十页扩展稿）。** [署名与 CC BY 4.0](../experimental/credits-dac-2024-qpilot.md#q-pilot-f10) · [原文](https://scopex-asu.github.io/files/publications/Quant_DAC2024_Gu.pdf#page=6)。

**先看图：** 0.0175秒是编译器运行时间还是编译出的量子程序估计运行时间？

<details><summary>核对答案与选图建议</summary>

正文物理p5–6：图给编译后程序的执行timeline，行标签 BV-70、QSIM-10、QAOA-40，横轴秒；颜色分别标移动、2Q、1Q门。作者使用现实运动参数估计执行过程，移动占主要部分；不是编译器的墙钟运行时间，也不是三条同负载的真机计时。图无每阶段误差或真实设备计时证据。

**数据 → 画法：** 若强调总耗时来源，用共同时间轴堆叠事件段，图区分估计执行时间与实际编译耗时；细段应有可辨图例。 对读 [Q-Pilot 的阵列连接、编译流程和移动调度示意](../gallery/papers/dac-2024-qpilot.md#图号导航)。

</details>

<a id="parallel-gpu-f1"></a>
## 原图卡：Parallel GPU：模拟耗时的数量级跨度

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F1 不同 workload 的单线程宿主运行秒数，对数纵轴。](../experimental/assets/arxiv-2025-parallel-gpu-F1.png)](../experimental/assets/arxiv-2025-parallel-gpu-F1.png)

**F1，物理 p1，arXiv:2502.14691v1，样本外 GPU 模拟器并行化实验轨。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2025-parallel-gpu.md#parallel-gpu-f1) · [原文](https://arxiv.org/pdf/2502.14691v1#page=1)。

**先看图：** 柱高到底表示目标程序执行时间还是模拟器在真实宿主消耗的时间？

<details><summary>核对答案与选图建议</summary>

§1：每个 workload 的单线程 Accel-Sim 执行时间（秒），并非目标 GPU 的运行秒数。lud 的标签为1200秒，nn为19秒；lavaMD 跨过五天。图内具体数值帮助发现目标模型不同负载的模拟成本跨度。不能把同一工作负载的柱高解释为目标硬件性能。

**数据 → 画法：** 耗时跨度大时用对数柱图配精确数值，明确宿主计时与目标时钟，两者不要混用。 对读同版[目标GPU整体F2](../gallery/papers/arxiv-2025-parallel-gpu.md#f2)与[SM组织F3](../gallery/papers/arxiv-2025-parallel-gpu.md#f3)（原图、署名及物理页）。

</details>

<a id="hydra-f11"></a>
## 原图卡：HyDRA：动态访问需求与实际完成数

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F11 Config-1/mix4下两个frame，每0.1ms epoch实际访问数与需求数、frame完成线。](../experimental/assets/arxiv-2026-hydra-F11.png)](../experimental/assets/arxiv-2026-hydra-F11.png)

**F11，物理 p12，arXiv:2605.08908v1，样本外异构系统共享缓存研究实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-hydra.md#hydra-f11) · [原文](https://arxiv.org/pdf/2605.08908v1#page=12)。

**先看图：** 蓝线低于粉线是否意味着该frame最终一定错过deadline？

<details><summary>核对答案与选图建议</summary>

§VI-C4：横轴为epoch编号、每epoch 0.1ms；纵轴是每个epoch完成／所需的访问次数，不是纳秒、IPC或累计访问数。粉线由剩余进度及deadline条件动态计算，随着时间变化；蓝线波动并不意味着每一epoch独立有硬性deadline。图中的frame完成虚线定义任务边界；10 IPS对应100ms的输入节奏，判断frame是否按期需依据完成界线及deadline。

**数据 → 画法：** 动态控制系统的目标线与实际轨迹应同量纲、同时间分辨率，标记任务边界，避免把局部短缺等同整体失败。 对读同版本[硬件架构F1](../gallery/papers/arxiv-2026-hydra.md#f1)与[进度和重用旁路控制器F7](../gallery/papers/arxiv-2026-hydra.md#f7)。

</details>

<a id="hydra-f14"></a>
## 原图卡：HyDRA：共享缓存占用的随时间迁移

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F14 Config-1/mix3的核心与加速器缓存行占用轨迹、IPC速度比与frame完成线。](../experimental/assets/arxiv-2026-hydra-F14.png)](../experimental/assets/arxiv-2026-hydra-F14.png)

**F14，物理 p14，arXiv:2605.08908v1，样本外异构系统共享缓存研究实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-hydra.md#hydra-f14) · [原文](https://arxiv.org/pdf/2605.08908v1#page=14)。

**先看图：** 最大占用行数的标记是否意味着两类用户同时达到了最大值？

<details><summary>核对答案与选图建议</summary>

§VI-C7：每epoch 0.1ms，8MB LLC含131072条64B cache line；-C为核心合计，-A为加速器。四种策略分别画两条轨迹；标记为两frame中达到的最大占用量，发生时间可能不同，不能把两个最大值直接相加。蓝色淡线读右轴IPC speedup，相对FIFO-NB；线条起伏非cache line数。图使用mix3，而F11使用mix4，不能将两个trace按横轴直接同步逐点相除。

**数据 → 画法：** 共享资源分配轨迹按实体与策略编码，标清容量上限、左右轴及统计窗口；比较同时刻占用，不相加独立峰值。 对读同版本[硬件架构F1](../gallery/papers/arxiv-2026-hydra.md#f1)与[进度和重用旁路控制器F7](../gallery/papers/arxiv-2026-hydra.md#f7)。

</details>

<a id="serverlessllm-f8"></a>
## 原图卡：ServerlessLLM：负载扫描的时延CDF及超时分母

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F8 OPT-6.7B在GSM8K/ShareGPT与0.2/0.8/1.4 RPS下的六个CDF。](../experimental/assets/arxiv-2024-serverlessllm-F8.png)](../experimental/assets/arxiv-2024-serverlessllm-F8.png)

**F8，物理 p11，arXiv:2401.14351v2，样本外LLM serverless推理系统实验轨。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2024-serverlessllm.md#serverlessllm-f8) · [原文](https://arxiv.org/pdf/2401.14351v2#page=11)。

**先看图：** 同一横坐标像素对应的延迟是否一致？曲线上0.99是否代表全部请求中99%成功？

<details><summary>核对答案与选图建议</summary>

§7.1定义主要指标为model startup latency，有migration/preemption时加pause latency；不是完整请求完成时长、TTFT或逐token耗时。§7.3比较随机Serverless、共享加载估计但抢占的Shepherd*、支持迁移的ServerlessLLM。各面板横轴范围不同，尾部inset也有独立刻度；最高负载ShareGPT 1.4 RPS出现超时，原文未明确CDF是否计入全部超时请求，不能当提交请求的成功比例。

**数据 → 画法：** CDF小倍图用于比较分布与尾部；同阈值/分位数读数先确认单位、刻度、样本纳入规则和超时处理。 对读同版[checkpoint加载F2](../gallery/papers/arxiv-2024-serverlessllm.md#f2)、[迁移F4](../gallery/papers/arxiv-2024-serverlessllm.md#f4)及[调度器F5](../gallery/papers/arxiv-2024-serverlessllm.md#f5)（已收录原图，附署名许可）。

</details>

<a id="serverlessllm-f9"></a>
## 原图卡：ServerlessLLM：模型尺寸与数据集双因素下的CDF

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F9 OPT-13B/30B分别在GSM8K及ShareGPT下的四个CDF。](../experimental/assets/arxiv-2024-serverlessllm-F9.png)](../experimental/assets/arxiv-2024-serverlessllm-F9.png)

**F9，物理 p12，arXiv:2401.14351v2，样本外LLM serverless推理系统实验轨。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2024-serverlessllm.md#serverlessllm-f9) · [原文](https://arxiv.org/pdf/2401.14351v2#page=12)。

**先看图：** 为何同样的调度方案在OPT-30B的ShareGPT场景可能无法像OPT-13B那样低延迟？

<details><summary>核对答案与选图建议</summary>

§7.3：OPT-30B的checkpoint约66GB，该测试中主存仅能保留两个模型，减弱本地性调度收益。面板分别是两种模型×两种数据集，横轴范围和inset各异；正文称最大场景下ServerlessLLM相对随机和Shepherd*的P99分别低35%和45%。不能把CDF曲线最高点或单个像素比作整体吞吐；§7.1的延迟为启动及迁移/抢占停顿。

**数据 → 画法：** 比较双因素分布用小倍图和显式相同/不同轴；若尾部压缩，配独立inset且说明内容。 对读同版[checkpoint加载F2](../gallery/papers/arxiv-2024-serverlessllm.md#f2)、[迁移F4](../gallery/papers/arxiv-2024-serverlessllm.md#f4)及[调度器F5](../gallery/papers/arxiv-2024-serverlessllm.md#f5)（已收录原图，附署名许可）。

</details>

<a id="acalsim-f7"></a>
## 原图卡：ACALSim：DGXSim宿主CPU利用率与完成时间

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F7 不同线程管理器、线程数下的CPU利用率时间序列和各次执行完成点。](../experimental/assets/arxiv-2026-acalsim-F7.png)](../experimental/assets/arxiv-2026-acalsim-F7.png)

**F7，物理 p17，arXiv:2605.22936v1，样本外并行系统仿真框架实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-acalsim.md#acalsim-f7) · [原文](https://arxiv.org/pdf/2605.22936v1#page=17)。

**先看图：** 超过100%的CPU utilization说明目标GPU超负荷了吗？右轴实线能否当成同一次运行的时间变化？

<details><summary>核对答案与选图建议</summary>

§5：DGXSim系统级8GPU配置、1066个SimBase，简化内存，F7为弱扩展实验，问题规模随计算资源变化。散点轨迹读左轴宿主CPU利用率（多核累计百分比可超过100%），而连线上的完成时间圆点须用横轴宿主wall-clock秒与右轴线程数量来读；连线连接不同运行的结束点，不是瞬时线程变化。不同thread manager下利用率与最终耗时不必同步。

**数据 → 画法：** 把资源利用时间序列和不同配置的完成时间放同图时，为两类标记分别定义轴；优先分面避免读者误把连接线当运行轨迹。 对读同版[框架组件F1](../gallery/papers/arxiv-2026-acalsim.md#f1)、[两阶段仿真F2](../gallery/papers/arxiv-2026-acalsim.md#f2)和[系统/设备级模型F6](../gallery/papers/arxiv-2026-acalsim.md#f6)（完整原图，附许可与物理页）。

</details>

<a id="acalsim-f8"></a>
## 原图卡：ACALSim：GPUSim强扩展下资源利用率瓶颈

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F8 GPUSim详细内存建模，1–8线程多策略的CPU利用率与完成时间。](../experimental/assets/arxiv-2026-acalsim-F8.png)](../experimental/assets/arxiv-2026-acalsim-F8.png)

**F8，物理 p18，arXiv:2605.22936v1，样本外并行系统仿真框架实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-acalsim.md#acalsim-f8) · [原文](https://arxiv.org/pdf/2605.22936v1#page=18)。

**先看图：** 和F7对照，为什么F8增加线程后CPU利用率仍可能不足250%？两图速度比可直接比较吗？

<details><summary>核对答案与选图建议</summary>

§5：GPUSim使用159个SimBase建模单GPU细粒度内存系统，F8是固定问题的强扩展；F7则是弱扩展且不同系统级模型。详细内存模拟产生更高频事件与包操作，正文指出即使平均约30+个simulator就绪，宿主CPU利用率仍低于250%，缓存与内存争用会抵消并行收益。图的右轴表示线程数，而非目标核数。

**数据 → 画法：** 比较扩展趋势需区分强/弱扩展与目标模型；报告资源利用与实际完成时间，并对可能的资源瓶颈另做验证。 对读同版[框架组件F1](../gallery/papers/arxiv-2026-acalsim.md#f1)、[两阶段仿真F2](../gallery/papers/arxiv-2026-acalsim.md#f2)和[系统/设备级模型F6](../gallery/papers/arxiv-2026-acalsim.md#f6)（完整原图，附许可与物理页）。

</details>

<a id="acalsim-f9"></a>
## 原图卡：ACALSim：每个模拟迭代的可并行任务数范围

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F9 GPUSim parallelism degree随模拟进程变化，红色Chunk Max、绿色Chunk Min。](../experimental/assets/arxiv-2026-acalsim-F9.png)](../experimental/assets/arxiv-2026-acalsim-F9.png)

**F9，物理 p18，arXiv:2605.22936v1，样本外并行系统仿真框架实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-acalsim.md#acalsim-f9) · [原文](https://arxiv.org/pdf/2605.22936v1#page=18)。

**先看图：** 红线和绿线是两种thread manager的实验结果，还是同一分块内的极值？

<details><summary>核对答案与选图建议</summary>

§5：GPUSim共159个simulator，图中每个节点代表520个模拟周期（横轴标Simulated Cycle），红/绿为chunk max/min并行度。不可将某个图中x读数未经单位确认直接当宿主秒数，也不可用极值范围当误差棒或计算精确平均。该图显示可用并行度并随迭代变化，但可并行任务数不等于实际同时运行的宿主线程数。

**数据 → 画法：** 时间分块的min/max可表示并行潜力上下界；注明确分块宽度和被计数对象，与CPU实际利用率分开。 对读同版[框架组件F1](../gallery/papers/arxiv-2026-acalsim.md#f1)、[两阶段仿真F2](../gallery/papers/arxiv-2026-acalsim.md#f2)和[系统/设备级模型F6](../gallery/papers/arxiv-2026-acalsim.md#f6)（完整原图，附许可与物理页）。

</details>

<a id="mqns-f11"></a>
## 原图卡：MQNS · 10 qubits 容量的宿主时间扩展曲线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![10 qubits 信道容量，16至512节点的仿真墙钟执行秒数对比](../experimental/assets/arxiv-2025-mqns-F11.png)](../experimental/assets/arxiv-2025-mqns-F11.png)

**F11，物理 p13，arXiv:2512.22937v1，样本外量子网络仿真器研究。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-mqns.md#mqns-f11) · [原文](https://arxiv.org/pdf/2512.22937v1#page=13)。

**先看图：** 横轴增加节点和边，纵轴增加的是量子网络完成纠缠的时间，还是仿真程序执行的时间？

<details><summary>核对答案与选图建议</summary>

附录 Use Case 4：纵轴是宿主墙钟秒数，目标模拟时间固定3秒；随机网络平均节点度约2.5，横轴节点与边数一起增加，端到端请求数量也按网络大小增长。每场景5次，两个容器各绑定一颗独占 EPYC 7H12 2.6 GHz 核。图中10 qubits 容量下 MQNS 用时随规模较慢上升；SeQUeNCe 的物理粒度可更细，作者明确不作普遍优越性主张。图中可见误差棒，所用统计区间未在此段指明，不擅自命名。

**数据 → 画法：** 规模曲线应同时标节点、边数与请求规模；纵轴明确是宿主秒数，另行报告固定的目标模拟时长。 对读同源 [F1 目标协议时序](../gallery/papers/arxiv-2025-mqns.md#f1) 与 [F3 仿真软件模块](../gallery/papers/arxiv-2025-mqns.md#f3)。

</details>

<a id="mqns-f12"></a>
## 原图卡：MQNS · 50 qubits 容量的带截断仿真时间曲线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![50 qubits 信道容量的宿主执行秒数，包含超过三小时截断阈值的估算](../experimental/assets/arxiv-2025-mqns-F12.png)](../experimental/assets/arxiv-2025-mqns-F12.png)

**F12，物理 p13，arXiv:2512.22937v1，样本外量子网络仿真器研究。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-mqns.md#mqns-f12) · [原文](https://arxiv.org/pdf/2512.22937v1#page=13)。

**先看图：** 曲线点超过10,800秒，是否表示每次都实际运行完了这么久？

<details><summary>核对答案与选图建议</summary>

附录 Use Case 4：同样模拟3秒目标时长，每场景5次；SeQUeNCe 中仍未完成且墙钟到10,800秒（3小时）的运行被终止，以截止时模拟时间进度外推完整3秒所需的执行秒数。图中虚线处于约10,800秒，曲线超过该线的结果不能都当作完整跑完的实测时间，也不能按图面推断每组有几次被截断。目标模型精细度不同，比较的是该设定下的宿主代价。

**数据 → 画法：** 对有时间上限的对照实验标出 cutoff；区分完成值和外推值，并在图注解释外推规则。 对读同源 [F1 目标协议时序](../gallery/papers/arxiv-2025-mqns.md#f1) 与 [F3 仿真软件模块](../gallery/papers/arxiv-2025-mqns.md#f3)。

</details>

<a id="mqns-f13"></a>
## 原图卡：MQNS · 100 qubits 容量的仿真时间量级变化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![100 qubits 信道容量的宿主执行时间，SeQUeNCe 与 MQNS 的规模曲线](../experimental/assets/arxiv-2025-mqns-F13.png)](../experimental/assets/arxiv-2025-mqns-F13.png)

**F13，物理 p13，arXiv:2512.22937v1，样本外量子网络仿真器研究。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-mqns.md#mqns-f13) · [原文](https://arxiv.org/pdf/2512.22937v1#page=13)。

**先看图：** F11、F12、F13 的橙色曲线形状类似，为何不能直接比较其图上高度？

<details><summary>核对答案与选图建议</summary>

三图固定不同信道存储容量10、50、100 qubits，横轴仍是16–512节点和20–640边，目标模拟时长3秒、5次/场景及单核宿主条件不变；纵轴最高标注刻度为6,000、50,000、120,000秒，量级不同。SeQUeNCe 超3小时的未完成运行按目标时间进度外推，不能把F13高值全当实测，也不能用相对图高推导跨容量倍数。结果展示避免逐光子模拟的条件性扩展优势，不等于相同物理精度或真实网络容量扩展性能。

**数据 → 画法：** 跨容量小多图统一纵轴或显著标出不同尺度；用独立标识区分实际完成与外推，保留目标与宿主时间的区分。 对读同源 [F1 目标协议时序](../gallery/papers/arxiv-2025-mqns.md#f1) 与 [F3 仿真软件模块](../gallery/papers/arxiv-2025-mqns.md#f3)。

</details>

<a id="dama-f4"></a>
## 原图卡：DAMA F4：三类仲裁器在关闭预取下的逐请求/平均延迟与上界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六面板：两workload、三仲裁器、逐请求和平均延迟、三个参考线，纵轴log](../experimental/assets/ecrts-2025-dama-F4.png)](../experimental/assets/ecrts-2025-dama-F4.png)

**F4，物理 p16，ECRTS 2025, LIPIcs 335, article 9, pp. 9:1–9:24, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2025-dama.md#dama-f4) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf#page=16)。

**先看图：** 浅蓝轨迹、蓝色平均、绿色累计界/K分别在说什么？为什么DAMA允许经过红色RR界但仍满足论文目标？

<details><summary>核对答案与选图建议</summary>

§5.1/F4：gem5模拟，PF关闭，foreground localization/ tracking分别在上、下两行；各行请求数量不同（横轴是请求序号×10³，不是 elapsed cycles）；纵轴log cycles且指F1定义的处理延迟β，不是端到端请求完成时间。绿色是累计处理延迟界除以K，蓝虚线是平均处理延迟；默认∆=B=8,S=16,P=1，RR逐请求界8、DAMA在该in-order条件的逐请求界24；DAMA可有高于RR界的瞬时值但平均仍低于绿色界。随着K增大，S/K趋0。

**数据 → 画法：** 对请求序列同时画瞬时值、均值和不同语义参考线；必须区分按序号变化的平均与整个实验的累计总值，并统一面板尺度，保留log轴。

</details>

<a id="dama-f5"></a>
## 原图卡：DAMA F5：预取启用后逐请求界被突破但累计界仍成立的例子

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两面板：tracking/localization在DAMA PF On的逐请求延迟与平均/累计界](../experimental/assets/ecrts-2025-dama-F5.png)](../experimental/assets/ecrts-2025-dama-F5.png)

**F5，物理 p16，ECRTS 2025, LIPIcs 335, article 9, pp. 9:1–9:24, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2025-dama.md#dama-f5) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf#page=16)。

**先看图：** 为何tracking出现超过F4紫色逐请求界的峰值但蓝色均值仍不越绿色累计界？能否因此说所有请求都有24cycle guarantee？

<details><summary>核对答案与选图建议</summary>

§5.1/F5：PF在所有核启用；左tracking、右localization，与F4行次序相反。预取side buffer命中允许后来的demand先完成，当前最老请求尚服务时Ci增加∆，可能延长HPA。于是F4的24-cycle个体界不再适用；该实验中累计β/K的界仍满足，不是所有个体请求都受到相同上界。横轴请求序号长度也不同，不能逐点减去F4。理论依赖论文假设与证明，图只验证该实验配置。

**数据 → 画法：** 当模型允许例外时并列同一指标的条件对比，保留超界点而非裁掉；明确哪条界仍受保证、哪条是被改变的基线条件。

</details>

<a id="cacheflow-f10"></a>
## 原图卡：CacheFlow F10：较大任务集上的平均分析耗时

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![20/30/40/50 tasks，与13种方法的平均宿主wall-clock秒数](../experimental/assets/ecrts-2026-cacheflow-F10.png)](../experimental/assets/ecrts-2026-cacheflow-F10.png)

**F10，物理 p19，ECRTS 2026, LIPIcs 375, article 13, pp. 13:1–13:22, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2026-cacheflow.md#cacheflow-f10) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=19)。

**先看图：** 纵轴的秒数是目标任务运行时还是分析器计算时长？横轴25、35、45是否也测试过？

<details><summary>核对答案与选图建议</summary>

§6.4/F10：caption给出|Γ|=20/30/40/50，图中的中间ticks只是坐标刻度，数据由raw CSV按任务集大小分组并对每个分析方法求均值，单位秒；不是目标任务实际CRPD，也不是§6.1提到的median。灰色COMBINED-UNION-MULTISET从约1s升到约15s，periodic/capped流方法几秒级，不能笼统称所有方法均不随规模增长。正文认为两种multiset都运行并排序导致高成本；图支持本样本范围的现象，非一般渐近复杂度证明。

**数据 → 画法：** 有效性图之外另画分析器wall time随规模的变化，点标真实测量规模、时间边界与聚合统计；若几条低耗时曲线被大值挤压，可增局部放大，但保留全量尺度。

</details>

<a id="cxl-nic-f3"></a>
## 原图卡：CXL-NIC F3：PCIe贡献与单往返延迟的测量边界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左右叠柱：包长扫描与固定64B包吞吐扫描，绝对微秒](../experimental/assets/micro-2025-cxlnic-F3.png)](../experimental/assets/micro-2025-cxlnic-F3.png)

**F3，物理 p4，MICRO 2025, pp. 1809–1823, exact author-hosted ACM conference-formatted PDF (15 pages); not claimed byte-identical to publisher download，固定100篇样本；作者托管会议排版稿，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-micro-2025-cxlnic.md#cxl-nic-f3) · [原文](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf#page=4)。

**先看图：** 左图绿段标Total，应该把蓝色PCIe和绿段相加后再除以绿段吗？两图横轴分别改变什么？

<details><summary>核对答案与选图建议</summary>

§3.1/F2/F3：NIC及CPU没有同步时钟，作者以DPDK ping–pong，在NIC侧记录T0/T3、host侧记录T1/T2。总测量窗口T3−T0，PCIe贡献比例为1−(T2−T1)/(T3−T0)。图蓝段为PCIe部分，绿段虽标Total，整根堆叠柱高度才是总延迟，不能把绿段自身当分母。左图64B至1500B，PCIe占比52%降至45%；右图固定64B，吞吐1至64Gbps，57%降至52%，批处理降低每包操作频率。绝对延迟和占比可反向变化；不能将图视为纯单向链路传播时间或物理层单独测量。

**数据 → 画法：** 分解总时长的堆叠柱应把残余段明确命名为非PCIe部分，并在图注定义总窗口；同一参考窗口内计算占比，分别画包长与吞吐两个自变量。

</details>

<a id="cxl-nic-f4"></a>
## 原图卡：CXL-NIC F4：数据搬运与同步操作的微基准

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左5种读写路径随包长变化的折线，右3种同步的PCIe/CXL成对柱](../experimental/assets/micro-2025-cxlnic-F4.png)](../experimental/assets/micro-2025-cxlnic-F4.png)

**F4，物理 p5，MICRO 2025, pp. 1809–1823, exact author-hosted ACM conference-formatted PDF (15 pages); not claimed byte-identical to publisher download，固定100篇样本；作者托管会议排版稿，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-micro-2025-cxlnic.md#cxl-nic-f4) · [原文](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf#page=5)。

**先看图：** 左图是包级ping–pong还是单操作延迟？哪一条DMA基线是同一Agilex-7平台，右图三对柱能否直接相加为完整包处理延迟？

<details><summary>核对答案与选图建议</summary>

§3.2/F4：每项100k以上连续迭代的中位数。DOCA-DMA读写来自BlueField-3，CXL NC-read/write来自Agilex-7，黄色DMA-rd是Agilex-7平台DMA读，用于同硬件参考。DOCA-DMA包含descriptor准备、doorbell、数据实际传送并非F3 DPDK优化后的往返；64B时作者报CXL写/读较DOCA-DMA低69%/81%，同Agilex DMA读低68%；右图descriptor读、completion、H2D信令分别低85%、82%、29%。作者强调硬件内部不可见，未精确分离根因。H2D signaling对比PCIe MMIO写 vs CXL NIC轮询共享host位置，不一定同一条真实物理请求方向。

**数据 → 画法：** 单操作微基准和端到端同轨对读时注明平台、时间窗口、统计量及读写方向；并列分项柱不是保证串行可相加的时间分解。

</details>

<a id="cxl-nic-f7"></a>
## 原图卡：CXL-NIC F7：设备内存访问延迟与越轴数值

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![MMIO读写与CXL.mem读写按包长分组，8µs以上显示精确标注](../experimental/assets/micro-2025-cxlnic-F7.png)](../experimental/assets/micro-2025-cxlnic-F7.png)

**F7，物理 p7，MICRO 2025, pp. 1809–1823, exact author-hosted ACM conference-formatted PDF (15 pages); not claimed byte-identical to publisher download，固定100篇样本；作者托管会议排版稿，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-micro-2025-cxlnic.md#cxl-nic-f7) · [原文](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf#page=7)。

**先看图：** 8µs柱顶的18.0、26.9是不是错误数据？对比的硬件平台与F4是否相同？

<details><summary>核对答案与选图建议</summary>

§5.1/F7：同Agilex-7切换PCIe设备（可预取MMIO）与CXL Type-2设备（CXL.mem），测H2D设备内存ld/st。对比F4 D2H访问host内存，两者路径不同；正文平均CXL.mem ld/st延迟分别低5.6×/4.5×。图纵轴上限8µs，MMIO-Rd 512/1024/1500B标8.8/18.0/26.9，MMIO-Wr 1024/1500B标8.5/13.3，不能把截顶高度当8µs数值或用柱高估比例。作者将优势归因于CXL.mem支持CPU ld/st及避免MMIO严格排序约束；不是PCIe与CXL所有场景的通用延迟比。

**数据 → 画法：** 跨量级成对柱可用清楚数值标注或对数轴/局部放大；截顶后必须保留全部越轴数字、单位与实验路径。

</details>
