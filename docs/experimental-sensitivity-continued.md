# 参数、规模与负载扫描（续）

[实验图鉴总览](experimental-figures.md) · [第一册](experimental-sensitivity.md) · [参数扫描缩略图](experimental-browse-sensitivity.md#browse-sensitivity-cards)

<a id="dcra-f5"></a>
## 原图卡：固定Tile总数时，SRAM容量与带宽配置如何共同变化？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DCRA F5：128与32 tiles/HBM通道，七种SRAM配置的三排相对指标分组柱。](../experimental/assets/arxiv-2023-dcra-F5.png)](../experimental/assets/arxiv-2023-dcra-F5.png)

**F5，物理 p9，arXiv:2311.15443v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-dcra.md#dcra-f5) · [原文](https://arxiv.org/pdf/2311.15443v1#page=9)。

**先看图：** 同样512KB的绿色与橙色柱，是否只改变了SRAM容量？

<details><summary>核对答案与选图建议</summary>

图注与§V-B：全系统固定1024 tiles（32×32），每DCRA chiplet连一个8通道HBM。128 T/C即每通道128 tiles，与32 T/C（每通道32 tiles）相比改变了chiplet数和每tile DRAM带宽；64KB/128 T/C为基线1。三排分别相对TEPS、TEPS/W、TEPS/$。图中各应用仅标R25，正文另有跨R22/R25几何均值描述，不能把后者数值直接当图中Geo。较大SRAM可能提高缓存命中并减少DRAM流量，但图未给出独立命中率或实测带宽。F1的256KB剖面非图中所有配置。

**数据 → 画法：** 离散双变量用一致颜色/纹理的分组柱，分面表示三种指标；固定总规模不等于固定带宽或成本，不可用单因素因果解释。 对读 [DCRA F1/F2/F3/F12](design-organization.md#dcra-hierarchical-torus-package)。

</details>

<a id="dcra-f7"></a>
## 原图卡：频率翻倍后吞吐是否仍线性增长？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DCRA F7：四档PU频率，WK/R22分组的吞吐和能效柱状图。](../experimental/assets/arxiv-2023-dcra-F7.png)](../experimental/assets/arxiv-2023-dcra-F7.png)

**F7，物理 p9，arXiv:2311.15443v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-dcra.md#dcra-f7) · [原文](https://arxiv.org/pdf/2311.15443v1#page=9)。

**先看图：** 2GHz比1GHz高一倍，Geo两柱是否也相差一倍？

<details><summary>核对答案与选图建议</summary>

图注与§V-B/C：64×64 tiles，每tile 1 PU、512KB SRAM；250MHz基准1，四档PU频率。正文指出性能到1GHz近线性，多数应用之后趋于饱和；2GHz相对1GHz的Geo提升38%，并非相对250MHz仅38%；WCC的R22仍近线性，不能说所有应用均饱和。能效下排纵轴截断约0.75而非0，柱高不可直接当比例；性能、能效均为模型结果，并非芯片DVFS测量。预硅最高频率需要硬件设计支持。

**数据 → 画法：** 多档离散配置用分组柱，标注归一化基准和固定资源，保留不同负载的反例；同类性能增长可用参照线辅助，但不把相对频率等同于实测时间。 对读 [DCRA F1/F2/F3/F12](design-organization.md#dcra-hierarchical-torus-package)。

</details>


<a id="obnocs-f12"></a>
## 原图卡：逐级改变保护范围，三种资源的绝对值如何展示？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ObNoCs F12：三种SoC在级别0–4的功率、ALM数量、逻辑寄存器数量分组柱。](../experimental/assets/arxiv-2023-obnocs-F12.png)](../experimental/assets/arxiv-2023-obnocs-F12.png)

**F12，物理 p16，arXiv:2307.05815v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-obnocs.md#obnocs-f12) · [原文](https://arxiv.org/pdf/2307.05815v1#page=16)。

**先看图：** 同一级别下三种SoC的柱子相近，能否直接推断相同的面积开销？

<details><summary>核对答案与选图建议</summary>

Table 1将等级0/I/II/III/IV对应0/2/4/8/16个router，而非等距增加的router数。F12三排不是同一单位：W、ALM数量和逻辑寄存器数量；各等级为不同router选择组合的算术均值（正文），原图无离散度标注。作者采用Quartus资源报告，ALM和逻辑寄存器代表FPGA资源，不是ASIC面积或相互独立而可相加的资源。功率柱也不等于实测工作负载能耗。

**数据 → 画法：** 用分组三面板展示不同单位的绝对量；级别标签为有序离散配置，注明实际配置与聚合方式。 对读 [F1/F2拓扑与局部逻辑](design-organization.md#obnocs-topology-switch) · [F13另一种表示](#obnocs-f13)。

</details>


<a id="obnocs-f13"></a>
## 原图卡：绝对资源趋势如何转换成有符号开销比例？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ObNoCs F13：MultiSoC/LUTSoC/FlashSoC分面，功率、逻辑寄存器、ALM相对开销折线。](../experimental/assets/arxiv-2023-obnocs-F13.png)](../experimental/assets/arxiv-2023-obnocs-F13.png)

**F13，物理 p16，arXiv:2307.05815v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-obnocs.md#obnocs-f13) · [原文](https://arxiv.org/pdf/2307.05815v1#page=16)。

**先看图：** 绿色折线为负，而蓝色为正，哪个结论能从F12进一步确认？

<details><summary>核对答案与选图建议</summary>

正文以各自未保护SoC为基准。F13以(资源量−基线)/基线表达百分比，负值是寄存器使用量减少，不是总面积下降；ALM内部包含寄存器，综合优化可能引起资源映射变化。第三面板纵轴范围与前两面板不同，不能横向比较线段斜率而忽略刻度。作者报告平均ALM+5.68%、功率+2.41%、寄存器−23.46%，不能相加为总资源开销；图非安全强度或ASIC实测结果。

**数据 → 画法：** 若关心相对代价，把原始单位分图转换成同定义百分比，零线与正负均保留，注明基线及不同分面轴范围。 对读 [F1/F2拓扑与局部逻辑](design-organization.md#obnocs-topology-switch) · [F12另一种表示](#obnocs-f12)。

</details>

<a id="obnocs-f14"></a>
## 原图卡：同一纵轴能否混用未标单位的Slack与关键路径百分比？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ObNoCs F14：LUTSoC各保护级别的Slack与Critical Path Overhead折线。](../experimental/assets/arxiv-2023-obnocs-F14.png)](../experimental/assets/arxiv-2023-obnocs-F14.png)

**F14，物理 p17，arXiv:2307.05815v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-obnocs.md#obnocs-f14) · [原文](https://arxiv.org/pdf/2307.05815v1#page=17)。

**先看图：** 红线11.27与绿线95.75可以相减为84.48个百分点吗？

<details><summary>核对答案与选图建议</summary>

F14仅为LUTSoC。横轴等级0–4对应Table 1的0、2、4、8、16个router，是离散等级而非线性router数；绿色为相对关键路径开销（0、14.08、24.23、73.45、95.75%），红色Slack图例未标单位，图和相邻正文不足以确认其单位或符号约定。两个序列共用纵轴Timing Parameters，但不能将红线解读为百分比，更不能相减或直接比较增长幅度。正文称结果来自Quartus Timing Analyzer报告，脚注4明确为pre-synthesis估计、尚需FPGA实现与后综合时序对照；不是实测端到端时延或安全强度。

**数据 → 画法：** 当同一配置下有不同单位的指标，宜分别分面并明确轴单位、基准及估计阶段；若单位缺失，保留缺口，不擅填ns或%。 对读 [F12绝对资源](#obnocs-f12) 与 [F13相对资源开销](#obnocs-f13)。

</details>


<a id="dcra-f10"></a>
## 原图卡：队列容量扫描怎样标注倍率与固定基准？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DCRA F10：WK/R22五应用，OQ2容量相对OQ1的1、4、8、16、32倍分组柱。](../experimental/assets/arxiv-2023-dcra-F10.png)](../experimental/assets/arxiv-2023-dcra-F10.png)

**F10，物理 p11，arXiv:2311.15443v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-dcra.md#dcra-f10) · [原文](https://arxiv.org/pdf/2311.15443v1#page=11)。

**先看图：** SPMV的收益明显，能否把32倍容量说成32倍吞吐？

<details><summary>核对答案与选图建议</summary>

图注及§V-E：固定64×64 tiles、1 PU/tile、512KB SRAM/tile，OQ1为12条任务调用消息，改变OQ2/OQ1并以相等容量为基线1。横轴各组WK/R22，R22平均32条边/顶点、WK为25（正文）；比值只代表队列槽数配置，而非字节或执行次数。WK中个别配置低于1，SPMV收益较突出，不能宣称所有任务都单调加速。HISTO仅两项任务、两者间仅一OQ，作者明确不绘；缺项不是零收益。

**数据 → 画法：** 离散容量倍率用分组柱；注明基线、槽数单位及固定资源，说明不适用的缺项。 对读 [DCRA F1/F2/F3/F12](design-organization.md#dcra-hierarchical-torus-package) · [F9能耗构成](experimental-components.md#dcra-f9)。

</details>


<a id="dcra-f11"></a>
## 原图卡：固定数据规模的强扩展，为什么吞吐与成本效率要分开看？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DCRA F11：R26固定规模六应用，网格规模对吞吐、带宽、能效、成本及总消息跳数的对数曲线。](../experimental/assets/arxiv-2023-dcra-F11.png)](../experimental/assets/arxiv-2023-dcra-F11.png)

**F11，物理 p11，arXiv:2311.15443v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-dcra.md#dcra-f11) · [原文](https://arxiv.org/pdf/2311.15443v1#page=11)。

**先看图：** 规模增大时绿色上升、蓝色下排却下降，能否据此认为链路速度变慢？

<details><summary>核对答案与选图建议</summary>

图注与§V-E：R26固定数据集，横轴是DCRA grid中的并行PU/tile数量（1024至2^16一PU/tile配置），不是芯粒数或数据集大小。上排TEPS、Operations/s、平均片上内存带宽Bytes/s；下排TEPS/$、TEPS/Watt、整次执行NoC消息总跳数。各排共用对数数值轴但量纲不同；总跳数不是每个消息的hop count，更不是延迟。正文指出末点数据适配32GB SRAM、HBM关断，能耗转移与F9相呼应；效益取舍来自模拟和成本模型，不能将不同单位的曲线垂直差解释为性能差。

**图注核对：** 图注与正文谈及FLOPs/s，图例却写TEPS和Operations/s，不单列FLOPs/s；§IV定义TEPS为遍历边数或任务相应元素数/秒，不等于浮点运算数。上下排绿色符号分别代表带宽和整次消息总跳数，必须重读各排图例。

**数据 → 画法：** 固定工作量强扩展用带实际规模的横轴、对数坐标和同应用分面；区分速率、每瓦/每美元比值与整次计数，另给单位。 对读 [DCRA F1/F2/F3/F12](design-organization.md#dcra-hierarchical-torus-package) · [F9能耗构成](experimental-components.md#dcra-f9)。

</details>


<a id="nugget-f4"></a>
## 原图卡：线程数改变时，归一化耗时的参照也改变了吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Nugget F4：NPB七程序按1、4、8、16线程分组的区间分析slowdown。](../experimental/assets/hpca-2026-nugget-F4.png)](../experimental/assets/hpca-2026-nugget-F4.png)

**F4，物理 p8，arXiv:2509.02873v2，固定样本论文的独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-nugget.md#nugget-f4) · [原文](https://arxiv.org/pdf/2509.02873v2#page=8)。

**先看图：** 4线程ft比1线程更高，能直接说相对各自产生了多少开销吗？

<details><summary>核对答案与选图建议</summary>

§IV-A3明确使用NPB Class D与1、4、8、16线程，所有开销统一除以原程序单线程执行时间；这不同于F2的Class A（4线程）及F3的Class C。上排1/4、下排8/16，虚线分隔线程档，纵轴均以相同尺度展示。ft与mg随线程数增加明显上升，而bt、cg、lu、sp低且变化不大。可观察分析耗时变化与同步成本线索，不能推断目标硬件执行变慢，也不能把F4值当作相对每档线程原程序的倍率。

**数据 → 画法：** 参数扫描分组以共用参照时间为前提；把线程数、输入与基线写清，保留非单调和小变化的负载。 对读 [F2/F3区间分析开销](experimental-cost-continued.md#nugget-f2)。

</details>


<a id="dcra-f6"></a>
## 原图卡：PU总数不变，合并Tile为什么仍可能损失能效？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DCRA F6：三种PU/Tile粒度，WK/R22六应用的吞吐与能效分组柱。](../experimental/assets/arxiv-2023-dcra-F6.png)](../experimental/assets/arxiv-2023-dcra-F6.png)

**F6，物理 p9，arXiv:2311.15443v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-dcra.md#dcra-f6) · [原文](https://arxiv.org/pdf/2311.15443v1#page=9)。

**先看图：** 黄色方案的PAGE吞吐较高，是否因为系统配置了16倍的PU？

<details><summary>核对答案与选图建议</summary>

图注与§V：固定64×64 PU、相同chiplet数、总SRAM及二分带宽；1/4/16 PU每tile对应64×64、32×32、16×16 tiles，合并粒度同时改变局部SRAM及网络资源组织。以1 PU/tile为基准，PAGE吞吐增益大，但每瓦吞吐下降；不能将吞吐收益解释为增加PU总数或等同于能效收益。来自模拟与模型，不是硅片测量。 图中PAGE的黄色柱接近2.5倍（WK），能效却小于0.5倍；正文将取舍与更大的tile中PU到存储bank距离、延迟及功耗联系起来，而图本身并未独立测量这些中间因素。图注固定的是系统总资源，而非每tile资源；若只从单tile结构推算整机吞吐，会误读实验控制变量。

**数据 → 画法：** 离散硬件组织方案用共用图例的分面柱状图，同时标注不变量及随配置变化的资源；用吞吐与每瓦吞吐两排揭示取舍，避免仅展示加速比。 对读 [F5容量与通道](#dcra-f5) · [F7频率扫描](#dcra-f7) · [F2/F3系统结构](design-organization.md#dcra-hierarchical-torus-package)。

</details>

<a id="balboa-f4"></a>
## 原图卡：RDMA消息尺度扫描如何区分吞吐率与单次延迟？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BALBOA F4：READ和WRITE分行，吞吐曲线和延迟分组柱分列，三种端点组合。](../experimental/assets/osdi2026-balboa-F4.png)](../experimental/assets/osdi2026-balboa-F4.png)

**F4，物理 p8，arXiv:2507.20412v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-osdi2026-balboa.md#balboa-f4) · [原文](https://arxiv.org/pdf/2507.20412v1#page=8)。

**先看图：** WRITE吞吐在32KiB附近饱和，为何不能用吞吐的倒数推出同一大小的延迟？

<details><summary>核对答案与选图建议</summary>

§6–6.1：100G交换网络，FPGA、Mellanox NIC及混合端点；MTU设4K。横轴是传输缓冲区字节数（2的幂），不是逐包大小，READ和WRITE横轴终点也不同。吞吐为连续64缓冲区批次，延迟为单缓冲区反复发送并轮询完成，两者测量流程不同。图注为100次重复的均值，误差条P5/P95（Mellanox至Mellanox吞吐例外），不是95%置信区间或P99；约100G是链路级别，图轴为MB/s，不能把二者数值直接相等。WRITE在32kB附近接近平台上限，而中等READ消息的差异明显。

**数据 → 画法：** 输入尺度跨数量级时可用2的幂横轴；同一对端编码跨图一致，操作与单位分面；均值与分位数误差条需说明重复次数、异常例外和测量负载。 对读 [F2/F3硬件收发流水线与配套模块](design-organization.md#balboa-rx-tx-state)。

</details>

<a id="bodega-f9"></a>
## 原图卡：读请求CDF怎样展示写干扰和站点混合造成的阶梯？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Bodega F9：WAN环境同一key，三种写比例下的读延迟CDF及独立写延迟CDF。](../experimental/assets/osdi2026-bodega-F9.png)](../experimental/assets/osdi2026-bodega-F9.png)

**F9，物理 p10，arXiv:2509.07158v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-osdi2026-bodega.md#bodega-f9) · [原文](https://arxiv.org/pdf/2509.07158v1#page=10)。

**先看图：** 蓝色曲线在约0.8处出现平台，能否说这些点来自一个站点内部的延迟分布？

<details><summary>核对答案与选图建议</summary>

§6.2：WAN设置50个客户端，过滤到一个特定key，每个站点均贡献20%样本，CDF因此是跨站点混合分布；80%近端读取不能推出每个单站点都有80%近端读。前三列分别10%、1%、0%写的读分布；第四列写延迟跨不同负载相近，作者独立呈现，不能按四列当成同一种负载。横轴均ms，但各列范围不同。10%写时两种Quorum Leases退化到leader lease水平，Bodega仍有非本地SC客户端的20%例外。CDF纵轴是累计比例、不是吞吐或误差条；尾部不同不等于正确性差异。

**数据 → 画法：** 对相同延迟统计量按干扰条件分面，方法样式保持一致；注明CDF抽样范围与权重、读写分离、横轴范围和尾部。 对读 [F2/F3租约与分类机制](design-organization.md#bodega-lease-classification)。

</details>

<a id="bodega-f11"></a>
## 原图卡：写比例扫描如何显出本地读收益在什么条件下消失？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Bodega F11：四种协议总吞吐随写比例1%–50%的变化。](../experimental/assets/osdi2026-bodega-F11.png)](../experimental/assets/osdi2026-bodega-F11.png)

**F11，物理 p10，arXiv:2509.07158v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-osdi2026-bodega.md#bodega-f11) · [原文](https://arxiv.org/pdf/2509.07158v1#page=10)。

**先看图：** 若PQR曲线近水平，而Bodega明显下降，能否得出PQR在所有写比例上都更好？

<details><summary>核对答案与选图建议</summary>

§6.2固定WAN环境与128B值，写比例从1%到50%，纵轴是aggregate throughput（千请求/s），横轴对数尺度。PQR（+ Ldr Ls）较平，Bodega及两种Quorum Leases随写干扰增强下降，但多数观测点Bodega仍领先。曲线反映该混合负载下总体吞吐，不是单独读吞吐、网络带宽或协议正确性；不外推0%写、100%写或任意跨数据中心网络。

**数据 → 画法：** 以对数自变量的多方案曲线比较干扰参数，固定其他关键设置；同时保留基线与退化条件，不把变化斜率等同绝对排名。 对读 [F2/F3租约与分类机制](design-organization.md#bodega-lease-classification)。

</details>

<a id="bodega-f12"></a>
## 原图卡：改变每请求数据量，能否把吞吐变化归因于写比例？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Bodega F12：四种协议总请求率随value size的变化，图例与相邻F11共用。](../experimental/assets/osdi2026-bodega-F12.png)](../experimental/assets/osdi2026-bodega-F12.png)

**F12，物理 p10，arXiv:2509.07158v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-osdi2026-bodega.md#bodega-f12) · [原文](https://arxiv.org/pdf/2509.07158v1#page=10)。

**先看图：** F12的蓝线在大value处下降，是否能把它与F11拼成一条写比例曲线？

<details><summary>核对答案与选图建议</summary>

§6.2固定写比例5%，改变value size，横轴标32/128/512/2K/8K且为对数尺度，纵轴为千请求/s。小value时影响不明显，大value因写变慢与较大读响应传输导致请求率下降。F11固定128B而扫描写比例，是独立实验；F12不自带重复图例，沿用[同页F11方法编码](experimental-sensitivity-continued.md#bodega-f11)，不能换指标或把两条曲线合成单一因果关系。请求数每秒不是字节数每秒。

**数据 → 画法：** 多个敏感性图分别控制变量，标清固定条件、坐标与共用图例；保留原图的共享图例关系而不自行补画。 对读 [F2/F3租约与分类机制](design-organization.md#bodega-lease-classification)。

</details>

<a id="bodega-f14"></a>
## 原图卡：增加响应者时，如何用分组柱显示读写代价的反向变化？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Bodega F14：WI为起始响应者，逐步增加MA/SC/APT/UT后的读写平均毫秒与离散性。](../experimental/assets/osdi2026-bodega-F14.png)](../experimental/assets/osdi2026-bodega-F14.png)

**F14，物理 p11，arXiv:2509.07158v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-osdi2026-bodega.md#bodega-f14) · [原文](https://arxiv.org/pdf/2509.07158v1#page=11)。

**先看图：** 横轴+SC表示仅有SC负责读，还是在WI和MA基础上继续加入SC？

<details><summary>核对答案与选图建议</summary>

§6.3：WAN全客户端10%写负载，WI始终leader；横轴为累计响应者集合，按WI、+MA、+SC、+APT、+UT递增，所有键用同一集合。更多本地响应者使平均读延迟下降，写需要覆盖更多响应者而代价上升。正文明确平均值与标准差，不是P99或置信区间；此处集合大小与地理位置一起变化，不能归因为节点数这个单一变量。

**数据 → 画法：** 离散且有累积语义的配置用分组柱，明确集合增量、平均/标准差及受控负载；不要把累积集合写成独立类别。 对读 [F2/F3租约及分类机制](design-organization.md#bodega-lease-classification)。

</details>

<a id="bodega-f15"></a>
## 原图卡：固定响应者集合后，键覆盖率参数怎样解释读写权衡？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Bodega F15：局部读启用键比例0–100%，读写平均毫秒及阴影。](../experimental/assets/osdi2026-bodega-F15.png)](../experimental/assets/osdi2026-bodega-F15.png)

**F15，物理 p11，arXiv:2509.07158v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-osdi2026-bodega.md#bodega-f15) · [原文](https://arxiv.org/pdf/2509.07158v1#page=11)。

**先看图：** 60%覆盖率是否表示60%的请求都是读请求？

<details><summary>核对答案与选图建议</summary>

§6.3：重复F14的10%写实验，但响应者集合固定为F7(a)，改变启用本地读的key占比。横轴为键范围覆盖率，不是读比例、命中率或副本比例；纵轴是集群平均读写延迟，正文报告标准差，图中用对应颜色阴影呈现。写代价总体上升、读均值总体下降，但局部不严格单调，不能据此定义所有负载下的最优覆盖率。

**数据 → 画法：** 连续或有序比例参数用带标准差阴影的双曲线，明确分子分母与固定配置；与另一个扫描分开，保留局部反例。 对读 [F2/F3租约及分类机制](design-organization.md#bodega-lease-classification)。

</details>

<a id="uctrace-f8"></a>
## 原图卡：节点规模与计算任务放置变化时，怎样展示多视角的通信集中？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ucTrace F8：16/8节点和GPU/CPU PME的四组GROMACS通信拓扑视图、NIC放大与NVSHMEM过滤图。](../experimental/assets/ipdps2026-uctrace-F8.png)](../experimental/assets/ipdps2026-uctrace-F8.png)

**F8，物理 p10，arXiv:2602.19084v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2026-uctrace.md#uctrace-f8) · [原文](https://arxiv.org/pdf/2602.19084v1#page=10)。

**先看图：** 底部CPU PME与顶部GPU PME是不是只改了PME设备？最右NVSHMEM图是否表示系统有另一套物理互连？

<details><summary>核对答案与选图建议</summary>

§IV-F：GROMACS water-cut1.0_GMX50_bare/0024运行200迭代；顶部每节点3个NB GPU task与1个PME GPU task（4 MPI tasks），底部4个NB GPU task与1个PME host task（5 MPI tasks），因此设备放置和任务组成一起变化。NIC在总图隐藏、局部图显示，且hcoll初始化低量通信被隐藏，8节点GPU PME另筛NVSHMEM操作。因hpcx已知问题禁用cuda_ipc，作者也禁用CUDA VMM；这些条件使同节点GPU通信可经NIC，不能推广为默认GROMACS或硬件物理路径。16节点采用dc_mlx5，8节点采用rc_mlx5；正文日志显示四组69%–75%节点间通信来自PME任务，多经每节点单个NIC。该百分比来自日志而非线宽估读，不能把节点更多、边更密解读为同比例带宽或效率变化。

**数据 → 画法：** 规模与任务放置用二维分面，总览隐藏细节时明确图例和过滤内容，用相同标注放大NIC关键路径；单独注明不能控制的变量与日志统计。 对读 [F1通信软件层级](design-execution.md#uctrace-layer-paths)及[F2记录/归因](design-execution.md#uctrace-recording-flow)。

</details>

<a id="vla-quantum-f6"></a>
## 原图卡：不同宿主与qubit规模的运行时间和组内加速比

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![VLA Quantum F6：5种线路×3宿主，左轴运行毫秒、右轴性能增益，横轴qubit数。](../experimental/assets/ipdps2026-vla-quantum-F6.png)](../experimental/assets/ipdps2026-vla-quantum-F6.png)

**F6，物理 p8，arXiv:2602.09604v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2026-vla-quantum.md#vla-quantum-f6) · [原文](https://arxiv.org/pdf/2602.09604v3#page=8)。

**先看图：** 三排qubit数的范围是否相同？橙线的倍率是否是A64FX相对Grace的速度？

<details><summary>核对答案与选图建议</summary>

§VII：15面板按线路与宿主组织，Grace 32–36、Graviton 29–33、A64FX 27–31 qubits，容量上限不同。左轴runtime/ms为auto-vec与Qsim-SVE的实测时间；橙线右轴perf. gain是同一宿主同一工作负载的基线时间/优化时间，并非跨机器加速。各机全部核心；Grace除GHZ用4 gate fusion，其余平台与GHZ用3。面板左轴范围相差很大；qubit数增加一位状态向量长度加倍，绝对时间趋势与这一规模相关。平台内倍率有差异，Graviton的向量位宽为Grace两倍但其收益并不更高；不能隔离位宽作为唯一原因，也不能把F2非向量化基线套用到F6。

**数据 → 画法：** 同一平台与同一规模的成对时间柱配组内倍率线，分面标清不同横轴范围及独立纵轴单位；跨平台系统比较要控制问题规模、核心/融合参数，保留绝对时间而不仅画speedup。 与[交错内存和向量寄存器](design-execution.md#vector-register-mapping)对读；这是执行模拟器的ARM宿主耗时，不是量子设备自身的门时延。

</details>

<a id="vla-quantum-f10"></a>
## 原图卡：参数扫描：不同最大融合门数下的归一化运行时间

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![VLA Quantum F10：三台ARM宿主，fused 2/3/4的归一化运行时间柱。](../experimental/assets/ipdps2026-vla-quantum-F10.png)](../experimental/assets/ipdps2026-vla-quantum-F10.png)

**F10，物理 p9，arXiv:2602.09604v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2026-vla-quantum.md#vla-quantum-f10) · [原文](https://arxiv.org/pdf/2602.09604v3#page=9)。

**先看图：** 哪个融合门数最好？三个面板同一横坐标位置一定是同一线路吗？

<details><summary>核对答案与选图建议</summary>

§VII.B：图中每组fused 2都为1，纵轴为归一化runtime（越低越好）。在Grace QRC使用4的柱略低于3，而Graviton QRC使用4的柱约2.4；正文说QRC在Grace使用4得到1.8×加速，但图中这一组相对2/3并不显示1.8×，保留正文与图面的口径差异，不自行补造基线。各平台最佳融合数不一致，如A64FX Grover的2优于3或4。A64FX面板QRC排在GHZ前，与前两面板不同，要按名称对应，不能按第二、第三柱组位置对齐。

**数据 → 画法：** 少数离散配置用成组柱状图，基线明确为1；不同面板保持类别顺序或显著注明不同，横轴名称优先于几何位置。 与[向量状态布局](design-execution.md#vector-register-mapping)及[F6运行时间](experimental-sensitivity-continued.md#vla-quantum-f6)对读。

</details>

<a id="vla-quantum-f11"></a>
## 原图卡：算术强度随融合门数如何变化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![VLA Quantum F11：Grace与A64FX上五种线路的fused 2/3/4算术强度。](../experimental/assets/ipdps2026-vla-quantum-F11.png)](../experimental/assets/ipdps2026-vla-quantum-F11.png)

**F11，物理 p9，arXiv:2602.09604v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2026-vla-quantum.md#vla-quantum-f11) · [原文](https://arxiv.org/pdf/2602.09604v3#page=9)。

**先看图：** 算术强度最大的一根柱是否就是F10耗时最低的配置？

<details><summary>核对答案与选图建议</summary>

§VII.B：作者用FP_OP/MEM_ACCESS测算Arithmetic Intensity，此图没有标FLOP/byte，不能直接当作以实际传输字节定义的Roofline横轴。融合减少遍历次数但会增加临时加载缓冲区和计算成本；例如A64FX QRC的fused 4算术强度高于3，而F10的运行时间也更高。仅凭AI上升不能证明程序已算力受限或性能一定提升；正文提出匹配machine balance需要考虑核心数、频率、带宽和SVE等条件。图无Graviton数据，正文说明无法取得该宿主硬件计数器。

**数据 → 画法：** 机制代理量和直接目标量分开画且共用负载/配置标识；若要作Roofline，需另给算力和带宽上限，并严格定义字节分母。 与[向量状态布局](design-execution.md#vector-register-mapping)及[F6运行时间](experimental-sensitivity-continued.md#vla-quantum-f6)对读。

</details>

<a id="vla-quantum-f13"></a>
## 原图卡：固定问题规模的强扩展：原图坐标文字与正文不一致

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![VLA Quantum F13：四平台强扩展，五种线路和灰色线性理想参照。](../experimental/assets/ipdps2026-vla-quantum-F13.png)](../experimental/assets/ipdps2026-vla-quantum-F13.png)

**F13，物理 p10，arXiv:2602.09604v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2026-vla-quantum.md#vla-quantum-f13) · [原文](https://arxiv.org/pdf/2602.09604v3#page=10)。

**先看图：** 横轴写qubits，纵轴写Runtime(s)，为什么线越高作者反而认为扩展越好？

<details><summary>核对答案与选图建议</summary>

图面原样保留：横轴标# qubits，纵轴标Runtime(s)，而图注说Speedup of strong scaling。§VII.D明确按线程数增加、每台机器固定其最大问题规模及最佳融合；Grace 36 qubits、Graviton 33、A64FX 31；四Grace Hopper节点单独一面板，图注未单列其qubit数。正文A64FX 48相对8线程4.1–5.7×、Grace 72相对8至7.2×、Graviton 64相对8至6.2×，灰色虚线为理想线性扩展。由此可判定作者讨论线程数对相对加速比，不可把轴文字当正确物理量；Quad-Grace参照线程数未明确列出，不自行补。该图保留原始错标提醒，既不是增加qubit数的弱扩展，也不是原始秒数。

**数据 → 画法：** 画强扩展曲线应明确固定输入、横轴线程或节点、纵轴T(N0)/T(N)，并标出各面板N0及理想线对应公式；轴名、图注、正文必须互相校验。 对读[宿主向量寄存器与状态向量](design-execution.md#vector-register-mapping)及[F6规模扫描](experimental-sensitivity-continued.md#vla-quantum-f6)。

</details>

<a id="vla-quantum-f14"></a>
## 原图卡：CPU与GPU执行时间交叉：对数轴上的规模阈值

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![VLA Quantum F14：五种量子线路的GPU CUDA和CPU SVE对数runtime(s)曲线。](../experimental/assets/ipdps2026-vla-quantum-F14.png)](../experimental/assets/ipdps2026-vla-quantum-F14.png)

**F14，物理 p11，arXiv:2602.09604v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2026-vla-quantum.md#vla-quantum-f14) · [原文](https://arxiv.org/pdf/2602.09604v3#page=11)。

**先看图：** Grover的CPU/GPU曲线发生交叉，能否说所有量子线路低于22 qubits时CPU都更快？

<details><summary>核对答案与选图建议</summary>

§VII.E：与H100 GPU加速版比较；F14横轴问题规模qubit数，纵轴秒数的对数坐标；CPU SVE与GPU CUDA两条曲线按每种线路分别画。Grover在低于22 qubits的区域CPU较快，随后交叉；GHZ面板却显示CPU比GPU慢，不能将Grover结论推广。各面板纵轴标度不同；最大全问题规模H100 31 qubits、CPU侧36 qubits来自正文而非F14可见的16–24附近测点，容量上限不能从曲线外推。此图未单独标CPU型号或此实验的线程配置，不把其它图的配置自动套入。

**数据 → 画法：** 找谁在不同规模下更快，用同单位成对线和每个工作负载的独立分面；跨度大用对数时间轴，交叉点须限定负载及环境；容量边界若非实测点用正文单列。 对读[宿主向量寄存器与状态向量](design-execution.md#vector-register-mapping)及[F6规模扫描](experimental-sensitivity-continued.md#vla-quantum-f6)。

</details>

<a id="dcc-f8"></a>
## 原图卡：AttAcc内核性能：相对于GPU的加速和DCC额外收益

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DCC F8：ATTN、GEMV、RED三个面板，AttAcc和AttAcc+DCC相对GPU，红线1×。](../experimental/assets/isca-2026-dcc-F8.png)](../experimental/assets/isca-2026-dcc-F8.png)

**F8，物理 p11，arXiv:2511.15503v5，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dcc.md#dcc-f8) · [原文](https://arxiv.org/pdf/2511.15503v5#page=11)。

**先看图：** RED在1024时DCC柱0.99，已经接近红线，能否说此时超过GPU？10.35×又是相对谁？

<details><summary>核对答案与选图建议</summary>

§5.1：模拟的A100 GPU为共同参照，AttAcc本身已有专用GEMV/softmax等单元，比较默认数据分布与DCC编译配置。红虚线1×表示与GPU相同，RED 1024的0.99仍略低于1；10.35是ATTN面板AttAcc+DCC标为Harmean的汇总GPU-relative speedup，不是相对AttAcc的额外提升。若要DCC相对默认后端收益，须在同一配置用两柱之比，例如ATTN首组11.35/8.71约1.30。面板纵轴范围不同，Harmean列不是普通样本；图没有直接给跨负载绝对秒数。

**数据 → 画法：** 两个归一化方案配共同1×线，分组写出尺寸/批次与后端；区分相对GPU的总收益和编译器在同一PIM后端的增量收益。 与[DCC硬件抽象及调度](design-execution.md#dcc-draft-trace)和[前端、IR、后端指令](design-organization.md#dcc-front-ir-backend)对读。

</details>

<a id="dcc-f9"></a>
## 原图卡：不同PIM后端的适用内核与图内反例

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DCC F9：HBM-PIM和HBM-PIM+DCC的GEMV、RED、VA、RELU四面板，GPU-relative speedup。](../experimental/assets/isca-2026-dcc-F9.png)](../experimental/assets/isca-2026-dcc-F9.png)

**F9，物理 p11，arXiv:2511.15503v5，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dcc.md#dcc-f9) · [原文](https://arxiv.org/pdf/2511.15503v5#page=11)。

**先看图：** 为什么F8含ATTN而F9不含？F9是否证明每一种负载都比GPU快？

<details><summary>核对答案与选图建议</summary>

§5及§5.1：AttAcc支持专门attention所需的softmax，HBM-PIM通用SIMD单元可运行VA、RELU；评估的不同内核集合源于后端能力，不应把无图项目当作零性能。F9沿用GPU-relative speedup，红线为1。RED 1024各批次DCC仍为0.84，虽改善默认0.36但未超GPU；RED 2048多组超过1。图中部分相同（如VA/RELU若干4096组）表示该配置收益有限，不能推断所有输入都提升。各面板有各自纵轴范围，Harmean汇总仍是相对GPU，不是DCC相对HBM-PIM的归一化。作者基于模拟而非两款芯片与GPU实测。

**数据 → 画法：** 同类后端比较保持单位、基线和图例，使低于1或等值的反例可见；缺少特定后端操作支持时标不适用，不编造0值。 与[DCC硬件抽象及调度](design-execution.md#dcc-draft-trace)和[前端、IR、后端指令](design-organization.md#dcc-front-ir-backend)对读。

</details>

<a id="dcc-f10"></a>
## 原图卡：批次和输出维度对编译器增量收益的影响

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DCC F10：HBM-PIM与AttAcc分别以默认后端为参照，输出维度与Batch Size 1/2/4/8。](../experimental/assets/isca-2026-dcc-F10.png)](../experimental/assets/isca-2026-dcc-F10.png)

**F10，物理 p11，arXiv:2511.15503v5，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dcc.md#dcc-f10) · [原文](https://arxiv.org/pdf/2511.15503v5#page=11)。

**先看图：** F8的红线1×代表GPU；F10的同样红线代表什么？增大batch是否必然提高DCC倍率？

<details><summary>核对答案与选图建议</summary>

§5.1：GEMV注意力层head count=32、input size=128，改变output dimension与batch。F10纵轴Speedup over Baseline，每一面板基线是对应PIM默认实现而非GPU，回答DCC在同一后端上的增量优化。输出维度512时HBM-PIM的1.39→2.36随batch增加，但1024时1.39→1.70→1.68并非严格单调；4096也接近1.3而非同等收益。红线与单位形式相同不代表F8/F9的分母可以沿用。结果为模拟评价。

**数据 → 画法：** 当从对外系统比较转入局部编译增益，写出新基线名而非只写Baseline；按输出维度分组并用同样色阶标batch，保留非单调情况。 对读[DCC调度与目标硬件](design-execution.md#dcc-draft-trace)及[F8/F9内核GPU-relative基线](experimental-sensitivity-continued.md#dcc-f8)。

</details>

<a id="sage-f4"></a>
## 原图卡：动机实验：理想基线与五种输入负载的吞吐量对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SAGe F4：RS1至RS5、GMean，pigz、(N)Spr和Ideal三组归一化吞吐量柱，RS3超轴标注28.5。](../experimental/assets/hpca-2026-sage-F4.png)](../experimental/assets/hpca-2026-sage-F4.png)

**F4，物理 p5，arXiv:2504.03732v4，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-sage.md#sage-f4) · [原文](https://arxiv.org/pdf/2504.03732v4#page=5)。

**先看图：** Ideal 是实际实现还是反事实参照？RS3 的28.5应当怎样与5的轴上限一起读？

<details><summary>核对答案与选图建议</summary>

图中每个输入的(N)Spr柱均为1，Ideal的RS3达到28.5而被封顶，末列单列几何平均值。§3.1中吞吐量按(N)Spr归一化，Ideal是消除数据准备瓶颈的理想配置，不是新方案测得的性能；数据准备使用主机测量，而分析阶段取已有加速器论文的吞吐量，端到端采用分阶段批次重叠的口径，不能把整图说成实测完整系统。文中12.3×和4.0×分别相对两种不同参照，并非同一根柱的两个标注。

**数据 → 画法：** 动机实验可用同一基线的分组柱加反事实理想上界；异常大值若截断，必须有清楚数字和方向，另用明显分隔的几何平均列；图注交代理想量的定义与测量/模型来源。 对读 [F12：三种集成边界](design-specialized.md#sage-integration-boundaries)，先区分部署位置和性能测量，再看柱高。

</details>

<a id="sage-f13"></a>
## 原图卡：按接口类型分面展示端到端归一化性能

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SAGe F13：PCIe SSD、SATA SSD两个面板，五种输入与几何平均，八种配置速度比、1×虚线、超轴值。](../experimental/assets/hpca-2026-sage-F13.png)](../experimental/assets/hpca-2026-sage-F13.png)

**F13，物理 p12，arXiv:2504.03732v4，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-sage.md#sage-f13) · [原文](https://arxiv.org/pdf/2504.03732v4#page=12)。

**先看图：** 左右面板柱高相近时，可以直接认为绝对速度相同吗？

<details><summary>核对答案与选图建议</summary>

§8.1的端到端速度比包括数据准备及分析，均相对(N)Spr；图内红虚线1×是参照，PCIe和SATA纵轴上限分别12和6，超轴值保留数字。不能从两侧同样1×推出两种设备的绝对吞吐量相同；两组各按本组参照读。正文还指出某些受外部带宽限制的配置并非总比其他配置快。图例Ideal及正文理想零阶段时间的解释不能当作实际产品；图中是论文评价口径（§7的测量与模型结合），不是所有配置真实硬件的独立部署实测。

**数据 → 画法：** 采用共享图例的并排分组柱，同时注明各面板归一化分母、轴范围及基线指示线；若要比较绝对设备速度，另提供共同单位的数值。不要让理想方案与实际方案使用无法区分的标签。 对读 [F12：三种集成边界](design-specialized.md#sage-integration-boundaries)，先区分部署位置和性能测量，再看柱高。

</details>

<a id="sage-f14"></a>
## 原图卡：局部阶段吞吐量：对数轴及不同归一化参照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SAGe F14：仅数据准备阶段，RS1至RS5、GMean，三种配置，对数speedup轴1、10、100。](../experimental/assets/hpca-2026-sage-F14.png)](../experimental/assets/hpca-2026-sage-F14.png)

**F14，物理 p12，arXiv:2504.03732v4，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-sage.md#sage-f14) · [原文](https://arxiv.org/pdf/2504.03732v4#page=12)。

**先看图：** 它为何不能与F13的柱值直接相除来估计其余阶段耗时？

<details><summary>核对答案与选图建议</summary>

§8.1明确这里仅数据准备吞吐量，在PCIe SSD系统中以pigz为基线；F13是端到端速度比，以(N)Spr为基线，统计范围与分母均不同。F14以1、10、100为对数刻度，等距离表示等倍数而非相同增量，图没有给出可直接相减的绝对时间。正文对不同基准分别报告91.3×、29.5×、22.3×，不应全部指向pigz。

**数据 → 画法：** 指标跨度大且关注倍数时，可采用对数坐标并明确1×含义；把阶段吞吐量和全系统指标并列时，标题注明范围、分母和坐标变换，若需计算阶段占比另给绝对时长。 对读 [F12：三种集成边界](design-specialized.md#sage-integration-boundaries)，先区分部署位置和性能测量，再看柱高。

</details>

<a id="sage-f15"></a>
## 原图卡：同一输入下扩大资源数量：多层横轴与对数速度比

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SAGe F15：RS1–RS5各含1、2、4个SSD，两种配置的对数速度比柱，分层横轴。](../experimental/assets/hpca-2026-sage-F15.png)](../experimental/assets/hpca-2026-sage-F15.png)

**F15，物理 p13，arXiv:2504.03732v4，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-sage.md#sage-f15) · [原文](https://arxiv.org/pdf/2504.03732v4#page=13)。

**先看图：** 2×与4×究竟指资源量还是测得的加速比？同一组增加资源一定使柱高翻倍吗？

<details><summary>核对答案与选图建议</summary>

横轴第一层#SSDs是设备数（1/2/4），第二层Read Set是输入组；纵轴1、10、100才是速度比。§8.1说明比较对象为(N)Spr、PCIe SSD，不逐个柱明示参照设备数是否随横轴同步变化，因此不能直接把两列的速度比之比当成严格的强扩展效率。可见RS4两种配置在各设备数组间变化有限，扩容不等于线性加速。

**数据 → 画法：** 资源扩展实验可用按输入分组的多层横轴和共享图例；若跨组求扩展效率，请同时提供共同参照或绝对吞吐量、固定工作量和资源数。 对读 [F12：部署边界](design-specialized.md#sage-integration-boundaries) 与 [F13：端到端性能](experimental-sensitivity-continued.md#sage-f13)。

</details>

<a id="chime-f11"></a>
## 原图卡：不同负载的吞吐量：OOM 时更换归一化基线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CHIME F11：四种请求轨迹×三个模型，六种配置的归一化吞吐量；OPT-66B两组GPU OOM。](../experimental/assets/isca-2026-chime-F11.png)](../experimental/assets/isca-2026-chime-F11.png)

**F11，物理 p11，arXiv:2504.17584v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-chime.md#chime-f11) · [原文](https://arxiv.org/pdf/2504.17584v2#page=11)。

**先看图：** 为什么(a)/(b)中OPT-66B的CHIME柱等于1，却不代表与GPU一样快？

<details><summary>核对答案与选图建议</summary>

图注说明常规组以GPU-only吞吐量为1；(a)/(b)的OPT-66B发生GPU OOM，改以CHIME为1，红色OOM不是零吞吐量也不是可用于除法的观测值。§VII-A/B说明使用由GPU roofline及周期级DRAM模拟组合的模拟器，每组从轨迹中抽取1000个请求，吞吐量为输出token总数／执行总时间。真实轨迹不是实际部署硬件测量；(d)是将Dolphin请求文本缩短为十分之一的构造场景。各面板量程不同且局部换分母，不能凭同高的柱跨组比较绝对性能。

**数据 → 画法：** 分类负载做成共享图例的小多图，保留失败状态及其原因；若不得不换归一化参照，应在该组直接标出分母或另给绝对吞吐量，使OOM不会被误读成零值。 对读 [F6/F7：GPU–DIMM-PIM 分工及局部流水](design-specialized.md#chime-placement-pipeline)。

</details>

<a id="chime-f12"></a>
## 原图卡：容量扫描中的批量、吞吐量与每批延迟三指标

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CHIME F12：GPT-175B与QWEN-72B；GPU、HBM-PIM、C-20%至C-80%、CHIME，两种柱和折线。](../experimental/assets/isca-2026-chime-F12.png)](../experimental/assets/isca-2026-chime-F12.png)

**F12，物理 p11，arXiv:2504.17584v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-chime.md#chime-f12) · [原文](https://arxiv.org/pdf/2504.17584v2#page=11)。

**先看图：** 为何批量持续变大，但吞吐量增长却逐步放缓？右轴折线是请求端延迟还是批延迟？

<details><summary>核对答案与选图建议</summary>

图注给出C-N%表示可用内存容量百分比，以GPU基线归一化。左轴给平均批量（两子批之和）和输出吞吐量，右轴给平均每批延迟，并非逐请求TTFT或端到端请求的P99。§VII-B正文讨论从10%到100%的趋势，而图上实际显示20%、40%、60%、80%及完整配置；10%点未单独画出，不补齐。不同指标的平均值/分母使柱与折线不能直接相减，也不能把平均批量除平均批延迟当作精确的输出token吞吐量。

**数据 → 画法：** 针对容量与性能权衡，可用按容量递增的组柱加右轴折线，明确每个指标、分母、采样粒度及数据点；若要推导请求级体验，另给请求级统计和时延分布。 对读 [F6/F7：GPU–DIMM-PIM 分工及局部流水](design-specialized.md#chime-placement-pipeline)。

</details>

<a id="chime-f13"></a>
## 原图卡：双资源扩展：单独变化和同步变化的分组柱

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CHIME F13：GPT-175B与QWEN-72B，Bw-only、Cap-only、Bw-Cap三种资源选择，1/2/4/8×。](../experimental/assets/isca-2026-chime-F13.png)](../experimental/assets/isca-2026-chime-F13.png)

**F13，物理 p12，arXiv:2504.17584v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-chime.md#chime-f13) · [原文](https://arxiv.org/pdf/2504.17584v2#page=12)。

**先看图：** 8×是资源倍率还是吞吐量倍率？图中GPT-175B的两个单资源组与正文的次序一致吗？

<details><summary>核对答案与选图建议</summary>

§VII-B说明基线为1 rankset、512GB，Bw-only只扩大带宽，Cap-only只扩大容量，Bw-Cap同时扩大两项；在OpenR1上计算1000个请求的平均吞吐量，相对基础配置1×。图中GPT-175B的8×带宽柱约2.28、容量柱约1.01，而正文按“capacity or bandwidth”的排列分别写2.28×与1.01×，图文次序不一致，未替作者调换标签；同步扩展正文报告8.23×。两组图量程也不同，不能据此宣称任意系统资源扩展都线性加速。

**数据 → 画法：** 对两个可能瓶颈，画仅改A、仅改B、同时改A/B三组，并标明不变的控制变量；资源倍数放图例，所得吞吐速度比放纵轴。组名、数据和正文复核不一致时保留原始证据。 对读 [F6/F7：GPU–DIMM-PIM 分工及局部流水](design-specialized.md#chime-placement-pipeline)。

</details>

<a id="chime-f15"></a>
## 原图卡：容量变化下吞吐量与 token 间隔的双指标对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CHIME F15：GPT-175B和QWEN-72B，1×/1.5×/2×容量，以不同填充符号区分吞吐柱与TBT柱。](../experimental/assets/isca-2026-chime-F15.png)](../experimental/assets/isca-2026-chime-F15.png)

**F15，物理 p12，arXiv:2504.17584v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-chime.md#chime-f15) · [原文](https://arxiv.org/pdf/2504.17584v2#page=12)。

**先看图：** 1×容量在两个模型中等同于同样多的内存吗？为什么吞吐和TBT数值相等时也不能互相替换？

<details><summary>核对答案与选图建议</summary>

图注明确1×分别为GPT-175B的2TB和QWEN-72B的1TB。左右轴均为归一化指标，但吞吐量高为优，平均Time-between-Tokens低为优，不等于TTFT或整个请求延迟。图中1× Base两指标显示1，图注并未独立详述每个轴的具体归一化计算。§VII-C讨论两种调度方法及最多70.93%的TBT降低；不是所有配置相同收益。

**数据 → 画法：** 若资源变化同时影响吞吐和延迟，可用图例清晰区分的并列双指标柱或上下共享横轴的小多图；明确1×对应的绝对容量和各指标分母、优化方向，避免双轴同数值造成误读。 对读 [F6/F7：目标分工和流水](design-specialized.md#chime-placement-pipeline) 与同版 [F12/F13](experimental-sensitivity-continued.md#chime-f12)。

</details>

<a id="chime-f3"></a>
## 原图卡：二维资源配置等高图：容量、带宽与模型吞吐

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CHIME F3：容量GB与带宽TB/s等高色块，红星表示引用的硬件配置，多类器件扩展轨迹，纵轴断开。](../experimental/assets/isca-2026-chime-F3.png)](../experimental/assets/isca-2026-chime-F3.png)

**F3，物理 p5，arXiv:2504.17584v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-chime.md#chime-f3) · [原文](https://arxiv.org/pdf/2504.17584v2#page=5)。

**先看图：** 带宽坐标上的白色断带意味着没有测量数据吗？红星上的值是不是各论文直接测得的性能？

<details><summary>核对答案与选图建议</summary>

图中横轴是注意力侧容量，纵轴为带宽，轴有分段断标和白色间隔，不等价于均匀坐标或普通缺失数据区域；颜色编码Max Throughput（K tokens/s）。红星和各类器件曲线是配置坐标及缩放路径，图注引用已有硬件参数，但颜色由作者AttAcc模拟GPT-175B得到，FC侧固定DGX-A100、上下文2048。PIM路径还假定理想等效带宽16倍，不能把曲线当实际器件性能测量或按颜色计算精确的实测吞吐。

**数据 → 画法：** 两种资源联合决定性能时，用二维色阶图叠加配置位置即可同时展示潜力与已有配置；明确色条单位、断轴位置、缩放假设、模型与实测的区别。 对读 [F6/F7：硬件与流水抽象](design-specialized.md#chime-placement-pipeline) 及 [F13：双资源扩展](experimental-sensitivity-continued.md#chime-f13)。

</details>

<a id="chime-f4"></a>
## 原图卡：四场景等高图：各面板色标不同

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CHIME F4：四面板，同一容量/带宽空间下变化上下文或FC侧GPU，独立吞吐量色标。](../experimental/assets/isca-2026-chime-F4.png)](../experimental/assets/isca-2026-chime-F4.png)

**F4，物理 p5，arXiv:2504.17584v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-chime.md#chime-f4) · [原文](https://arxiv.org/pdf/2504.17584v2#page=5)。

**先看图：** (a)与(b)中同样的深紫色是不是相同K tokens/s？(c)/(d)只改了请求长度吗？

<details><summary>核对答案与选图建议</summary>

图注称共享F3图例；(a)/(b)固定DGX-A100，分别Lt=256和8192；(c)/(d)Lt=2048，但FC设备变为8×H20与HGX-B200。各面板自身色阶上方刻度约4.8、1.2、2.1、9.0；颜色相同不能推出绝对吞吐量相同。§III-D讨论在不同上下文和计算配置下瓶颈变化；这是同一模拟框架估计的能力空间，不是这四种硬件独立实测。共享类别图例请回看[F3](experimental-sensitivity-continued.md#chime-f3)，不要把图例共享理解为色标共享。

**数据 → 画法：** 跨场景绝对值对比优先统一色标及单位；若为了看局部结构采用独立色标，每幅须标清范围，在面板标题写出变动变量及固定量。 对读 [F6/F7：硬件与流水抽象](design-specialized.md#chime-placement-pipeline) 及 [F13：双资源扩展](experimental-sensitivity-continued.md#chime-f13)。

</details>

<a id="rteaal-f15"></a>
## 原图卡：RTeAAL Sim F15：编译时间与内存的配置权衡

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四种宿主机、七类内核配置的编译时间和峰值内存两幅对齐折线图](../experimental/assets/asplos-2026-rteaal-F15.png)](../experimental/assets/asplos-2026-rteaal-F15.png)

**F15，物理 p11，arXiv:2601.18140v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-rteaal.md#rteaal-f15) · [原文](https://arxiv.org/pdf/2601.18140v1#page=11)。

**先看图：** 相邻点是实际经过的时间吗？上下两图可以相加吗？

<details><summary>核对答案与选图建议</summary>

不是。§7.1–7.2 固定目标为 8-core RocketChip，在 Intel Core、Xeon、AMD、AWS 四台异构机器上改变七种 kernel 形态 RU→TI；报告三次运行均值。上图是编译耗时（秒），下图是编译峰值内存（MB），两轴均为对数轴，后半段开销显著增加，不是叠加总成本，也不是目标 CPU 的硬件周期。横轴是有序离散配置，连线便于比较，不能在 RU 与 OU 之间插值。

**数据 → 画法：** 一个配置影响多个异质指标时，用共享离散横轴的上下小图、相同颜色和标记；各自明确单位和对数刻度。 对读 [F14 工具流程](design-execution.md#rteaal-input-output)：生成器的输入／表示／输出与宿主机编译及执行代价是两个不同层次。

</details>

<a id="rteaal-f16"></a>
## 原图卡：RTeAAL Sim F16：同一目标、不同宿主机的最优配置

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四种宿主机在同一 8 核 RocketChip 目标上的模拟耗时离散配置折线](../experimental/assets/asplos-2026-rteaal-F16.png)](../experimental/assets/asplos-2026-rteaal-F16.png)

**F16，物理 p12，arXiv:2601.18140v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-rteaal.md#rteaal-f16) · [原文](https://arxiv.org/pdf/2601.18140v1#page=12)。

**先看图：** F15 编译最省的配置是否一定模拟最快？哪个配置是所有宿主机的共同最优？

<details><summary>核对答案与选图建议</summary>

§7.2 固定 8-core RocketChip 与相同七个配置，比较宿主运行模拟所用秒数（对数轴）；文中指出 Xeon、AMD、AWS 在 PSU 最快，Intel Core 则 TI 最快。F15 编译开销与 F16 执行开销是不同阶段；无需将点间连线解释成连续调参空间。Table 5 的动态指令数与 IPC、Table 6 的 I/D cache 计数解释 Xeon 局部机制，但不能直接套用到每台主机。不是被模拟 RocketChip 的实际运行时间，也不意味着模型准确性已由该图独立证明。

**数据 → 画法：** 多平台配置敏感性可沿用上一图的颜色与配置顺序，保留交叉点和平台特有最优，不汇总掉差异。 对读 [F14 工具流程](design-execution.md#rteaal-input-output)：生成器的输入／表示／输出与宿主机编译及执行代价是两个不同层次。

</details>

<a id="rteaal-f17"></a>
## 原图卡：RTeAAL Sim F17：模拟目标规模扩大时的配置交叉

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![七种内核随模拟 RocketChip 目标核数变化的线性秒数折线，RU 仅首点](../experimental/assets/asplos-2026-rteaal-F17.png)](../experimental/assets/asplos-2026-rteaal-F17.png)

**F17，物理 p12，arXiv:2601.18140v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-rteaal.md#rteaal-f17) · [原文](https://arxiv.org/pdf/2601.18140v1#page=12)。

**先看图：** r1–r24 是宿主机并行度吗？RU 后面的点是零还是缺失？

<details><summary>核对答案与选图建议</summary>

§7.3 在同一 Intel Xeon 上模拟 1–24 核 RocketChip，FIRRTL 18–150+ MB。r1–r24 表示目标核数，不是宿主线程数；RU 慢得多，作者明确只显示首点以便阅读，后续不能补零，也不宜假定恰好位于纵轴上限。TI 在 r1 较好，NU/PSU 从 r4 起更有优势；这说明配置排序随目标规模变化，不是同一计算任务的强扩展加速比。横轴为设计规模，纵轴宿主耗时（秒），该图与 F16 的对数轴不同。

**数据 → 画法：** 画规模扫描时固定宿主、明确规模是目标还是执行资源，保留方法交叉；省略超界点时要在图注说明缺失原因而非画为零。 对读 [F14 工具流程](design-execution.md#rteaal-input-output)：生成器的输入／表示／输出与宿主机编译及执行代价是两个不同层次。

</details>

<a id="rteaal-f18"></a>
## 原图卡：RTeAAL Sim F18：相同执行配置下的模拟器规模比较

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Verilator、ESSENT 与 PSU 在 1–24 目标核下的模拟时间曲线](../experimental/assets/asplos-2026-rteaal-F18.png)](../experimental/assets/asplos-2026-rteaal-F18.png)

**F18，物理 p13，arXiv:2601.18140v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-rteaal.md#rteaal-f18) · [原文](https://arxiv.org/pdf/2601.18140v1#page=13)。

**先看图：** 同一个目标设计下，F18 的最低线是否意味着完整工具使用时间也最低？

<details><summary>核对答案与选图建议</summary>

不一定。§7.3 在 Intel Xeon Gold 5512U 执行三种模拟器的 clang -O3 产物，曲线是模拟时间，ESSENT 最低；Table 7 对照另为在 Gold 6248 编译的开销，r24 的 ESSENT 编译时间约13700秒，PSU 约4.26秒。ESSENT 因编译内存需求不能在5512U完成编译。不要把异机编译结果与执行时间简单相加当作原文同机端到端测量；需另行说明编译复用次数和机器。

**数据 → 画法：** 规模比较用共享目标核数、统一单位的折线；若要解释完整成本，单独显示编译条件及运行次数。 对读 [F14 工具流程](design-execution.md#rteaal-input-output)，区别宿主执行模型与目标 RTL 结构。

</details>

<a id="rteaal-f19"></a>
## 原图卡：RTeAAL Sim F19：编译优化开关改变排序

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![clang -O0 下三种模拟器的目标规模扫描，模拟时间纵轴最高10000秒](../experimental/assets/asplos-2026-rteaal-F19.png)](../experimental/assets/asplos-2026-rteaal-F19.png)

**F19，物理 p13，arXiv:2601.18140v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-rteaal.md#rteaal-f19) · [原文](https://arxiv.org/pdf/2601.18140v1#page=13)。

**先看图：** 与 F18 比较时，哪个变量发生改变？两幅图视觉斜率能直接比较吗？

<details><summary>核对答案与选图建议</summary>

§7.4 将 clang 优化标志由 -O3 改为 -O0，仍使用 Intel Xeon，横轴 1–24 核目标设计。ESSENT 由 F18 最快变为 F19 最慢，说明编译器优化依赖性；两图纵轴秒数上限不同（F18 约450 秒、F19 10000 秒），不能比较视觉斜率。正文报告动态指令数相对 -O3 平均增加 3.8×（PSU）、4.42×（Verilator）、103.3×（ESSENT），是指令数倍数，不是整体模拟耗时倍数。

**数据 → 画法：** 消融实验固定设计规模、平台和方法编码；并排面板尽量共享纵轴，若数量级不同则显式标注各自轴范围和对照条件。 对读 [F14 工具流程](design-execution.md#rteaal-input-output)，区别宿主执行模型与目标 RTL 结构。

</details>

<a id="rteaal-f21"></a>
## 原图卡：RTeAAL Sim F21：缩减宿主 LLC 的条件扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Intel Xeon 8 核目标 SmallBOOM 的三档 LLC 容量，Verilator=1 的分组柱图](../experimental/assets/asplos-2026-rteaal-F21.png)](../experimental/assets/asplos-2026-rteaal-F21.png)

**F21，物理 p14，arXiv:2601.18140v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-rteaal.md#rteaal-f21) · [原文](https://arxiv.org/pdf/2601.18140v1#page=14)。

**先看图：** LLC 是被模拟的缓存容量吗？三组柱高是否能推出绝对模拟耗时？

<details><summary>核对答案与选图建议</summary>

§7.5 在 Intel Xeon 上用 Cache Allocation Technology 限制宿主 LLC，模拟同一8-core SmallBOOM；横轴 10.5、7、3.5 MB（容量从大到小）。PSU 相对于 Verilator 为1.32、1.51、1.55，ESSENT 相对速度下降；基线每组重新归一化为1。图证明的是相对趋势，不能由分组比值单独恢复绝对耗时或 Verilator 在缩减容量时的变化。此实验针对宿主缓存而非目标 RTL cache 或产品性能。

**数据 → 画法：** 资源限制实验明确控制的是宿主还是目标；使用三档分组柱和统一组内基线，若需证明绝对稳定性可另附绝对秒数。 对读 [F14 工具流程](design-execution.md#rteaal-input-output)，区别宿主执行模型与目标 RTL 结构。

</details>

**先看代码再核对：** 作者脚本也选择 8 核目标，并把进程绑定到一个 CPU。直接运行就能重画 F21 吗？先找目标设计、宿主控制、对照组和重复次数。

<details><summary>核对论文与计时入口</summary>

[作者计时入口（固定提交，静态核对）](https://github.com/TAC-UCB/RTeAAL-Sim/blob/a41492ee3177a15a01f3583fd7e08010b2ab3886/experiments/RTeAALSim_perf.sh#L5-L18)选择 8-core RocketChip、Dhrystone、七种 kernel；[L23–L49](https://github.com/TAC-UCB/RTeAAL-Sim/blob/a41492ee3177a15a01f3583fd7e08010b2ab3886/experiments/RTeAALSim_perf.sh#L23-L49)使用 CPU affinity 限定宿主 CPU，逐次计时并保存日志。不等于 F21 的 8-core SmallBOOM、PSU 及 Intel CAT 三档 LLC；绑核不是缓存容量分配。脚本可读到空重复次数参数的 10 次回退值，而 [§7.1](https://arxiv.org/pdf/2601.18140v1#page=11)报告 3 次均值。这一入口没有建立 F21 各条件的 Verilator 分母、归一化及绘图；[作者 README](https://github.com/TAC-UCB/RTeAAL-Sim/blob/a41492ee3177a15a01f3583fd7e08010b2ab3886/README.md#obtaining-rtl-design-files)说明大部分评估 RTL 不随仓库提供。先核对所需输入、宿主配置和结果处理，再考虑复现。另见 [F20](experimental-validation.md#rteaal-f20) 的逐工况最优选择。

这里只核对固定提交的计时入口，未运行代码，也不声称没有其他原图生成脚本或完整 artifact。

</details>

<a id="rteaal-f8"></a>
## 原图卡：RTeAAL Sim F8：动机中的编译代价反例

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两种模拟器在相同八类目标规模上各自的编译秒数和峰值内存 MB，两幅对数轴柱图](../experimental/assets/asplos-2026-rteaal-F8.png)](../experimental/assets/asplos-2026-rteaal-F8.png)

**F8，物理 p5，arXiv:2601.18140v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-rteaal.md#rteaal-f8) · [原文](https://arxiv.org/pdf/2601.18140v1#page=5)。

**先看图：** F7 的前端改善伴随什么代价？上下两个数量级可以直接相乘或相加吗？

<details><summary>核对答案与选图建议</summary>

§3 以同一 AWS Graviton 4、clang -O3 条件比较 Verilator、ESSENT 的编译成本；图中上下分别为编译秒数、峰值内存 MB，均为对数刻度。随着目标核数增加，ESSENT 的额外编译开销明显；这不同于后文 F15 的七种 RTeAAL kernel，也不同于 F18 的 Intel Xeon 模拟耗时。不能由两枚柱的视觉高度求绝对差或把不同量纲相加；也不能用编译峰值内存代替运行时内存。

**数据 → 画法：** 两个代价指标共享同一离散设计顺序；使用分面、共同图例及明确对数轴，并让读者对照 F7 的机制动机。 对读 [F14 工具流程](design-execution.md#rteaal-input-output)，先量化已有模拟器瓶颈，再解释张量表示设计。

</details>

<a id="grains-f4"></a>
## 原图卡：GRAINS F4：输入规模下存储 I/O 的归一化吞吐

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两种软件分别绘制 SSD-G4、SSD-G5 和 No-I/O，三档输入规模的吞吐柱图](../experimental/assets/isca-2026-grains-F4.png)](../experimental/assets/isca-2026-grains-F4.png)

**F4，物理 p5，arXiv:2606.26468v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-grains.md#grains-f4) · [原文](https://arxiv.org/pdf/2606.26468v1#page=5)。

**先看图：** 两个面板中等高的 1 是同一个绝对吞吐吗？No-I/O 是一款真实 SSD 吗？

<details><summary>核对答案与选图建议</summary>

§3.1 对比两种软件在实际服务器上的存储配置，No-I/O 为零存储 I/O 性能开销的假设配置，作为各软件各输入规模的归一化分母（查询吞吐，单位查询数/秒）。服务器主存容量大于数据容量；SSD-G4/G5 是 PCIe 代际不同的实际 SSD 配置，不代表理想基准存在真实设备。每组 No-I/O 都标为 1，但不同组基线吞吐未给出，不能据柱高推断不同软件或输入规模的绝对查询速率。

**数据 → 画法：** 体现输入规模与 I/O 配置的交互时采用并列柱、小多图、共同归一化轴；明确各面板和每组分母，并以文字标记理想配置。 对读 [F6 主机与SSD系统抽象](design-execution.md#grains-host-device)，只讨论图中存储层次和实验量纲。

</details>

<a id="grains-f5"></a>
## 原图卡：GRAINS F5：数据库容量与输入规模不是同一个扫描变量

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两套软件对大小不同的数据库分别绘制三种存储配置的相对吞吐柱图](../experimental/assets/isca-2026-grains-F5.png)](../experimental/assets/isca-2026-grains-F5.png)

**F5，物理 p5，arXiv:2606.26468v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-grains.md#grains-f5) · [原文](https://arxiv.org/pdf/2606.26468v1#page=5)。

**先看图：** F4 和 F5 的横轴分别是什么？(i) 与 (ii) 中左侧数据库的 GB 数为何不同？

<details><summary>核对答案与选图建议</summary>

§3.1 F4 固定大图数据，改变输入规模；F5 比较两个数据库规模。两种工具的表示方式不同，各自小/大数据库容量分别为 161/659 GB 与 231/822 GB；相同数据库名不等于相同内存字节数，也不是只改变物理 SSD 容量的控制实验。F5 仍按同组理想 No-I/O 归一化，不能用两组相对值倒推真实吞吐或 I/O 延迟比例。

**数据 → 画法：** 把输入规模和数据集规模分为两张图，横轴同时列数据集名及实际数据容量；同组归一化需与跨组容量差异分别标注。 对读 [F6 主机与SSD系统抽象](design-execution.md#grains-host-device)，只讨论图中存储层次和实验量纲。

</details>

<a id="tally-f7"></a>
## 原图卡：Tally F7：扩展性、消融与阈值扫描的证据组合

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四个面板：双轴规模扫描、对数轴消融柱、两张对数横轴参数权衡](../experimental/assets/asplos-2025-tally-F7.png)](../experimental/assets/asplos-2025-tally-F7.png)

**F7，物理 p12，arXiv:2410.07381v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-tally.md#tally-f7) · [原文](https://arxiv.org/pdf/2410.07381v3#page=12)。

**先看图：** (a) 两条曲线为何不能判断交叉点含义？(b) 与 (c) 改变的是同一个变量吗？

<details><summary>核对答案与选图建议</summary>

§5.4–5.6：(a) 以多个低负载 ResNet50 任务评估规模扩展，左轴高优先级 P99（ms），右轴总吞吐（100K requests/min），单点交叉没有共同量纲；正文分别使用 1–10 workloads 和 8 concurrent best-effort workloads 的表述，横轴仅标 # Workloads，不将 8 自行转换为含或不含高优先级任务的精确总数。(b) 固定高优先级 BERT、改变六种共置训练任务与四种调度配置，P99 为对数纵轴；不能将柱高直接作为线性差。(c-i)/(c-ii) 扫描 turnaround latency threshold（ms、对数横轴），分别度量 P99 与归一化训练吞吐，不是 (a) 的总吞吐；论文据此选择默认阈值，不能推广到所有未测模型。

**数据 → 画法：** 把规模、组件消融和超参数扫描分开画；双轴图明确两单位与对应线，配对敏感性图共享横轴并注明指标分母。 对读 [F3 kernel 执行变换](design-specialized.md#tally-kernel-transform) 与 [F4 调度条件](design-specialized.md#tally-scheduling-conditions)，机制图不能代替隔离效果测量。

</details>

<a id="chassis-f7"></a>
## 原图卡：Chassis F7：速度与数值精度的 Pareto 曲线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![速度—精度曲线与 Clang 多配置对照](../experimental/assets/asplos-2025-chassis-F7.png)](../experimental/assets/asplos-2025-chassis-F7.png)

**F7，物理 p9，arXiv:2410.14025v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-chassis.md#chassis-f7) · [原文](https://arxiv.org/pdf/2410.14025v3#page=9)。

**先看图：** 曲线上最右点一定最好吗？黑叉和橙色加号为什么不构成同样的连续曲线？

<details><summary>核对答案与选图建议</summary>

§6.2 使用 Herbie 2.0.2 的547个基准，Chassis C目标输出用 Clang -O2 和精确浮点模型编译；Clang 对照是6个优化级别各带或不带 fast-math。每个程序测10,000个预采样输入点；横轴为相对原始程序 -O0 的速度比几何均值，纵轴是各基准平均精度 p−log₂ ULP 的和，不是百分比正确率；轴标签简写为 log2(ULP)，而图注与§6.2明确采用 p−log₂ ULP（精度越高越好），不能按普通对数误差方向解读。上、右分别更精确、更快，但同一曲线上无法同时最大化两轴。Chassis允许改变源级浮点行为，不是严格语义保持编译的等价比较。

**数据 → 画法：** 存在互相竞争的两个最大化目标时，用 Pareto 点／前沿加基线标记，写清误差度量和聚合方式；不要将前沿误当作时间变化曲线。 对读 [F3 目标描述](design-execution.md#chassis-target-description) 与 [F1 候选迭代](design-execution.md#chassis-candidate-loop)，设计描述不是性能或精度保证。

</details>

<a id="chassis-f8"></a>
## 原图卡：Chassis F8：九种目标的精度—速度前沿分面

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![九种目标各自的 Pareto 前沿及输入程序基线](../experimental/assets/asplos-2025-chassis-F8.png)](../experimental/assets/asplos-2025-chassis-F8.png)

**F8，物理 p9，arXiv:2410.14025v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-chassis.md#chassis-f8) · [原文](https://arxiv.org/pdf/2410.14025v3#page=9)。

**先看图：** 每个面板黑方块的纵值都为1，能据此比较 AVX 与 Python 的绝对耗时吗？

<details><summary>核对答案与选图建议</summary>

§6.3 的纵轴为相对各目标输入程序的速度比、横轴为精度和，与 F7 交换了轴。每个黑方块是初始程序；Herbie 输出具有直接转写和消糖两种处理方式，不能实现的输出被剔除；若一个基准所有 Herbie 输出均不可实现，则两侧共同剔除。作者还去掉了高于 Herbie 最大精度的 Chassis 输出。各面板纵轴范围不同，目标的语义和运算支持也不同，不能比较绝对运行时间或从曲线高度推断通用硬件性能。

**数据 → 画法：** 多个平台的同一双目标权衡可以分面，但应写明组内参照及坐标范围；若绝对比较才需要统一单位。 对读 [F3 目标描述](design-execution.md#chassis-target-description) 与 [F1 候选迭代](design-execution.md#chassis-candidate-loop)，设计描述不是性能或精度保证。

</details>

<a id="chassis-f9"></a>
## 原图卡：Chassis F9：同一数据更换速度比参照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![九个按同等精度 Herbie 输出重归一化的速度比面板](../experimental/assets/asplos-2025-chassis-F9.png)](../experimental/assets/asplos-2025-chassis-F9.png)

**F9，物理 p10，arXiv:2410.14025v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-chassis.md#chassis-f9) · [原文](https://arxiv.org/pdf/2410.14025v3#page=10)。

**先看图：** 同一结果换参照后为什么高精度端可能低于1？

<details><summary>核对答案与选图建议</summary>

F9 与 F8 使用同一数据，但按达到给定精度的 Herbie 输出程序作为速度比参照，而非初始输入。§6.3 说明此视图对离群基准敏感：547个基准中19个（约3.5%）Chassis 未找到 Herbie 的最高精度程序；多图右端出现尾部。蓝线低于1是可见反例，不能把 F8 的相对输入加速泛化到所有同等精度比较，更不能只报告最优点。

**数据 → 画法：** 相同结果有两种合理基线时并列展示原始基线与比较对象基线，用1区分领先与落后；不能把归一化结果当成新增独立实验。 对读 [F3 目标描述](design-execution.md#chassis-target-description) 与 [F1 候选迭代](design-execution.md#chassis-candidate-loop)，设计描述不是性能或精度保证。

</details>

<a id="dicephy-f5"></a>
## 原图卡：DICE PHY F5：三种信号质量下纠错冗余扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三组信号质量、不同冗余字节数下的纠错前后错误率折线](../experimental/assets/isca-2026-dicephy-F5.png)](../experimental/assets/isca-2026-dicephy-F5.png)

**F5，物理 p4，arXiv:2607.24221v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dicephy.md#dicephy-f5) · [原文](https://arxiv.org/pdf/2607.24221v2#page=4)。

**先看图：** 最下方的线近似贴底，能直接把三个子图中的改善量作大小比较吗？

<details><summary>核对答案与选图建议</summary>

§III-C 使用模型比较纠错前及后的 flit 错误率，固定4轮迭代预算，扫描1/2/4/8冗余字节及三种基线信号质量。第一组纵轴上界0.0010，最下组0.02（20倍），中间组上界也不同，绿色是纠错 flit 的比例标记（图例称 EC’ed flits），不是独立绝对计数。35/40dB 中图例标注的零是有限模拟样本内无观察到纠错后错误；不保证真实链路绝对无错。横轴1、2、4、8按实际字节数间距排布；点之间并没有测试其他整数，不能由连线断言未测配置的结果。

**数据 → 画法：** 同一机制在多环境下扫描离散参数用小多图折线，明确纵轴尺度和零的样本意义，保留实际参数间距。 对读 [F2 模型参数关系](design-systems.md#dice-model-parameters)、[F11 路由器反馈](design-systems.md#dice-router-feedback) 与 [F12 实机验证](experimental-validation.md#dicephy-f12)。局部建模结果不能代替整机测量。

</details>

<a id="dicephy-f9"></a>
## 原图卡：DICE PHY F9：信号质量与纠错前后错误率的对数轴

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![纠错前后 flit 错误率随基线信号质量变化的对数折线](../experimental/assets/isca-2026-dicephy-F9.png)](../experimental/assets/isca-2026-dicephy-F9.png)

**F9，物理 p6，arXiv:2607.24221v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dicephy.md#dicephy-f9) · [原文](https://arxiv.org/pdf/2607.24221v2#page=6)。

**先看图：** 对数坐标底部的一串点就是精确零吗？横坐标是包含串扰后的有效信号质量吗？

<details><summary>核对答案与选图建议</summary>

§III-E 区分基线 SNR 与有效 SNR；横轴 SNRbase 是基线，不是综合后的有效质量。纵轴是 FER 的对数尺度，显示跨数量级变化，低于最低标注刻度的点不代表数学上的精确零；图注未明确绘制零值的替代规则或样本置信区间。与 F5 中显式标注的0区分，不能从图底推断完全可靠或准确的极小错误率。

**数据 → 画法：** 跨数量级错误率使用对数纵轴；零值、检测限、无样本值须单独标记，报告采样规模。 对读 [F2 模型参数关系](design-systems.md#dice-model-parameters)、[F11 路由器反馈](design-systems.md#dice-router-feedback) 与 [F12 实机验证](experimental-validation.md#dicephy-f12)。局部建模结果不能代替整机测量。

</details>

<a id="dicephy-f10"></a>
## 原图卡：DICE PHY F10：有条件的译码迭代次数小提琴图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两种信号质量与四种冗余配置的迭代分布小提琴图](../experimental/assets/isca-2026-dicephy-F10.png)](../experimental/assets/isca-2026-dicephy-F10.png)

**F10，物理 p8，arXiv:2607.24221v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dicephy.md#dicephy-f10) · [原文](https://arxiv.org/pdf/2607.24221v2#page=8)。

**先看图：** 低信号质量下迭代少就说明译码更可靠吗？

<details><summary>核对答案与选图建议</summary>

§III-G 与脚注4明确：排除本来无错的 flit，以及在20轮宽松上限内未收敛的运行。小提琴只展示入选样本中迭代到收敛的分布，并非所有 flit 的无条件译码时间；部分低质量配置可靠性差却可能显示少轮迭代，因为困难失败样本没有画入。图中 R 标签为冗余字节配置，不能与公式(2)中小于1的码率数值直接等同。作者正文报告35dB测试配置入选样本在2轮内收敛，这不能证明整个系统每次一定收敛。

**数据 → 画法：** 小提琴图用于展示分布形状，离散迭代次数应明确取值与受限样本范围；配套失败率或未收敛计数，而不是把省略样本当0。 对读 [F2 模型参数关系](design-systems.md#dice-model-parameters)、[F11 路由器反馈](design-systems.md#dice-router-feedback) 与 [F12 实机验证](experimental-validation.md#dicephy-f12)。局部建模结果不能代替整机测量。

</details>

<a id="dicephy-f13"></a>
## 原图卡：DICE PHY F13：纠错前错误率按负载分类柱状图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六种基线信号质量下逐应用前置 flit 错误率对数柱组](../experimental/assets/isca-2026-dicephy-F13.png)](../experimental/assets/isca-2026-dicephy-F13.png)

**F13，物理 p10，arXiv:2607.24221v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dicephy.md#dicephy-f13) · [原文](https://arxiv.org/pdf/2607.24221v2#page=10)。

**先看图：** 哪个因素是横轴分类，哪个是图例扫描？绿色柱意味着单独的另一种算法吗？

<details><summary>核对答案与选图建议</summary>

§IV-B2 采用同一 DICE 模型、六个基线信号质量对比各应用的纠错前 flit 错误率；绿色35dB是默认设置强调色，其余是同一模型的参数组，不代表另一算法。横轴负载、纵轴对数 FER，最右为 GMEAN。误差比例不是错误总数，图内没有各负载 flit 样本数。参照 F14 看纠错后的同一指标，但两张图没有直接列出原始样本数。

**数据 → 画法：** 多个类别和少量参数组可用分组柱状图；强调默认基线时在图例明说，不把颜色视为变量数值。 对读 [F2 模型参数关系](design-systems.md#dice-model-parameters)、[F11 路由器反馈](design-systems.md#dice-router-feedback) 与 [F12 实机验证](experimental-validation.md#dicephy-f12)。局部建模结果不能代替整机测量。

</details>

<a id="dicephy-f14"></a>
## 原图卡：DICE PHY F14：纠错后错误率与 F13 对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![纠错后六种信号质量与各应用的对数柱形图](../experimental/assets/isca-2026-dicephy-F14.png)](../experimental/assets/isca-2026-dicephy-F14.png)

**F14，物理 p10，arXiv:2607.24221v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dicephy.md#dicephy-f14) · [原文](https://arxiv.org/pdf/2607.24221v2#page=10)。

**先看图：** 为何某些柱在纠错后不见了？可否直接用柱高差算被纠正的百分比？

<details><summary>核对答案与选图建议</summary>

§IV-B2 与下一页正文报告纠错后 FER，并称平均纠正原始错误的97.8%，剩余2.2%需重传；这是相对原始错误数的比例，不是全部 flit 中2.2%出错。F13/F14 的纵轴都是对数，柱高差不能直接转成算术比例；没有绘出柱的组不能自动等同于0、没有样本明细亦不足以重算整体加权比例。这里是模型运行的误码评估，非真实链路现场统计。

**数据 → 画法：** 前后使用一致分组和颜色；图轴若采用对数，则直接标注比例定义。缺柱、零值或低于检测限应在图例中分别解释。 对读 [F2 模型参数关系](design-systems.md#dice-model-parameters)、[F11 路由器反馈](design-systems.md#dice-router-feedback) 与 [F12 实机验证](experimental-validation.md#dicephy-f12)。局部建模结果不能代替整机测量。

</details>

<a id="dicephy-f15"></a>
## 原图卡：DICE PHY F15：链路符号吞吐配置与平均包延迟

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![逐负载分组柱对比2到32 symbols/cycle的目标包延迟](../experimental/assets/isca-2026-dicephy-F15.png)](../experimental/assets/isca-2026-dicephy-F15.png)

**F15，物理 p11，arXiv:2607.24221v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dicephy.md#dicephy-f15) · [原文](https://arxiv.org/pdf/2607.24221v2#page=11)。

**先看图：** 符号每周期与物理线路每秒传输次数可以直接等同吗？

<details><summary>核对答案与选图建议</summary>

§IV-B3 扫描模型的每周期符号数2–32，按2 symbols/cycle配置归一化平均包延迟（APL），不同负载各自基线。横轴为应用类别，图例是模型配置而非时间或多个实施方案；实际每秒物理符号率还取决于对应周期及链路组织，不能只由图给出 GB/s。文中报告高符号率边际收益递减，但此图只是模拟目标网络延迟，不是吞吐率实测或仿真器运行速度。

**数据 → 画法：** 几个离散硬件配置在多个应用上的敏感性适合分组柱，明确扫描单位和组内基线；后续用同配置执行时间对读。 对读 [F2 物理层模型参数](design-systems.md#dice-model-parameters)、[F3 目标延迟分解](experimental-components-continued.md#dicephy-f3) 与 [F21 宿主机时间](experimental-components-continued.md#dicephy-f21)。

</details>

<a id="dicephy-f16"></a>
## 原图卡：DICE PHY F16：链路配置的应用级执行时间

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![相同链路配置与负载下的归一化应用执行时间柱](../experimental/assets/isca-2026-dicephy-F16.png)](../experimental/assets/isca-2026-dicephy-F16.png)

**F16，物理 p11，arXiv:2607.24221v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dicephy.md#dicephy-f16) · [原文](https://arxiv.org/pdf/2607.24221v2#page=11)。

**先看图：** F15 包延迟减半是否必然令 F16 程序时间减半？

<details><summary>核对答案与选图建议</summary>

§IV-B3 同样归一化至2 symbols/cycle，指标从平均包延迟改为应用执行时间。通信密集负载改善较明显，而 leela、radiosity 等受影响小。不能用 F15 的延迟相对值当执行时间比例，也不能反推单位时间内总包数；无实际秒数且属于同一模拟评估。

**数据 → 画法：** 配对机制指标与端到端指标用同顺序及配置图例，保留不同纵轴名称；不要把两组柱合成一个提升百分比。 对读 [F2 物理层模型参数](design-systems.md#dice-model-parameters)、[F3 目标延迟分解](experimental-components-continued.md#dicephy-f3) 与 [F21 宿主机时间](experimental-components-continued.md#dicephy-f21)。

</details>

<a id="dicephy-f17"></a>
## 原图卡：DICE PHY F17：IOD 延迟参数与包平均延迟

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![1、3、5周期配置下各负载的目标网络延迟分组柱](../experimental/assets/isca-2026-dicephy-F17.png)](../experimental/assets/isca-2026-dicephy-F17.png)

**F17，物理 p11，arXiv:2607.24221v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dicephy.md#dicephy-f17) · [原文](https://arxiv.org/pdf/2607.24221v2#page=11)。

**先看图：** 图注写 IOD link latency，正文讲的是 router latency，能直接当物理链路传播时间看吗？

<details><summary>核对答案与选图建议</summary>

§IV-B4 明确说改变 IOD router latency，F17/F18 图注却称 IOD link latency；图例仅标1/3/5周期。本文保留原图术语差异，按正文解释为 IOD 路由器延迟参数扫描，不推断具体物理传播时间。APL 是目标包平均延迟，1-cycle柱为可见归一化参照（约1），并不意味着绝对APL为1周期。

**数据 → 画法：** 参数名同时放在图例和坐标说明；图注与方法术语不一致时先记录核对，不擅自改原图。 对读 [F2 物理层模型参数](design-systems.md#dice-model-parameters)、[F3 目标延迟分解](experimental-components-continued.md#dicephy-f3) 与 [F21 宿主机时间](experimental-components-continued.md#dicephy-f21)。

</details>

<a id="dicephy-f18"></a>
## 原图卡：DICE PHY F18：IOD 配置对应用执行时间的影响

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![同一1、3、5周期配置的归一化执行时间](../experimental/assets/isca-2026-dicephy-F18.png)](../experimental/assets/isca-2026-dicephy-F18.png)

**F18，物理 p11，arXiv:2607.24221v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dicephy.md#dicephy-f18) · [原文](https://arxiv.org/pdf/2607.24221v2#page=11)。

**先看图：** 每个负载都受相同百分比影响吗？1-cycle柱等于程序运行了1周期吗？

<details><summary>核对答案与选图建议</summary>

§IV-B4 讨论通过 IOD 的通信比例，leela、radio 等计算密集应用受影响小；bfs、cc 等跨片通信较多时更敏感。图注仍用 link、正文用 router，和 F17 一并记录。图例的周期数是模型参数，纵轴的归一化执行时间无量纲，以1-cycle配置为可见组内参照；无法得知真实芯片或宿主机耗时。

**数据 → 画法：** 对同一参数扫描使用一致配色及排序，另给应用级结果；差异要结合路径使用比例，而非所有负载整体平均。 对读 [F2 物理层模型参数](design-systems.md#dice-model-parameters)、[F3 目标延迟分解](experimental-components-continued.md#dicephy-f3) 与 [F21 宿主机时间](experimental-components-continued.md#dicephy-f21)。

</details>

<a id="dicephy-f19"></a>
## 原图卡：DICE PHY F19：共享缓存范围与目标包延迟

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![单片、Garnet/DICE及全局/局部共享LLC五组的归一化平均包延迟](../experimental/assets/isca-2026-dicephy-F19.png)](../experimental/assets/isca-2026-dicephy-F19.png)

**F19，物理 p12，arXiv:2607.24221v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dicephy.md#dicephy-f19) · [原文](https://arxiv.org/pdf/2607.24221v2#page=12)。

**先看图：** GS／LS表示模型不同，还是缓存共享组织不同？

<details><summary>核对答案与选图建议</summary>

§IV-B5 比较全局共享 LLC（GS）及局部共享 LLC（LS），在 HG 与 DICE 模型下分别构成配置；另有单片基线。此处为 multi-programmed workloads：同一基准的多个独立进程在不同片上同时运行，不是 F23 多线程共享同一程序的试验。图内柱高为相对单片的目标平均包延迟，不能据柱推断绝对周期或所有跨片访问比例。

**数据 → 画法：** 两因素组合用成组图例明确模型和硬件配置，有额外参考组则单独标识；必要时另给硬件结构图说明共享范围。 对读 [F2 物理层模型参数](design-systems.md#dice-model-parameters)、[F3 目标延迟分解](experimental-components-continued.md#dicephy-f3) 与 [F21 宿主机时间](experimental-components-continued.md#dicephy-f21)。

</details>

<a id="dicephy-f20"></a>
## 原图卡：DICE PHY F20：共享缓存范围与应用执行时间

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![同五组缓存组织及模拟器模型的归一化执行时间](../experimental/assets/isca-2026-dicephy-F20.png)](../experimental/assets/isca-2026-dicephy-F20.png)

**F20，物理 p12，arXiv:2607.24221v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dicephy.md#dicephy-f20) · [原文](https://arxiv.org/pdf/2607.24221v2#page=12)。

**先看图：** 为什么 F19 某些平均包延迟高出数倍，F20 的程序时间却不等比例增长？

<details><summary>核对答案与选图建议</summary>

§IV-B5 同配置切换至目标执行时间指标，局部共享时不少负载接近单片，但全局共享与 DICE 的差距随应用变化；此结果来自相同多程序模拟设置，而不是对量产全局共享或局部共享处理器的直接测量。另注意 F23 是全局共享 LLC 上的单／多线程对比，不应以此图自动推断多线程的 GS 与 LS 差异。

**数据 → 画法：** 并列两个因子对照图分别回答局部代价及系统影响，明确二者归一化参照与负载形态；不把相同配置的两张图当独立重复实验。 对读 [F2 物理层模型参数](design-systems.md#dice-model-parameters)、[F3 目标延迟分解](experimental-components-continued.md#dicephy-f3) 与 [F21 宿主机时间](experimental-components-continued.md#dicephy-f21)。

</details>

<a id="bpsf-f12"></a>
## 原图卡：BP-SF：把目标质量放横轴，代价放纵轴，如何表现急剧折返？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F12，每轮逻辑错误率反向对数横轴与串行迭代数对数纵轴，成对均值及Worst曲线。](../experimental/assets/hpca-2026-bpsf-F12.png)](../experimental/assets/hpca-2026-bpsf-F12.png)

**F12，物理 p9，arXiv:2507.00254v3，固定样本论文的独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-bpsf.md#bpsf-f12) · [原文](https://arxiv.org/pdf/2507.00254v3#page=9)。

**先看图：** 向右走表示错误率增加还是降低？虚线是否像F13一样指后处理阶段平均值？

<details><summary>核对答案与选图建议</summary>

F12横轴从10⁻¹降至10⁻⁴，向右代表更低逻辑错误率；纵轴是迭代数而不是耗时，两轴对数。各色区分配置，实线Average与虚线Worst来自图例，不能视为置信区间、后处理平均值或P99。§V-C明确按串行执行累计迭代数，不表示并行实现时延；固定物理错误率3×10⁻³，逻辑错误率高于10⁻³时采用10,000次模拟、低于时100,000次，采样预算会改变。曲线拐点仅支持这些设置的代价—质量权衡，不是所有规模的统一阈值。

**数据 → 画法：** 同一目标质量的代价比较用代价—质量曲线；反向轴标明方向，标记有限观测点评价预算，区分平均工作量与极端工作量。 对读 [F4条件流程](../gallery/papers/hpca-2026-bpsf.md#f4) 与 [F15延迟分布](experimental-time.md#bpsf-f15)。

</details>

<a id="bpsf-f13"></a>
## 原图卡：BP-SF：总体平均时延与失败后条件平均时延能直接相减吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F13，四种问题规模下两种方法总体平均时间与失败后条件时间。](../experimental/assets/hpca-2026-bpsf-F13.png)](../experimental/assets/hpca-2026-bpsf-F13.png)

**F13，物理 p9，arXiv:2507.00254v3，固定样本论文的独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-bpsf.md#bpsf-f13) · [原文](https://arxiv.org/pdf/2507.00254v3#page=9)。

**先看图：** 为什么顶部虚线可能比实线高一个数量级？能否把实线减去虚线得到初始阶段的时间？

<details><summary>核对答案与选图建议</summary>

§V-C和图注明确固定物理错误率3×10⁻³；横轴6426/8784/12474/26208表示实验电路的误差机制数（不是量子比特数），上方斜标签标识不同代码。纵轴ms对数，实线为总体平均时间；虚线只在初始解码失败的样本中统计后处理平均值，两个集合分母不同，所以不能直接相减或当作堆叠成分。正文报告最大该代码规模下总体时间约为另一方法0.63×，而失败后条件时间约0.1×；二者不等价于同一批请求尾分位数。与F12虚线含义不同，必须重新读图注。

**数据 → 画法：** 将总体与条件子群画为同单位成对曲线，并明确子群筛选条件、样本数与发生率；若要做时间分解，必须使用同样本的可加阶段。 对读 [F4条件流程](../gallery/papers/hpca-2026-bpsf.md#f4) 与 [F15延迟分布](experimental-time.md#bpsf-f15)。

</details>

<a id="balboa-f10"></a>
## 原图卡：BALBOA：吞吐曲线的垂直差值是否就是加速倍数？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BALBOA F10，预处理+传输吞吐随缓冲区大小变化，垂线标两条件差值。](../experimental/assets/osdi2026-balboa-F10.png)](../experimental/assets/osdi2026-balboa-F10.png)

**F10，物理 p12，arXiv:2507.20412v1，固定样本论文的独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-osdi2026-balboa.md#balboa-f10) · [原文](https://arxiv.org/pdf/2507.20412v1#page=12)。

**先看图：** 图中竖排的8010MB/s是否为加速比？改变了预处理位置之外还有没有改变传输路径？

<details><summary>核对答案与选图建议</summary>

§8.2和F9区分三个配置：①CPU预处理再复制到GPU、②FPGA预处理仍经CPU内存复制、③FPGA预处理直接传GPU。F10比较①与③，即同时改变预处理位置和数据传输路径；竖线标两曲线的绝对吞吐差（MB/s），不是误差条或相对倍数。缓冲区大小按2倍递增、标签用Byte，不是线性时间。正文约700对8500MB/s；FPGA与GPU跨NUMA，局部PCIe路径约70Gbps/8500MB/s限制，不等于100G网络上限。

**数据 → 画法：** 多配置共同变化时，用对照设置图或表标明区别；差值标注保留单位，若主张倍数另列明确分母。 对读 [F2数据/控制流水线](design-organization.md#balboa-rx-tx-state) 和[测试拓扑 F9（仅原文链接）](https://arxiv.org/pdf/2507.20412v1#page=11)。

</details>
