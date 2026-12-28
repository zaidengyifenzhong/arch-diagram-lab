# 数据中心传输协议：负载、拓扑、机制与敏感性验证

[实验图鉴入口](experimental-figures.md) · [选图矩阵](experimental-selection.md#choose-by-data) · [按问题浏览](experimental-browse.md#browse-experiments)

从 [dcSim 的交换机队列、路径与理想时序图](../gallery/papers/nines-2026-dcsim.md) 出发，区分无限流量时间序列、有限通信任务的完成时间和机制验证。该论文在 dcPIM 仿真器内研究网络传输协议，并非实际设备测量，也不是单独的通用离线仿真器。先读 F4–F8 的负载与拓扑对照，再看 F9–F11 对参数和机制的验证，最后读 F12–F13 的策略取舍。实验设置 §4.1：128 主机，三层 fat-tree（k=8），每链路 800 Gbps，默认 9 KB 帧、500 KB/端口，20 次仿真均值及 SEM；各扫描改变的条件见各卡。F3 的多级反例说明成功探测不构成普遍零丢包承诺。

<a id="dcsim-f4"></a>
## 原图卡：dcSim F4：无限流量下共享时间轴的利用率、丢包和乱序

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三个时间序列面板，四种协议的网络利用率、丢弃百分比和乱序百分比](../experimental/assets/nines-2026-dcsim-F4.png)](../experimental/assets/nines-2026-dcsim-F4.png)

**F4，物理 p11，NINeS 2026, OASIcs 139, article 19, pp. 19:1–19:22, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-nines-2026-dcsim.md#dcsim-f4) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf#page=11)。

**先看图：** 三条曲线的百分比是否采用相同分母？0%丢包是否适用于后续所有负载？

<details><summary>核对答案与选图建议</summary>

§4.1–4.2/F4：在dcPIM模拟器中，默认128主机、k=8三层fat-tree、800Gbps、9KB帧、500KB/端口，B=12短包。图横轴至1000µs，(a)接收数据量/该时间段主机总链路容量，(b)丢包百分比，(c)乱序百分比（正文一般指标定义按测量间隔非最大序号包数，此处画比例，未明确比例细节）；不是把三个百分比相加。dcSim约97%稳态利用率且图示零丢包、零乱序；与其他算法差距不等于吞吐加速倍数，也不保证其他拓扑或有限流量零丢包。每配置仿真20次，作者一般报告均值及SEM。

**数据 → 画法：** 连续时间上的吞吐/异常对比用共享时间轴分面；清楚标注各百分比的分母和统计窗口，不以一个时间序列替代任务完成时间。

</details>

<a id="dcsim-f5"></a>
## 原图卡：dcSim F5：不同通信模式的相同流大小扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两幅分组柱状图，Permutation和All-to-all的CCT随0.5至4倍BDP变化](../experimental/assets/nines-2026-dcsim-F5.png)](../experimental/assets/nines-2026-dcsim-F5.png)

**F5，物理 p12，NINeS 2026, OASIcs 139, article 19, pp. 19:1–19:22, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-nines-2026-dcsim.md#dcsim-f5) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf#page=12)。

**先看图：** 为什么不能从两幅图的柱高直接比较CCT？0.5×时哪个反例值得关注？

<details><summary>核对答案与选图建议</summary>

§4.1–4.2/F5：BDP为87包，单个collective使用128主机，permutation每主机一个流（128流），all-to-all为128×127个流；不是同等网络总字节量。两面板纵轴µs但范围分别约600和20000。CCT为collective最后一个包到达的时间；每配置20次模拟均值与SEM。0.5× permutation时dcPIM比dcSim更快，正文指出短流不启动完整控制算法；相同0.5× all-to-all下控制缺失反而使dcPIM更慢。不能用单一稀疏流量结果证明总体优越。

**数据 → 画法：** 同一横轴和算法编码，按不同通信模式分面；明确总流量和纵轴范围差异，保留使主张失效的低负载点。

</details>

<a id="dcsim-f6"></a>
## 原图卡：dcSim F6：单个不均匀collective的四指标联合比较

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四面板扫描平均流大小，CCT、丢包率、总排队延迟、乱序包数](../experimental/assets/nines-2026-dcsim-F6.png)](../experimental/assets/nines-2026-dcsim-F6.png)

**F6，物理 p12，NINeS 2026, OASIcs 139, article 19, pp. 19:1–19:22, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-nines-2026-dcsim.md#dcsim-f6) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf#page=12)。

**先看图：** CCT更小而排队延迟并非最小，会矛盾吗？乱序图中的单位与F4相同吗？

<details><summary>核对答案与选图建议</summary>

§4.1–4.2/F6：单个all-to-all-v使用随机接收者形成不均衡流量，以流大小平均值/BDP作横轴。CCT是最后包完成时间，(c)作者称总排队延迟但定义为数据包从源发送到目的到达的时间（非仅队列等待），(d)乱序为包数，不是F4的百分比。dcSim各点CCT较低，正文报告平均改善12.5%（未明确跨基线汇总方式）；该图呈零丢包与乱序，不保证所有场景。均值及SEM来自20次模拟。

**数据 → 画法：** 把任务级完成、数据包级时间、异常比例及计数分面展示，不能只报告CCT或把计数与比例混用。

</details>

<a id="dcsim-f7"></a>
## 原图卡：dcSim F7：并行collective的完成与排队取舍

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四面板扫描五个并发all-to-all-v的平均流大小，CCT、丢包率、排队延迟、乱序数](../experimental/assets/nines-2026-dcsim-F7.png)](../experimental/assets/nines-2026-dcsim-F7.png)

**F7，物理 p13，NINeS 2026, OASIcs 139, article 19, pp. 19:1–19:22, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-nines-2026-dcsim.md#dcsim-f7) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf#page=13)。

**先看图：** 五个collective同时运行一定意味着比F6单个流量更大吗？最小排队与最短CCT一致吗？

<details><summary>核对答案与选图建议</summary>

§4.1–4.2/F7：五个collective从{8,16,32,64}随机选择参与主机数，主机可能重叠；流大小仍以平均BDP倍数表示。此处并非F6同一个128主机全互连请求简单复制五次，正文指出总负载较低。CCT跨collective平均。pHost保守调度使排队延迟最低但CCT较高；dcSim乱序出现非零小值。纵轴与F6部分尺度不同，不能用像素高度跨图推断。误差条为20次均值SEM而非尾延迟。

**数据 → 画法：** 多租户/并发场景复用四面板语法但明确参与规模与平均方式，展示局部指标改善未必意味着整体任务更快。

</details>

<a id="dcsim-f8"></a>
## 原图卡：dcSim F8：核心层降容量后的鲁棒性对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五个collective、半数核心交换机可用，四面板比较不同算法的完成、丢包、排队、乱序](../experimental/assets/nines-2026-dcsim-F8.png)](../experimental/assets/nines-2026-dcsim-F8.png)

**F8，物理 p13，NINeS 2026, OASIcs 139, article 19, pp. 19:1–19:22, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-nines-2026-dcsim.md#dcsim-f8) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf#page=13)。

**先看图：** 相比F7改变了负载还是网络？该图能证明任何故障都可以避免吗？

<details><summary>核对答案与选图建议</summary>

§4.2/F8：沿用五个all-to-all-v基线，保留奇数编号核心交换机并将其余核心速率降至原1%以近似减半，而非报告真实故障切换。图中dcSim CCT低、丢包与乱序很小；同图其他协议损失明显。F7和F8的纵轴尺度并不一致；比较相同横轴数值的真实单位而不是像素。它支撑这一个阻塞拓扑下的表现，并不证明一般多跳无丢包（F3为反例）。

**数据 → 画法：** 保持流量及指标不变、单独改变可用拓扑容量，拥塞场景分面复用同一图形语法并写清瓶颈约束。

</details>

<a id="dcsim-f9"></a>
## 原图卡：dcSim F9：五种单因素扫描的量纲和基线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五面板展示报文大小、缓冲容量、collective数量、最大collective规模和时钟漂移下CCT](../experimental/assets/nines-2026-dcsim-F9.png)](../experimental/assets/nines-2026-dcsim-F9.png)

**F9，物理 p14，NINeS 2026, OASIcs 139, article 19, pp. 19:1–19:22, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-nines-2026-dcsim.md#dcsim-f9) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf#page=14)。

**先看图：** 哪个面板改变的是时钟漂移而非算法？缓冲大小扫描是否只改变Data缓冲？

<details><summary>核对答案与选图建议</summary>

§4.3/F9：依次扫描1.5/4/9KB Data长、75/100/250/500KB缓冲、2/5/7/15个collective、最大参与规模8/16/32/64，以及0/5/10/20/30/40 PPM静态漂移。前四幅颜色区分算法，第五幅颜色区分同一dcSim时钟漂移；都画CCT但比例尺不同。§4.1说明低于250KB时B同步按比例缩小，所以(b)不是只改变Data容量而保持Sim队列不变。正文称40PPM静态漂移CCT退化不足1%，不能从误差条重叠认定没有统计差异或一般动态漂移无害。

**数据 → 画法：** 对五种因素使用分面而非混合异量纲横轴；每个分面注明保持不变的设置与同时联动的参数。

</details>

<a id="dcsim-f10"></a>
## 原图卡：dcSim F10：滞后相关曲线与时移序列的机制验证

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![滞后/RTTmax与相关系数曲线，右侧同单位的SIM及移位DATA进入速率](../experimental/assets/nines-2026-dcsim-F10.png)](../experimental/assets/nines-2026-dcsim-F10.png)

**F10，物理 p15，NINeS 2026, OASIcs 139, article 19, pp. 19:1–19:22, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-nines-2026-dcsim.md#dcsim-f10) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf#page=15)。

**先看图：** 右图的两条线为什么不是原始同一时刻的观测？相关系数0.77是不是77%准确率？

<details><summary>核对答案与选图建议</summary>

§4.4/F10：随机最后一跳（edge→host）交换机队列，选择末跳降低Sim后续丢弃的影响。左图扫描时间滞后（RTTmax倍数），最大相关0.77在约0.86 RTTmax；不是准确率，也非整个网络相同。右图纵轴明确为Entry Rate（packets/µs），显示时移后的速率趋势，不是队列占用大小或任意相同时刻测量。作者将小于RTTmax的滞后解释为Data比Sim排队更少；这支持近似同步，不是因果证明或无丢包保证。

**数据 → 画法：** 验证时移机制用相关系数扫描定位滞后，并同时展示对齐序列及速率单位；披露对齐处理与选取位置。

</details>

<a id="dcsim-f11"></a>
## 原图卡：dcSim F11：缓存配额比值与丢包阈值

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![横轴Data缓冲可容纳包数除以Sim缓冲包数，纵轴丢包率，带均值误差条](../experimental/assets/nines-2026-dcsim-F11.png)](../experimental/assets/nines-2026-dcsim-F11.png)

**F11，物理 p15，NINeS 2026, OASIcs 139, article 19, pp. 19:1–19:22, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-nines-2026-dcsim.md#dcsim-f11) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf#page=15)。

**先看图：** 2×指两倍字节容量还是两倍包数？该曲线能证明理论最小缓冲吗？

<details><summary>核对答案与选图建议</summary>

§4.4/F11：固定B=12个Sim短包，BData表示Data长包容量的包个数；五个all-to-all-v高负载仿真，比例≥2（即24 Data包）观察无丢失。两类包尺寸分别约64B与9KB，2×不是缓冲字节比；由图不能认定1.75等贴近零的点等于严格零，作者明确阈值为≥2。误差条为SEM。理想精确仿真阈值1未达到，且不同负载未保证阈值普遍成立。

**数据 → 画法：** 参数阈值用带采样点和误差条的曲线，明确比值分子分母与取样范围，不把经验零点称为理论下界。

</details>

<a id="dcsim-f12"></a>
## 原图卡：dcSim F12：异步变体的延迟—乱序权衡

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Async和原版四面板比较，不同流大小下完成、丢包、延迟、乱序](../experimental/assets/nines-2026-dcsim-F12.png)](../experimental/assets/nines-2026-dcsim-F12.png)

**F12，物理 p16，NINeS 2026, OASIcs 139, article 19, pp. 19:1–19:22, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-nines-2026-dcsim.md#dcsim-f12) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf#page=16)。

**先看图：** 为什么CCT差别很小但乱序增加明显？二者都零丢包是否等价？

<details><summary>核对答案与选图建议</summary>

§4.4/F12：原版等到tSim+RTTmax，Async收到Sim-ACK即发送；图示0.5–4倍BDP。正文称Async排队延迟降低最多24%、CCT仅略降，两者观测零丢包；乱序包数在4×时约3 vs1。此处同步规则变化不是网络容量增加，零丢包并不证明同等乱序、任务完成时间或普遍可靠性。均值及SEM，不能读作尾部保障。

**数据 → 画法：** 机制变体使不同指标方向不一致时，分面并列原始单位和相同负载，明确改动的唯一策略。

</details>

<a id="dcsim-f13"></a>
## 原图卡：dcSim F13：分数等待时间扫描与不同归一化基准

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四面板扫描RTTmax系数；原版和Async水平基线以及Fractional曲线](../experimental/assets/nines-2026-dcsim-F13.png)](../experimental/assets/nines-2026-dcsim-F13.png)

**F13，物理 p16，NINeS 2026, OASIcs 139, article 19, pp. 19:1–19:22, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-nines-2026-dcsim.md#dcsim-f13) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf#page=16)。

**先看图：** 四个纵轴都采用百分比吗？0.85能否理解为任意网络的安全等待系数？

<details><summary>核对答案与选图建议</summary>

§4.4/F13：Data发送时间为max(tSim+fraction×RTTmax, ACK到达时刻)，横轴约0.5–1.0。CCT以原版100%为参考，丢包率保持原百分比单位，延迟与乱序以原版1为参考的比值。Async为水平对照而非横轴的某个数据点。缩短等待仅边际改善CCT、丢包率图示零，乱序随系数下降显著增加；作者称从1降至0.85时队列和乱序与原版相近，再降趋向Async。该数值是所测设置下经验结果，不是理论通用保证；读图要分开98.5–101.5%的截断纵轴与其他尺度。

**数据 → 画法：** 对策略系数扫描同时画原版/另一极端作为水平基准，逐面板标明归一化或绝对单位，避免小差异被截断轴夸大。

</details>
