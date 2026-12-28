# 数据表示、存储层次与处理路径

[设计图鉴总览](design-figures.md) · [按问题扫图](design-browse.md#browse-design)

<a id="grains-background-mapping"></a>
## 107. GRAINS：从普通SSD的硬件抽象，到图索引与主机查询流程

先看F3资源和共享边界，回看[F6新增模块及数据流](design-execution.md#grains-host-device)，再看F7/F9中逻辑数据对象怎样变换。不是按一张大图强行讲完三个层次。

### F3：背景硬件SSD层级及通道共享关系

[![GRAINS F3：DRAM、SSD控制器、通道、封装、Die、Plane与Block层次。](../gallery/assets/arxiv-2606.26468v1-grains-F3-c835be66ab4ae316.png)](../gallery/papers/isca-2026-grains.md#f3)

*固定样本原图 · arXiv:2606.26468v1，物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/isca-2026-grains.md#f3) · [原文](https://arxiv.org/pdf/2606.26468v1#page=4)*

**先看图：** 右侧Plane及Block的虚线放大是不是数据传输？同一个channel下多个die能同时占用channel吗？

<details><summary>核对答案与画法</summary>

§2.4：控制器含多个闪存控制器、FTL与核，NAND封装经通道连接；同一channel同时只有一个die与控制器通信，但die可独立操作。右侧是die内部planes和blocks的局部放大，不是额外外接模块或运行轨迹。编号1/2/3是正文的三类资源，非三个执行周期。图是典型SSD背景抽象，非GRAINS新硬件或一款实物SSD的全部配置。

**选图建议：** 先用共享边界与一级放大交代目标资源和竞争位置，再到F6画新功能放置；避免在硬件总览上混入软件时序。

</details>

### F7：哈希索引与图结构查找示例

[![GRAINS F7：minimizer经Hash访问Sizes，再定位Offsets与Strings。](../gallery/assets/arxiv-2606.26468v1-grains-F7-b23d369e67437a91.png)](../gallery/papers/isca-2026-grains.md#f7)

*固定样本原图 · arXiv:2606.26468v1，物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/isca-2026-grains.md#f7) · [原文](https://arxiv.org/pdf/2606.26468v1#page=7)*

**先看图：** 蓝色7、9、118分别是什么？从Sizes到Offsets的箭头能证明数据搬到了SSD吗？

<details><summary>核对答案与画法</summary>

§5：示例minimizer经最小完美哈希得到索引h（图中5）；Sizes[h]和Sizes[h+1]给Offsets访问范围，7与9为边界索引，随后两个Offsets值9/118用于定位Strings中的候选位置。这里是在不同逻辑结构中查找地址及序列的示例，非实测访问时序或物理地址。本文借鉴SSHash作为字典，图注未注明第三方图源。

**选图建议：** 索引示例要把索引行与内容行分开，用同色、编号箭头保持跨表对象身份；硬件存放位置与传输另用F6/F9说明。

</details>

### F9：查询划分、排序及紧凑表示流程

[![GRAINS F9：K-mer提取、Sizes lookup、等分范围批处理及排序紧凑。](../gallery/assets/arxiv-2606.26468v1-grains-F9-600233b4306ba0ed.png)](../gallery/papers/isca-2026-grains.md#f9)

*固定样本原图 · arXiv:2606.26468v1，物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/isca-2026-grains.md#f9) · [原文](https://arxiv.org/pdf/2606.26468v1#page=8)*

**先看图：** 图从Batch#1和Batch#2到排序后的内容，这两个批次是两颗die吗？区间0…m−1表示周期吗？

<details><summary>核对答案与画法</summary>

§6：批次是按Sizes值的不相交范围组织的查询，不是设备编号或时间；排序并紧凑表示共享minimizer的k-mer，减少传输冗余。正文说明前一批的Offsets查找与后一批排序可重叠，但F9四个框本身只画变换过程，没有周期或吞吐轴。硬件位置需回F6查证：输入查询准备在主机侧。

**选图建议：** 先画输入、索引、批次的中间表示，再画输出变化；如需证明重叠和节省，另画F15阶段计时与F16条件消融。

</details>

<a id="grains-three-lookup-paths"></a>
## 108. GRAINS：如何用同一个硬件底图解释三种局部操作

先看 [F3 背景SSD资源与F7 逻辑图结构](#grains-background-mapping)。F10/F11/F12保持DRAM、控制器、channel、die内部放大的共同底图，改变查询数据及局部逻辑，适合比较机制而不是重新画三张毫无关联的架构总览。

### F10：Offsets局部读取与页内选择路径

[![GRAINS F10：Host、双chunk内部DRAM、控制器、通道、die内Page Buffer与Select。](../gallery/assets/arxiv-2606.26468v1-grains-F10-b469e4be58a09af6.png)](../gallery/papers/isca-2026-grains.md#f10)

*固定样本原图 · arXiv:2606.26468v1，物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/isca-2026-grains.md#f10) · [原文](https://arxiv.org/pdf/2606.26468v1#page=8)*

**先看图：** 双chunk和右侧扩大的Page Buffer分别保存什么？图中有实测的时间轴吗？

<details><summary>核对答案与画法</summary>

§7.1：主机批次送入DRAM，一份chunk接收输入、另一份处理Offsets查找；控制器请求相应die，die内对读入页完成轻量处理并选取相关Offsets项，返回目标值而非整页。虚线放大显示die内部Page Buffer和局部逻辑，不表示跨封装网络；编号1–4是正文定位处理动作，不是周期或绝对耗时。双chunk所表达的缓冲关系需正文核实，不能仅由这张结构图断定无限重叠。

**选图建议：** 将共用存储底图保持不变，只强调被访问结构与局部选择单元的边界；另用F15的阶段计时表示整体耗时。

</details>

### F11：Strings查询的按die调度与比较机制

[![GRAINS F11：各channel/die对应GST、Light Scheduler、die内shift register与比较单元。](../gallery/assets/arxiv-2606.26468v1-grains-F11-9c4f21534ab4c946.png)](../gallery/papers/isca-2026-grains.md#f11)

*固定样本原图 · arXiv:2606.26468v1，物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/isca-2026-grains.md#f11) · [原文](https://arxiv.org/pdf/2606.26468v1#page=9)*

**先看图：** 左侧的GST是一个die的物理页缓冲吗？与F10相比，右侧新出现的局部功能是什么？

<details><summary>核对答案与画法</summary>

§7.2：内部DRAM的GRAINS Scheduler Table按die组织查找记录，调度器按记录发出Strings访问；右侧die内加入用于比较查询和读入Strings窗口的局部逻辑。GST是调度元数据结构，不是die内Page Buffer；两者在不同层级。编号1–4仍是该图的局部动作编号，不应和F10相同数字强行对应，更不能通过框宽推算调度开销。

**选图建议：** 保持相同物理边界与配色，点明DRAM内元数据、控制器决定与die内操作的归属；需要比较不同机制时只改变有意义的模块。

</details>

### F12：Colors查询的位图、索引和局部选择

[![GRAINS F12：控制器颜色索引及寄存器、各通道Color Bitmap流和die内Select。](../gallery/assets/arxiv-2606.26468v1-grains-F12-2ea39e5487755c9e.png)](../gallery/papers/isca-2026-grains.md#f12)

*固定样本原图 · arXiv:2606.26468v1，物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/isca-2026-grains.md#f12) · [原文](https://arxiv.org/pdf/2606.26468v1#page=9)*

**先看图：** 蓝色虚线Color Bitmap代表真实导线吗？为何F12的Color Index和F11的GST并不在同一块上？

<details><summary>核对答案与画法</summary>

§7.3：Unitig ID串行送入控制端，Color Bitmap的流式访问帮助形成Color Index，后续Colors查询在die内选取相关部分。虚线标的是位图数据流，非具体PCB走线；Color Index是逻辑查找状态，不是F11中按die保存查询记录的GST。F12中两处编号2对应示意中的多通道位图路径，非独立两个阶段。图本身不提供带宽、错误率下降或三类查询的性能比较。

**选图建议：** 同一个硬件基图做机制变体时，为控制流、数据流、放大引线分别保留语义；重复编号需写明是并行实例或同类动作。

</details>

<a id="grains-data-semantics"></a>
## 109. GRAINS：如何在介绍处理器或SSD之前，先画清楚数据的含义

F1解释对象与表示，F2解释任务，F8解释颜色这一逻辑字段。对照 [F3/F6/F7/F9](#grains-background-mapping) 和 [F10–F12](#grains-three-lookup-paths)，不要把图数据的逻辑边误认为硬件连线。

### F1：输入序列与图压缩前后表示

[![GRAINS F1：三条输入序列、重叠k-mer、de Bruijn图及紧凑图。](../gallery/assets/arxiv-2606.26468v1-grains-F1-e416c8aee01077cd.png)](../gallery/papers/isca-2026-grains.md#f1)

*固定样本原图 · arXiv:2606.26468v1，物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/isca-2026-grains.md#f1) · [原文](https://arxiv.org/pdf/2606.26468v1#page=4)*

**先看图：** 上方三组颜色与下方三分支是什么关系？压缩后框数少了能直接说明硬件存储访问少吗？

<details><summary>核对答案与画法</summary>

§2.2：输入序列按滑动窗口得到k-mer；本例用节点中心de Bruijn图，边由相邻k-mer的k−1重叠表达；紧凑图把非分支路径归为unitig。相同颜色帮助追踪分支来自哪类序列。省略号表示示例未完全枚举，而不是缺测数据。框数减少表达逻辑表示的紧凑化，不等价于实际字节比例、SSD访问次数或吞吐提升。

**选图建议：** 先列最小输入例，再并列两种表示并保留分支颜色；如研究容量和访问代价，另给数据规模及计数实验。

</details>

### F2：图查询任务分类及输入输出关系

[![GRAINS F2：Read Set、K-mers、图数据库和k-mer lookup、两类read mapping。](../gallery/assets/arxiv-2606.26468v1-grains-F2-49a71a2e875da080.png)](../gallery/papers/isca-2026-grains.md#f2)

*固定样本原图 · arXiv:2606.26468v1，物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/isca-2026-grains.md#f2) · [原文](https://arxiv.org/pdf/2606.26468v1#page=4)*

**先看图：** 编号1/2/3是三个必须串行执行的阶段吗？图数据库是SSD内部硬件吗？

<details><summary>核对答案与画法</summary>

§2.2：任务包括k-mer集合查找与逐读段映射；映射又分无比对与带比对，后者对候选区域进行进一步序列匹配。图中圆柱表示逻辑图数据库，1/2/3对应任务类别，虽然映射可以复用查询结果，却不是对所有请求规定三个串行阶段。右侧剪贴板为示意输出，没有独立第三方来源标注；此图不提供具体SSD放置或物理传输时间。

**选图建议：** 为至少两类任务画共用输入和共用数据源，输出分支明确对应任务类别；若后文实验分别比较不同任务，复用同一命名。

</details>

### F8：图颜色ID、位图与元数据共享表示

[![GRAINS F8：Strings按颜色排列，位图标记颜色边界，C1/C2/C3指向元数据。](../gallery/assets/arxiv-2606.26468v1-grains-F8-d22b7c18cc26d5c5.png)](../gallery/papers/isca-2026-grains.md#f8)

*固定样本原图 · arXiv:2606.26468v1，物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/isca-2026-grains.md#f8) · [原文](https://arxiv.org/pdf/2606.26468v1#page=7)*

**先看图：** 绿色、蓝色、粉色是热力图的数值强度吗？位图的1对应一条数据还是一个新颜色的起点？

<details><summary>核对答案与画法</summary>

§5：图颜色指关联的数据库元数据类别，unitig按颜色整理到Strings；Color Bitmap标记新颜色的起始位置，使相邻同色对象共享一次颜色记录。颜色不是数值大小、压力或热度；位图中的1表示类别切换位置而非访问事件次数。图中的彩色块和C1/C2/C3帮助把对象分组，不能仅凭显示的范围推断压缩比。与F12配合看逻辑字段如何参与硬件侧查找。

**选图建议：** 用离散颜色、显式ID和边界标记表达类别共享；需要适配灰度或色觉差异时保留文字ID与分界线。

</details>

<a id="sage-encoding-before-hardware"></a>
## 110. SAGe：先画清数据表示，再画硬件解码

先通过 F3 识别传统编码的四个字段，再用 F6/F9 解释为什么适合轻量流式解码。随后对读 [F8/F11/F12](../gallery/papers/hpca-2026-sage.md)：编码表示映射到解码单元，最后落到系统部署。这里的具体数字是机制示例，不是测量结果。

### F3：通用压缩数据表示图

[![SAGe F3：读段、共识序列、匹配位置、差异位置、差异碱基与类型、长度。](../gallery/assets/arxiv-2504.03732v4-sage-F3-1824bbf25567c29c.png)](../gallery/papers/hpca-2026-sage.md#f3)

*固定样本原图 · arXiv v4，物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/hpca-2026-sage.md#f3) · [原文](https://arxiv.org/pdf/2504.03732v4#page=4)*

**先看图：** 背景图怎样把字符串压缩问题变成硬件可解码的字段？

<details><summary>核对答案与画法</summary>

图中绿色读段映射到黄色共识序列；紫色箭头定位匹配起点7，差异位置以+2/+3/+2表示，长度15。§2.2解释传统编码仍将这些信息交给后端通用压缩器；数字和位置是编码示例，不是带宽、周期或统计比例。

**选图建议：** 画数据表示时保留一对具体输入和字段输出，用颜色同时指向原字符和字段；不要提前把逻辑字符串画成硬件连线。

</details>

### F6：位宽优化与引导数组机制图

[![SAGe F6：顺序编码差异数据，变长数组与引导数组、参数调整和质量分数压缩。](../gallery/assets/arxiv-2504.03732v4-sage-F6-ac03028366abc532.png)](../gallery/papers/hpca-2026-sage.md#f6)

*固定样本原图 · arXiv v4，物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/hpca-2026-sage.md#f6) · [原文](https://arxiv.org/pdf/2504.03732v4#page=6)*

**先看图：** 读段编号与位宽标记各自代表什么？

<details><summary>核对答案与画法</summary>

图中红紫对应 Read#1/Read#2，同一序列先变成定宽4位编码，再把数值1、0编码成1位而9保留4位。§5.1指出各类差异信息分别顺序存放，guide array指出对应条目位宽，并根据读段集合特征调整参数。右侧小图是参数调优示意而非实测分布；后续实际解码读 [F8 原文](https://arxiv.org/pdf/2504.03732v4#page=8)。

**选图建议：** 先画原始字段、固定宽度和压缩表示三个层次，再让同位置的引导位与数据位对齐；标记说明编码含义，不用块的颜色暗示速度。

</details>

### F9：多匹配位置与重构示意图

[![SAGe F9：嵌合读段的两个共识序列匹配位置及差异标记。](../gallery/assets/arxiv-2504.03732v4-sage-F9-68d8c44e27ecbed0.png)](../gallery/papers/hpca-2026-sage.md#f9)

*固定样本原图 · arXiv v4，物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/hpca-2026-sage.md#f9) · [原文](https://arxiv.org/pdf/2504.03732v4#page=8)*

**先看图：** 两种颜色来自两个独立硬件吗？

<details><summary>核对答案与画法</summary>

蓝色、橙色表示同一读段的不同匹配位置，红色字符为差异。§5.1.2给出两个匹配位置各自8和9处差异，结合两处可将差异降至3处；这是示意而非数据集上的普遍收益。论文实际设计考虑 top N，脚注7说明所评估数据集采用N=3。

**选图建议：** 如果机制的收益来自重新分组或多段匹配，用一个局部反例说明它怎样减少字段，而不是仅画模块名。

</details>

<a id="asterinas-trust-vs-tool"></a>
## 111. Asterinas：信任边界、资源关系与验证工具三种图

先识别红与绿，在 F1/F4 是TCB与非TCB，在 F2 是资源分类，在 F8 颜色语义发生改变。对照 F3 可沿接口判断责任归属。

### F1：三种内核组织与信任边界比较

[![Asterinas F1：单体内核、微内核和framekernel三种组织，TCB与非TCB颜色、快慢路径。](../gallery/assets/atc2025-asterinas-F1-12de5e6aa2fcd3dc.png)](../gallery/papers/atc2025-asterinas.md#f1)

*固定样本原图 · arXiv v1，物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/atc2025-asterinas.md#f1) · [原文](https://arxiv.org/pdf/2506.03876v1#page=2)*

**先看图：** 右边的非TCB是否搬到了另一个硬件地址空间？

<details><summary>核对答案与画法</summary>

图中红色表示TCB、绿色表示非TCB；外层框表示framekernel的受信框架。§1说明framekernel仍在单一地址空间，只有特权框架允许unsafe Rust，服务从安全API访问资源。图例快慢路径是调用方式的比较，不给出测得延迟或内存安全证明。

**选图建议：** 对比体系结构时保持三组App及层序一致，以颜色表示信任角色，以线型区分调用方式；不要把示意路径速度当作基准数值。

</details>

### F2：资源分类与封装关系图

[![Asterinas F2：CPU、内存和设备资源在框架侧分类，再通向服务侧。](../gallery/assets/atc2025-asterinas-F2-a0b01fa23c8b3bfb.png)](../gallery/papers/atc2025-asterinas.md#f2)

*固定样本原图 · arXiv v1，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/atc2025-asterinas.md#f2) · [原文](https://arxiv.org/pdf/2506.03876v1#page=5)*

**先看图：** 看起来像桑基图，带宽是否代表某种资源消耗量？

<details><summary>核对答案与画法</summary>

§3图注明确节点是操作系统资源，边是分类与封装关系。CPU、Memory、Devices在框架侧分解；红绿区分低层敏感与高层非敏感资源，面向用户空间、内核逻辑、外设驱动提供抽象。图没有定量流量标尺，带宽不是访问次数、容量或代码占比，也不能仅凭颜色证明隔离。

**选图建议：** 需要同时说明多级分类及其服务归属时，可用定性带状连接，但图注应标明边与宽度是否定量；后续用资源API图说明如何访问。

</details>

### F3：跨信任边界的系统调用API示意

[![Asterinas F3：左侧OSTD资源接口，右侧任务上下文与处理系统调用流程。](../gallery/assets/atc2025-asterinas-F3-2d7d2d3b5cd364f9.png)](../gallery/papers/atc2025-asterinas.md#f3)

*固定样本原图 · arXiv v1，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/atc2025-asterinas.md#f3) · [原文](https://arxiv.org/pdf/2506.03876v1#page=5)*

**先看图：** 虚线Uses和绿色内部箭头能否串成统一指令流水线？

<details><summary>核对答案与画法</summary>

§4.1与图注：OSTD的Task管理上下文，UserMode、UserContext、VmSpace提供安全用户态与内核交互抽象，右侧绿色步骤由OSTD client执行；虚线关联不同API，右图实线才是示意控制流程。左侧接口并不是硬件单元或每次调用固定的延时阶段。

**选图建议：** 用两列分别画对象API和调用方的流程；不同连线明确调用、管理、控制流程三种关系，避免把抽象API连线冒充硬件信号。

</details>

### F4：操作系统整体分层与资源接口

[![Asterinas F4：用户进程、OSTD外框、Asterinas服务、底层设备与资源的双向接口。](../gallery/assets/atc2025-asterinas-F4-492aedf0f037e8ef.png)](../gallery/papers/atc2025-asterinas.md#f4)

*固定样本原图 · arXiv v1，物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/atc2025-asterinas.md#f4) · [原文](https://arxiv.org/pdf/2506.03876v1#page=8)*

**先看图：** 绿色设备驱动如何到达底部的外设？

<details><summary>核对答案与画法</summary>

§5：上层Asterinas服务在OSTD提供的安全API上实现，图中绿色驱动、文件系统、调度等服务位于禁止unsafe Rust的区域；粉色接口连接CPU/内存/核心设备及外设。红框是软件权限与信任边界，不是单独芯片或新的物理地址空间；底部设备只是目标资源分类，不是实现拓扑。

**选图建议：** 总览图保留用户、内核服务、受信接口、硬件四层；用连接对应责任而不是用框面积表示运行开销。

</details>

### F8：软件验证工具的既有与新增模块

[![Asterinas F8：灰色Miri模块及绿色KernMiri新增物理内存模拟、分页和shims。](../gallery/assets/atc2025-asterinas-F8-cd79d258ffeb1fd9.png)](../gallery/papers/atc2025-asterinas.md#f8)

*固定样本原图 · arXiv v1，物理 p12 · CC BY 4.0 · [署名与裁切](../gallery/papers/atc2025-asterinas.md#f8) · [原文](https://arxiv.org/pdf/2506.03876v1#page=12)*

**先看图：** 绿色物理内存模拟框是被测试操作系统的实体硬件吗？

<details><summary>核对答案与画法</summary>

§6.3说明KernMiri继承Miri解释器和未定义行为检测逻辑，增加物理内存及分页模型与同步shims，解析OSTD的测试执行。灰绿图例表示工具原有与扩展部件，不是F1/F4的TCB信任颜色。Table 10才报告所选模块测试覆盖与解读时间；F8并非目标硬件，也不独立证明全部内存安全。

**选图建议：** 当论文同时提出系统与验证工具，用独立工具图标明已有/新增组件、输入和结果；不要复用系统权限图图例来表达工具实现。

</details>

<a id="scale-sim-v3-target-mapping"></a>
## 112. SCALE-Sim v3：从目标阵列的分区、共享存储到逻辑地址映射

先看[原文F1](https://arxiv.org/pdf/2504.15377v2#page=2)中绿色目标加速器与右侧 workload、mapping、report 的工具流程，再用 F2、F4、F11 解释被模拟系统的特定抽象层。对读同版[F3 分区代价](experimental-cost-continued.md#scale-sim-v3-f3)、[F9 DRAM吞吐](experimental-sensitivity-reliability.md#scale-sim-v3-f9)、[F10 队列等待](experimental-components-continued.md#scale-sim-v3-f10)。继续同源对读[F5 容量与周期](experimental-sensitivity-reliability.md#scale-sim-v3-f5)、[F7 稀疏值与元数据](experimental-components-continued.md#scale-sim-v3-f7)、[F8 块大小](experimental-sensitivity-reliability.md#scale-sim-v3-f8)、[F12/F13 布局相对差异](experimental-sensitivity-reliability.md#scale-sim-v3-f12)及[F15 估算能耗](experimental-cost-continued.md#scale-sim-v3-f15)。

### F2：同一核阵列的空间与时空维度划分

[![SCALE-Sim v3 F2：同样的四核网格分别沿Sr／Sc、Sr／T和T／Sc分区。](../gallery/assets/arxiv-2025-scalesim-v3-F2-705c0ea43af3629b.png)](../gallery/papers/arxiv-2025-scalesim-v3.md#f2)

*样本外原图 · arXiv v2，物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-scalesim-v3.md#f2) · [原文](https://arxiv.org/pdf/2504.15377v2#page=3)*

**先看图：** 图中三个四核网格是否表示三种处理器物理拓扑？

<details><summary>核对答案与画法</summary>

§III-A、Table II、式(1)–(3)：同一Pr×Pc核组织可沿两条空间维度或一条空间、一条时间维度分割工作；Sr、Sc、T是数据流映射维度，具体对应M/N/K随IS、WS、OS而变化。图的左右位置不是执行顺序，T/Pc不是时钟周期。F3才对同一配置比较计算周期与存储占用。

**选图建议：** 先固定资源框的形状，再用相同核色与边界更换映射轴；将不同数据流的符号映射放在表中，避免重复画整机。

</details>

### F4：行列共享L2与每核本地L1

[![SCALE-Sim v3 F4：左图输入矩阵按行连接共享L2及多个L1；右图权重矩阵按列连接共享L2及多个L1。](../gallery/assets/arxiv-2025-scalesim-v3-F4-b857b00e2fdfcba0.png)](../gallery/papers/arxiv-2025-scalesim-v3.md#f4)

*样本外原图 · arXiv v2，物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-scalesim-v3.md#f4) · [原文](https://arxiv.org/pdf/2504.15377v2#page=4)*

**先看图：** 同一行和同一列各共享什么？它是不是一张完整的芯片布局图？

<details><summary>核对答案与画法</summary>

§III-B：同一行核心接收相同输入分区，同一列核心接收相同权重分区，只有本地L1会出现副本；作者用共享L2缓解重复。上部脉动阵列图是局部消费对象，左右是输入与权重两种共享视图，不是两个按顺序执行的芯片。L2需要容纳相应分区才可避免这部分等待，L1大小仍影响miss。图未给出物理尺寸、端口数或全局互连时序。

**选图建议：** 共享边界要用一个L2连向多个本地L1而非画多个独立L2；标出分区沿哪个轴复用，再单列带宽与等待实验。

</details>

### F6：稀疏矩阵与Blocked ELLPACK表示转换

[![SCALE-Sim v3 F6：左侧带空格原矩阵，右侧紧凑值区与紫色索引元数据。](../gallery/assets/arxiv-2025-scalesim-v3-F6-a38ed3a61d0092bd.png)](../gallery/papers/arxiv-2025-scalesim-v3.md#f6)

*样本外原图 · arXiv v2，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-scalesim-v3.md#f6) · [原文](https://arxiv.org/pdf/2504.15377v2#page=5)*

**先看图：** 绿色值区是全部压缩开销吗？

<details><summary>核对答案与画法</summary>

§IV-C：作者在稀疏实验选择Blocked ELLPACK，F6展示原矩阵与块式表示。紫色值是表示中的索引元数据；比较存储成本必须计入值及元数据，不能只按非零元素数得到整个存储开销。F6是示例编码，不是测量结果或硬件路径。

**选图建议：** 用同色保留元素身份，单列索引；将表示图和存储容量实证图分开。

</details>

### F11：多bank片上存储的维度到地址映射

[![SCALE-Sim v3 F11：C64 H8 W8逻辑数据、16个bank、跨行及行内嵌套顺序和地址布局。](../gallery/assets/arxiv-2025-scalesim-v3-F11-9434081c343d5f62.png)](../gallery/papers/arxiv-2025-scalesim-v3.md#f11)

*样本外原图 · arXiv v2，物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-scalesim-v3.md#f11) · [原文](https://arxiv.org/pdf/2504.15377v2#page=8)*

**先看图：** 图上连续的逻辑维度等于连续的物理bank吗？

<details><summary>核对答案与画法</summary>

§VI-A/B：作者把多bank存储抽象为二维数组，一条全局行聚合各bank相同索引行；用跨行和行内的嵌套循环把张量索引映射至行、列及bank。不同bank可独立访问，但每bank端口有限，访问冲突与需求共同决定等待；F11没有给出延迟测量。F12/F13原文才比较真实布局模型相对于理想带宽模型的模拟减速。

**选图建议：** 先列逻辑形状、bank数与布局次序，再明确映射到每bank的行、列；示意图只说明映射，不把地址位置当成时间或实际硅片坐标。

</details>

<a id="beyond-binary-virtual-capacity"></a>
## 113. Beyond Binary Priorities：有数字的定义图是不是实验图？

[前置调度架构F1及迁移F4](design-systems.md#beyond-binary-scheduler-migration) · [后续实验F5](experimental-sensitivity.md#beyond-binary-f5) · [F6–F9](experimental-sensitivity-reliability.md#beyond-binary-f6)。看清指标的构成再读效果。

### F2：虚拟KV容量构成与freeness定义示例

[![Beyond Binary F2：35%运行占用、15%队首需求、20%优先级余量、30%虚拟剩余，及freeness公式。](../gallery/assets/arxiv-2026-beyond-binary-F2-e6771cb00ba26762.png)](../gallery/papers/arxiv-2026-beyond-binary.md#f2)

*样本外原图 · arXiv:2608.16336v1，物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-beyond-binary.md#f2) · [原文页](https://arxiv.org/pdf/2608.16336v1#page=4)*

**先看图：** 35%右侧总共65%是否都是实际空闲？F又为什么不是30%？

<details><summary>核对答案与画法</summary>

35%、15%、20%、30%是单个副本的示例，不是实测 GPU 内存占比；§3.2 式(1)以总 KV block 容量 M 减虚拟占用之和，再除以当前运行 batch size B。HoL 需求及 headroom 是虚拟承诺，不是已实际分配的 KV block；图中虚拟余量30%意味着 F=0.30M/B（B>0），不是可直接读出的物理剩余百分比。§3.4 的 Ffull 用于派发和迁移，Fnormal 排除 headroom 用于扩缩容。

**选图建议：** 在形式定义图中用括号区分真实占用与虚拟承诺，标注分母和假设值；如果用实测占用，另列采样时刻和实际容量。

</details>

### F3：优先级余量指数衰减的解析参数示意

[![Beyond Binary F3：四档优先级的容量百分比20.0、7.4、2.7、1.0及指数衰减虚线。](../gallery/assets/arxiv-2026-beyond-binary-F3-9e8d19b20a4a56b6.png)](../gallery/papers/arxiv-2026-beyond-binary.md#f3)

*样本外原图 · arXiv:2608.16336v1，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-beyond-binary.md#f3) · [原文页](https://arxiv.org/pdf/2608.16336v1#page=5)*

**先看图：** 这张有纵坐标和数字的柱状图为何不属于实验数据图？31.1%是不是始终预留在 GPU 上？

<details><summary>核对答案与画法</summary>

§3.3 式(3)固定 K=4、hmax=0.20、λ=1.0，纵轴为每档 headroom Hp/M，四档是公式代入（20e^−p%），不是实验采样；四档全活跃的总预算约31.1% M。式(4)只在相应优先级存在请求时计入该档完整预算，因此单一请求也可触发该档预算；未必四档均有请求，也不是实际占用或隔离收益。虚线只连接指数衰减关系，p 为离散档位。

**选图建议：** 以柱表达离散档位，用虚线提示解析关系，随图给公式、参数、归一化容量和生效条件；另用 F5–9 验证 SLA 达成与延迟，不把参数图当效果证明。

</details>

<a id="obnocs-topology-small-multiples"></a>
## 114. ObNoCs：如何用相同硬件底图比较多个不同拓扑？

[前置F1/F2/F4与评估目标F9](design-organization.md#obnocs-topology-switch)。先看F5：六个小图和(a)是否是七个依次执行的阶段？是否把所有候选都画完了？

### F5：同一互连背景下七种配置的拓扑小多图对照

[![ObNoCs F5：(a)全局树形互连及R1局部放大，(b)–(g)六种替代配置，保留节点及彩色连接。](../gallery/assets/arxiv-2023-obnocs-F5-c179dd019bf7d879.png)](../gallery/papers/arxiv-2023-obnocs.md#f5)

*样本外原图 · arXiv:2307.05815v1，物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2023-obnocs.md#f5) · [原文页](https://arxiv.org/pdf/2307.05815v1#page=9)*

<details><summary>核对答案与画法</summary>

图注将(a)标作原始拓扑，(b)–(g)为六种替代合法功能拓扑；p10正文称全图展示24种合法拓扑中的七种（含原始），因此不是七个按时序串行阶段，也不是穷举。原图p9底部文字同时提到非功能拓扑，与图注“其余六种合法功能”存在表述张力；p10说明及图注支持六个替代合法例子，不据此判定其余17种或每种功能。局部放大文字列R6，图中节点标R5，p10正文也列R5，保留差异。彩色箭头是连接身份，用相同节点位置隔离变化部分，不是实测带宽或安全性证明。

**选图建议：** 用同一背景、同一节点位置及同色连接对比结构候选，把唯一变化区域放大；注明展示的是候选子集。实际行为、资源与时序用后续证据分图呈现。

**补图边界：** 源文[F7 测试对象示意](https://arxiv.org/pdf/2307.05815v1#page=10)与[F8 仿真输出波形](https://arxiv.org/pdf/2307.05815v1#page=11)的对象集合并不是F5七幅示意的一对一索引；具体实验依据见§4.3。F7/F8为工具环境画面，未引入图库，原文可用于区分比较拓扑与验证行为。

</details>

<a id="scale-sim-tpu-workflow"></a>
## 115. SCALE-Sim TPU：目标硬件图与模拟器工作流如何配对？

先看[此前的SCALE-Sim v3 F2/F4：核阵列与共享L2](#scale-sim-v3-target-mapping)，再看本图。两篇论文分别提供硬件抽象与工具建模流程；这不是同一版本的硬件验证。

### F1：统一编译IR与分路延迟模型的仿真工具工作流

[![SCALE-Sim TPU F1：JAX或PyTorch转为StableHLO，解析后分流至逐元素学习模型及GEMM／卷积的SCALE-Sim与解析模型。](../gallery/assets/arxiv-2026-scalesim-tpu-F1-40f95444faf031b9.png)](../gallery/papers/arxiv-2026-scalesim-tpu.md#f1)

*样本外原图 · arXiv:2603.22535v1，物理 p1 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-scalesim-tpu.md#f1) · [原文页](https://arxiv.org/pdf/2603.22535v1#page=1)*

**先看图：** 橙色虚线边界是TPU芯片边界吗？两路结果能否直接证明完整模型的端到端延迟精度？

<details><summary>核对答案与画法</summary>

F1图注将圆形定义为数据文件或数据结构、矩形为处理组件，绿色为完整工具，蓝色虚线为继承的v3组件、橙色虚线为本文贡献。§4.3的解析器提取运算及张量元数据；两路分别估计非脉动阵列逐元素操作和GEMM／卷积，后者从目标周期映射到实测TPU时间。这里表达软件处理及数据依赖，并不是TPU v4的物理资源拓扑或宿主执行时序。卷积预处理与数据布局变换的开销没有在该版本建模；F2–F5验证各操作模型，不能仅凭F1声称整网端到端精度。

**选图建议：** 统一编译IR用数据对象承接不同前端；用框表示处理组件、箭头表示输入输出；区分继承和新增组件。这类流程图和目标硬件资源图各自承担一项任务。后续证据分别是[F2周期到时间校准](experimental-validation.md#scale-tpu-f2)、[F3实测张量尺度与延迟](experimental-sensitivity-reliability.md#scale-tpu-f3)、[F4脉动阵列预测验证](experimental-validation.md#scale-tpu-f4)及[F5逐元素预测验证](experimental-validation.md#scale-tpu-f5)；不要把相关系数、相对误差和宿主模拟速度混成一个数字。

</details>

<a id="wcet-processor-timing-replay"></a>
## 116. Processor Timing Validation：怎样画出验证模型时的共同输入和可比输出？

### F2：参考RTL模拟、事件回放与提交轨迹对照的验证工作流

[![WCET 2023 F2：上部Verilog参考模拟产生事件与提交轨迹，模型模拟器回放事件并比较提交；下部由形式模型生成模拟器。](../gallery/assets/wcet-2023-processor-timing-F2-dfe0f9ae958876c2.png)](../gallery/papers/wcet-2023-processor-timing.md#f2)

*样本外原图 · WCET 2023 出版版，物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/wcet-2023-processor-timing.md#f2) · [原文页](https://drops.dagstuhl.de/storage/01oasics/oasics-vol114-wcet2023/OASIcs.WCET.2023.2/OASIcs.WCET.2023.2.pdf#page=4)*

**先看图：** 如果上下两条commit轨迹完全一样，就能证明模型对所有工作负载都准确吗？模型模拟器的输入是不是独立产生的？

<details><summary>核对答案与画法</summary>

§3把参考路径分成两路：Verilog模拟器记录指令和数据缓存访问、除法、分支错误预测等事件，作为模型模拟器的回放输入；同时记录参考commit轨迹，与模型输出对照。§3末说明比较字段是指令地址和提交周期，并非所有寄存器值或每个流水级状态。下方生成路径由形式模型自动生成C++模拟器（§5），不是运行时的后续硬件阶段。§4.1发现数据依赖、cache miss后空闲周期及CSR限制的模型差异；§4.2明确测试不能保证覆盖全部错误。两路共享参考事件，不是独立预测缓存、分支等行为；一致只支持这些benchmark的回放条件下所比较的提交时序，不是物理芯片实测或形式等价证明。

**选图建议：** 用一个分叉同时展示参考端给出的受控事件和比较基准，再把输出字段与匹配条件写在比较框旁。对照 [SCALE-Sim TPU F2/F4](experimental-validation.md#scale-tpu-f2)：后者用实测时间建立和检查数值预测；本例用RTL时序模拟回放事件并检查提交轨迹。两者都属于验证，却不是相同参考对象、比较指标或独立性条件。若需要目标硬件抽象，先画流水级与核心资源，再另画这里的工具验证边界。

</details>

<a id="pydrofoil-compile-runtime"></a>
## 117. Pydrofoil：指令集模拟器的编译管线与目标CPU管线并不相同

F1、F4保持输入ISA描述与guest binary不变，观察编译期和运行期改变；F8解释运行期内部的状态元数据。对照[WCET的形式时序模型验证工作流](#wcet-processor-timing-replay)，两者都生成模拟器，但一个是功能ISS，另一个围绕提交时序模型验证。

### F1：静态生成指令集模拟器的编译与运行边界

[![Pydrofoil F1：Sail模型经frontend、JIB、backend、C程序与C编译器，形成运行在host的ISS；X binary从下方输入。](../gallery/assets/ecoop-2025-pydrofoil-F1-b5cead3716936965.png)](../gallery/papers/ecoop-2025-pydrofoil.md#f1)

*样本外原图 · ECOOP 2025 出版版，物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecoop-2025-pydrofoil.md#f1) · [原文页](https://drops.dagstuhl.de/storage/00lipics/lipics-vol333-ecoop2025/LIPIcs.ECOOP.2025.3/LIPIcs.ECOOP.2025.3.pdf#page=3)*

**先看图：** X binary在图中的右下角，是编译ISS的输入还是运行ISS的输入？

<details><summary>核对答案与画法</summary>

§2.1：Sail是用来表达ISA模型的DSL。F1把ISA描述、编译中间产物与编译器表示为左侧生成流程，右侧ISS解释guest二进制。灰框左右对应编译期和运行期，而非模拟目标CPU的流水级；本图没有周期准确性或真实硬件执行时间的证据。

**选图建议：** 以同一灰色边界标注编译期和执行期，圆形表示代码产物、矩形表示转换组件；把客体程序明确连接至运行时。

</details>

### F4：Sail前端复用与运行时JIT编译边界对照

[![Pydrofoil F4：保留Sail frontend及JIB，用绿色Pydrofoil frontend生成RPython，再由JIT backend与运行中的ISS交换trace。](../gallery/assets/ecoop-2025-pydrofoil-F4-9b83f54e5bf771b3.png)](../gallery/papers/ecoop-2025-pydrofoil.md#f4)

*样本外原图 · ECOOP 2025 出版版，物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecoop-2025-pydrofoil.md#f4) · [原文页](https://drops.dagstuhl.de/storage/00lipics/lipics-vol333-ecoop2025/LIPIcs.ECOOP.2025.3/LIPIcs.ECOOP.2025.3.pdf#page=9)*

**先看图：** 与F1相比，哪段工具被替换，运行期多了哪条反馈？

<details><summary>核对答案与画法</summary>

§3.1：复用Sail前端并把JIB转换成SSA IR，静态优化后生成RPython程序；RPython工具链生成可选带tracing JIT的二进制。对比F1，JIT backend与运行时ISS交互，红绿框指出路径差异、不是物理处理器组件或线程。F4是功能ISS生成方法，不代表目标芯片cycle-accurate pipeline。§4的KIPS、宿主执行时间比较才是效率证据。

**选图建议：** 配对保持输入与输出位置、节点形状和颜色含义一致，仅替换新增编译路径及运行时双向箭头。

</details>

### F8：模拟内存64位字的JIT状态迁移图

[![Pydrofoil F8：default、immutable、mutable三种状态，read/write、fetch及any自环与迁移。](../gallery/assets/ecoop-2025-pydrofoil-F8-787102a16781c4d5.png)](../gallery/papers/ecoop-2025-pydrofoil.md#f8)

*样本外原图 · ECOOP 2025 出版版，物理 p15 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecoop-2025-pydrofoil.md#f8) · [原文页](https://drops.dagstuhl.de/storage/00lipics/lipics-vol333-ecoop2025/LIPIcs.ECOOP.2025.3/LIPIcs.ECOOP.2025.3.pdf#page=15)*

**先看图：** immutable字是不是不能写？如果guest自修改代码会发生什么？

<details><summary>核对答案与画法</summary>

§3.5：每个模拟内存64位字初始default，普通读写不改状态；取指令后转immutable，可对读取常量折叠；若写入改变immutable字，相关宿主生成代码失效并将字标mutable，后续不再对该字读值作常量折叠。图的immutable是ISS内部优化状态，并非guest页的硬件只读权限、缓存一致性状态或物理内存结构，write箭头也不是固定周期。

**选图建议：** 用小状态图表示模拟器自己的元数据与条件转换；在文字里补充失效动作和适用粒度，不与目标硬件状态机混画。

**同源机制→实验：** 先读 [F10 原图](experimental-components-continued.md#pydrofoil-f10)：哪个消融项直接对应F8，12.26×能归因于仅关闭JIT吗？F10的full→no-mem-immutability是第一步，mcf.0/perlbench.0分别慢2.85×/3.23×；下一项no-jit还保留前一步关闭状态，12.26×/8.56×不能当作独立JIT贡献。两项都是宿主KIPS相对full的减速倍数，不是目标CPU时间。绘制累积消融时，应在柱旁标出哪些功能仍启用；比较相邻两行只能回答该前提下的追加改动，不能代替独立单因素实验。

</details>

<a id="ossim-live-modeled-time"></a>
## 118. Ossim：原生执行与显式模拟共享一个时间控制边界

先读F1的宿主OS控制层，再用F2解释两种执行组件怎样在统一的模拟时间下同步。

### F1：原生VM、用户态模型与宿主内核控制的层次抽象

[![Ossim F1：左侧Live VM内的应用、系统软件、vCPU和VirtIO设备，右侧用户态建模组件与控制面，底部宿主内核IPC、调度、协调及内存管理。](../gallery/assets/arxiv-2026-ossim-F1-e5d5bca13b4e8767.png)](../gallery/papers/arxiv-2026-ossim.md#f1)

*样本外原图 · arXiv v1 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-ossim.md#f1) · [原文](https://arxiv.org/pdf/2611.29173v1#page=4)*

**先看图：** 哪些框是目标系统，哪些框是宿主仿真机制？

<details><summary>核对答案与画法</summary>

§3.2：蓝框是目标组件，浅橙框是Ossim模块；左侧VM通过虚拟化原生执行，目标建模逻辑与Ossim daemon在用户态，内核中的scheduling、IPC、coordination和memory management提供共同控制。libossim跨用户空间的模型与控制接口。叠放的Host示意可扩展至多机，不等同目标服务器数量，也不表示物理芯片结构。原生执行不意味着目标时钟等于宿主真实时钟；图未给模型精度、设备带宽或宿主执行速度。

**选图建议：** 用两种颜色区分目标组件和模拟器控制；把宿主用户态／内核分隔、原生组件／显式模型分开，避免把控制模块画成目标硬件。

</details>

### F2：域层次、时间约束最小堆与示意调度时序

[![Ossim F2：root domain含ns-3和两个VM gang，内有progress/event约束，右上角示意各vtask可在skew bound内前进。](../gallery/assets/arxiv-2026-ossim-F2-4f099a22c56bb1ef.png)](../gallery/papers/arxiv-2026-ossim.md#f2)

*样本外原图 · arXiv v1 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-ossim.md#f2) · [原文](https://arxiv.org/pdf/2611.29173v1#page=5)*

**先看图：** 同一幅图中域时间、执行线程时间和宿主墙钟是否是同一个量？

<details><summary>核对答案与画法</summary>

§4.1–4.2：live vtask的vtime由实际执行及映射推进，modeled vtask则由模型逻辑报告进度；宿主线程运行本身不自动推进model-driven vtime。左图层次是调度domain及其约束堆；min-heap最小约束决定domain vtime，成员最多在配置的skew bound内独立推进。右上Dispatch Timeline以physical time为横轴、vtime为纵轴，红蓝live gang与绿色modeled ns-3的推进及报告行为不同；红蓝平段为受约束抢占，绿虚线区分idle／forward vtime／report Δvtime。它是示意，不是测量所得时间序列。暂不活跃vtask移除progress node且保留vtime，定时唤醒由event node记录时间再恢复。正文§8.3要求skew bound与最小交互延迟相匹配；图本身不证明任意bound都准确。

**选图建议：** 同图分区表示域的层次结构和执行进度；分别标注共享时间、局部进度、约束窗口，避免把层级连接误读成数据通路。

</details>

### F3：消息转发与可见时间约束交接示意

[![Ossim F3：上端消息沿sender endpoint→hub→receiver endpoint，底部域堆标出tx/relay/rx安装、到期和移除。](../gallery/assets/arxiv-2026-ossim-F3-be7ea1c4d8ae96cc.png)](../gallery/papers/arxiv-2026-ossim.md#f3)

*样本外原图 · arXiv v1 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-ossim.md#f3) · [原文](https://arxiv.org/pdf/2611.29173v1#page=7)*

**先看图：** 为什么4a要在4b之前？红箭头都是实际传输的数据吗？

<details><summary>核对答案与画法</summary>

§6.1–6.2：hub负责路由、转发和通信模型，端口只提供连接与中继接口；绿色实线箭头是IPC消息，红箭头是vtime控制；黑色小箭头指向域时间约束的最小堆节点，灰色大箭头表示堆的状态变化。发送端先装tx，到期转发；4a在接收域安装下一可见时间的relay约束之后，4b才移除发送域原约束，避免在途消息没有任何域时间限制、仿真进度越过交付时间。7a/7b同类交接在接收端。编号是条件步骤，非固定周期或测量分解；不代表真实网络必须零丢包、物理拓扑只有一跳或所有消息延迟相同。

**选图建议：** 用不同线型分离数据和控制，附同一事务的前后约束状态；关键顺序写成先安装新约束、再释放旧约束，避免只画消息方向。

</details>

### F4：多主机仿真生命周期与内核数据平面

[![Ossim F4：左侧目标配置与YAML，中间controller和两个worker，右侧两宿主的用户态、内核代理hub、跨机IPC及vtime同步。](../gallery/assets/arxiv-2026-ossim-F4-a8abe892642405a5.png)](../gallery/papers/arxiv-2026-ossim.md#f4)

*样本外原图 · arXiv v1 物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-ossim.md#f4) · [原文](https://arxiv.org/pdf/2611.29173v1#page=8)*

**先看图：** 图中两个host是不是两台被模拟的目标服务器？controller是否转发所有模拟消息？

<details><summary>核对答案与画法</summary>

§7.1–7.2：左边配置声明逻辑VM/NIC/hub及其物理放置，图中host-0/host-1是运行仿真的宿主；上方controller/worker负责准备、声明、实例化、执行（实例化通过所有worker就绪的prepare/commit barrier）。绿色是内核IPC，红色是vtime同步，运行时worker内核直接交换frontier更新和带可见时间的消息，而不是经过controller。跨主机hub有Home与Member及proxy endpoint，消息经可靠宿主TCP，模型自身丢包语义仍可保留。§7.2可在客体启动时暂不做vtime同步，ROI之前再同步；本图不证明每段运行都准确、宿主消息带宽或实际网络时延。

**选图建议：** 同时展示目标声明、宿主部署、控制平面与数据平面；用颜色区分消息与时间同步，不把部署流程编号误读成每次请求路径。

</details>

<a id="ossim-table2-e2e"></a>
### 对读练习：六张图之外，哪张表能验证论文的端到端准确性？

**先看图：** 只看 [F5 机制验证](experimental-sensitivity-reliability.md#ossim-f5) 和 [F6 执行成本与时间窗口](experimental-cost-continued.md#ossim-f6)，能核对论文报告的端到端误差中位数 3.2% 吗？[Table 2（物理 p9）](https://arxiv.org/pdf/2611.29173v1#page=9) 的 155 / 60 又在量什么？

<details><summary>参考答案：表格保留异质指标，图展示机制与趋势</summary>

- §8.2 的 Table 2 才是端到端准确性证据。它将 memcached、Hotel、TPC-C、Redis 与 TPC-DS 等工作负载的七个不同指标对照物理系统值，分别列 stock KVM／Ossim 误差。七个 Ossim 误差按大小排列，中间（第四个）是3.2%；这是所报告指标的中位数，不是七种负载平均，也不是所有请求的百分位数。物理数值列的单位分别可能为 µs、ms、tpmC 和 s，不能直接在同一数值轴上加总。
- memcached 的 p50 为66 µs（表中物理和 Ossim 的显示精度相同）；同一行 Wall/Vtime 的 155 / 60 是宿主运行时间155秒、模拟时间60秒，即每模拟1秒消耗约2.58宿主秒。它不是请求 p50，也不是误差百分比。不同工作负载的模拟时长可以不同。
- §8.3 明确用 F5 隔离调度、内存及通信机制，用 F6 研究模拟成本及 skew bound；当真实硬件参考不可得时，F5 部分子项比较配置模型。F6 中 gem5 CPU 模型未针对该物理处理器校准，作者只作模拟性能比较；§8.2 对照的 gem5 端到端实验在24小时内均未完成，不可以用 F6 的微基准柱替代这些缺失的端到端性能值。

**选图建议：** 当各负载报告不同单位且需要核对绝对参照、误差及运行时长时，保留精确表格；再用图隔离控制变量、展示趋势或权衡。不要把三种证据压成一个归一化性能柱而丢失分母。

</details>

同一 arXiv v1 PDF 的物理 p9（SHA-256 与图库 F1–F6 一致）；表只链接原文，不增加原图或设计卡计数，未运行论文实验。

<a id="gpower-model-transfer"></a>
## 119. G-Power：将跨芯片的模型选择与目标芯片的参数更新分开

先分清 F3 选择哪些来源模型，然后看 F4 如何在目标GPU上调节组系数。二者是功率模型的构建机制，不是目标GPU的物理结构。

### F3：基础功率模型的相似度筛选和加权聚合

[![G-Power F3：上半部对一个目标query与三组key计算余弦相似度并筛选，下半部将保留的模型按相似度聚合。](../gallery/assets/dac-2026-gpower-F3-db307aacb08cf1e1.png)](../gallery/papers/dac-2026-gpower.md#f3)

*样本外原图 · arXiv v1 物理 p4 · CC BY-NC-SA 4.0 · [署名与裁切](../gallery/papers/dac-2026-gpower.md#f3) · [原文](https://arxiv.org/pdf/2608.06870v1#page=4)*

**先看图：** 阈值筛掉的是目标GPU事件，还是某个来源GPU的基础模型？

<details><summary>核对答案与画法</summary>

§3.2.2：同一个目标GPU query与各来源GPU的key比较余弦相似度，按阈值判别informative或uninformative；图中第二组被剔除。下部对应来源的基础模型经softmax归一化相似度加权聚合，而非按事件次序或数据流时钟执行。key与query由微基准生成（§3.2.1），用于迁移相似度；基础模型的训练数据还包含来源GPU的真实工作负载。图不表示物理GPU之间互连、传输权重或实测功率，也不证明第三组的聚合权重大于第一组。

**选图建议：** 在上下两块之间保持来源索引一致，用勾、叉和箭头分清筛选条件及聚合数据，避免将任意连线画成测量流水线。

</details>

### F4：特征组共享可训练系数与固定基础权重

[![G-Power F4：架构事件分组乘以冻结的基础系数，求和后乘各组可训练knob，再加空闲功率截距。](../gallery/assets/dac-2026-gpower-F4-00c582e11f8db185.png)](../gallery/papers/dac-2026-gpower.md#f4)

*样本外原图 · arXiv v1 物理 p4 · CC BY-NC-SA 4.0 · [署名与裁切](../gallery/papers/dac-2026-gpower.md#f4) · [原文](https://arxiv.org/pdf/2608.06870v1#page=4)*

**先看图：** 每个事件的基础参数都被独立训练吗？哪一层系数共享？

<details><summary>核对答案与画法</summary>

§3.3.1–3.3.2：下方事件特征 e_i 与冻结基础系数 p_i 相乘，同组求和为 g_j，再乘可训练的组系数 α_j；各组贡献与可训练截距 p_idle 相加得到 P。训练时保持组内原有系数比例，而非逐事件独立调整。表1划分 SM array、NoC & L2Cache、global memory 三个架构域；进一步对SM域的20个特征进行数据驱动聚类。图中Group0/3/5仅示意，不是固定的硬件分区，也不表示能直接测量每个组的物理瓦数。训练后将 α_j 乘回基础系数形成目标GPU模型，和 F3 来源筛选不是同一个训练步骤。

**选图建议：** 同时画参数冻结与可更新层，保持每组的相同边界和共享系数；公式节点表示数学运算，不用硬件流水级语义解释。

</details>

**对读同源实验：** [F8 消融](experimental-components-continued.md#g-power-f8)分别去掉F3聚合或F4微调，两个变体不是累积阶段；[F7预测散点](experimental-validation.md#g-power-f7)检验结果而不直接证明每个组系数的物理意义。

<a id="step-hierarchical-tiling"></a>
## 120. STeP：从逻辑 tile 到物理 tile

### F18：逻辑分块到物理分块的图变换

[![STeP F18：左边一个矩阵乘 Map，右边分为 Bufferize、Repeat、Streamify、Map 和 Accum，标注逻辑流形状与 tiles。](../gallery/assets/asplos-2026-step-F18-09a3a78b22e38144.png)](../gallery/papers/asplos-2026-step.md#f18)

*固定样本原图 · ASPLOS 2026 作者托管会议版，物理 p19 · CC BY 4.0 · [署名与裁切](../gallery/papers/asplos-2026-step.md#f18) · [原文](https://weiya711.github.io/publications/asplos2026step.pdf#page=19)*

**先看图：** 图左的一个 Map 节点为什么变成图右的多节点流？是增加了真实硬件流水级吗？

<details><summary>核对答案与画法</summary>

附录 B.2：图左逻辑 tile 为 [16,256] 与 [32,256]，输出 [16,32]。图右将其改为适配模型中 16×16 物理计算 tile 的流与张量数据类型；Bufferize、Repeat、Streamify 明示缓冲和重复使用，Map 后 Accum 进行逐元素加法，输出流形状 [4,1,2]、tile [16,16]。左到右的粗箭头是图变换而非一次传输或时间推进。与 §4.5/F8 的 HDL 校验相联系，但图本身没有周期标尺，也没有证明实际硬件中每节点必须是独立流水级。

**选图建议：** 需要解释编译或分块变换时，将前后两张图放在同一画面、保留算子名和逻辑/物理形状，在变换箭头上标语义，不用连续时序箭头暗示实际执行。 [对读 F8 的同配置模拟校验](experimental-tradeoffs.md#step-f8)。

</details>

<a id="parallel-gpu-hardware-and-host"></a>
## 121. Parallel GPU：目标硬件与宿主并行化边界

先看目标GPU和SM内部结构，再去[实验原图](../experimental/credits-arxiv-2025-parallel-gpu.md)确认宿主模拟器花费时间的部分；图中红框不是实验结果。

### F2：目标GPU的SM—互连—内存分区层级

[![F2多SM与互连、含两子分区的memory partition及VRAM；红色轮廓圈选SM。](../gallery/assets/arxiv-2025-parallel-gpu-F2-746c6b7191b6fdd7.png)](../gallery/papers/arxiv-2025-parallel-gpu.md#f2)

*样本外原图 · Parallel GPU · arXiv v1 · 样本外补充 · 物理 p2 · CC BY-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-parallel-gpu.md#f2) · [原文](https://arxiv.org/pdf/2502.14691v1#page=2)*

**先看图：** 红框圈住的SM是并行化对象，是否意味着宿主创建同样数量的线程？

<details><summary>核对答案与画法</summary>

§3：图的上下层级属于目标GPU而非模拟器端的软件实例。各SM连接到共享互连，memory partition分为两个带L2的sub-partition，底端VRAM；省略号表示重复结构，数量需看Table 1（80 SM、24 memory partition），不从画出的格数估计。红框圈选拟并行化的SM；§4.2实际扫描2–24宿主线程，其数量不是80个目标SM。

**选图建议：** 画目标系统总览时先标组件和连接，再以轮廓标指出模型处理区域；宿主线程数量单独说明。

</details>

### F3：SM内部四个重复子核及共享资源

[![F3单SM内四个sub-core，每个含L0/Fetch/Decode/Issue Scheduler/Register File/Execution Units，底部共享资源。](../gallery/assets/arxiv-2025-parallel-gpu-F3-12e0e316a88731a2.png)](../gallery/papers/arxiv-2025-parallel-gpu.md#f3)

*样本外原图 · Parallel GPU · arXiv v1 · 样本外补充 · 物理 p3 · CC BY-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-parallel-gpu.md#f3) · [原文](https://arxiv.org/pdf/2502.14691v1#page=3)*

**先看图：** F3中的四组重复方框表示四个计算阶段，还是同一层级的四个子核？

<details><summary>核对答案与画法</summary>

§3：四个sub-core各自有取指、译码、发射、寄存器与执行单元，底部L1指令缓存、共享执行单元以及L1数据/纹理缓存/Shared Memory属于共享区域。图以包围和重复表示资源层级；内部无阶段连线，不能把竖直排列当作逐级固定周期，也不能把四个sub-core当成宿主OpenMP线程。Algorithm 1在SM层循环调用，F4测量的是宿主软件调用耗时。

**选图建议：** 局部结构放大图保持与总览一致的组件名称；用边界清晰区分私有和共享资源，时序规则另画。

</details>

<a id="hydra-llc-bypass"></a>
## 122. HyDRA：从全系统路径定位控制器中的动态旁路规则

从共享LLC的正常访问路径与蓝色旁路出发，理解训练时的特征分类如何变成在线查表和时间约束。F2/F3提出性能冲突，F5/F6验证特征分离与分布；完整来源与实验图见[独立实验轨](../experimental/credits-arxiv-2026-hydra.md)。

### F1：异构目标SoC的共享LLC、写请求与响应旁路

[![F1八个CPU核、加速器、共享LLC控制器和下一级内存；两条蓝色旁路。](../gallery/assets/arxiv-2026-hydra-F1-c967554e3fa5778c.png)](../gallery/papers/arxiv-2026-hydra.md#f1)

*样本外原图 · HyDRA · arXiv v1 · 样本外补充 · 物理 p1 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-hydra.md#f1) · [原文](https://arxiv.org/pdf/2605.08908v1#page=1)*

**先看图：** 蓝色箭头是到同一缓存的路径吗？哪部分是新增的目标硬件机制？

<details><summary>核对答案与画法</summary>

§I、VI-A：左侧CPU核及其私有L1/L2、加速器的请求队列接入共享LLC控制器；蓝色箭头区分写请求向下一级内存的旁路和从内存返回的响应旁路。请求队列仍有FIFO/ARP仲裁；蓝线并非所有请求必走的路径。作者增强gem5以模拟集成加速器的共享缓存及新增路径；图是目标系统抽象，不是gem5的程序组件图，未给具体周期。

**选图建议：** 概览先画正常数据路径，再用单一强调色表示新增或替代路径；用边界区分物理组件与模拟代码。

</details>

### F4：从加速器trace到RC/RI两条离线聚类流程

[![F4网络拓扑、配置输入模拟器，DRAM读写trace转成两套特征并聚类。](../gallery/assets/arxiv-2026-hydra-F4-a3c19b99e1df153b.png)](../gallery/papers/arxiv-2026-hydra.md#f4)

*样本外原图 · HyDRA · arXiv v1 · 样本外补充 · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-hydra.md#f4) · [原文](https://arxiv.org/pdf/2605.08908v1#page=5)*

**先看图：** F4两条彩色流程的输入从哪来？同一组框是在模拟执行时重复执行吗？

<details><summary>核对答案与画法</summary>

§IV-A–C：模型拓扑及加速器配置进入模拟器生成DRAM读写trace，形成地址级训练样本。在离线RC（重用次数）与RI（重用间隔）两条特征支路中分别聚类；RC单维计数，RI四个区间的频数特征，两支均聚成四类，单次出现者另标无重用。底部轮廓示意四种特征类别，不是F5实测散点；分类映射在在线predictor表中使用，不意味着运行时每次访问都执行K-means。

**选图建议：** 把离线学习与运行时查表画成两个阶段，逐一标注输入trace、特征、类别和输出映射。

</details>

### F7：进度约束到LLC旁路判定的控制器结构

[![F7(a)三段示意epoch和访问分类；(b)进度监视、LERN表、旁路决策及四条路径。](../gallery/assets/arxiv-2026-hydra-F7-05fc930f786b1ace.png)](../gallery/papers/arxiv-2026-hydra.md#f7)

*样本外原图 · HyDRA · arXiv v1 · 样本外补充 · 物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-hydra.md#f7) · [原文](https://arxiv.org/pdf/2605.08908v1#page=8)*

**先看图：** 上半图的三段时间曲线和下半图的4条路径，哪些是示意、哪些是控制／数据关系？

<details><summary>核对答案与画法</summary>

§V：上半图表达三个示例epoch，实际进度相对需求从充足到临近再到不足，阈值改动使两个示例访问走不同的旁路/不旁路路径。这不是采集到的真实时间序列。下半图中APM输出阈值，LERN预测两类reuse类别，决策模块选择写请求路径1/2、响应路径3/4；编号分属两类访问路径，不是一个请求的四个连续周期。底部表为查表结构。

**选图建议：** 同一组合图可用上方小算例解释条件，下方硬件图将编号绑定互斥路径；实测时间序列单独展示。

</details>

### F8：安全裕量估计的条件分支与公式

[![F8在miss rate与进度条件、剩余时间阈值下选择不同的需求估计公式。](../gallery/assets/arxiv-2026-hydra-F8-086695f4bb575e22.png)](../gallery/papers/arxiv-2026-hydra.md#f8)

*样本外原图 · HyDRA · arXiv v1 · 样本外补充 · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-hydra.md#f8) · [原文](https://arxiv.org/pdf/2605.08908v1#page=9)*

**先看图：** 四个带编号的输出是四个循环阶段，还是条件分支的不同终点？

<details><summary>核对答案与画法</summary>

§V-A1：树先判断LLC miss rate和历史进度，再在相应分支比较剩余时间与两个裕量，选定每epoch所需完成的访问数估计公式。输出1–4为互斥条件下的估计，不是依次执行，也不是测量的访问量分布；公式中的剩余时间与每epoch时长是时间量，而输出是访问数量估计。

**选图建议：** 决策树用条件框与清晰YES/NO路径，叶子标结果；明确变量单位，避免把决策树读成流水线。

</details>

### F9：进度区间映射到两类重用阈值的规则矩阵

[![F9各进度区间、BYPASS/DON’T BYPASS类别组合及RI/RC阈值。](../gallery/assets/arxiv-2026-hydra-F9-76f60f9d872c3c25.png)](../gallery/papers/arxiv-2026-hydra.md#f9)

*样本外原图 · HyDRA · arXiv v1 · 样本外补充 · 物理 p10 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-hydra.md#f9) · [原文](https://arxiv.org/pdf/2605.08908v1#page=10)*

**先看图：** 颜色是否代表实际访问比例？每行数值是否可以读成加速器性能？

<details><summary>核对答案与画法</summary>

§V-A3、V-C：表格形式的figure列出不同进度条件下两类簇的旁路选择及阈值；绿色数字对应RC类别，红色数字对应RI类别，-1标无重用。相同类别ID在不同进度行可能被划入不同处理路径；这是设计规则矩阵，色块不表示测量幅度或概率。表中的阈值是类别边界而非周期。

**选图建议：** 离散状态×动作的映射适合规则矩阵，行标条件、列标动作或阈值；颜色代表枚举类别时不要使用连续热图色条。

</details>

<a id="serverlessllm-storage-and-migration"></a>
## 123. ServerlessLLM：从GPU存储层级到请求迁移与调度

用F1交代目标集群、模型加载与LLM推理循环的边界，再用F2 F3 F4 F5分别说明数据表示、场景动机、消息顺序、调度服务。对读 [F6–F12实验原图](../experimental/credits-arxiv-2024-serverlessllm.md)；模型启动延迟与迁移暂停不同于完整请求完成时间。

### F1：GPU serverless集群与LLM推理循环的双层总览

[![F1 controller中的request router与loading scheduler、GPU server内推理进程、存储及推理循环。](../gallery/assets/arxiv-2024-serverlessllm-F1-debcc35bfc34818f.png)](../gallery/papers/arxiv-2024-serverlessllm.md#f1)

*样本外原图 · ServerlessLLM · arXiv v2 · 样本外补充 · 物理 p3 · CC BY-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2024-serverlessllm.md#f1) · [原文](https://arxiv.org/pdf/2401.14351v2#page=3)*

**先看图：** 左侧服务系统与右侧token生成循环，是同一条流水线的前后两个阶段吗？

<details><summary>核对答案与画法</summary>

§2.2：请求路由与模型加载调度属于集群控制面，正常推理在各GPU服务器执行；右侧放大的是推理运算中输入、KV Cache、下一token及EOS循环。底部三个方法框以蓝色虚线关联涉及位置，不表示按箭头先后依次执行，也不是软件模拟器框架。图内存储下载、调度指令和token传递有不同语义。

**选图建议：** 系统概览先交代角色和边界，再局部展开算法；机制贡献用虚线标位置，勿与真实数据流混用。

</details>

### F2：checkpoint三部分表示与分层加载的数据路径

[![F2执行文件、tensor索引、binary分区，经加载子系统、GPU内存和直接地址恢复；底部remote/SSD/pinned/GPU的chunk流水。](../gallery/assets/arxiv-2024-serverlessllm-F2-0591a85ec1786753.png)](../gallery/papers/arxiv-2024-serverlessllm.md#f2)

*样本外原图 · ServerlessLLM · arXiv v2 · 样本外补充 · 物理 p5 · CC BY-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2024-serverlessllm.md#f2) · [原文](https://arxiv.org/pdf/2401.14351v2#page=5)*

**先看图：** 上方索引中的offset从哪里得到？它与下方层级装载的IO线程是什么关系？

<details><summary>核对答案与画法</summary>

§4：checkpoint转换后包含模型执行文件、索引映射和按GPU分区排列的二进制文件；索引记录名字、GPU ID、offset、size，初始化模型后用GPU内存基地址加offset恢复tensor地址。下方展开chunk-based多层加载，remote storage→本地SSD→pinned memory→GPU，线程读取数据并实现并行。索引到tensor地址是元数据映射，不是复制一个tensor的同一条物理通道；图示两个GPU不是系统支持数量上限。

**选图建议：** 格式＋执行组合图中用清晰边界区分持久表示、运行时对象及加载通路，显式标出元数据与数据流。

</details>

### F3：固定双服务器场景的四种策略示意时间轴

[![F3两服务器GPU/DRAM/SSD模型状态与availability、locality、preemption、live migration四种时间线。](../gallery/assets/arxiv-2024-serverlessllm-F3-d438ec4f5a80b52e.png)](../gallery/papers/arxiv-2024-serverlessllm.md#f3)

*样本外原图 · ServerlessLLM · arXiv v2 · 样本外补充 · 物理 p6 · CC BY-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2024-serverlessllm.md#f3) · [原文](https://arxiv.org/pdf/2401.14351v2#page=6)*

**先看图：** 何时只改变模型所在位置，何时会中断正在执行的模型A？打勾是否意味着测试集里100%请求成功？

<details><summary>核对答案与画法</summary>

§5.1：示例S1 GPU空闲但Model B在SSD；S2运行A、B在DRAM。仅看可用资源在S1加载B；只看本地性则等待S2上的A完成。preemption令A中断并在S1加载重算，迁移支持方案先在S1加载A再迁移，S2执行B。右栏勾叉属于作者对这个设定的相对时延示意，不是成功比例、实测毫秒或普遍优劣排行。

**选图建议：** 机制动机适合固定初态、横向并排策略；用事件和依赖说明差异，若给出性能结论另用实测图。

</details>

### F4：请求路由、加载调度与源/目标服务器迁移消息时序

[![F4四实体纵向时间轴、七个标注事件、迁移时间及迁移影响区间。](../gallery/assets/arxiv-2024-serverlessllm-F4-6e0555f4fbc712af.png)](../gallery/papers/arxiv-2024-serverlessllm.md#f4)

*样本外原图 · ServerlessLLM · arXiv v2 · 样本外补充 · 物理 p7 · CC BY-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2024-serverlessllm.md#f4) · [原文](https://arxiv.org/pdf/2401.14351v2#page=7)*

**先看图：** 完整迁移时间与用户可感知的暂停时间，为什么图中画成两个区间？

<details><summary>核对答案与画法</summary>

§5.3：1在目标服务器加载A；2/3源收到迁移请求并把中间token发目标以重建KV cache；4目标处理恢复；5源停下当前推理后把全部token返回并标迁移；6调度器释放源模型资源，7路由器更新到目标继续推理。文中2–4可能多轮，源侧在恢复计算期间仍可生成token。左边整体迁移时间与右边推理中断影响不是同一指标；图未声明绝对比例或周期。

**选图建议：** 消息序列图显式标出参与者、循环、交接和观察到的暂停边界；不能凭箭头长度读延迟。

</details>

### F5：启动时间感知的调度器、状态存储和候选GPU

[![F5 controller中router、两类时间估计器、server task queues、可靠KV状态与三台目标服务器。](../gallery/assets/arxiv-2024-serverlessllm-F5-e402c72c07becb8f.png)](../gallery/papers/arxiv-2024-serverlessllm.md#f5)

*样本外原图 · ServerlessLLM · arXiv v2 · 样本外补充 · 物理 p8 · CC BY-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2024-serverlessllm.md#f5) · [原文](https://arxiv.org/pdf/2401.14351v2#page=8)*

**先看图：** 图中A/B标签位于GPU与DRAM/SSD的何处？调度器估计的时间是否等于实测启动时间？

<details><summary>核对答案与画法</summary>

§6–6.2：调度器维护各服务器和GPU、DRAM、SSD状态，分别估计模型加载及迁移时间，并使用按服务器组织的加载任务队列。Model A/B/C在不同服务器的各层存放，A/B圆标对应候选位置或动作的说明，不是硬件地址/时间标签。加载时间估计考虑排队、模型尺寸和带宽（§6.1）；迁移时间估计与token恢复有关。最终实际启动及停顿指标要到F8–F12验证。

**选图建议：** 系统控制器图将决策组件、持久状态、队列与目标系统分开，给状态更新与任务发送各自标签。

</details>

<a id="occamy-offload-from-topology-to-phases"></a>
## 124. Occamy：从64/512位硬件互连到offload阶段剖析

从F2层级目标系统图辨认主核、簇、互连与scratchpad，再读F3端到端的九阶段示意与F4–F6局部机制。F3图注声明按观察定性绘制，不能量化其条长；[F7–F12实验轨](../experimental/credits-arxiv-2025-occamy-offload.md)才是周期级RTL模拟记录及解析模型对照。

### F1：GIC规范中的中断分发抽象

[![F1 Distributor、Redistributor、CPU interface与处理元素PE的抽象连接。](../gallery/assets/arxiv-2025-occamy-offload-F1-5b0f3acc48a676c5.png)](../gallery/papers/arxiv-2025-occamy-offload.md#f1)

*样本外原图 · Occamy Offload · arXiv v1 · 样本外补充 · 物理 p3 · CC BY-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-occamy-offload.md#f1) · [原文](https://arxiv.org/pdf/2505.05911v1#page=3)*

**先看图：** 这张图是本文Occamy的硬件总览，还是已有中断架构的背景？

<details><summary>核对答案与画法</summary>

§2.3结合ARM GIC架构规范描述标准中断分发，左侧Distributor、Redistributor与右侧CPU接口/处理元素给出抽象连接。并非Occamy中使用的CLINT/MCIP路径，也不是对特定ARM芯片物理布线或中断延迟的测量。正文引用了规范，图内无独立第三方图源署名。

**选图建议：** 用于背景对照的组件示意应标明其所属架构和抽象范围；目标系统另画，不混淆不同平台。

</details>

### F2：主机与加速器簇、窄/宽互连分层的目标硬件

[![F2 CVA6、64/512bit AXI XBAR、scratchpad、多个quadrant与cluster的分层展开。](../gallery/assets/arxiv-2025-occamy-offload-F2-b69dd78834907b3a.png)](../gallery/papers/arxiv-2025-occamy-offload.md#f2)

*样本外原图 · Occamy Offload · arXiv v1 · 样本外补充 · 物理 p4 · CC BY-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-occamy-offload.md#f2) · [原文](https://arxiv.org/pdf/2505.05911v1#page=4)*

**先看图：** 64b和512b连线分别服务什么类型的请求？省略号究竟省略了哪些层级？

<details><summary>核对答案与画法</summary>

§3.1：文中配置单CVA6加288个Snitch核，32簇组织为8个quadrant，每quadrant四簇。每簇共享TCDM由32个4KiB bank组成，有8个计算核与DMA用途的核；64位narrow网络处理配置和常规数据访问，512位wide网络服务宽数据及I$/DMA等。图用嵌套边界放大cluster内部；宽度是总线位宽，不代表实测带宽。

**选图建议：** 对多层硬件先画完整层级再展开重复单元；用边界、省略号和明确位宽注释，避免把标称通路宽度当作吞吐。

</details>

### F3：按观察定性绘制的offload A–I阶段时序

[![F3 2簇Occamy 19条hart轨道，A–I阶段及虚线中断延迟、红色barrier。](../gallery/assets/arxiv-2025-occamy-offload-F3-b3566b39c99a4088.png)](../gallery/papers/arxiv-2025-occamy-offload.md#f3)

*样本外原图 · Occamy Offload · arXiv v1 · 样本外补充 · 物理 p5 · CC BY-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-occamy-offload.md#f3) · [原文](https://arxiv.org/pdf/2505.05911v1#page=5)*

**先看图：** F3条带长短能否直接读取实际纳秒？虚线和红线分别表示什么？

<details><summary>核对答案与画法</summary>

图注明确Segments drawn to qualitatively reflect actual observations；图中Hart0是host，其他轨道为两簇执行资源，A–I对应发送job信息、唤醒、获取指针／参数／操作数、执行、写回、完成通知、host恢复。虚线示意中断触发与接收延迟，红线为同步barrier。不同hart开始位置非同时，但无定量时间刻度，不能用像素长短推导速度比；F11是RTL模拟的阶段运行时间统计。

**选图建议：** 定性时序图按角色对齐泳道，显式标依赖、同步及阶段颜色；若非比例时间，清楚声明不可数字读数。

</details>

### F4：4×4 AXI交叉开关的地址解码及多路选择

[![F4 四master/slave、address decode、axi demux/mux及彩色互连。](../gallery/assets/arxiv-2025-occamy-offload-F4-f3e8b7d4016ba444.png)](../gallery/papers/arxiv-2025-occamy-offload.md#f4)

*样本外原图 · Occamy Offload · arXiv v1 · 样本外补充 · 物理 p6 · CC BY-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-occamy-offload.md#f4) · [原文](https://arxiv.org/pdf/2505.05911v1#page=6)*

**先看图：** 彩色线是否说明四种传输同时发生？

<details><summary>核对答案与画法</summary>

§4.2：master连接slave port，目标端slave连接master port；解码依据请求地址与地址映射选择目标，demux转发、mux仲裁。彩色线显示结构连接而非记录某一周期同时活跃的四组事务。作者基于现有XBAR架构讨论多播扩展；图不提供吞吐、拥塞或实际布线信息。

**选图建议：** 局部互连图明确端口方向与选择模块；连接用颜色区分时注明只是结构，不示意实测并发。

</details>

### F5：地址位域和mask的多地址编码算例

[![F5 32位address和mask的位域示意，quadrant idx与cluster idx分别括出。](../gallery/assets/arxiv-2025-occamy-offload-F5-6adbc3865b847ccf.png)](../gallery/papers/arxiv-2025-occamy-offload.md#f5)

*样本外原图 · Occamy Offload · arXiv v1 · 样本外补充 · 物理 p6 · CC BY-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-occamy-offload.md#f5) · [原文](https://arxiv.org/pdf/2505.05911v1#page=6)*

**先看图：** 掩码位为1是将该位固定为1，还是允许多个匹配地址？

<details><summary>核对答案与画法</summary>

§4.2：在文中多播写请求的编码中，mask为1的地址位被视为不关心，在匹配目的地址时可取0或1。因此用mask表达多个在相关位不同的目的位置。图中quadrant和cluster字段展示Occamy的地址空间布局，不是二进制统计，也不是通用地址位域规范。

**选图建议：** 位域算例用上下两行同位对齐、括号标字段；写明mask语义并联系实际地址解码模块，勿用流程箭头替代位级对照。

</details>

### F6：job completion unit的寄存器与计数比较逻辑

[![F6 Offload、Arrivals、MSIP寄存器和写入、比较与完成标志电路逻辑。](../gallery/assets/arxiv-2025-occamy-offload-F6-c2905b4c02c20757.png)](../gallery/papers/arxiv-2025-occamy-offload.md#f6)

*样本外原图 · Occamy Offload · arXiv v1 · 样本外补充 · 物理 p7 · CC BY-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-occamy-offload.md#f6) · [原文](https://arxiv.org/pdf/2505.05911v1#page=7)*

**先看图：** 这是每个计算核的barrier本体，还是跨簇任务完成后向主机通知的逻辑？

<details><summary>核对答案与画法</summary>

§4.3：host为所选簇数量配置Offload寄存器，各簇完成时使Arrivals计数递增，达到指定数量才标job done；MSIP用于通知host，完成后计数复位以备下一job。图为逻辑电路抽象，寄存器位宽是所选配置的实现细节，没有给出总面积、功耗或时序闭合实测；对读F11(H)的完成通知运行时间。

**选图建议：** 控制电路图说明输入事件、状态寄存器、判断条件与输出信号；性能结论需要阶段实验而不是逻辑结构本身。

</details>

<a id="terapool-shared-l1-and-hbm"></a>
## 125. TeraPool：千核目标硬件的层级互连与内存映射

F1先界定scale-up与scale-out，F2/F4/F5/F6依次从互连原语、PE、Tile与Cluster展开。再沿F7/F8理解主存高带宽接口和地址映射；[F3/F9–F14实验轨](../experimental/credits-arxiv-2026-terapool.md)提供布局布线、模拟传输与指标对照。

### F1：共享L1集群scale-up与多集群scale-out对比

[![F1(a)共享L1/core及本地NoC整体扩容；(b)增加多个集群并由global NoC连接。](../gallery/assets/arxiv-2026-terapool-F1-47a0f13e8da366d4.png)](../gallery/papers/arxiv-2026-terapool.md#f1)

*样本外原图 · TeraPool · arXiv v1 · 样本外补充 · 物理 p2 · CC BY-NC-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-terapool.md#f1) · [原文](https://arxiv.org/pdf/2603.01629v1#page=2)*

**先看图：** 两种方案改变的是核心数还是共享存储可达范围？

<details><summary>核对答案与画法</summary>

§2.1/2.2：scale-up扩大同一共享L1集群、核心与bank都增加；scale-out增加独立集群数，并通过全局NoC交换数据。图中块大小和格数为示意，不代表精确规模、面积比例或延迟。差别在数据共享范围和跨集群复制/同步需求，后续F3及分析比较才提供物理约束证据。

**选图建议：** 并排绘制扩展范式时保持Core/L1/NoC视觉编码一致，突出共享域边界；不要用面积暗示未给出的物理量。

</details>

### F2：Tile Building Block与logarithmic-staged crossbar互连

[![F2 Tile含N计算核、K个L1 bank、O路out-tile端口，上方分级树状互连。](../gallery/assets/arxiv-2026-terapool-F2-4a766bd1a74da3ca.png)](../gallery/papers/arxiv-2026-terapool.md#f2)

*样本外原图 · TeraPool · arXiv v1 · 样本外补充 · 物理 p3 · CC BY-NC-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-terapool.md#f2) · [原文](https://arxiv.org/pdf/2603.01629v1#page=3)*

**先看图：** 上方树的节点是实际存储bank，还是可实例化的路由／仲裁结构？

<details><summary>核对答案与画法</summary>

§3：每个Tile内部N个core及K个分布式bank通过本地crossbar连接，O个端口提供跨Tile互连。上方示意logarithmic-staged互连中routing/arbitration树交错，用组合复用/解复用实现；右侧Hier Interco连接M Tiles。符号是参数化模型，不是最终1024核布局图；端口乘积描述结构，不代表运行时功率/带宽。

**选图建议：** 参数化结构图用符号标重复单元与端口数量，局部树用于解释连接原语；具体实例的数字放在后续图。

</details>

### F4：Snitch Core-Complex中LSU与浮点单元的数据路径

[![F4 FP子系统与Snitch core、scoreboard、out-of-order LSU transaction table的连接。](../gallery/assets/arxiv-2026-terapool-F4-dabe145853cb693d.png)](../gallery/papers/arxiv-2026-terapool.md#f4)

*样本外原图 · TeraPool · arXiv v1 · 样本外补充 · 物理 p6 · CC BY-NC-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-terapool.md#f4) · [原文](https://arxiv.org/pdf/2603.01629v1#page=6)*

**先看图：** 蓝色与橙色箭头代表哪种接口？LSU支持乱序是否表示整个核心都是通用乱序处理器？

<details><summary>核对答案与画法</summary>

§4.1：PE为单发射、单级RISC-V Snitch；FP子系统与整数、取指/译码及LSU分别配合，图例区分data response、data request、instruction cache。事务表用于追踪未完成load/store，scoreboard处理数据相关；LSU可以乱序处理访存事务，不应把该特征扩张为核心支持通用乱序发射。

**选图建议：** 微体系结构局部图用颜色标明确的接口类型；限定功能模块称谓，勿由一个局部特征推断整核调度架构。

</details>

### F5：Tile内计算复合体、TCDM与local/remote互连

[![F5 八个core-complex、共享FP-DIVSQRT、L1 I$、32个TCDM bank及local/remote req-resp X-BAR。](../gallery/assets/arxiv-2026-terapool-F5-3197664f5a75e831.png)](../gallery/papers/arxiv-2026-terapool.md#f5)

*样本外原图 · TeraPool · arXiv v1 · 样本外补充 · 物理 p6 · CC BY-NC-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-terapool.md#f5) · [原文](https://arxiv.org/pdf/2603.01629v1#page=6)*

**先看图：** 本地单周期访问的含义是什么？所有远端读取也都是一周期吗？

<details><summary>核对答案与画法</summary>

§4.2：每Tile八个CC，两个共享FP-DIVSQRT单元；共享L1 I$与32-bank TCDM。local crossbar提供1-cycle本地访问，远端request/response经第二crossbar与更高层互连连接，不能由局部一周期推论远端相同。remote arbiter与端口重复标记体现层级路由资源，非实测访问率。

**选图建议：** 局部结构图同时标私有/共享资源及local/remote边界；时延数字只归属于明确路径与条件。

</details>

### F6：4 Group×4 SubGroup×8 Tile的千核互连层次

[![F6 Cluster层级示意，四Group、每Group四SG、每SG八Tile；8×8/32×32跨层互连及7/9/11周期。](../gallery/assets/arxiv-2026-terapool-F6-c7221211bf7770e7.png)](../gallery/papers/arxiv-2026-terapool.md#f6)

*样本外原图 · TeraPool · arXiv v1 · 样本外补充 · 物理 p6 · CC BY-NC-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-terapool.md#f6) · [原文](https://arxiv.org/pdf/2603.01629v1#page=6)*

**先看图：** 图中的“7/9/11 cycles”是访问所有bank的平均值吗？重复结构如何与1024个PE对应？

<details><summary>核对答案与画法</summary>

§3.2及4.3：每Tile8 PE，8 Tile/SG、4 SG/Group、4 Group/Cluster，总数8×8×4×4=1024。数字表示层级路径的配置延迟；local tile1、同SG3、同Group5、remote Group7/9/11取决于spill registers及频率权衡。图注的layout view为层级连接抽象，不是F10 EDA工具实际PnR布局，也不能据此计算真实负载AMAT。

**选图建议：** 总体拓扑同时保留重复单元的数量、跨层连接和不同路径条件；与物理布局结果分开展示。

</details>

### F7：HBML的分层AXI4与模块化DMA前中后端

[![F7 从系统接口与HBM2E到Group/SubGroup/Tile的分层AXI4，DMA frontend、midend、backend。](../gallery/assets/arxiv-2026-terapool-F7-f5cf728d6020c455.png)](../gallery/papers/arxiv-2026-terapool.md#f7)

*样本外原图 · TeraPool · arXiv v1 · 样本外补充 · 物理 p7 · CC BY-NC-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-terapool.md#f7) · [原文](https://arxiv.org/pdf/2603.01629v1#page=7)*

**先看图：** 一个软件配置DMA是否意味着只有一个物理DMA数据通路？

<details><summary>核对答案与画法</summary>

§5.1/5.2：统一物理地址空间允许程序以单一DMA接口指定源、目的和长度，frontend向midend提交，midend按SubGroup的L1地址边界拆成子任务，backend负责L2与AXI4系统互连之间传输并连接L1 SPM bank。图中的多个backend为分布式数据路径，控制面仍统一。标称接口宽度和master数不等价于F9测量的有效带宽。

**选图建议：** 控制服务与物理执行支路分开画，注明任务拆分与跨层地址边界；估计吞吐需要独立的验证图。

</details>

### F8：混合地址映射与层次访问的零负载周期示意

[![F8(a)顺序／交错L1 bank区域与HBM2E通道映射；(b)local至remote Group的零负载访问路径周期。](../gallery/assets/arxiv-2026-terapool-F8-060e75f62cd32276.png)](../gallery/papers/arxiv-2026-terapool.md#f8)

*样本外原图 · TeraPool · arXiv v1 · 样本外补充 · 物理 p8 · CC BY-NC-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-terapool.md#f8) · [原文](https://arxiv.org/pdf/2603.01629v1#page=8)*

**先看图：** 右半图的随机访问层级延迟是实验直方图，还是拓扑路径的确定性标注？左半的区域说明什么？

<details><summary>核对答案与画法</summary>

§5.4：4MiB L1 SPM默认分512KiB顺序区与3.5MiB交错区，可在设计时配置；顺序区就近分配、交错区分散访问。正文明确右图为随机访问地址时的zero-load latency示意，用层级线条和周期数说明距离，未显示样本频数或负载扫描。不是实测带宽或AMAT分布，也不意味不同地址区域完全没有竞争；对读F9的传输实验。

**选图建议：** 将地址位域／区域与物理bank层级的映射并排呈现；确定性路径周期标明零负载假设，真实负载延迟另用统计图。

</details>

<a id="vr-pipe"></a>
## 127. VR-Pipe：从图形 API 流程到目标 GPU 微架构，再展开两种硬件扩展

先观察 [F2](../gallery/papers/hpca-2025-vrpipe.md#f2) 的图形 API 语义层，再对照 [F4](../gallery/papers/hpca-2025-vrpipe.md#f4) 的 Gaussian 输入与中间表示，[F12](../gallery/papers/hpca-2025-vrpipe.md#f12) 则是目标 GPU 的 SIMT cluster 微架构。三个层次不可互换。F13–F15 以局部机制图解释扩展及运行时过程。固定同版 [实验数据图](../experimental/credits-hpca-2025-vrpipe.md)；图中箭头与色块并非自行测得的性能。

### F2：图形 API 背景流水线与阶段示意图

[![OpenGL 渲染流水线、可编程核与固定功能单元以及中间数据](../gallery/assets/hpca-2025-vrpipe-F2-b08ee575a50c81ef.png)](../gallery/papers/hpca-2025-vrpipe.md#f2)

*固定样本原图 · VR-Pipe · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/hpca-2025-vrpipe.md#f2) · [原文](https://arxiv.org/pdf/2502.17078v1#page=2)*

**先看图：** 蓝、黄两种颜色在 API 流程图里分别代表什么？这就是 VR-Pipe 新硬件吗？

<details><summary>核对答案与画法</summary>

§II 的 F2 是 OpenGL 渲染的背景抽象：蓝色顶点与片段 shader 在可编程核，黄色 primitive assembly、clip/cull、raster、raster operations 在固定功能单元；右侧虚线框展示中间数据或操作细节。不是提出的 VR-Pipe 微架构、也不是实际执行周期。

**选图建议：** 背景流水线可用同一条主路径与少量分支图，颜色承担实现类型，实例框承担输入输出语义。

</details>

### F4：输入表示转换与算法映射流程图

[![Gaussian splatting 经预处理排序、顶点指定、着色、栅格化和混合的中间表示](../gallery/assets/hpca-2025-vrpipe-F4-e49d669d2841a54f.png)](../gallery/papers/hpca-2025-vrpipe.md#f4)

*固定样本原图 · VR-Pipe · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/hpca-2025-vrpipe.md#f4) · [原文](https://arxiv.org/pdf/2502.17078v1#page=4)*

**先看图：** 为什么不能把六个图形小框直接画成六个 GPU 硬件模块？

<details><summary>核对答案与画法</summary>

§III-A：先 CUDA kernels 预处理／深度排序，再以椭圆的 OBB 两个三角形表示 splat，经顶点着色转为 screen-space 顶点、栅格化产生片段、fragment shader 求 alpha、ROP 混合。图中是算法和几何表示的变化，不证明每阶段独立硬件或时间相等；注意 F2 的实现层标签和 F4 数据图形语义不同。

**选图建议：** 数据表示变化主导的流程图，把同一对象在相邻阶段的可辨识实例画出来，不用仅列动作的空方框。

</details>

### F12：目标 GPU SIMT cluster 架构及扩展位置图

[![SIMT cluster 中 VPO Rasterizer PROP ROP SM L2 及蓝色新增扩展](../gallery/assets/hpca-2025-vrpipe-F12-7cfbf719eaea44d5.png)](../gallery/papers/hpca-2025-vrpipe.md#f12)

*固定样本原图 · VR-Pipe · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/hpca-2025-vrpipe.md#f12) · [原文](https://arxiv.org/pdf/2502.17078v1#page=7)*

**先看图：** 读图时蓝色现在仍然等于可编程核吗？SM、ROP、L2 属于何种层次？

<details><summary>核对答案与画法</summary>

§V-A 的 F12 聚焦一个 SIMT cluster（GPC）及与 L2 的连接；图例浅色表示 baseline architecture，蓝色表示扩展 HW。Vertex 输出属性存 L2，VPO/TGC/raster/TC/PROP 经提前终止检查，再送 shader cores 和 CROP。F2 蓝表示可编程核，F12 蓝表示新增硬件，两图颜色不能交叉解码；一个 cluster 不是整个 GPU，箭头也不表示总线带宽。

**选图建议：** 硬件整体图先定绘制边界和基线单元，再突出新增模块并用图例说明；若与背景图复用颜色，须明确是否同义。

</details>

### F13：ROP 内部早终止逻辑与状态位示意图

[![ROP 色彩缓存和 Z 缓存，以及 Alpha Test、Termination Update、Termination Test 的逻辑展开](../gallery/assets/hpca-2025-vrpipe-F13-17f3985615e8200d.png)](../gallery/papers/hpca-2025-vrpipe.md#f13)

*固定样本原图 · VR-Pipe · 物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/hpca-2025-vrpipe.md#f13) · [原文](https://arxiv.org/pdf/2502.17078v1#page=8)*

**先看图：** 三个编号扩展是三个必须按顺序经过的固定时钟阶段吗？

<details><summary>核对答案与画法</summary>

§V-B：CROP 混合后仅在 alpha 新跨越阈值时通知 ZROP，按像素坐标在 stencil 值 MSB 设置终止位；之后待着色片段读该位以提前丢弃。1/2/3 对应逻辑职责和局部框，不代表三个每次都执行的独立周期，图也未给出面积/访问时延。

**选图建议：** 状态更新与后续查询不同时间发生时，先画位置／信号，再展开状态位的读写条件。

</details>

### F14：Quad 合并硬件流水线与缓冲组织图

[![Tile Grid Coalescing、Quad Reorder 与 Shader Core 的硬件位置和 bins、quad registers、merge bitmap](../gallery/assets/hpca-2025-vrpipe-F14-9a40d8a35f6eb5dd.png)](../gallery/papers/hpca-2025-vrpipe.md#f14)

*固定样本原图 · VR-Pipe · 物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/hpca-2025-vrpipe.md#f14) · [原文](https://arxiv.org/pdf/2502.17078v1#page=8)*

**先看图：** 右侧 128-bit merge bitmap 是整个 GPU 的容量，还是图中局部逻辑？

<details><summary>核对答案与画法</summary>

§V-C：TGC 让同一 tile grid 的 primitives 更易同时到达后续 TC；PROP 的 quad reorder unit 在 bin 中找可合并的重叠 quads，设置 merge flags；shader cores 通过 shuffle 与 partial blend 完成合并。框中的 128-bit bitmap 为局部合并信息，不是 GPU 总容量。结合式允许保持顺序的重新分组并不允许任意颠倒 fragment blending 顺序。

**选图建议：** 把数据结构展开图与所在流水线框用编号对应；区分物理缓冲容量和局部标记字段。

</details>

### F15：Warp 内 Quad 合并示意时序图

[![两个四线程 Quad 的 alpha 与 RGB 计算、shuffle、混合和丢弃](../gallery/assets/hpca-2025-vrpipe-F15-295b4240d5362b53.png)](../gallery/papers/hpca-2025-vrpipe.md#f15)

*固定样本原图 · VR-Pipe · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/hpca-2025-vrpipe.md#f15) · [原文](https://arxiv.org/pdf/2502.17078v1#page=9)*

**先看图：** 横轴标 time 却没有周期刻度，可以量出省了几个周期吗？

<details><summary>核对答案与画法</summary>

§V-C：Q1 的 threads 4–7 与 Q0 的 0–3 在标志允许的情况下计算颜色与 alpha，shuffle 传递 RGBA，部分混合得到一个 quad 送 ROP，另一个丢弃。该图说明 warp 内任务先后和合并关系，不是实测波形；无绝对周期尺度，也不能凭图宽推断 GPU 的真实速度收益。

**选图建议：** 示意时序用时间方向与线程行表明依赖，不将块宽当定量时间；测量结果另用坐标与单位。

</details>

<a id="case-verti-channel-hbm"></a>
## 139. VC-HBM：从三维堆叠放大到bank域数据路径

[arXiv v1](https://arxiv.org/pdf/2612.32492v1) 四幅图完整分轨：F1 用三维结构和细粒度路径把物理局部性连接到控制器接口；F2–4 以热仿真结果依次检查机制、负载和联合映射。

### F1：三维堆叠结构及通道内部局部数据路径

[![16通道HBM三维叠层，虚线突出CH3/CU3并放大两个pseudo-channel内四个bank domain与MUX](../gallery/assets/arxiv-2026-verti-channel-hbm-F1-4e3d485fdf7f4f6a.png)](../gallery/papers/arxiv-2026-verti-channel-hbm.md#f1)

*样本外原图 · VC-HBM · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-verti-channel-hbm.md#f1) · [原文](https://arxiv.org/pdf/2612.32492v1#page=2)*

**先看图：** 橙色虚线为什么跟随同一通道穿过多层die？右图是另一个系统还是CH3的放大？零hop是否意味着访存无时延？

<details><summary>核对答案与画法</summary>

§III-A 以16 channels 示意，每个 channel 纵向穿越所有 DRAM dies，对齐 compute die 上的归属 CU；模型评估为32 CUs/VCs。右图 VC-BD 给每个 pseudo-channel 四个 bank domains，各有 column path，通过4:1 mux 共享一个32-bit DQ外部接口；C/A共享，CU3例示本地零 inter-CU fabric hop，不是零 DRAM latency。其他 CU 仍可访问，需经过远端 fabric；容量及 bank count 保持，新增路径并非四倍外部 DQ 宽度。

**选图建议：** 把物理局部性主张画成三维层级及单个路径的放大；虚线或同色追踪同一对象，明确局部/远端边界，不能用示意拷贝数代替仿真配置。

</details>

<a id="case-dama"></a>
## 215. DAMA：先定义延迟，再画仲裁结构与切换时序

F1 将请求到达、变成最老请求与完成三个事件对齐，避免重叠延迟重复求和；F2 展示每请求者独立的两类队列、控制计数器和两个仲裁器；F3 用一条具体的计数器曲线解释何时选择两种仲裁模式。F4–F5再以gem5数据检验单请求/累计处理延迟的边界，说明为什么原理例子要与定量结果分开。

### F1：相互重叠的请求延迟定义时间线

[![四条LTC请求的到达、成为最老请求和完成，分离δ排队与β处理延迟](../gallery/assets/ecrts-2025-dama-F1-9d4d159618718a08.png)](../gallery/papers/ecrts-2025-dama.md#f1)

*样本外原图 · DAMA · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2025-dama.md#f1) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf#page=5)*

**先看图：** 第三个请求有到达和完成，为什么没有β？把四条完整服务时间直接相加能得到任务处理延迟吗？

<details><summary>核对答案与画法</summary>

§3.1/F1：tᵃ为到达，tᵒ为本请求成为本请求者最早到达且仍未完成的LTC请求的时刻，tᶠ为完成。成为最老之前的区间记δ，之后记β；若先于更早请求完成（第三行），则无tᵒ，β=0而δ=tᶠ−tᵃ。β是本文特定的处理延迟定义，不等同于内存芯片实际服务时间。分析关注累计β，避免重叠时间重复计入。

**选图建议：** 以对齐的多行时间轴画清相同事件、重叠和例外，先给分母及精确定义再进入性能曲线；不要把每行长度当可直接相加的独立等待时间。

</details>

### F2：每个请求者独立队列与双仲裁器硬件抽象

[![C1至CM计数器、L/N两类队列、HP与RT Arbiter、Mode Switcher、Selector与Resource](../gallery/assets/ecrts-2025-dama-F2-01be0bb15af187e7.png)](../gallery/papers/ecrts-2025-dama.md#f2)

*样本外原图 · DAMA · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2025-dama.md#f2) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf#page=6)*

**先看图：** 紫色NLTC队列能进入哪个仲裁器？C计数器的连线是数据路径还是选择控制？两个仲裁器是不是同时服务资源？

<details><summary>核对答案与画法</summary>

§3.2/F2：每个请求者分离LTC与NLTC队列；HPA接受两类，RTA仅L队列。每请求者计数器Ci记录相对目标∆i的剩余裕量，Mode Switcher监视计数器并控制Selector，只选相应模式的仲裁输出。图是逻辑层抽象，不提供资源端的实际物理布局、并行端口或请求服务cycle。

**选图建议：** 在硬件结构图中保留数据路径与决策路径，两种请求使用相同颜色语义贯穿队列和仲裁器；在后一张时序图展示控制状态的改变，而非从拓扑推断切换时间。

</details>

### F3：计数器阈值和仲裁模式切换示例

[![Ci随目标时延和完成事件变化，HP/RT模式分段及上限、切换虚线](../gallery/assets/ecrts-2025-dama-F3-65200296eadfdeee.png)](../gallery/papers/ecrts-2025-dama.md#f3)

*样本外原图 · DAMA · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2025-dama.md#f3) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf#page=9)*

**先看图：** 曲线纵轴为负是否表示请求出现负延迟？为何c=0触发RT，而第三个请求的到达没有马上使计数器下降？

<details><summary>核对答案与画法</summary>

§3.4/F3：作者设∆=3、S=4、B=3。Ci由S初始化，有未完成LTC请求时按cycle递减，完成请求时增加∆且封顶S；第三个请求t=6到达但直到t=11才成为最老。t=8耗尽切换RT，t=13完成后Ci>0切回HP。负值是已消耗的裕量，不是负请求延迟。该数值折线是作者演示例，而非gem5轨迹；多请求者任一Ci≤0触发RT，全部>0才回HP。

**选图建议：** 用带有事件、阈值及背景状态区间的折线解读控制方程；明确曲线是否计算示例、日志还是实验，不以有坐标轴判定实验图。

</details>
