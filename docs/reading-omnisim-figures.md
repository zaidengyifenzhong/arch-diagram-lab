# OmniSim：图能否复用，与程序是否重编译是两个问题

[返回五张已收录原图](../gallery/papers/micro-2025-omnisim.md) · [返回固定样本目录](../catalog/README.md#reading-guide-micro-2025-omnisim)

本导读只采用13页作者稿 **arXiv:2508.19299v1（2025-08-25）**，所有物理页定位于[该版 PDF](https://arxiv.org/pdf/2508.19299v1)，并以[同版官方 HTML](https://arxiv.org/html/2508.19299v1)核对正文。保留 MICRO 2025 论文身份，不断言作者稿与正式会议文件字节或排版相同。

早期导读核验范围：当时查看了仓库已发布的 F2、F4 原图，并核对可读 v1 正文、图注及既有页码记录；F1、F3、F5–F8没有在本轮逐图重新视觉审核。下文不据此补猜其配色或面板几何，不将已有审核说成本轮重验。只新增原创说明和原文链接，既有五张图及许可不变，未收录的图、实验图、表或 PDF 均不上传。

## F4例5 → §7.2 → Table 6：复用的到底是什么？

先看[已有 F4 原图的例5](../gallery/papers/micro-2025-omnisim.md#f4)（[原文p4](https://arxiv.org/pdf/2508.19299v1#page=4)）：控制器先尝试向一个 FIFO 非阻塞写入，失败时再尝试另一个；两个 PE 的处理不同，选路取决于反压。改变 FIFO 深度可能改变查询结果，继而改变功能执行路径，不能只把它看成修改一个与功能无关的容量数字。

接着读 [§7.2（p10）](https://arxiv.org/pdf/2508.19299v1#page=10)，再看 [Table 6／§8.2.3（p12）](https://arxiv.org/pdf/2508.19299v1#page=12)。从初始深度 **(2,2)** 出发，分别试两种修改：

- 改为 **(2,100)**：前次 query 结果的约束仍成立，可以复用已有模拟图并重算时序。复用图不表示目标周期完全不变。
- 改为 **(100,2)**：查询结果改变，旧功能行为不再适用，必须重跑模拟；但已经编译的可执行文件仍可复用，不必连前端编译一起重做。

**练习：第二种情况不能复用图，为什么仍可能比从头开始省时？** 因为“旧图是否仍有效”和“已编译程序是否可继续使用”是两层判断。先标出 Table 6 的约束检查，再区分 FE 前端编译与 MT 多线程执行；不要将增量检查失败写成必须重新编译，也不要将第一种配置的成功推广为任意 FIFO 改动都可复用图。这里仅解释该案例，不转录表中性能数字。

## F2 → §8.1.1–8.1.3／F8：输出、周期和宿主时间各记一栏

[已有 F2](../gallery/papers/micro-2025-omnisim.md#f2)（[原文p2](https://arxiv.org/pdf/2508.19299v1#page=2)）的 toy timer 轮询 FIFO。它的输出虽然叫 `cycles`，仍然是一个功能结果；正确结果依赖目标硬件的 FIFO 访问时序，不能以宿主 OS 调度线程的先后替代。图中真实硬件例子的计数为3，而两种软件调度例子给出不同错误计数。这不意味着整个目标设计的总延迟恰为3周期。

读 [§8.1.1／F8（p11）](https://arxiv.org/pdf/2508.19299v1#page=11)时，用 `fig2_timer` 找到这个 toy timer，再分写四栏：**功能输出／目标周期／宿主端到端模拟耗时／宿主子阶段耗时**。输出正确、周期正确和模拟速度快，需要不同证据；不能拿一个编译或执行子阶段代表整个宿主端到端流程。

v1 的 F8 部分标签写作 `fig3_ex*`，而 Tables 3/4 及正文使用 `fig4_ex*`，存在命名不一致。本导读保留该差异，不擅自将每个柱或标签与 F4 例子逐项配对，也不据此复制实验数值。

<a id="omnisim-expected-outcome"></a>

### 对读练习：有运行完成标记，是否等于 F8 的验证通过？

先看 [F8 原图](experimental-validation.md#omnisim-f8) 的 deadlock 项，再看同版 [Table 3 / §8.1.2（p11）](https://arxiv.org/pdf/2508.19299v1#page=11) 对 `fig2_timer` 和 `deadlock` 的功能结果。最后看作者公开基准仓库的 [Makefile 第37–40行](https://github.com/sharc-lab/omnisim-benchmarks/blob/622de3fbf90cd96b11c3ff9d1cc29306f6c360e3/Makefile#L37-L40)（固定提交 `622de3f`）。问：如果发现 `.cosim_ok`，能够仅凭这个文件断言两个用例行为均正确吗？

<details>
<summary>参考答案：区分执行完成、预期行为和性能测量</summary>

- Makefile 的 co-sim 命令将 `cosim_design` 放在 Tcl 的 `catch` 中，随后直接执行 `exit`，没有根据 `catch` 的返回值对每个用例分类。外层 Vitis 命令成功退出时，后续 shell 命令才创建 `.cosim_ok`。因此这个标记不是用例结果的判定依据，也不能由此推断任意一次错误都会被正确处理。
- Table 3 的 `fig2_timer` 必须对照实际内部计时输出：作者报告 co-sim 和 OmniSim 均为 6075 cycles，而 C-sim 输出 0。这里检验的是程序观察到的 timer 值，不是 F8(a) 的整个设计目标周期，也不是 F8(b) 的宿主秒数。
- `deadlock` 本来是为验证死锁检测而构造的。Table 3 报告 co-sim 的死锁诊断和 OmniSim 的不可解死锁诊断；一个普通崩溃、超时或功能错误都不能仅凭运行未成功而归为正确检测。F8(a) 明确标注检测到死锁，不应将其当作零周期。
- 如果复核实验，先读用例预期与 `cosim.log` 的实际结果，再分别记录功能值、目标周期和宿主时间。代码中的完成标记只帮助定位执行阶段，不能替换这些证据。

</details>

本次只检查已收录的同版 PDF（哈希见下）和作者仓库固定提交中的 Makefile；该代码提交不等于已证明是论文实验所用版本。未运行 Vitis 或模拟器，未检查本地日志，也不宣称独立复现或发现实现缺陷。不增加原图或案例计数。

## F5 → F6 → F7：理解耦合，而非强行串成同一次执行

[F5（原图）](../gallery/papers/micro-2025-omnisim.md#f5)对应[原文p6](https://arxiv.org/pdf/2508.19299v1#page=6)，先对照功能模拟与性能模拟的关系；再在 [F6（p7）](https://arxiv.org/pdf/2508.19299v1#page=7)读工作流，最后到 [F7（原图）](../gallery/papers/micro-2025-omnisim.md#f7)／[p9](https://arxiv.org/pdf/2508.19299v1#page=9)看线程协同。重点是功能线程何时需要目标时序反馈，性能模拟怎样支撑这一决策。

F6 上下两例以及 F7 不应被写成同一个输入从前到后的连续回放。跨图时先核对设计类型、输入和查询条件；这条阅读顺序用于比较耦合机制，不宣称各图共享一次执行轨迹。

## F1–F8 角色索引

| 图号 | 阅读任务与边界 | v1 PDF物理页 |
|---|---|---|
| F1 | 定位 HLS 流程与工具目标；不是被模拟芯片的完整拓扑。 | [p2](https://arxiv.org/pdf/2508.19299v1#page=2) |
| F2 | 用 timer 区分目标硬件时序与宿主线程调度。 | [p2](https://arxiv.org/pdf/2508.19299v1#page=2) |
| F3 | 读设计分类与模拟要求，再选择对应例子。 | [p4](https://arxiv.org/pdf/2508.19299v1#page=4) |
| F4 | 从分类、代码例子追到例5的双 PE 反压选路。 | [p4](https://arxiv.org/pdf/2508.19299v1#page=4) |
| F5 | 比较功能与性能模拟的耦合方式。 | [p6](https://arxiv.org/pdf/2508.19299v1#page=6) |
| F6 | 读两种工作流及交叠关系，不假定上下例输入相同。 | [p7](https://arxiv.org/pdf/2508.19299v1#page=7) |
| F7 | 看线程协同执行；不是 F6 同一输入的必然后续。 | [p9](https://arxiv.org/pdf/2508.19299v1#page=9) |
| F8 | 检查目标周期、宿主模拟耗时及阶段分解；保留标签歧义，[实验原图已收录](experimental-validation.md#omnisim-f8)。 | [p11](https://arxiv.org/pdf/2508.19299v1#page=11) |

Table 6 等表独立编号，不增加 Figure 数。非实验图库仍收 F2、F3、F4、F5、F7 共五张。2026-12-25另核验当前精确 v1 PDF 并收录 [F8实验原图](experimental-validation.md#omnisim-f8)：13页、1,133,124字节，SHA-256 `c2dfa06d70004aa1061eaf6aafc2cbfee1f0db3a6ff0942546ced9bcb5a35aa8`；此前非实验原图源PDF哈希为 `1d25e3646769cb92b38c10ce9ef38e095a583ebd4e8adee588e9d25eb93e7b71`，不宣称二者字节相同。2026-12-26进一步重新裁切F2，使其与F8使用同一份当前PDF；F3/F4/F5/F7仍保留历史源哈希。F2的原图条目ID及路径保持不变，新旧裁切记录见[F2署名页](../gallery/papers/micro-2025-omnisim.md#f2)。
