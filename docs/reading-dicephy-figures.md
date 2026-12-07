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
