# Assassyn: A Unified Abstraction for Architectural Simulation and Implementation

[返回图集](../README.md) · Assassyn · ISCA 2025 · 9张非实验图

研究对象：编译器、语言与中间表示 / Assassyn统一硬件抽象与仿真／RTL代码生成工具链

固定100篇样本外补充，不增加该样本完成数。

[F1（物理p2）](#f1)先看为什么改变开发流程，再用 F3（物理p3）看语言、编译与双后端生成工作流；F9（p8）读一个周期内的 stage 执行与寄存器提交，F10（p8）再找事件计数器、寄存器和 FIFO 的 RTL 实现。

固定100篇样本外补充；收录范围与物理页以以下原图卡为准。F9 是生成的 Rust 仿真器，F10 是生成的 SystemVerilog RTL，后者不是运行前者的平台。

读图练习：F9 在 wait_until 为假时为何保留事件？在 F10(b) 中，哪条条件路径会令事件计数减一？对照事件消费条件，不把软件队列和硬件计数器视为同一结构。

版本许可依据：[精确作者仓库版本](https://github.com/were/were.github.io/blob/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf)，16页 PDF 首页明确 CC BY 4.0。源 PDF SHA-256：`25f4c9c011703b3bcb557a231860bedb3d9aa4c930fbe0530c7df598e0a66ee2`；git blob：`8623bdf88f94c8b9584042b4c60eb7fd713d5f9c`。PDF不随库分发。

[实验 F12：面积归一性能](../../docs/experimental-figures.md#assassyn-f12) · [实验 F13：组件面积组成](../../docs/experimental-figures.md#assassyn-f13)解释 F10 中 FIFO 与事件记账结构的估算成本；单独综合组件之和不等于完整芯片面积。

[F4：代码着色、异步调用与跨 stage 引用](#f4) → [F7：编译改写](#f7)。

## 图号导航

[F2](#f2) · [F3](#f3) · [F5](#f5) · [F7](#f7) · [F8](#f8) · [F9](#f9) · [F10](#f10)

## F3

[先看 F2：目标流水线及两种表达](#f2) · [F2/F3 精选对读](../../docs/design-systems.md#assassyn-target-and-tool)

**非实验图 · 工具工作流，不是目标硬件拓扑**

![Assassyn F3，作者稿物理p3：F3 是工具工作流：语言前端经程序 IR 与编译重写，分别生成事件仿真器和 RTL 实现。Sim／Impl 是两个输出方向，不是目标芯片上的两条数据通路；Naturally aligned 是设计目标，仍须正文的对齐验证，不是此示意图自身证明。](../assets/isca-2025-assassyn-F3-4c249b7e781d32ba.png)

[原文物理 p3](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

F3 是工具工作流：语言前端经程序 IR 与编译重写，分别生成事件仿真器和 RTL 实现。Sim／Impl 是两个输出方向，不是目标芯片上的两条数据通路；Naturally aligned 是设计目标，仍须正文的对齐验证，不是此示意图自身证明。

**先自行判断：** 对照 [F2(a.1)](#f2) 与本图，①反向 `ready` 表示数据倒流吗？②`Sim`／`Impl` 是芯片上的两条路径吗？③`Naturally aligned` 是否已证明生成结果按周期一致？哪些能从标签判断，哪些必须另找证据？

<details><summary>展开答案与证据位置</summary>

① `data` 与 `valid/ready` 分别标数据和握手，反向 `ready` 不是数据逆行。② F3 的两路是工具生成的仿真器与 RTL 产物，不是目标芯片路径；两图的箭头也不是宿主耗时刻度。③ 该标签是主张，不能单凭总览证明：先看[同版 §2.1–2.2（物理 p3–4）](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=3)的表达对应，再查[§7 Q5 Alignment（物理 p11）](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=11)：作者报告所测目标设计中 Verilator RTL 与生成的 Rust 仿真器周期数一致；这是所测范围的证据，不是任意设计逐周期行为等价的普遍证明。

</details>

<a id="target-ipc-vs-simulation-rate"></a>
**再判断一次：** 对照 [F15(a) 的 CPU IPC](../../docs/experimental-figures.md#assassyn-f15) 与 [F16 的 Simulated k-cycles/s](../../docs/experimental-figures.md#assassyn-f16)，各是谁的速度？F16 的柱更高，能否说目标芯片更快？F15 的均值接近，是否已证明与 RTL 行为一致？

<details><summary>展开：目标行为、工具速度与对齐证据</summary>

F15(a) 是目标 CPU 每周期完成的指令数；F16 是宿主每秒模拟的千个目标周期，柱更高只说明该条件下工具推进模拟更快。IPC 也不包含芯片时钟频率，不能单凭它断言实物每秒执行更快。F16 的斜线柱是 Verilator 执行 RTL 的速度，不是 RTL 电路的运行频率；实验为单线程、宿主 AMD EPYC-7763，见[同版方法（物理 p9）](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=9)。

[F15 的 Q3（物理 p10）](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=10)比较目标实现；[Q5 Alignment／Performance（物理 p11）](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=11)另报告生成 Rust 仿真器与对应 RTL 仿真的周期数一致，不能用三系统 IPC 均值接近替代这项证据。Q5 还指出短任务的 gem5 初始化开销会被长任务摊薄，因此 F16 的短任务速率不能当作稳态速率或目标核心快慢。

</details>

署名：Jian Weng, Boyang Han, Derui Gao, Ruijie Gao, Wanning Zhang, An Zhong, Ceyu Xu, Jihao Xin, Yangzhixin Luo, Lisa Wu Wills, Marco Canini. Assassyn: A Unified Abstraction for Architectural Simulation and Implementation. ISCA 2025. DOI: https://doi.org/10.1145/3695053.3731004. Source: https://github.com/were/were.github.io/blob/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf. Version: 16-page ISCA 2025 PDF in author repository commit 2b510990e04d5a7ba213af6c21049b303869dd56, blob 8623bdf88f94c8b9584042b4c60eb7fd713d5f9c. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete F3 cropped from the exact author Git PDF and rasterized at 360 dpi; all labels and boundary arrows retained, caption and neighboring F2 excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete F3 cropped from the exact author Git PDF and rasterized at 360 dpi; all labels and boundary arrows retained, caption and neighboring F2 excluded; no redrawing or recoloring. 完整页、图注及裁图已目视核对，未见单图第三方署名或许可例外。

## F8

**非实验图 · 共享写回阶段的硬件通路与编译器仲裁改写**

![Assassyn F8：EX 与 MA 共享 WB，硬件通路、原始调用和仲裁器改写三面板。](../assets/isca-2025-assassyn-F8-2caa9b9c001e7371.png)

§4.2 的编译器仲裁示例：(a) 画 EX、MA 到 WB 的数据通路及阶段寄存器，虚线框标出编译器改写部分；(b) 两个上游都可能调用 write_back，(c) 改为分别写入不同的操作数槽，再由仲裁器选择提交。例中 MA 对应更早的指令，因此优先于 EX。适合用同名阶段和同色 reg-id/result 将硬件资源与编译变换对应；这不是宿主线程调度，也不能由示意图推出吞吐、等待周期或一般性的公平保证。

[原文物理 p7](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [F10：阶段寄存器与 RTL 支持](#f10)

署名：Jian Weng, Boyang Han, Derui Gao, Ruijie Gao, Wanning Zhang, An Zhong, Ceyu Xu, Jihao Xin, Yangzhixin Luo, Lisa Wu Wills, Marco Canini. Assassyn: A Unified Abstraction for Architectural Simulation and Implementation. ISCA 2025. DOI: https://doi.org/10.1145/3695053.3731004. Source: https://github.com/were/were.github.io/blob/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf. Version: 16-page ISCA 2025 PDF in author repository commit 2b510990e04d5a7ba213af6c21049b303869dd56, blob 8623bdf88f94c8b9584042b4c60eb7fd713d5f9c. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 8 cropped from the exact 16-page ISCA 2025 author Git PDF and rasterized at 432 dpi; all three panels, stage registers, compiler-rewritten legend, colored operand pairs and priority annotation retained; caption and surrounding prose excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete Figure 8 cropped from the exact 16-page ISCA 2025 author Git PDF and rasterized at 432 dpi; all three panels, stage registers, compiler-rewritten legend, colored operand pairs and priority annotation retained; caption and surrounding prose excluded; no redrawing or recoloring. PNG SHA-256：`2caa9b9c001e7371932b0e7d00caf96c90d619035126d0b87ff0b38df8ff38ea`。源 PDF SHA-256 与本页精确版本记录一致。

## F9

**非实验图 · 周期精确仿真调度与提交机制图**

![Assassyn 图 9，物理第8页：F9 展示生成的 Rust 周期精确仿真器：先按拓扑顺序执行 stage，再提交寄存器写入。wait_until 为假时事件不出队；待写值到后半周期才生效。这是调度与提交机制，不是测量时间线。](../assets/isca-2025-assassyn-F9-23bf8e60dca171d9.png)

[原文物理页 8](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=8) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

F9 展示生成的 Rust 周期精确仿真器：先按拓扑顺序执行 stage，再提交寄存器写入。wait_until 为假时事件不出队；待写值到后半周期才生效。这是调度与提交机制，不是测量时间线。

署名：Jian Weng, Boyang Han, Derui Gao, Ruijie Gao, Wanning Zhang, An Zhong, Ceyu Xu, Jihao Xin, Yangzhixin Luo, Lisa Wu Wills, Marco Canini. Assassyn: A Unified Abstraction for Architectural Simulation and Implementation. ISCA 2025. DOI: https://doi.org/10.1145/3695053.3731004. Source: https://github.com/were/were.github.io/blob/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf. Version: 16-page ISCA 2025 PDF in author repository commit 2b510990e04d5a7ba213af6c21049b303869dd56, blob 8623bdf88f94c8b9584042b4c60eb7fd713d5f9c. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figure cropped from the exact author-hosted PDF and rasterized at 240 dpi; main caption excluded, all subfigure labels and annotations retained; figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the exact author-hosted PDF and rasterized at 240 dpi; main caption excluded, all subfigure labels and annotations retained; figure content unchanged.

## F10

**非实验图 · RTL阶段事件与存储结构图**

![Assassyn 图 10，物理第8页：F10 展示生成的 SystemVerilog RTL：stage 执行逻辑配合事件计数器、寄存器读写选择与 FIFO stage buffer。它实现硬件语义，不是运行 Rust 仿真器的平台；四个子图分别展开这些结构。](../assets/isca-2025-assassyn-F10-78eb47fb1dd25852.png)

[原文物理页 8](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=8) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

F10 展示生成的 SystemVerilog RTL：stage 执行逻辑配合事件计数器、寄存器读写选择与 FIFO stage buffer。它实现硬件语义，不是运行 Rust 仿真器的平台；四个子图分别展开这些结构。

署名：Jian Weng, Boyang Han, Derui Gao, Ruijie Gao, Wanning Zhang, An Zhong, Ceyu Xu, Jihao Xin, Yangzhixin Luo, Lisa Wu Wills, Marco Canini. Assassyn: A Unified Abstraction for Architectural Simulation and Implementation. ISCA 2025. DOI: https://doi.org/10.1145/3695053.3731004. Source: https://github.com/were/were.github.io/blob/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf. Version: 16-page ISCA 2025 PDF in author repository commit 2b510990e04d5a7ba213af6c21049b303869dd56, blob 8623bdf88f94c8b9584042b4c60eb7fd713d5f9c. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figure cropped from the exact author-hosted PDF and rasterized at 240 dpi; main caption excluded, all subfigure labels and annotations retained; figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the exact author-hosted PDF and rasterized at 240 dpi; main caption excluded, all subfigure labels and annotations retained; figure content unchanged.

## F2

**非实验图 · 目标流水线、事件模型与RTL周期对应**

![Assassyn F2：五级CPU、FIFO握手边界、事件驱动模型、RTL与周期轨迹。](../assets/isca-2025-assassyn-F2-f8f1595bc593dab5.png)

先看 (a) 的五级目标流水线，再放大 (a.1)：push.data/pop.data 是数据，valid/ready 是握手信号，反向 ready 不能读成反向数据传输。(b) 用事件队列推动 stage，(c) 是 RTL 的事件监听表达，并明确省略 FIFO 实现与 valid/ready；(d) 将事件轨迹与波形按周期对应。适合在工具工作流 F3 之前说明被描述的硬件与两种表达为何需要对齐；示意周期不是宿主执行耗时，也不是本图独立证明所有生成电路等价。样本外补充，不计入固定100篇。

[原文物理 p3，§2.1 延续至 p4](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [F3：工具总览](#f3) · [F9：生成仿真器](#f9) · [F2/F3 精选对读](../../docs/design-systems.md#assassyn-target-and-tool)

署名：Jian Weng, Boyang Han, Derui Gao, Ruijie Gao, Wanning Zhang, An Zhong, Ceyu Xu, Jihao Xin, Yangzhixin Luo, Lisa Wu Wills, Marco Canini. Assassyn: A Unified Abstraction for Architectural Simulation and Implementation. ISCA 2025. DOI: https://doi.org/10.1145/3695053.3731004. Source: https://github.com/were/were.github.io/blob/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf. Version: 16-page ISCA 2025 PDF in author repository commit 2b510990e04d5a7ba213af6c21049b303869dd56, blob 8623bdf88f94c8b9584042b4c60eb7fd713d5f9c. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from the exact 16-page ISCA 2025 author Git PDF and rasterized at 360 dpi; panels a–d including the generalized FIFO boundary, code, event trace and waveform retained; caption, neighboring Figure 3 and prose excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from the exact 16-page ISCA 2025 author Git PDF and rasterized at 360 dpi; panels a–d including the generalized FIFO boundary, code, event trace and waveform retained; caption, neighboring Figure 3 and prose excluded; no redrawing or recoloring. PNG SHA-256：`f8f1595bc593dab52d3222a9ad743812747d6b9fc3ae39721fc8b6505b958468`。源 PDF SHA-256 与本页精确版本记录一致。

## F7

**非实验图 · 阶段调用的时序变换与 FIFO 降低**

![Assassyn F7：inc/adder 代码经有效性等待、bind 与 FIFO push/pop、事件订阅的编译变换。](../assets/isca-2025-assassyn-F7-93b62c9d8ab8083d.png)

输入是 (a) 的 inc/adder 阶段代码。左支 (b.1) 为 adder 加入操作数有效性检查与 wait_until，(b.2) 展开 FIFO pop；右支 (c.1) 把调用拆成 bind，(c.2) 再展开 FIFO push 与事件订阅。§4.2–4.3 说明编译器隐藏输入到达时序与阶段缓冲的实现细节；粗箭头标 transform/lower，表示编译改写，不是硬件数据线、消息发送或每箭头一个时钟周期。图中代码是原文示例，保留变量与省略注记，不当作已经运行的工件；最终硬件结构另看 F10。样本外补充，不计入固定100篇。

画法：对同一个小例子并列展开生产者和消费者，给改写箭头命名，并高亮新增等待；阶段激活的运行次序另画，不能从这张编译图读吞吐或延迟。

[F3 工具总览](#f3) → 本图编译变换 → [F9 软件调度](#f9)／[F10 RTL 支持结构](#f10)。[原文物理 p7，§4.2–4.3](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Jian Weng, Boyang Han, Derui Gao, Ruijie Gao, Wanning Zhang, An Zhong, Ceyu Xu, Jihao Xin, Yangzhixin Luo, Lisa Wu Wills, Marco Canini. Assassyn: A Unified Abstraction for Architectural Simulation and Implementation. ISCA 2025. DOI: https://doi.org/10.1145/3695053.3731004. Source: https://github.com/were/were.github.io/blob/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf. Version: 16-page ISCA 2025 PDF in author repository commit 2b510990e04d5a7ba213af6c21049b303869dd56, blob 8623bdf88f94c8b9584042b4c60eb7fd713d5f9c. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 7 cropped from the exact 16-page ISCA 2025 author PDF and rasterized at 360 dpi; all five code panels, transformation arrows, labels and annotations retained; adjacent Figure 8, caption and prose excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete Figure 7 cropped from the exact 16-page ISCA 2025 author PDF and rasterized at 360 dpi; all five code panels, transformation arrows, labels and annotations retained; adjacent Figure 8, caption and prose excluded; no redrawing or recoloring. PNG SHA-256：`93b62c9d8ab8083d36f856878b5ff93bf00907f0c6ba4362892848ff29d67a9c`。

## F5

**非实验图 · 脉动阵列、阶段函数与层级实例化**

![Assassyn F5：脉动阵列与 PE 数据通路、高阶阶段函数及顶层连接。](../assets/isca-2025-assassyn-F5-ec7810a7283415a1.png)

(a) 画脉动阵列与单个 PE：north、west 两路输入送入乘加，acc 保存累加值，输入沿 south、east 传给邻居；箭头表示数据通路，不是宿主调用栈或带刻度的时间轴。(b) 用阶段函数表示 PE，以邻居作为高阶参数，并用 bind 与 async_call 表达多来源输入的衔接；(c) 声明实例、连接邻居并设置输入 FIFO 深度。§3.6–3.10 解释这种表示与层级构造，图本身不证明吞吐、资源面积或所有执行时序。原代码含 I/i 等大小写差异，保持原样，未执行或声称可直接运行。样本外补充，不计入固定100篇。

画法：先放阵列，再局部放大一个 PE，并用相同端口名对照函数参数和顶层连接；这比只列编译阶段更适合解释“硬件对象如何写进表示”。[F3 工具总览](#f3)另讲生成产物，[F7 编译变换](#f7)另讲表示如何降低，不能把三种图都当成硬件流水级。

[原文物理 p6，图 5；§3.6–3.10 见 p5–6](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)


署名：Jian Weng, Boyang Han, Derui Gao, Ruijie Gao, Wanning Zhang, An Zhong, Ceyu Xu, Jihao Xin, Yangzhixin Luo, Lisa Wu Wills, Marco Canini. Assassyn: A Unified Abstraction for Architectural Simulation and Implementation. ISCA 2025. DOI: https://doi.org/10.1145/3695053.3731004. Source: https://github.com/were/were.github.io/blob/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf. Version: 16-page ISCA 2025 PDF in author repository commit 2b510990e04d5a7ba213af6c21049b303869dd56, blob 8623bdf88f94c8b9584042b4c60eb7fd713d5f9c. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 5 cropped from the exact 16-page ISCA 2025 author Git PDF and rasterized at 288 dpi; architecture and PE detail, higher-order stage function, top-level instantiation, legend and all code lines retained; caption and prose excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from the exact 16-page ISCA 2025 author Git PDF and rasterized at 288 dpi; architecture and PE detail, higher-order stage function, top-level instantiation, legend and all code lines retained; caption and prose excluded; no redrawing or recoloring. PNG SHA-256：`ec7810a7283415a1f975a91ed15a24cb151ffc03292e909b010a066422e26285`。

## F4

**非实验图 · 先区分代码类别，再给连线命名**

完整 fetcher／decoder 代码旁保留三色图例：黄色 Function Args (Ports)、绿色 Combinational Logic、红色 Sequential Logic。③ Sequential async call 指向 decoder 的输入；④ Cross-stage combinational reference 从 decoder.on_br 返回 fetcher 的条件表达式。两条箭头表达不同语言关系，不能都当成硬件数据反向传输或等间隔时序。§3.2–3.4（物理p5）解释同步组合计算、下一周期生效的副作用与跨 stage 引用；F7 才进一步展开编译改写。图中 wait_until decoder.on_br 与 §3.5 关于检测分支时等待的例句需并读，不从这段示例自行确定停顿信号极性、分支正确性或运行性能。

![Assassyn F4：fetcher 与 decoder 的端口、组合和时序逻辑着色，以及异步调用和跨 stage 引用。](../assets/isca-2025-assassyn-F4-2c6cc5901f7b5974.png)

[原文物理页4：F4](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=4) · [§3.2–3.5，物理页5](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

画法提示：语言与硬件语义需要对应时，可直接给代码片段着色，再用不同名称标调用与引用；不要仅凭箭头方向判断数据流。回看 [F2 的目标流水线](#f2)，再到 [F7 的 FIFO／事件改写](#f7)，分开语言表示、目标硬件和编译过程。

修改：Complete Figure 4 cropped from the exact 16-page author Git PDF and rasterized at 432 dpi; both stage code blocks, all three legend colors, numbered relation arrows and full cross-stage reference retained; caption and prose excluded; no redrawing or recoloring.

署名：Jian Weng, Boyang Han, Derui Gao, Ruijie Gao, Wanning Zhang, An Zhong, Ceyu Xu, Jihao Xin, Yangzhixin Luo, Lisa Wu Wills, Marco Canini. Assassyn: A Unified Abstraction for Architectural Simulation and Implementation. ISCA 2025. DOI: https://doi.org/10.1145/3695053.3731004. Source: https://github.com/were/were.github.io/blob/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf. Version: 16-page ISCA 2025 PDF in author repository commit 2b510990e04d5a7ba213af6c21049b303869dd56, blob 8623bdf88f94c8b9584042b4c60eb7fd713d5f9c. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from the exact 16-page author Git PDF and rasterized at 432 dpi; both stage code blocks, all three legend colors, numbered relation arrows and full cross-stage reference retained; caption and prose excluded; no redrawing or recoloring. No endorsement implied.

## F1

**非实验图 · 同一设计决策，两种开发与生成流程**

(a) 从 Design Idea & Decisions 分别走向 Performance Modeling 与 RTL Implementation，再用双向箭头表示迭代对齐；(b) 保留设计决策，以 Assassyn Lang. 作为共同输入生成 Simulator 与 RTL Impl.。两排比较的是开发流程与代码组织，人物符号表示团队，不是处理核心；箭头表示实现、生成和迭代关系，不是芯片数据通路或硬件周期。§1（同页）的 Our Goal 将统一、高层接口与模型／RTL 对齐表述为目标；图中的笑脸及 Naturally aligned 标签不是测量结果或等价性证明，实际生成机制另看 F3，评估另看实验 F15/F16。

![Assassyn F1：分别开发性能模型与 RTL，对照统一语言生成模拟器和 RTL 的目标流程。](../assets/isca-2025-assassyn-F1-f59495cb09b7b81d.png)

[原文物理页2：F1、图注与 §1](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

画法提示：提出工具的动机时，保留同名输入与产物，用上下两排显示协作关系如何变化；别用流程图上的优势标签代替验证。继续看 [F3 的编译与双后端](#f3)，或 [F2 的目标硬件](#f2)，把“构建工具”与“被工具建模的系统”分开；[F15/F16 实验读法](../../docs/experimental-figures.md#assassyn-f15)另分目标行为与工具速度。

修改：Complete Figure 1 cropped from the exact 16-page author Git PDF and rasterized at 432 dpi; both workflow panels, team icons, annotations, all arrows, panel headings and dashed alignment link retained; caption and prose excluded; no redrawing or recoloring.

署名：Jian Weng, Boyang Han, Derui Gao, Ruijie Gao, Wanning Zhang, An Zhong, Ceyu Xu, Jihao Xin, Yangzhixin Luo, Lisa Wu Wills, Marco Canini. Assassyn: A Unified Abstraction for Architectural Simulation and Implementation. ISCA 2025. DOI: https://doi.org/10.1145/3695053.3731004. Source: https://github.com/were/were.github.io/blob/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf. Version: 16-page ISCA 2025 PDF in author repository commit 2b510990e04d5a7ba213af6c21049b303869dd56, blob 8623bdf88f94c8b9584042b4c60eb7fd713d5f9c. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from the exact 16-page author Git PDF and rasterized at 432 dpi; both workflow panels, team icons, annotations, all arrows, panel headings and dashed alignment link retained; caption and prose excluded; no redrawing or recoloring. No endorsement implied.
