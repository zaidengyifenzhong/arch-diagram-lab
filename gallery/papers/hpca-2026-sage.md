# SAGe: A Lightweight Algorithm-Architecture Co-Design for Mitigating the Data Preparation Bottleneck in Large-Scale Genome Sequence Analysis

[返回图集](../README.md) · SAGe · arXiv v4 · 4个非实验图示条目

研究对象：专用加速器与可重构/存内计算平台 / SAGe基因组数据解压加速平台

可先区分离线压缩与在线数据准备，再展开流式解压硬件，最后比较三种部署边界；示意流程解释方法，不代替实验结果，也不是必须图模板。

F5 数据准备与压缩存储流程 → F8 变长数据与引导数组 → F11 流式解压架构（读段构建单元） → F12 三种加速器集成方案

SAGe · arXiv v4固定版本；源PDF哈希与既有许可记录匹配；不独立断言正式会议身份或出版商版本一致。收录F5/F8/F11/F12，其余图未纳入此次审核。

## F5

[精选：读写路径的不同处理职责](../../docs/design-specialized.md#sage-read-write-roles) · [F11：内部单元](#f11) · [F12：集成方案](#f12)。

### 图 5

**非实验图 · 数据准备与压缩存储工作流图**

![图 5：数据准备与压缩存储工作流图。SAGe · arXiv v4，PDF 第 6 页。](../assets/arxiv-2504.03732v4-sage-F5-933228a5d9e08968.png)

[原文物理页 6](https://arxiv.org/pdf/2504.03732v4#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

子图 a 表达分析系统发起请求、存储读取、硬件解压与返回；子图 b 表达主机压缩及存储。 读写方向与编号步骤区分离线压缩和在线数据准备。 机制或架构示意，非实测性能结果；具体效果需阅读论文评估部分。 固定arXiv版本，不声称与出版社版一致；仅收录指定图，不代表其余图已审核或可再分发。

署名：Nika Mansouri Ghiasi, Talu Güloglu, Harun Mustafa, Can Firtina, Konstantina Koliogeorgi, Konstantinos Kanellopoulos, Haiyu Mao, Rakesh Nadig, Mohammad Sadrosadati, Jisung Park, and Onur Mutlu. SAGe: A Lightweight Algorithm-Architecture Co-Design for Mitigating the Data Preparation Bottleneck in Large-Scale Genome Sequence Analysis. arXiv:2504.03732v4, 22 January 2026. Source: https://arxiv.org/abs/2504.03732v4. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Cropped from exact version PDF and rasterized at 240 dpi; main caption excluded, diagram content unchanged. No endorsement implied.

修改说明：Cropped from exact version PDF and rasterized at 240 dpi; main caption excluded, diagram content unchanged.

## F11

[精选：单元与局部路径分层编号](../../docs/design-specialized.md#sage-unit-paths) · [F12：整体部署边界](#f12)。

### 图 11

**非实验图 · 流式解压硬件架构图**

![图 11：流式解压硬件架构图。SAGe · arXiv v4，PDF 第 9 页。](../assets/arxiv-2504.03732v4-sage-F11-42927f57a2dcfaf8.png)

[原文物理页 9](https://arxiv.org/pdf/2504.03732v4#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

扫描单元、读段构建单元和控制单元连接位置数组、引导数组、共识序列与输出序列。 编号路径连接扫描、计数、匹配位置处理、读段重构和输出；寄存器与计数器显示轻量硬件组成。 机制或架构示意，非实测性能结果；具体效果需阅读论文评估部分。 固定arXiv版本，不声称与出版社版一致；仅收录指定图，不代表其余图已审核或可再分发。

署名：Nika Mansouri Ghiasi, Talu Güloglu, Harun Mustafa, Can Firtina, Konstantina Koliogeorgi, Konstantinos Kanellopoulos, Haiyu Mao, Rakesh Nadig, Mohammad Sadrosadati, Jisung Park, and Onur Mutlu. SAGe: A Lightweight Algorithm-Architecture Co-Design for Mitigating the Data Preparation Bottleneck in Large-Scale Genome Sequence Analysis. arXiv:2504.03732v4, 22 January 2026. Source: https://arxiv.org/abs/2504.03732v4. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Cropped from exact version PDF and rasterized at 240 dpi; main caption excluded, diagram content unchanged. No endorsement implied.

修改说明：Cropped from exact version PDF and rasterized at 240 dpi; main caption excluded, diagram content unchanged.

## F12

### 图 12

**非实验图 · 基因分析加速器集成方案对比图**

![图 12：基因分析加速器集成方案对比图。SAGe · arXiv v4，PDF 第 10 页。](../assets/arxiv-2504.03732v4-sage-F12-92c826d14ac38d59.png)

[原文物理页 10](https://arxiv.org/pdf/2504.03732v4#page=10) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

并列展示独立总线设备、与分析系统同芯片以及 SSD 内部集成三种 SAGe 部署。 不同系统边界体现设备之间的数据流和硬件放置选择。 机制或架构示意，非实测性能结果；具体效果需阅读论文评估部分。 固定arXiv版本，不声称与出版社版一致；仅收录指定图，不代表其余图已审核或可再分发。

署名：Nika Mansouri Ghiasi, Talu Güloglu, Harun Mustafa, Can Firtina, Konstantina Koliogeorgi, Konstantinos Kanellopoulos, Haiyu Mao, Rakesh Nadig, Mohammad Sadrosadati, Jisung Park, and Onur Mutlu. SAGe: A Lightweight Algorithm-Architecture Co-Design for Mitigating the Data Preparation Bottleneck in Large-Scale Genome Sequence Analysis. arXiv:2504.03732v4, 22 January 2026. Source: https://arxiv.org/abs/2504.03732v4. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Cropped from exact version PDF and rasterized at 240 dpi; main caption excluded, diagram content unchanged. No endorsement implied.

修改说明：Cropped from exact version PDF and rasterized at 240 dpi; main caption excluded, diagram content unchanged.


## F8

**非实验图 · 变长编码的索引表、引导数组及数据数组关联**

![SAGe F8：Association Table、MMPGA与MMPA三种对象及字段对应箭头。](../assets/arxiv-2504.03732v4-sage-F8-1ab4e6a781f533a6.png)

[原文物理 p8](https://arxiv.org/pdf/2504.03732v4#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选](../../docs/design-organization.md#sage-guide-data-array)

§5.1.1：图中左侧Association Table解释引导数组中的编码与数据数组条目位宽的对应；上方MMPGA显示引导字段，下方MMPA显示变长数据字段。编号和颜色用来追踪同一个逻辑记录在两种表示中的对应；2、4、8是条目bit数，不是解码周期或总线宽度。图不表达物理内存地址、资源数量或吞吐量，也不说明任意数据集均使用图中的参数。它是存储格式和解码过程的示例，硬件处理职责需要对读F11。

署名：Nika Mansouri Ghiasi, Talu Güloglu, Harun Mustafa, Can Firtina, Konstantina Koliogeorgi, Konstantinos Kanellopoulos, Haiyu Mao, Rakesh Nadig, Mohammad Sadrosadati, Jisung Park, and Onur Mutlu. SAGe: A Lightweight Algorithm-Architecture Co-Design for Mitigating the Data Preparation Bottleneck in Large-Scale Genome Sequence Analysis. arXiv:2504.03732v4, 22 January 2026. Source: https://arxiv.org/abs/2504.03732v4. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 8 cropped from exact arXiv v4 PDF at 432 dpi; annotations and diagram content retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[48, 609, 299, 696]` PDF点；432 dpi；1506×522；PNG SHA-256 `1ab4e6a781f533a6d698e612296c1f5fb7f7c36d5fd8fc10859bec98cd912809`。
