# DICE PHY：64 B 为什么发成 108 B？时间花在哪台机器上？

[返回原图页](../gallery/papers/isca-2026-dicephy.md) · [按对象浏览](../catalog/by-object.md#object-模拟器与仿真平台) · [固定目录](../catalog/README.md)

锁定 **arXiv:2607.24221v2，15页**，下列均为该版物理页，不与其他 DICE 论文混同。本轮核对可读正文、图注和文本页定位，不宣称新增完整视觉审核；复用已发布原图链接，实验只链回原文。

**先问：64 B 缓存行，为什么发 108 B？图 16 和图 21 的时间各花在哪台机器上？**

先按 [F1](../gallery/papers/isca-2026-dicephy.md#f1)／[F2](../gallery/papers/isca-2026-dicephy.md#f2)（[原文 p1](https://arxiv.org/pdf/2607.24221v2#page=1)）定位计算 die 与 I/O die 间的 PHY，区分 SymbolRate 等输入和计算出的延迟；再看 [F4](../gallery/papers/isca-2026-dicephy.md#f4)（[p4](https://arxiv.org/pdf/2607.24221v2#page=4)）的串并边界与反向 ACK/NACK。最后用 [F6](../gallery/papers/isca-2026-dicephy.md#f6)（[p5](https://arxiv.org/pdf/2607.24221v2#page=5)）核算编码 flit，用 [F11](../gallery/papers/isca-2026-dicephy.md#f11)（[p8、§III-H](https://arxiv.org/pdf/2607.24221v2#page=8)）追踪数据包与反馈。

<details>
<summary>展开答案：先数正向字节，再区分目标与宿主时间</summary>

**字节账：** F6 与 §III-C 中每个 128-bit flit 加 16-bit 校验，共 144 bit＝18 B。数据包有 HEAD、四个承载 64 B 缓存行的 BODY、TAIL，共六个 flit；一次正向包为 `6 × 18 = 108 B`，有效载荷占 `64/108 ≈ 59%`。此账不含反向反馈、额外开销、空闲和重传，不是实测吞吐或整个链路效率。

**别搬用示例参数：** F6 的 `Z=16` 是示意；[Table II（p9）](https://arxiv.org/pdf/2607.24221v2#page=9)实验配置是 `Z=8`，校验仍为 16 bit。PAM4 每个符号映射两个编码 bit；表中 GT/s 与实验扫描的 symbols/cycle 分别按秒、按周期计，不能直接等同，换算须有对应时钟与符号定义。

**两台机器的时间：** [F16（p11）](https://arxiv.org/pdf/2607.24221v2#page=11)比较被模拟目标上程序的执行时间，归一到各自 2 symbols/cycle 设置。[F21（p12、§IV-C）](https://arxiv.org/pdf/2607.24221v2#page=12)则以 Linux perf_event 剖析宿主 gem5：纵轴是归一化运行时间分解，Core、Ruby 与错误注入、编码、解码等份额合看；它不直接给出绝对墙钟秒数。目标执行时间改善不等于宿主模拟更快。

</details>

本导读只增加独立阅读入口，原有五图、许可和图示条目数均不变；F16／F21 不收入非实验原图库。

<a id="fixed-latency-evidence"></a>
## 固定延迟：丢掉信息，还是探索新设计？

**先问：固定延迟在哪一步失去信息？下面比较是在测试模型近似，还是探索工作负载对新硬件的反应？** 先读 DICE v2 [F22（物理 p13）](https://arxiv.org/pdf/2607.24221v2#page=13)，再读 [TraceRTL 期刊扩展的 F11 与 F18](reading-tracertl-figures.md#journal-fdivsqrt-comparison)。不要把两篇的周期、误差或筛选样本直接相除。

<details>
<summary>展开答案：先确认保留了哪些变化，再判断实验的问题</summary>

**DICE：均值接近不等于保留了分布。** F22(a/b) 在 `SNRbase = 35 dB` 下，bfs 的图标签依次为 HG／HG+／DICE：均值 **32.99／38.25／39.26 cycles**，样本最大值 **61／79／104 cycles**。p12–13 的一句正文对调了 HG 与 DICE 的均值名称；这里按图标签读取，后续 HG+ 的描述也支持这一读法。最大值只是本次样本中的最大值，不是延迟上界；bc 没有 HG+ 结果是模拟因积压失败，不是零。

将变化压成固定延迟会丢掉逐次传输的差异；F22 中即使 HG+ 均值接近 DICE，分布与 IPC 仍有差距。不过仅凭此实验，不能把尾部延迟断言为 IPC 差距的唯一原因。证据角色也要分开：[F1/F2（p1）](https://arxiv.org/pdf/2607.24221v2#page=1)定位模型，[F3（p2）](https://arxiv.org/pdf/2607.24221v2#page=2)展示模拟结果，[F12（p10）](https://arxiv.org/pdf/2607.24221v2#page=10)提供独立测量对照，F22 才是后续模型比较。

**TraceRTL：同叫固定延迟，问题却不同。** 期刊扩展 §6.2.3／F11 测试现有 blocking FDivSqrt 的近似：常数按操作类型和位宽区分，却省略同组内操作数造成的延迟变化；展示的子项按固定模型误差 **>0.5%** 筛选。§7.3／F18 则用可配置时延原型探索流水化设计，按预测变化 **>0.5%** 筛选；它不是完成并验证了新的功能 RTL。F19 的 BTB 容量、FMA 数量与 L2 Best-Offset 预取开关是另外三种改动的对照，不能充当 F18 的独立验证。

因此，先写清“近似同一个既有单元”还是“预测改变单元后的行为”，再判断需要误差对照还是设计趋势验证。以上只核对正文、图注及可读标签，不新增完整视觉审核声明；所有结果图仅链接原文。

</details>


## 六幅同风格实验图：红线不一定是同一个参照

**先看图：** [F15](experimental-sensitivity-continued.md#dicephy-f15) · [F16](experimental-sensitivity-continued.md#dicephy-f16) · [F17](experimental-sensitivity-continued.md#dicephy-f17) · [F18](experimental-sensitivity-continued.md#dicephy-f18) · [F19](experimental-sensitivity-continued.md#dicephy-f19) · [F20](experimental-sensitivity-continued.md#dicephy-f20)。六幅都画了红色的 1，能当成同一个基线吗？先按相同图例配对，再说每张图中的 1 是谁。

<details><summary>核对：一致的视觉规则，不一定是相同的统计含义</summary>

| 对图 | 变化的条件 | 红线 1 的参照 | 分子／分母是什么 |
|---|---|---|---|
| F15 / F16 | PHY 每周期符号数 | 2 symbols/cycle（§IV-B3明示） | F15 为本配置 APL／基准 APL；F16 为本配置应用执行时间／基准执行时间 |
| F17 / F18 | IOD 延迟 | 图中1-cycle柱与红线重合；正文讲 router、图注讲 link，保留术语差异（§IV-B4） | 依旧是两种指标各自的归一化，不能因同一红线而互换 |
| F19 / F20 | 模型 × LLC 共享范围 | Monolithic 单片参照（图例及§IV-B5） | APL 与执行时间各自相对单片；灰度不再是顺序参数，而是配置类别 |

整篇统一了负载顺序、灰阶柱和 GMEAN 分界，但最后一对的纵轴范围改变，灰色也改变含义。统一视觉语法帮助读者定位，不授权跨基准相乘、相减或将包延迟比当成程序时间比。回查[同版本原文物理p11](https://arxiv.org/pdf/2607.24221v2#page=11) 和 [p12](https://arxiv.org/pdf/2607.24221v2#page=12)，可核对参照及实验条件；无需复现数据。

</details>
