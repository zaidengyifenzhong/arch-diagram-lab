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
