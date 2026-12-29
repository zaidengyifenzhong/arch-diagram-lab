# 系统边界、协议与资源表示（第五册）

[架构与机制图总览](design-figures.md) · [第四册](design-systems-continued-3.md)

从真实论文图示学习结构、机制、软件表示及其与实验的证据边界。

<a id="case-truefloat-ode"></a>
## 239. TrueFloat-ODE：函数调用图与定制精度的边界

F3的调用关系为函数级位宽设置提供依据；F1合成流程仅链接；F2精度输出及F4综合结果再回答是否值得改变格式。

### F3：ODE求解器的函数调用图与精度定制边界

[![solve→RKF45Step、interpolateResult、内部memcpy及子步骤、computeF和数学函数](../gallery/assets/parma-ditam-2025-truefloat-ode-F3-15ce88aff4e4cec0.png)](../gallery/papers/parma-ditam-2025-truefloat-ode.md#f3)

*样本外原图 · TrueFloat-ODE · 物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2025-truefloat-ode.md#f3) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.2/OASIcs.PARMA-DITAM.2025.2.pdf#page=8)*

**先看图：** 一条调用边表示一次调用还是一条硬件数据通路？哪些子函数存在精度变换，能从框数直接推导DSP数吗？

<details><summary>核对答案与画法</summary>

§3.3/4.1/F3：solve反复调用interpolateResult及RKF45Step，后者循环调用RKF45subStep再多次computeF；内置数学函数形成依赖边。边表示调用关系，不含次数/周期/硬件实例。Bambu可从根函数传播格式并为子函数单独设定，Table1配置3降低interpolateResult精度、4再改RKF45subStep；跨格式调用会插入转换，F4显示资源降低不保证延迟降低。实际运算次数也随自适应步长及精度改变。图为n-body代理，不是完整目标MFA/MA加速器物理拓扑。

**选图建议：** 用调用图和配置表共同表达定制范围，另标动态次数及跨格式接口；若需要论证硬件面积或时间，再配真实综合图及单位。

</details>

<a id="case-hipart"></a>
## 240. HiPART：任务映射与跨迭代事件同步

F5任务依赖到线程队列，F9应用时序把CPU/GPU事件关系具体化。F7观察故障结果；F10给出同步实现的分布。

### F5：任务依赖、分配与派发双阶段图

[![任务依赖图由Allocation映射至AQ队列；Dispatching连接Th_i与Multicore platform](../gallery/assets/parma-ditam-2025-hipart-F5-6f41575a0c92294a.png)](../gallery/papers/parma-ditam-2025-hipart.md#f5)

*样本外原图 · HiPART · 物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2025-hipart.md#f5) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.6/OASIcs.PARMA-DITAM.2025.6.pdf#page=8)*

**先看图：** 左侧多个任务节点与右侧队列中的圆点能逐个对应吗？Allocation和Dispatching是否都是选择线程？

<details><summary>核对答案与画法</summary>

§4.3/F5：左侧为任务依赖示意，Allocation将任务分配到线程就绪队列AQ0、AQ1…AQn；Dispatching选择队列中的任务交给相应线程Th0、Th1…Thn，底层为多核平台。图没有给出节点/圆点一一身份，也没有队列容量、线程与物理核绑定、任务耗时和上界。正文提出按就绪任务数和执行时间等信息选择启发式，评估是此前工作；调度可行性分析及多GPU扩展是后续计划。

**选图建议：** 调度器示意先画任务图、每线程队列和执行资源边界，再用不同箭头标分配与派发；真正的时序成本用另一张实验或实例时间图。

</details>

### F9：AO跨迭代事件、等待与计算示意时序图

[![Camera、Pipeline1、Pipeline2、Timer泳道中的Wait、Signal、Compute、Timer及通知虚线](../gallery/assets/parma-ditam-2025-hipart-F9-65808a9b3e0ea051.png)](../gallery/papers/parma-ditam-2025-hipart.md#f9)

*样本外原图 · HiPART · 物理 p11 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2025-hipart.md#f9) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.6/OASIcs.PARMA-DITAM.2025.6.pdf#page=11)*

**先看图：** 虚线箭头是不是每条都表示数据传输？第二次迭代是否表示所有组件都同时开始？

<details><summary>核对答案与画法</summary>

§4.5/F9：天文自适应光学（AO）控制示例，两阶段分别处理传感器像素和矩阵向量运算。泳道Camera、Pipeline1、Pipeline2、Timer，颜色编码等待、通知、计算、计时；虚线表示通知，竖向初次迭代信号与两个流水阶段和计时器的关系，非物理线宽、数据大小或周期。正文F8（原文）将事件启动约束与数据依赖分开。该图横轴仅Time，不含数值刻度或频率；F10直方图才提供运行观测。

**选图建议：** 时间示意明确每泳道对象、事件虚线与计算颜色、迭代边界；不要以横向长度作延迟或由通知箭头推出数据通路带宽。

</details>
