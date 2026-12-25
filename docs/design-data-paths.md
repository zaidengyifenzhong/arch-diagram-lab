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
