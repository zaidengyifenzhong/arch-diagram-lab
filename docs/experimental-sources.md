# 仅原文链接的实验读法

[实验图鉴总览](experimental-figures.md) · [按数据问题扫图](experimental-browse.md#browse-experiments)

<a id="source-only-cases"></a>
<a id="仅链接原文的七类练习"></a><!-- legacy heading -->
## 仅链接原文的七类练习

以下按七类问题提供原文链接练习；这些图号链接打开原论文，不代表已收录或直接展示图片。

[返回按数据与问题选图](experimental-selection.md#按问题选图)。下列章节均为原文链接，图片未在本页展示。

<a id="baseline"></a>
<a id="1-跨工作负载先配对再谈排序"></a><!-- legacy heading -->
## 1. 跨工作负载：先配对，再谈排序

**原文链接案例：** TraceRTL，15页 HPCA 2026 版，[F9 物理 p10](https://tutorial.xiangshan.cc/hpca26/slides/tracertl_hpca2026.pdf#page=10)。参考是 XiangShan 原 RTL，TraceRTL 与校准后的 XS-gem5 是两个待比较模型；这是模型性能误差，不是真机吞吐。见[完整解读](reading-tracertl-figures.md)。

**怎么画：** 每个工作负载保留一个固定位置，用相邻标记比较方法；误差轴明确正负含义和参考。若排序，用共同基线或预先指定的统计量给所有方法同一顺序；报告汇总时说明算术／几何平均等定义。

**不要这样画：** 各方法独立排序后按位置配对，会把不同负载当成同一对象。只画平均误差也可能遮住少数严重偏离；不要从误差小推出吞吐高。

<a id="osplit-paired-validation"></a>

**实测—预测配对散点（仅原文链接，未收录原图）：** OSplit，*Analytical Modeling and Optimal GPU Provisioning for Disaggregated LLM Inference*，[arXiv:2611.28760v1](https://arxiv.org/abs/2611.28760v1)，14 页预印本。[F3，物理 p9](https://arxiv.org/pdf/2611.28760v1#page=9)按 H100／GB300 与 prefill／decode 分成四面板，横轴 measured、纵轴 predicted，均为毫秒且使用 log-log 坐标；比较的是 **vLLM iteration duration**，不是完整请求时延、TTFT 或周期模拟器输出。实线 `y=x` 表示预测与测量相等，虚线 ±15% 是固定相对误差导线，不是置信区间；读图时先在同一面板核对单位与点的对应，再判断偏离方向。

数值预测准确与配置选择正确应分开验证：[§6.3、F4／Table 4，物理 p10](https://arxiv.org/pdf/2611.28760v1#page=10)在一台 8-GPU H100 机器上比较 2 个模型 × 3 个 workload；两个 W3 情况的吞吐曲线中位误差为 25%／27%，但仍选对配置。不能将这两个数当作 F3 的 iteration 时长误差或 GB300 结论，也不能据“选对”声称所有预测都准确。需要展示校准程度时用 F3 的配对散点；需要证明决策价值时另给候选配置及所选结果。本例只提供同版原文跳转，F3／F4 均未复制，不填补原图收录缺口。

<a id="sweep"></a>
<a id="2-参数扫描横轴是输入不是测量结果"></a><!-- legacy heading -->
## 2. 参数扫描：横轴是输入，不是测量结果

**原文链接案例：** Huang 等 IEEE CAL 作者版，[F5 物理 p4](https://jongse-park.github.io/files/paper/2026-cal-cxlsim.pdf#page=4)，扫描有效交换机带宽 100 Gbps–64 Tbps，输入为 32 tokens、输出为 64 tokens。文中比较时延降幅时，各模型使用自己的模拟 100 Gbps 端点作计算参照；这不表示图中纵轴已经归一化。见[带宽证据对照](check-simulator-evidence.md)。

**怎么画：** 让带宽值按数值排列，跨度大时可用标明刻度的对数轴；不同模型分别给曲线，并在图注明确固定的输入／输出 token 数及纵轴单位。计算相对降幅时另写参照端点，不能因为正文报告降幅，就把原图时延轴称作归一化轴。

**误读：** 这里是模拟参数扫描，不是这些带宽的光 CXL 硬件实测。连线不证明所有中间点都被测过。

<a id="distserve-joint-slo"></a>

**联合达标率还是阶段 CDF（仅原文链接，未复制图、不计入原图）：** DistServe 的18页 arXiv:2401.09670v3，[F8、§6.2，物理 p10–11](https://arxiv.org/pdf/2401.09670v3#page=10)纵轴是 TTFT 与 TPOT **同时**满足 SLO 的请求比例。上排固定 SLO、扫描每 GPU 请求率；下排固定请求率、以同一个 SLO Scale 同时缩放两个时延门槛。它既不是两条独立边际 CDF，也不是分别扫描两个门槛的二维网格：画联合达标率时，应就地写明门槛如何联动。

[F10(b)、§6.3，物理 p11](https://arxiv.org/pdf/2401.09670v3#page=11)才是 KV cache **传输时间**的 CDF，横轴为秒（s）；不能读成请求端到端完成时延。要定位传输环节，可回看 [F6 与 §4.3，物理 p8](https://arxiv.org/pdf/2401.09670v3#page=8)：正文说明由解码实例按需拉取 KV cache，结构箭头本身不能证明发起者或耗时。三处只对照观测对象与画法，不新增图库资产。


<a id="distribution"></a>
<a id="3-时延分布均值不能替代尾部"></a><!-- legacy heading -->
## 3. 时延分布：均值不能替代尾部

**原文链接案例：** DICE arXiv:2607.24221v2，[F22(a/b) 物理 p13](https://arxiv.org/pdf/2607.24221v2#page=13)。35 dB SNRbase 下 bfs 的 HG、HG+、DICE 图标签均值分别为 32.99、38.25、39.26 cycles，样本最大值为 61、79、104；正文有均值名称对调，见[已标注冲突的导读](reading-dicephy-figures.md#fixed-latency-evidence)。

<a id="serverlessllm-cdf"></a>
**启动／停顿延迟与超时边界（现已收录原图）：** ServerlessLLM 的 [19页 arXiv:2401.14351v2 记录](https://arxiv.org/abs/2401.14351v2)链接 **CC BY-SA 4.0**，不是 CC BY 4.0；以下锁定该预印本，不替换为 OSDI 出版文件。[F8 与 §7.3，物理 p11](https://arxiv.org/pdf/2401.14351v2#page=11)以 OPT-6.7B 比较 GSM8K／ShareGPT 在 0.2／0.8／1.4 RPS 下的请求延迟 CDF，共六面板。§7.1定义延迟为模型启动时间、有迁移或抢占时加上暂停时间，而非完整请求耗时。横轴为延迟秒，纵轴为累计比例；各面板横轴范围不同，尾部 inset 要按自身刻度读，不能比较曲线的像素位置。固定延迟阈值读比例，或固定比例读分位延迟，都只针对对应面板的观测集合。

**先检查谁进入了曲线：** 最重负载 ShareGPT 1.4 RPS 有超时，CDF 是否包含超时请求未明确，不能把曲线高度直接称为所有提交请求的成功比例。Shepherd* 共享选 GPU 的加载时间估计，却通过 preemption 而非 live migration 处理争用；相对随机调度的分布更集中，不能单独证明迁移耗时或各机制步骤的贡献。机制背景可回看 [F4，物理 p7](https://arxiv.org/pdf/2401.14351v2#page=7)，机制图不替代这个实验边界。现已取得同一 v2 PDF 并核对源哈希、许可、图页和最终裁图；[F8 原图卡与署名](experimental-time.md#serverlessllm-f8)，实验轨计数一次，旧阅读入口保留。

<a id="supmario-cdf"></a>
**CDF 对读（仅原文链接，未收录图片）：** *Dissecting CXL Memory Performance at Scale: Analysis, Modeling, and Optimization*（SupMario），锁定 [arXiv:2409.14317v1 记录](https://arxiv.org/abs/2409.14317v1)与 [F3、§3.3，物理 p5](https://arxiv.org/pdf/2409.14317v1#page=5)。这是样本外预印本；不混作异名且作者列表不同的 ASPLOS 2025 正式版。版本记录的 CC BY 4.0 不替代本项目对具体图稿的入库检查：本轮正常下载精确 PDF 被 HTTP 403 拒绝，未取得字节、未完成本轮裁图与图级版权核验，因此没有内嵌图。

**先问：** 给定一个时延阈值，CDF 的高度回答什么？能与 DICE F22(b) 的柱高直接比较吗？

<details><summary>按观测对象与累积方向回答</summary>

CDF 纵轴是时延不超过该阈值的观测比例，不是该时延区间的频数。此 v1 的实验比较四个真实 CXL 扩展器与本地 DRAM／NUMA，使用 1–32 个同驻留指针追逐线程、关闭预取，测试处于未饱和条件。MIO 可按每 N 次操作平均，阅读时须先确认一个观测代表什么；不能直接称作应用请求时延，或把曲线差异全部归因为单个控制器。

DICE F22(b) 是模拟 flit 时延直方图，柱表示区间中的样本，而非累计比例。两图可比较“怎样呈现分布”，但测量对象、真机／模拟和样本聚合不同，不能按曲线位置或柱高跨论文排名。没有原始样本时，也不能把直方图或均值擅自重画成精确 CDF。

</details>

**怎么画：** 同一单位、样本定义与采样窗口下展示分布；若采用 CDF/CCDF，要写清累积方向、样本量与删失规则。均值、p95/p99 和样本最大值分别标识，没有原始样本不要凭均值补画分布。

**误读：** 最大观测值不是上界，bc 缺 HG+ 结果不是零。接近均值不等于分布或 IPC 一致，也不能仅凭这组结果认定尾部是 IPC 差距的唯一原因。


<a id="unison-bft-first-step"></a>

**首步与后续步（仅原文链接）：** *Unison: Byzantine Fault Tolerant LLM Inference on Heterogeneous GPUs*，[arXiv:2612.08359v1](https://arxiv.org/abs/2612.08359v1)，31 页（SHA-256 `57928cd978c6a86be51d2b67ef2e0953717b7b5fe04315b5be804d5a530704f2`）。该版本为 arXiv 非排他分发许可；只链接原文、不复制图片，也不是另一篇 CXL 内存 Unison。

**先看 [F16，物理 p29](https://arxiv.org/pdf/2612.08359v1#page=29)：** 中位数纵轴最高 5 秒，能否排除用户首次等待超过 20 秒？

<details><summary>核对首步与后续步统计口径</summary>

F16 的横轴是已实现 verified tokens/s，不是输入请求率；每个面板的纵轴为所有 step 的 p50。§G.5 同页：最低 offered load、8k prompt 条件下，首步必须在 executor 和 verifiers 完成完整 prompt prefill，首步中位 21.4 s，后续步中位 1.9 s，超过混合 p95 的 27 个 step 全是首步。21.4 s 不是 p95，27 个 step 不是所有会话个数；不能推广到各负载。聚合曲线隐藏不同生命周期阶段，并非把大于 5 s 的首步数据截掉。

**数据 → 画法：** 保留总体吞吐—p50 曲线比较容量；若声称改善交互体验，需分 cohort 单列首步和后续步的分位数、样本量及 prompt 长度，或给相应小表。[F6，物理 p11](https://arxiv.org/pdf/2612.08359v1#page=11) 明确排除初始 step 且部署不同；[F15，物理 p28](https://arxiv.org/pdf/2612.08359v1#page=28) 使用 certified steps/s，不是 verified tokens/s。不得作为 F16 的同口径测点。

</details>

<a id="breakdown"></a>
<a id="4-时间分解份额变化不一定是总时间变化"></a><!-- legacy heading -->
## 4. 时间分解：份额变化不一定是总时间变化

**原文链接案例：** 同一 DICE v2，[F21 物理 p12](https://arxiv.org/pdf/2607.24221v2#page=12)是宿主 gem5 的归一化运行时间分解；[F16 p11](https://arxiv.org/pdf/2607.24221v2#page=11)却是目标程序执行时间，不能共用一个“加速”结论。

**怎么画：** 只堆叠同一总量中互斥、可加的部分；100% 堆叠回答份额，若还要回答快慢，就另给绝对总时间。重叠执行阶段不能未经处理直接相加，宜用时间线或单独说明重叠。

**误读：** 某段占比下降可能只是其他段增大。目标周期、宿主秒数和归一化份额要分轴或分图。

<a id="lotus-resource-normalization"></a>

**整体速度还是每板效率（仅原文链接，未复制原图）：** [Lotus Table IV 与 Emulator baseline，物理 p10](https://people.csail.mit.edu/sanchez/papers/2026.lotus.isca.pdf#page=10)的 Multicore 行，整体模拟速率比为 `485/800≈0.61×`，按 FPGA 数归一后为 `(485/8)/(800/15)≈1.14×`。前者数的是每真实秒推进的目标周期，后者还除以板数；报告资源效率时应同时保留整体速率与资源量，不能把 1.14× 写成任务完成更快。

其中 15 板是 Lotus 的容量估计，不是实测部署；约 800 kHz 是其沿用 [FireAxe F11 与 §VI-A1，物理 p10](https://people.eecs.berkeley.edu/~ysshao/assets/papers/ISCA2024-FireAxe.pdf#page=10)两板 QSFP、cycle-exact 的比较数，并乐观假设扩至任意板数仍保持该速率。F11 本身扫描接口宽度、bitstream 频率与模式；不能把这些数当目标硬件时钟、双方同场实测或直接的强扩展结果。Table IV 是表，不是新增 figure；本例不计入原图。


<a id="ablation"></a>
<a id="5-消融把改动和筛选条件一起交代"></a><!-- legacy heading -->
## 5. 消融：把改动和筛选条件一起交代

已有完整原图的[组件移除／逐步添加对照](experimental-selection.md#component-controls)见上方；以下 TraceRTL 仍仅链接原文。

**原文链接案例：** TraceRTL HPCA 版，[F8 物理 p9](https://tutorial.xiangshan.cc/hpca26/slides/tracertl_hpca2026.pdf#page=9)比较有无错路模拟，以原执行驱动 XiangShan RTL 为参考。原文对展示子项有筛选，展示集合不能替代完整评估集合；详见[证据链练习](check-simulator-evidence.md)。

**怎么画：** 用相同负载顺序配对“有／无”，保持其他设置一致；标出筛选规则与汇总范围。若多个改动一起移除，应称组合消融，或再做分项对照。

**误读：** 某些展示子项获益，不能推出所有负载都获益；机制图本身也不证明消融效果。

<a id="heatmap"></a>
<a id="6-热图颜色是数值编码不是好坏的通用符号"></a><!-- legacy heading -->
## 6. 热图：颜色是数值编码，不是好坏的通用符号

**原文链接案例：** RUPlace，DAC 2025 作者版，[F5 物理 p6](https://magic3007.github.io/data/publications/PLACE_DAC2025_Chen/PLACE_DAC2025_Chen.pdf#page=6)，同一 VORTEX_S 比较工具，自己的 demand-minus-capacity 图例是蓝低、白高。版本与机制背景见[目录导读](../catalog/README.md#reading-guide-dac-2025-ruplace)。

**怎么画：** 同一设计对齐空间坐标与范围；跨方案共用色标、单位、上下限并说明饱和截断。若各图单独拉伸色域，应明确写出，不能用相似颜色判断相等。

**误读：** 浅色不天然代表更好；不同空间网格需先解释映射。整套工具的结果差异不能独立证明某一组件的效果。

<a id="gpu-thermal-measurement"></a>

**实物热图原文链接：最亮的 NVIDIA 字样是电路热点吗？** Jincong Lu、Sachin Sachdeva、Yuxuan Lin、Sheldon X.-D. Tan，*Real-time Thermal Map Characterization and Analysis for Commercial GPUs with AI Workloads*，ISQED 2025，[DOI 10.1109/ISQED65160.2025.11014443](https://doi.org/10.1109/ISQED65160.2025.11014443)。[原文 F3，物理 p4](https://sheldonucr.github.io/published_papers/isqed25_real_time_thermal.pdf#page=4)，8 页作者托管会议稿（PDF SHA-256 `89d4d56d8430b4e6f567df8fa18ecb31c2a4dff0f705ef0c419e4d02d095e033`）。该文件有 IEEE 版权及使用限制声明；只给原文链接，不分发图片或 PDF，也不增加原图收录量。

**先看图：** 找最亮的文字轮廓、色标与功能区标注。亮的像素能直接判断同处电路温度最高吗？

<details><summary>展开测量与色彩边界</summary>

F3 是 RTX 4060 表面红外热像示例；F2 是实验装置和被测芯片照片，不是温度结果。正文 §IV 指出印刷字样改变表层厚度、反射特性，干扰温度读数，因此这些像素在研究中被掩去或视为缺失，而不是零温度。F3 没有带单位的数字色条，无法直接恢复具体摄氏度或各区域温差。边缘热区与 I/O 对应是作者结合芯片布局所作解释，不是 F3 单靠颜色便能辨识的功能块，更不能推广到所有 GPU 或 CPU。

**数据 → 画法：** 测得空间温度场优先保留坐标及温度单位、统一数字色标，显式标出因材质、反射或遮挡而无效的测量区，避免将掩膜填成真实温度 0。与 [2D-ThermAl F5](experimental-validation.md#thermal-f5)／[F6](experimental-validation.md#thermal-f6) 的模拟参考热场及预测残差对读：两者虽都像热图，但实物 IR 表面观测、模拟温度场与模型误差是不同数据来源，必须分别说明。

</details>

<a id="normalization"></a>
<a id="7-归一化每个比值都需要自己的分母"></a><!-- legacy heading -->
## 7. 归一化：每个比值都需要自己的分母

**已升级为原图的对读案例：** [Virtuoso F19/F20 原图](../experimental/credits-asplos-2025-virtuoso.md#virtuoso-f19)，22页 arXiv:2403.04635v2，[F19/F20 物理 p14](https://arxiv.org/pdf/2403.04635v2#page=14)。F19 为翻译延迟相对 Utopia 的 8 GB RestSeg；F20 为模拟交换周期相对 Radix，横轴也从 GB 改为主内存覆盖比例。

**怎么画：** 图注写“量／参照”，保留无量纲比值与原始单位的区别；不同基线用分面或表格分列。若没有共同分母和可加绝对量，就不画“总节省”。

**误读：** 两个百分比不能直接相加，归一化带宽也不是 GB/s。用[四栏检查表](check-baselines-across-figures.md)逐图记录对象、自变量、分母、单位和阶段。

<a id="aqb8-work-versus-energy"></a>

**更多求交，为什么仍可能节能？（仅原文链接，未收录原图）** AQB8，Yen-Chieh Huang、Chen-Pin Yang、Tsung Tai Yeh，ISCA 2025，DOI 10.1145/3695053.3731104。样本外，采用作者仓库固定提交 `c0950374dc4cd6013d8e8322fdcf39c6cb42636c` 的 14 页会议排版 PDF；不声明与出版社文件字节相同。[F6／§3，物理 p4](https://raw.githubusercontent.com/nycu-caslab/AQB8/c0950374dc4cd6013d8e8322fdcf39c6cb42636c/AQB8%20Energy-Efficient%20Ray%20Tracing%20Accelerator%20through%20Multi-Level%20Quantization.pdf#page=4)用包围盒与遍历路径示意：低精度包围盒为包住原包围盒而向外扩张，可产生额外相交判定和遍历。图是机制解释，不是图像质量或误判率测量。

先看 [F13／F14 与 §7.2–7.3，物理 p11](https://raw.githubusercontent.com/nycu-caslab/AQB8/c0950374dc4cd6013d8e8322fdcf39c6cb42636c/AQB8%20Energy-Efficient%20Ray%20Tracing%20Accelerator%20through%20Multi-Level%20Quantization.pdf#page=11)：**求交次数增加，能否直接推出能耗增加？**

<details>
<summary>展开指标与评估条件</summary>

F14 比较 Baseline-2、Compress-2、AQB8-2 的 ray-box 与 ray-triangle 测试次数；F13 则按 Compute、SRAM、Cache、DRAM 分解相对 Baseline-2 的能耗。正文分别报告 AQB8-2 增加的求交测试与减少的能耗：运算次数、每次运算代价和存储访问代价不是同一指标，不能以次数比例替代能耗比例。这里不从 F14 柱高补猜其归一化分母。

还必须核对 [§6.2–6.3，物理 p10](https://raw.githubusercontent.com/nycu-caslab/AQB8/c0950374dc4cd6013d8e8322fdcf39c6cb42636c/AQB8%20Energy-Efficient%20Ray%20Tracing%20Accelerator%20through%20Multi-Level%20Quantization.pdf#page=10)：能耗分析重放 pbrt-v4 光线，使用周期精确仿真与功能级内存子系统；其他分析使用 Vulkan-Sim、256×256 场景及完整 GPU 内存子系统。因此这组图不是同一次真机测量，不应将 F14 计数与 F13 柱高直接相乘或反推单位操作能耗。

**选图建议：** 解释额外工作从何而来用机制图，量化工作量与总代价则分别作图，并紧邻注明各自评估条件。相邻图也需要核对是否用了同一批输入。

</details>

本例只提供来源跳转；该 PDF 首页仅授予个人／课堂复制，未确认公开转载许可，不复制图片或整份 PDF、不增加原图计数。核验源文件 SHA256：`a2f4c4d70ad834b817b0d92dcd2f935a4fd7ec871be5de0f2f582b6a6ade2b5f`。[返回选图矩阵](experimental-selection.md#choose-by-data)。

<a id="交稿前的一分钟检查"></a><!-- legacy heading -->
## 交稿前的一分钟检查

让同事只看图注回答：比较谁、固定什么、量纲是什么、参照是谁、是真机测量还是模型输出？再检查缺测、失败与零是否区分，是否报告不确定性与重复次数。没有这些证据时如实说明缺口，不能凭图形补写置信区间。上述建议不替代领域统计规范；本页不提供论文原始数据或复现实验。
