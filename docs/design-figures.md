# 架构与机制图：怎样把系统讲清楚？

[首页](../README.md) · [实验数据图](experimental-figures.md) · [按19类研究对象找原图](../catalog/by-object.md) · [贡献案例](../CONTRIBUTING.md)

先选读者要追踪的对象，再决定框和箭头。下面 5 个案例使用已发布、逐图标注来源与许可的原图；点击图号直接在 GitHub 看图。建议是原创解读，复用既有版本与审核记录，不新增图或声称本轮重新审完论文。

| 读者的问题 | 案例 | 画法起点 |
|---|---|---|
| 系统有哪些部件、数据在哪里？ | [PIPM F6/F7](#overview) | 先画归属边界，再画映射与动作 |
| 数据和控制怎样通过流水线？ | [DICE F4/F11](#pipeline) | 沿一个包追数据，反向反馈单独编码 |
| 谁必须等谁？ | [vCXLGen F4/F6](#protocol) | 参与者泳道＋消息；分支另画状态图 |
| 一个抽象项落在哪种表示？ | [LVM F7/F8](#representation) | 路径图与字段图分开，保留对应名称 |
| 一套方法在哪一步测量或模拟？ | [LoopPoint F2/F4](#workflow) | 工作流与测量边界分两层 |

<a id="overview"></a>
## 1. 架构总览：位置、映射、搬运分开画

[![PIPM · ASPLOS 2026 · 样本外补充 F6：点击查看完整图、来源和许可](../gallery/assets/asplos-2026-pipm-F6-4ba81c7e9fa7bba7.png)](../gallery/papers/asplos-2026-pipm.md#f6)

*已显示原图 · CC BY 4.0 · [署名、来源与修改说明](../gallery/papers/asplos-2026-pipm.md#f6)*

**原图：** PIPM，16页 ASPLOS 2026 作者固定 Git 稿，[F6 p5](../gallery/papers/asplos-2026-pipm.md#f6) → [F7 p6](../gallery/papers/asplos-2026-pipm.md#f7) → [F9 p8](../gallery/papers/asplos-2026-pipm.md#f9)。F6 全局表选目的主机，局部表给本地地址；F7 更新映射不等于搬完一页，F9 才以条件化事件解释缓存行移动。

**画法：** 先圈主机与 CXL 节点的归属，给表项和应用数据不同的名称；为查询、映射更新、实际迁移标不同动词。总览只保留跨边界接口，具体条件放到 F9 式局部机制图；大量字段用表格，不把每一位挤进总览。

**反例：** 把更新目录的箭头画成整页传输，会误导读者以为选择主机就立即迁移。框是目标系统组件，不应混入运行模拟器的宿主进程。

<a id="pipeline"></a>
## 2. Pipeline：数据与反馈不共用一个模糊箭头

[![DICE PHY · ISCA 2026 / arXiv v2 F4：点击查看完整图、来源和许可](../gallery/assets/isca-2026-dicephy-F4-25eb5384717827f2.png)](../gallery/papers/isca-2026-dicephy.md#f4)

*已显示原图 · CC BY 4.0 · [署名、来源与修改说明](../gallery/papers/isca-2026-dicephy.md#f4)*

**原图：** DICE PHY，arXiv:2607.24221v2，[F4 p4](../gallery/papers/isca-2026-dicephy.md#f4)与[F11 p8](../gallery/papers/isca-2026-dicephy.md#f11)，必要时回到[F6 p5](../gallery/papers/isca-2026-dicephy.md#f6)。F4 展示串并边界及 ACK/NACK，F11 展开封包。

**画法：** 先沿单次正向数据标输入／输出表示，再用单独的线型或文字标反向控制；阶段框写执行动作，跨线处写传输对象。封包内部格式另画一个放大框，并沿用字段名称；其字节账与实际吞吐交给另一张评估图。

**反例：** 一根无标签回箭头无法区分重传、确认与循环处理；等宽框也不代表等时延。读者若需要精确条件，用短表列出 ACK/NACK 的触发与后续动作，而不是加更多装饰箭头。

<a id="protocol"></a>
## 3. 时序／协议：消息顺序与状态分支分两张

[![vCXLGen · ASPLOS 2026 · 样本外补充 F4：点击查看完整图、来源和许可](../gallery/assets/asplos-2026-vcxlgen-F4-59777761ef8bdad6.png)](../gallery/papers/asplos-2026-vcxlgen.md#f4)

*已显示原图 · CC BY 4.0 · [署名、来源与修改说明](../gallery/papers/asplos-2026-vcxlgen.md#f4)*

**原图：** vCXLGen，20页 ASPLOS 2026 作者固定 Git 稿，[F4 p5](../gallery/papers/asplos-2026-vcxlgen.md#f4) → [F6 p7](../gallery/papers/asplos-2026-vcxlgen.md#f6)。先问本地 Ack 等哪条跨域响应，再从 `(S,S)+GetM` 找消息分支与后果。

**画法：** 以参与者为泳道，以有方向、带消息名的箭头表示发送与接收，标出等待结束条件。时序示例只讲一条具体路径；状态图补其他合法分支，边标触发／动作，节点注明状态属于谁。

**反例：** 示意箭头间距不是测量延迟；一条成功路径不证明协议正确或覆盖全部故障。若条件过多，转移表比交叉连线更易核查。

<a id="representation"></a>
## 4. 局部机制与表示：不要让字段图冒充完整预算

[![LVM · MICRO 2025 F8：点击查看完整图、来源和许可](../gallery/assets/micro-2025-lvm-F8-78b813d9e61ee061.png)](../gallery/papers/micro-2025-lvm.md#f8)

*已显示原图 · CC BY 4.0 · [署名、来源与修改说明](../gallery/papers/micro-2025-lvm.md#f8)*

**原图：** LVM，MICRO 2025 作者版，[F7 p9](../gallery/papers/micro-2025-lvm.md#f7)与[F8 p9](../gallery/papers/micro-2025-lvm.md#f8)。同一模型请求有 walk cache 命中与主存按需取模型的备选路径；到叶节点后读取 PTE，PTE 不存 LWC。F8 所示位段不含正文提及但未定位的 ASID。

**画法：** 路径图用条件标明备选而非连续步骤；字段图按位段列名称与已知宽度，用同一名称连接正文。未画出的字段明确写“本图省略／正文另述”，不要自行补宽度。

**反例：** 把编号①②读成必经的先后步骤，或把可见位宽之和当完整存储预算。完整字段、对齐和实现开销更适合另列表格。

<a id="workflow"></a>
## 5. 方法工作流：抽样对象与测量边界另画

[![LoopPoint · TACO 2026 · 样本外补充 F2：点击查看完整图、来源和许可](../gallery/assets/taco-2026-looppoint-F2-b5924a78d7c491e0.png)](../gallery/papers/taco-2026-looppoint.md#f2)

*已显示原图 · CC BY 4.0 · [署名、来源与修改说明](../gallery/papers/taco-2026-looppoint.md#f2)*

**原图：** LoopPoint，25页 TACO 2026 扩展作者稿，[F2 p5](../gallery/papers/taco-2026-looppoint.md#f2) → [F4 p13](../gallery/papers/taco-2026-looppoint.md#f4)。前者沿循环限定区段选择代表性工作，后者用 ROIperf 描述真机测量的起止边界，不是结果曲线。

**画法：** 工作流框写输入产物、选择动作和去向；用不同标签区分真实执行、trace 与详细模拟。测量边界在单独时序图写出程序起止、ROI 起止和计数器读出，别让“选择区间”隐含测量已完成。

**反例：** 将宿主执行步骤画成目标硬件拓扑，或把时间线的宽度读成实测。若关心样本权重和汇总公式，用表格／公式补证据，不把数字全塞入流程框。

## 从草稿到可审阅的图组

1. 写出唯一主问题，选一条数据、消息或状态贯穿全图。
2. 为每种框和箭头写一句图例；总览与局部图复用名称。
3. 若第二张图换了对象、场景或版本，显式标明；不要假造连续执行。
4. 机制图解释“如何”，实验图再检验“是否有效”：继续到[实验轨](experimental-figures.md)。

更多练习：[两张机制图怎么对照读](reading-mechanism-pairs.md)、[跨图追踪同一数据](tracing-data-across-figures.md)、[选图指南](figure-selection.md)、[风格约定](style-and-conventions.md)、[练习与答案](exercises.md)。
