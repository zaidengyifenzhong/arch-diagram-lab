# 仿真器事件计数、时间分箱与性能诊断

[实验图鉴入口](experimental-figures.md) · [选图矩阵](experimental-selection.md#choose-by-data) · [按问题浏览](experimental-browse.md#browse-experiments)

把每周期事件率、队列占用与执行阶段对齐，可帮助定位机制；注意模型的周期不等于主机仿真时间，且每张图的观测窗口和统计单位可能不同。先读 [F1 时间分箱抽象](../gallery/papers/frontiers-2025-procsim.md#f1)，再读下面的 F2–F6 实验。

<a id="procsimprofile-f2"></a>
## 原图卡：ProcSimProfile F2：指令提交率时间序列与代码区间对齐

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![GROMACS三面板，load/store和浮点等提交率随模拟cycles变化，下方代码块色带](../experimental/assets/frontiers-2025-procsim-F2.png)](../experimental/assets/frontiers-2025-procsim-F2.png)

**F2，物理 p4，Frontiers in High Performance Computing 3:1669101, published 2025-12-02, corrected 2026-01-08, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-frontiers-2025-procsim.md#procsimprofile-f2) · [原文](https://www.frontiersin.org/journals/high-performance-computing/articles/10.3389/fhpcp.2025.1669101/pdf#page=4)。

**先看图：** 为什么SimdFP图例0.86，而正文说主核约1.7？底部色带宽度等于源代码行数吗？

<details><summary>核对答案与选图建议</summary>

§3.1–3.3及§5.1/F2：纵轴为模拟器的每周期按指令类别提交率，水平虚线/图例为相应全程平均；主核色带gmx::nbnxmKernelSimd（红）三块局部SimdFP约1.7，与全ROI平均0.86不冲突。底部代码区间来自分箱内高频指令与objdump符号匹配、过滤合并，宽度是模型周期跨度，不是源码长度；不等于完整函数调用trace。TB=5000 cycles、median窗口mw=20箱，宽约10万模拟周期；不同曲线的颜色独立于底部代码标签。Table2模型Arm64、两条SVE pipeline，局部提交率接近2提供利用率线索，不证明实机吞吐。

**数据 → 画法：** 同X轴并列指令类别和代码阶段；显示全局均值与局部波形，明示分箱、平滑和代码标签生成方式，勿把颜色条当调用栈。

</details>

<a id="procsimprofile-f3"></a>
## 原图卡：ProcSimProfile F3：改变SIMD延迟后区分执行单元忙与依赖等待

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三幅相同模拟周期轴的ROB提交、就绪但执行单元忙、IQ依赖等待，对比lat2/4/6/8](../experimental/assets/frontiers-2025-procsim-F3.png)](../experimental/assets/frontiers-2025-procsim-F3.png)

**F3，物理 p6，Frontiers in High Performance Computing 3:1669101, published 2025-12-02, corrected 2026-01-08, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-frontiers-2025-procsim.md#procsimprofile-f3) · [原文](https://www.frontiersin.org/journals/high-performance-computing/articles/10.3389/fhpcp.2025.1669101/pdf#page=6)。

**先看图：** 第三面板数值30以上，是否表示30条指令每周期提交？为什么延迟增加时第二面板忙等待反而降低？

<details><summary>核对答案与选图建议</summary>

§4.1、§5.1/F3：第一幅是FP SIMD ROB提交率，第二幅是已就绪却因执行单元busy未issue的平均指令数，第三幅是IQ中等待数据依赖解决的平均指令数（占用类，非提交吞吐）。lat=2/4/6/8为模型执行延迟周期，三主核区间中lat2/4忙等待约>1、lat6/8<1，而依赖等待仍高；支持依赖阻塞令有效供给下降的诊断，不是所有应用均有同一延迟阈值。正文说延迟≥4开始敏感，忙等待跌破1在图中主要见6/8；不将等号解释为硬阈值。mw=200箱，按TB=5000为100万周期统计平滑窗；不同曲线核区间出现位移，不能同一横坐标直接认作相同处理进度。

**数据 → 画法：** 三层时间序列分别展示吞吐、资源阻塞和依赖占用；区分平均数量与流速，参数改变会推移事件时间，需核对对应执行阶段。

</details>

<a id="procsimprofile-f4"></a>
## 原图卡：ProcSimProfile F4：不同分块大小的ROB load提交率

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DD-αAMG的b4/8/16/32负载指令提交率，模拟周期轴1e8](../experimental/assets/frontiers-2025-procsim-F4.png)](../experimental/assets/frontiers-2025-procsim-F4.png)

**F4，物理 p8，Frontiers in High Performance Computing 3:1669101, published 2025-12-02, corrected 2026-01-08, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-frontiers-2025-procsim.md#procsimprofile-f4) · [原文](https://www.frontiersin.org/journals/high-performance-computing/articles/10.3389/fhpcp.2025.1669101/pdf#page=8)。

**先看图：** b8平均0.109低于b4的0.118，能以0.009绝对差直接推出内存带宽损失吗？

<details><summary>核对答案与选图建议</summary>

§5.2/F4：模拟DD-αAMG多个内积核，b为RHS数量/编译期blocking size。ROB提交的是load instructions/cycle，b=8未向量化而生成scalar load；b4、8、16、32所移动的工作量也不同，因此提交率和曲线长度都不能直接代表等工作量运行时间或字节带宽。mw=25箱；图例均值b4=0.118、b8=0.109、b16和32约0.125。F5另测内存控制器的read requests/cycle，且横轴指数不同；必须查看表4的计算量与有效内存带宽，不能从F4差值独立确定带宽下降。

**数据 → 画法：** 跨硬件层的指标分开画，给同名指标不同单位和位置；比较分块大小时注明实际工作量，不把指令计数直接换算带宽。

</details>

<a id="procsimprofile-f5"></a>
## 原图卡：ProcSimProfile F5：内存控制器读请求率与ROB提交证据的差别

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DD-αAMG在b4/8/16/32下内存控制器request rate，x轴1e7](../experimental/assets/frontiers-2025-procsim-F5.png)](../experimental/assets/frontiers-2025-procsim-F5.png)

**F5，物理 p8，Frontiers in High Performance Computing 3:1669101, published 2025-12-02, corrected 2026-01-08, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-frontiers-2025-procsim.md#procsimprofile-f5) · [原文](https://www.frontiersin.org/journals/high-performance-computing/articles/10.3389/fhpcp.2025.1669101/pdf#page=8)。

**先看图：** F4和F5都写Cycles，为何不能将它们同一像素位置对齐？0.0156是否等于0.0156字节/周期？

<details><summary>核对答案与选图建议</summary>

§4.2、§5.2/F5：纵轴是内存控制器read requests/cycle，b8约0.0156，相较其他b约0.0354–0.0359显著下降（约0.44倍）；不是字节率，也不是内存端吞吐的完整测量。F4横轴1e8，F5为1e7，两图时间跨度不同，不在未核对ROI、工作量及记录窗口条件下逐点连因果；原文明确指出b8编译器未向量化，表4给有效带宽与flop/cycle。TB=5000 cycles、mw=25，真实硬件A64FX观察仅为诊断动机，图是gem5配置结果。

**数据 → 画法：** 用不同观察层相互印证，但需明确请求单位、总字节量、观测范围和X轴数量级；先证局部现象再给推断。

</details>

<a id="procsimprofile-f6"></a>
## 原图卡：ProcSimProfile F6：ROB commit/squash与BFS源代码区域

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Ligra三面板提交率、squash率和代码块时间带](../experimental/assets/frontiers-2025-procsim-F6.png)](../experimental/assets/frontiers-2025-procsim-F6.png)

**F6，物理 p10，Frontiers in High Performance Computing 3:1669101, published 2025-12-02, corrected 2026-01-08, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-frontiers-2025-procsim.md#procsimprofile-f6) · [原文](https://www.frontiersin.org/journals/high-performance-computing/articles/10.3389/fhpcp.2025.1669101/pdf#page=10)。

**先看图：** 绿色Int squash平均0.40是不是40%分支误预测率？图中红色EdgeMapDense是否直接证明重排load会加速真实硬件？

<details><summary>核对答案与选图建议</summary>

§4.3、§5.3/F6：gem5模拟单线程scale16 Kronecker图；ROB squash指误推测需丢弃的已执行或待执行指令，单位为每周期平均计数，0.40非百分比，也不是分支misprediction率。底部代码区间经时间分箱映射，显示edgeMapDense阶段的高squash并提出进一步定位问题；源码行归因来自作者的补充计数分析。正文另把load移出条件分支、讨论潜在多余访问，并在AWS Graviton4 bare metal scale21–24进行N=10次实机测试，结果见表6（约1.04–1.07×）。图本身不是实机验证，也不能直接推断所有图规模收益。mw=40箱。

**数据 → 画法：** 让提交率、squash及代码阶段同轴；如据此提出代码优化，另给实机或独立验证和输入规模，勿把squash速率当误预测率。

</details>

<a id="cc4cs-f3"></a>
## 原图卡：CC4CS F3：频数直方图与拟合分布的双轴对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![8051、ATmega、LEON3、Bambu四面板CC4CS采样直方图与红色拟合概率曲线，双纵轴及模型参数](../experimental/assets/parma-ditam-2025-cc4cs-F3.png)](../experimental/assets/parma-ditam-2025-cc4cs-F3.png)

**F3，物理 p9，PARMA-DITAM 2025, OASIcs 127, article 3, pp. 3:1–3:14, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2025-cc4cs.md#cc4cs-f3) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.3/OASIcs.PARMA-DITAM.2025.3.pdf#page=9)。

**先看图：** 红线和柱子能直接比高度吗？8051的µ=5.29784是平均每C语句5.3周期吗？

<details><summary>核对答案与选图建议</summary>

§4.1/F3：15个基准C函数、均匀随机输入（总6×10⁴）、-O0，目标8051/ATmega328/P/LEON3的ISS和Bambu HLS Artix7。横轴CC4CS为时钟周期/执行C语句，左轴Frequency为采样频数，右轴Probability为红线（图注称拟合PDF，即概率密度；未明确bin宽转换，不能将其直接与频数或单点事件概率相等）。三个GPP以拟合优度选lognormal，Bambu选normal；前者图注µ、σ为对数域参数（如8051=5.29784），不是原尺度算术均值，后者µ=1.7326为原尺度平均值。各面板横轴差异巨大，不能直接比较视觉宽度。§4.2用GPP中位数和SPP均值计算初始语句时间，以80/20训练/测试LASSO；F3本身不是预测误差或速度收益。Table 3有ATmega int32 MAPE22.04%、Bambu int8 11.84%，并非所有目标都低于10%。完整刻画可耗时数小时，训练后才估算很快，不能把两者混用。

**数据 → 画法：** 拟合数据分布用直方图与概率密度曲线，并明确频数及密度双轴、bin宽与拟合参数所在尺度。另以独立误差/运行时间结果支持模型精度与速度，而非仅展示拟合图。

</details>

<a id="openvadl-qemu-f6"></a>
## 原图卡：OpenVADL F6：x86-64宿主的模拟器速度及优化消融

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![各Embench程序与mean的三类柱图，相对上游QEMU的速度倍率，跳转槽与参数优化消融](../experimental/assets/samos-2025-openvadl-qemu-F6.png)](../experimental/assets/samos-2025-openvadl-qemu-F6.png)

**F6，物理 p13，2025 long author preprint (SAMOS XXV associated; exact 16-page TU Wien PDF, not the short version of record)，样本外作者长预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-samos-2025-openvadl-qemu.md#openvadl-qemu-f6) · [原文](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=13)。

**先看图：** 1.77×是客体RISC-V执行周期数减少还是模拟器宿主耗时减少？三组柱使用的基线一样吗？

<details><summary>核对答案与选图建议</summary>

§6/F6：生成的RV64IM QEMU与upstream riscv64 frontend运行Embench裸机基准，在x86-64宿主上相对上游速度比，以1为水平基线。三组是全优化、取消无需归一化的内建参数优化、取消jump-slot/TB chaining；比值都相对于上游而非全优化，不能把不同柱直接当相对消融百分数。某些基准达1.77×，正文归因于生成版较简单的CPU TB state计算（上游支持更多扩展）而非目标硬件变快；crc32在upstream中47%时间耗于该函数。右端mean聚合方式未在图注交代，无错误条/重复次数明确说明，不能由此构造置信区间。

**数据 → 画法：** 相同宿主与客体基准下用带1×参考线的分组柱图显示软件优化，并明确共同基线、功能支持范围及度量为宿主运行时间。

</details>

<a id="openvadl-qemu-f7"></a>
## 原图卡：OpenVADL F7：AArch64宿主的同一组优化对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![同一Embench顺序与全优化、skip args、skip jump-slot柱图，AArch64宿主相对上游速度比](../experimental/assets/samos-2025-openvadl-qemu-F7.png)](../experimental/assets/samos-2025-openvadl-qemu-F7.png)

**F7，物理 p13，2025 long author preprint (SAMOS XXV associated; exact 16-page TU Wien PDF, not the short version of record)，样本外作者长预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-samos-2025-openvadl-qemu.md#openvadl-qemu-f7) · [原文](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=13)。

**先看图：** 能不能用F6和F7的柱高判断x86-64宿主比AArch64快多少？跳转槽消融的绝对差是否等于客体指令数差？

<details><summary>核对答案与选图建议</summary>

§6/F7：AArch64 Apple Silicon宿主，客体仍是RV64IM，横轴与F6相同。两图各自以该宿主upstream riscv64速度为1，纵轴范围不同，所以不是两个宿主的绝对执行时间比较。取消TB chaining导致多基准速度跌至1以下，这反映宿主的块翻译/分派开销变化，不是客体指令数或目标周期误差证据；all opts约≥1，部分skip args出现降低。也不能只由mean判断不同宿主的绝对性能。

**数据 → 画法：** 跨宿主归一化比较保持相同基准顺序与图例，但清晰注明每个宿主各自的分母；报告绝对时间才能证明跨机器速度。

</details>

<a id="openvadl-qemu-f8"></a>
## 原图卡：OpenVADL F8：解码器微基准拆分字段抽取与判定过程

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![base/simplified/no-extraction三模式中OpenVADL与QEMU Reduced相对upstream的速度](../experimental/assets/samos-2025-openvadl-qemu-F8.png)](../experimental/assets/samos-2025-openvadl-qemu-F8.png)

**F8，物理 p14，2025 long author preprint (SAMOS XXV associated; exact 16-page TU Wien PDF, not the short version of record)，样本外作者长预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-samos-2025-openvadl-qemu.md#openvadl-qemu-f8) · [原文](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=14)。

**先看图：** QEMU Reduced是1×基线本身吗？no-extraction中两柱接近是否说明端到端模拟器完全一样快？

<details><summary>核对答案与选图建议</summary>

§6/F8：AArch64 Apple Silicon上的均匀RV64IM指令分布微基准。完整upstream decoder支持更多扩展，另设只包含64位IM的QEMU Reduced（一条有色柱，不等于完整upstream参考线）。base为未修改两种生成解码器；simplified移除QEMU昂贵验证检查与VDT常量字段提取；no-extraction去掉字段提取，专门测试分类判定。base时OpenVADL≈1.5×，简化/无提取后两者几乎相同；正文归因于字段提取实现差异而非树结构天然更优。解码微基准不等同于F6/F7应用运行速度，更非目标硬件时序。

**数据 → 画法：** 局部性能主张用分阶段消融和功能范围匹配的对照，保留完整基线与缩减基线区别；与全程序速度实验共同解释但不互相替代。

</details>

<a id="punxa-f4"></a>
## 原图卡：Punxa F4：自定义指令优化前后的嵌套函数执行轨迹

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![上下两组Perfetto时间轨迹，JpegEncoder构造、Compress、WriteCompressedData与getYCCArray嵌套](../experimental/assets/ell-2025-punxa-F4.png)](../experimental/assets/ell-2025-punxa-F4.png)

**F4，物理 p6，Electronics Letters 61:e70300 (2025), exact 8-page publisher PDF mirrored by Universitat Autònoma de Barcelona repository，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ell-2025-punxa.md#punxa-f4) · [原文](https://ddd.uab.cat/pub/artpub/2025/313505/Electronics_Letters_-_2025_-_Castells_Rufas_-_Punxa_A_Python_Based_RISC_V_System_Simulator_for_Education.pdf#page=6)。

**先看图：** 上下两次轨迹中哪一段发生明显变化？能不能直接用像素宽度报告具体周期数或已验证的真实芯片加速比？

<details><summary>核对答案与选图建议</summary>

§6.3/F4：作者让同一JPEG encoder二进制通过命令行flag分别启用/禁用RGB到YCbCr转换自定义指令（CI），组合两次模拟轨迹到Perfetto。较短的下方轨迹主要缩短构造与getYCCArray前段；后续Compress/WriteCompressedData重复调用仍明显存在，故局部优化和整个程序执行时间需要分开。图无明确数值时间轴、配置标签或周期单位，不能从像素宽度给出精确速度比，较短轨迹对应CI是依据上下文所作推断（正文未逐行标明）。该验证来自教学模型，并非实际硬件计时；模型边界见[F1/F2](../gallery/papers/ell-2025-punxa.md)。另读原文F3（同页）：用TRACEMEM/ECALL捕获变量地址与长度，画的是模拟程序的地址区域，而不是物理内存互连；不要把其空间长度直接与F4时间宽度比较。

**数据 → 画法：** 对同一个二进制有无优化的轨迹使用同一时间尺度，保留函数嵌套和明确配置行名；加上刻度及工作量，另外报告端到端时间与局部事件，防止将示意截图当精确实验曲线。

</details>
