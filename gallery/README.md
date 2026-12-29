# 体系结构与系统非实验原图图库

**214篇 / 771个非实验图示条目（768个原图条目＋3个机制子区域／非整图）**。仅收录系统抽象、架构、机制、数据/控制流、示意时序、形式定义与对应正文图号的复现资料组织示意；排除实验结果、测量照片和未分离的混合图。

完整下载仓库，保持 JS、CSS、assets 的相对目录，再在浏览器打开 [gallery/index.html](index.html)；不能仅下载 HTML。GitHub文件预览不执行HTML。[100篇来源目录](../catalog/README.md)不代表全部原图已获许可或研究全部完成。[逐图署名与许可](licenses.json)。

## [LVM · MICRO 2025](papers/micro-2025-lvm.md)
缓存、地址转换与DRAM系统 · 学习式虚拟内存翻译子系统 · 6张

[![图 1：地址转换方案对比图。原论文 Learning to Walk: Architecting Learned Virtual Memory Translation，PDF 第 3 页。](assets/micro-2025-lvm-F1-9dbb3edb5652a530.png)](papers/micro-2025-lvm.md)

## [OmniSim · MICRO 2025](papers/micro-2025-omnisim.md)
模拟器与仿真平台 · HLS功能与周期联合模拟器 · 5张

[![图 2：硬件时序与线程调度对比图。原论文 OmniSim: Simulating Hardware with C Speed and RTL Accuracy for High-Level Synthesis Designs，PDF 第 2 页。](assets/micro-2025-omnisim-F2-c44d751e21643ef7.png)](papers/micro-2025-omnisim.md)

## [Compass · ASPLOS 2026](papers/asplos-2026-compass.md)
RTL验证、生成与修复工具 · Compass RTL信息流污点验证工具 · 4张

[![图 1：污点验证总体流程图。原论文 Compass: Navigating the Design Space of Taint Schemes for RTL Security Verification，PDF 第 5 页。](assets/asplos-2026-compass-F1-9667122e96f92d53.png)](papers/asplos-2026-compass.md)

## [PCcheck · ASPLOS 2025](papers/asplos-2025-pccheck.md)
运行时与调度系统 · PCcheck持久并发检查点运行时 · 5张

[![图 3：传统检查点执行时序图。原论文 PCcheck: Persistent Concurrent Checkpointing for ML，PDF 第 3 页。](assets/asplos-2025-pccheck-F3-808a78121dc2c079.png)](papers/asplos-2025-pccheck.md)

## [CXL model · ASPLOS 2026](papers/asplos-2026-cxlmodel.md)
并发与故障语义模型 · CXL0并发与故障编程语义模型 · 4张

[![图 1：CXL存储与刷新语义示意图。原论文 A Programming Model for Disaggregated Memory over CXL，PDF 第 5 页。](assets/asplos-2026-cxlmodel-F1-e11614782937136f.png)](papers/asplos-2026-cxlmodel.md)

## [MAGE · DAC 2025 / arXiv v1](papers/dac-2025-mage.md)
RTL验证、生成与修复工具 · MAGE多代理RTL代码生成与调试系统 · 2张

[![图 1：多智能体RTL生成架构图。原论文 MAGE: A Multi-Agent Engine for Automated RTL Code Generation，PDF 第 3 页。](assets/dac-2025-mage-F1-fe10e66dfb8439f3.png)](papers/dac-2025-mage.md)

## [StreamTensor · MICRO 2025](papers/micro-2025-streamtensor.md)
编译器、语言与中间表示 · 流式张量编译器与itensor IR · 8张

[![图 1：数据流加速器计算与调度图。原论文 StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs，PDF 第 1 页。](assets/micro-2025-streamtensor-F1-d25ec9d1420051dd.png)](papers/micro-2025-streamtensor.md)

## [Tally · ASPLOS 2025](papers/asplos-2025-tally.md)
运行时与调度系统 · Tally GPU共享与优先级调度运行时 · 3张

[![图 1：GPU线程层级示意图。原论文 Tally: Non-Intrusive Performance Isolation for Concurrent Deep Learning Workloads，PDF 第 3 页。](assets/asplos-2025-tally-F1-3dedb561c6b1006f.png)](papers/asplos-2025-tally.md)

## [Cxlalloc · ASPLOS 2026](papers/asplos-2026-cxlalloc.md)
操作系统、内存分配与硬件管理层 · cxlalloc CXL共享内存分配器 · 6张

[![图 1：CXL一致性与设备拓扑图。原论文 Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod，PDF 第 3 页。](assets/asplos-2026-cxlalloc-F1-c2ce782a867916cc.png)](papers/asplos-2026-cxlalloc.md)

## [Quartz · MICRO 2025](papers/micro-2025-quartz.md)
专用加速器与可重构/存内计算平台 · 分布式SRAM可重构稀疏加速器 · 11张

[![图 2：稀疏应用算法伪代码图。原论文 Quartz: A Reconfigurable, Distributed-Memory Accelerator for Sparse Applications，PDF 第 3 页。](assets/micro-2025-quartz-F2-529e43576ff5f7cf.png)](papers/micro-2025-quartz.md)

## [RTeAAL Sim · ASPLOS 2026](papers/asplos-2026-rteaal.md)
模拟器与仿真平台 · RTeAAL Sim张量表示RTL仿真器 · 13张

[![图 1：RTL到数据流与代码转换图。原论文 RTeAAL Sim: Using Tensor Algebra to Represent and Accelerate RTL Simulation (Extended Version)，PDF 第 2 页。](assets/asplos-2026-rteaal-F1-eb3643ef902009bb.png)](papers/asplos-2026-rteaal.md)

## [CHERI-SIMT · ASPLOS 2026](papers/asplos-2026-naylor.md)
内存保护与资源隔离构件 · CHERI-SIMT GPU能力内存保护构件 · 5张

[![图 1：GPU越界读取代码示例图。原论文 CHERI-SIMT: Implementing Capability Memory Protection in GPUs，PDF 第 2 页。](assets/asplos-2026-naylor-F1-bf19d3edd04d06ef.png)](papers/asplos-2026-naylor.md)

## [Virtuoso · ASPLOS 2025 / arXiv v2](papers/asplos-2025-virtuoso.md)
模拟器与仿真平台 · Virtuoso操作系统与体系结构协同仿真平台 · 4张

[![图 4：轻量内核仿真系统架构图。原论文 Virtuoso: Enabling Fast and Accurate Virtual Memory Research via an Imitation-based Operating System Simulation Methodology，PDF 第 6 页。](assets/asplos-2025-virtuoso-F4-1c9aadaf5c76870f.png)](papers/asplos-2025-virtuoso.md)

## [Chassis · ASPLOS 2025 / arXiv v3](papers/asplos-2025-chassis.md)
编译器、语言与中间表示 · Chassis目标感知数值表达式编译器 · 6张

[![图 1：目标感知数值编译流程图。原论文 Target-Aware Implementation of Real Expressions，PDF 第 3 页。](assets/asplos-2025-chassis-F1-e7b88dea69c3ccdb.png)](papers/asplos-2025-chassis.md)

## [STeP · ASPLOS 2026](papers/asplos-2026-step.md)
编译器、语言与中间表示 · STeP动态张量程序流式语言抽象 · 9张

[![图 2：片外张量流加载示意图。原论文 Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism，PDF 第 5 页。](assets/asplos-2026-step-F2-c679e4a54c282c77.png)](papers/asplos-2026-step.md)

## [Rights / AssertSolver · DAC 2025](papers/dac-2025-rights.md)
RTL验证、生成与修复工具 · AssertSolver RTL断言修复模型与工具链 · 1张

[![图 1：断言失败人工定位示意。原论文 Insights from Rights and Wrongs: A Large Language Model for Solving Assertion Failures in RTL Design，PDF 第 1 页。](assets/dac-2025-rights-F1-ceac754c43b7b57c.png)](papers/dac-2025-rights.md)

## [ATR · MICRO 2025](papers/micro-2025-atr.md)
CPU/GPU处理器与执行构件 · 乱序CPU物理寄存器管理单元 · 6张

[![图 2：推测释放错误复用示例。原论文 ATR: Out-of-Order Register Release Exploiting Atomic Regions，PDF 第 3 页。](assets/micro-2025-atr-F2-825e73710a3eca4b.png)](papers/micro-2025-atr.md)

## [LoopFrog · MICRO 2025](papers/micro-2025-loopfrog.md)
CPU/GPU处理器与执行构件 · 支持threadlet的单核乱序处理器 · 4张

[![图 2：循环结构与并行执行示意。原论文 LoopFrog: In-Core Hint-Based Loop Parallelization，PDF 第 3 页。](assets/micro-2025-loopfrog-F2-02c9d5e121fcfcc5.png)](papers/micro-2025-loopfrog.md)

## [Radshield · ASPLOS 2026](papers/asplos-2026-radshield.md)
运行时与调度系统 · Radshield软件辐射容错运行时 · 4张

[![图 3：软件抗辐射系统架构。原论文 Radshield: Software Radiation Protection for Commodity Hardware in Space，PDF 第 5 页。](assets/asplos-2026-radshield-F3-0dbdc0e17d6d4221.png)](papers/asplos-2026-radshield.md)

## [ColumnDisturb · MICRO 2025](papers/micro-2025-columndisturb.md)
缓存、地址转换与DRAM系统 · 真实DRAM芯片及列方向读扰动 · 2张

[![图 1：行列扰动机制比较。原论文 ColumnDisturb: Understanding Column-based Read Disturbance in Real DRAM Chips and Implications for Future Systems，PDF 第 2 页。](assets/micro-2025-columndisturb-F1-4062359de6804878.png)](papers/micro-2025-columndisturb.md)

## [LeakyHammer · MICRO 2025](papers/micro-2025-leakyhammer.md)
缓存、地址转换与DRAM系统 · DRAM RowHammer防护构件及其时间泄漏 · 1张

[![图 1：DRAM层级结构。原论文 Understanding and Mitigating Covert Channel and Side Channel Vulnerabilities Introduced by RowHammer Defenses，PDF 第 2 页。](assets/micro-2025-leakyhammer-F1-b9f660bcc64a932f.png)](papers/micro-2025-leakyhammer.md)

## [NetSparse · MICRO 2025](papers/micro-2025-netsparse.md)
互连、网络接口与数据通路 · SNIC与交换机协同的稀疏通信数据通路 · 10张

[![图 1：稀疏核通信示意。原论文 NetSparse: In-Network Acceleration of Distributed Sparse Kernels，PDF 第 2 页。](assets/micro-2025-netsparse-F1-d360ed1ed7f49ff9.png)](papers/micro-2025-netsparse.md)

## [StackEngine · MICRO 2025](papers/micro-2025-stackengine.md)
CPU/GPU处理器与执行构件 · 商用CPU栈引擎及其隐藏状态 · 3张

[![图 1：处理器流水线概览。原论文 One Flew over the Stack Engine’s Nest: Practical Microarchitectural Attacks on the Stack Engine，PDF 第 3 页。](assets/micro-2025-stackengine-F1-170949b73328587d.png)](papers/micro-2025-stackengine.md)

## [Diffuse / Fusion · ASPLOS 2025](papers/asplos-2025-fusion.md)
编译器、语言与中间表示 · Diffuse分布式任务与内核融合IR及编译系统 · 8张

[![图 1：分布式融合执行示例。原论文 Composing Distributed Computations Through Task and Kernel Fusion，PDF 第 2 页。](assets/asplos-2025-fusion-F1-a496343b1d10a743.png)](papers/asplos-2025-fusion.md)

## [VLA Quantum · IPDPS 2026 / arXiv v3](papers/ipdps2026-vla-quantum.md)
模拟器与仿真平台 · Qsim-SVE量子状态向量模拟器 · 4张

[![图 1：谓词向量化示例。原论文 High-performance Vector-length Agnostic Quantum Circuit Simulations on ARM Processors，PDF 第 3 页。](assets/ipdps2026-vla-quantum-F1-233c6d5be3f5b3e9.png)](papers/ipdps2026-vla-quantum.md)

## [DICE PHY · ISCA 2026 / arXiv v2](papers/isca-2026-dicephy.md)
模拟器与仿真平台 · 芯粒互连PHY运行时模型 · 5张

[![图 1：芯粒体系结构示例。原论文 DICE: Detailed Inter-Chiplet End-to-End PHY Modeling for Accurate Chiplet Simulation，PDF 第 1 页。](assets/isca-2026-dicephy-F1-d575c7e9879a13b4.png)](papers/isca-2026-dicephy.md)

## [ZK-Flex · DAC 2026](papers/dac-2026-zkflex.md)
专用加速器与可重构/存内计算平台 · ZK-Flex可重构证明生成加速器 · 3张原图＋2个机制子区域（F2 Step1–3、F3(a–c)，非整图；排除运行时间与面积结果）

[![图 4：软硬件协同加速器架构图。原论文 ZK-Flex: A Flexible and Scalable Framework for Accelerating Zero-Knowledge Proofs，PDF 第 3 页。](assets/dac-2026-zkflex-F4-45f3915265ca78ec.png)](papers/dac-2026-zkflex.md)

## [Q-Pilot · arXiv v3 / DAC 2024](papers/dac-2024-qpilot.md)
编译器、语言与中间表示 · Q-Pilot可移动中性原子阵列量子编译器 · 8张

[![图 1：量子门映射与辅助位。原论文 Q-Pilot: Field Programmable Qubit Array Compilation with Flying Ancillas，PDF 第 1 页。](assets/dac-2024-qpilot-F1-ee3ce2064baedf75.png)](papers/dac-2024-qpilot.md)

## [TRACE · arXiv v3](papers/dac-2026-trace.md)
EDA工具与电路设计表示 · TRACE电路图表示学习模型 · 3张

[![图 1：节点连线图、模型框图。原论文 TRACE: Learning to Compute on Circuit Graphs，PDF 第 1 页。](assets/dac-2026-trace-F1-d9b0de97a8a317d7.png)](papers/dac-2026-trace.md)

## [ucTrace · IPDPS 2026 / arXiv v1](papers/ipdps2026-uctrace.md)
程序与网络分析、测试、追踪工具 · ucTrace UCX通信剖析工具 · 2张

[![图 1：框图。原论文 ucTrace: A Multi-Layer Profiling Tool for UCX-driven Communication，PDF 第 2 页。](assets/ipdps2026-uctrace-F1-c08b5a7f0b595400.png)](papers/ipdps2026-uctrace.md)

## [Loaded Dice · ISCA 2026 / arXiv v1](papers/isca-2026-loadeddice.md)
缓存、地址转换与DRAM系统 · PrISM DRAM行扰动防护构件 · 2张

[![图 3：框图、队列布局图。原论文 Loaded Dice: Solving the Non-Selection Problem for Scalable Probabilistic RowHammer Defense，PDF 第 4 页。](assets/isca-2026-loadeddice-F3-5d72b06fe12d364f.png)](papers/isca-2026-loadeddice.md)

## [Sandwich · DAC 2026](papers/dac-2026-sandwich.md)
机器学习训练与推理系统 · Sandwich CPU LLM推理服务系统（联合配置搜索、动态形状内核生成与阶段热切换） · 3张

[![图 1：执行时间示意对照。原论文 Sandwich: Joint Configuration Search and Hot-Switching for Efficient CPU LLM Serving，PDF 第 1 页。](assets/dac-2026-sandwich-F1-85f36f21200182ea.png)](papers/dac-2026-sandwich.md)


## 单图复用边界

单图许可分别适用，不是整个仓库的统一许可。标记 CC BY-NC-SA 4.0 的图片仅限非商业使用；改编作品须以相同许可共享，并保留署名、来源及修改说明。其他图片仍按各自 CC BY 或 CC0 许可使用。代码和原创文字未因此获得统一开源许可。

## [CXL-NIC · MICRO 2025](papers/micro-2025-cxlnic.md)

互连、网络接口与数据通路 / CXL一致性网络接口与端主机数据通路 · 6张非实验图 · CC BY-NC-SA 4.0

[![图 1：CXL Type 1/2 设备架构。控制器、用户设计和可选设备内存的组成；Type 1 不含设备内存。](assets/micro-2025-cxlnic-F1-166ca0ff795e8414.png)](papers/micro-2025-cxlnic.md)

## [DCC · arXiv v5](papers/isca-2026-dcc.md)
编译器、语言与中间表示 · DCC PIM内核编译器 · 6张非实验图

[![图1：近存计算硬件抽象与数据重排流程图。DCC arXiv v5，PDF第3页。 固定arXiv v5，不声称出版商版本一致。](assets/arxiv-2511.15503v5-dcc-F1-91e67944f43dbbb1.png)](papers/isca-2026-dcc.md)

固定arXiv v5，不声称出版商版本一致。

## [CHIME · arXiv v2](papers/isca-2026-chime.md)
专用加速器与可重构/存内计算平台 · CHIME GPU–DIMM-PIM推理平台 · 8张非实验图

[![图 6：GPU–DIMM-PIM系统总览图。CHIME · arXiv v2，PDF 第 6 页。](assets/arxiv-2504.17584v2-chime-F6-1ef61890f453e99e.png)](papers/isca-2026-chime.md)

固定arXiv版本，不声称出版商版本一致。

## [GRAINS · arXiv v1](papers/isca-2026-grains.md)
专用加速器与可重构/存内计算平台 · 基因图查询计算型SSD · 10张非实验图

[![图 6：计算型SSD系统总览与数据流图。GRAINS · arXiv v1，PDF 第 7 页。](assets/arxiv-2606.26468v1-grains-F6-f5465aed3651a526.png)](papers/isca-2026-grains.md)

固定arXiv版本，不声称出版商版本一致。

## [BP-SF · arXiv v3](papers/hpca-2026-bpsf.md)
量子纠错解码算法与软件 · BP-SF量子LDPC解码器 · 2张非实验图

[![图 1：译码振荡与校验子翻转机制图。BP-SF · arXiv v3，PDF 第 3 页。](assets/arxiv-2507.00254v3-bpsf-F1-a8407122abc1d8dd.png)](papers/hpca-2026-bpsf.md)

固定arXiv版本，不声称出版商版本一致。

## [Revelator · arXiv v2](papers/isca-2026-revelator.md)
缓存、地址转换与DRAM系统 · 软硬协同虚拟地址翻译子系统 · 6张非实验图

[![图 1：传统与推测地址转换时序对比图。Revelator · arXiv v2，PDF 第 3 页。](assets/arxiv-2508.02007v2-revelator-F1-73854cf4cb16f63f.png)](papers/isca-2026-revelator.md)

固定arXiv版本，不声称出版商版本一致。

## [SAGe · arXiv v4](papers/hpca-2026-sage.md)
专用加速器与可重构/存内计算平台 · SAGe基因组数据解压加速平台 · 7张非实验图

[![图 5：数据准备与压缩存储工作流图。SAGe · arXiv v4，PDF 第 6 页。](assets/arxiv-2504.03732v4-sage-F5-933228a5d9e08968.png)](papers/hpca-2026-sage.md)

固定arXiv版本，不声称出版商版本一致。

## [Assassyn · ISCA 2025](papers/isca-2025-assassyn.md)

[F8：共享写回阶段的仲裁改写](papers/isca-2025-assassyn.md#f8)
编译器、语言与中间表示 · Assassyn统一硬件抽象与仿真／RTL代码生成工具链 · 9张非实验图（固定100篇样本外补充）

[![Assassyn F9 周期精确仿真机制](assets/isca-2025-assassyn-F9-23bf8e60dca171d9.png)](papers/isca-2025-assassyn.md)

[![Assassyn F4 代码类别与跨阶段关系](assets/isca-2025-assassyn-F4-2c6cc5901f7b5974.png)](papers/isca-2025-assassyn.md#f4)

[![Assassyn F1 分离开发与统一生成流程](assets/isca-2025-assassyn-F1-f59495cb09b7b81d.png)](papers/isca-2025-assassyn.md#f1)

## [HMFS · SoCC 2025 · 样本外补充](papers/socc-2025-hmfs.md)
文件、存储与缓存软件 · HMFS分布式文件系统元数据服务（SoCC 2025样本外补充） · 5张，不计入固定100篇或其分类覆盖完成量。

[![HMFS F1 目录语义与索引解耦](assets/socc-2025-hmfs-F1-a0ad5e8b02b6fc1f.png)](papers/socc-2025-hmfs.md)

## [Fix · EuroSys 2026 · 样本外补充](papers/eurosys-2026-fix.md)

[F4：目录递归的数据依赖](papers/eurosys-2026-fix.md#f4)
运行时与调度系统 · Fix无服务器计算模型与Fixpoint运行时（样本外补充） · 7张，不计入固定100篇或其分类覆盖完成量。

[![Fix F1 调用与数据依赖表示](assets/eurosys-2026-fix-F1-3fe29338bdc030bc.png)](papers/eurosys-2026-fix.md)

[![Fix F2 条件选择与返回 Thunk](assets/eurosys-2026-fix-F2-a12962f6762b4908.png)](papers/eurosys-2026-fix.md#f2)

[![Fix F3 递归 Thunk 与 Strict 依赖](assets/eurosys-2026-fix-F3-a6c3c8f514ec0ca1.png)](papers/eurosys-2026-fix.md#f3)

## [Fused3S · ICS 2025 · 样本外补充](papers/ics-2025-fused3s.md)
矩阵与张量计算内核 · Fused3S稀疏注意力融合GPU内核（ICS 2025样本外补充） · 4张，不计入固定100篇或其分类覆盖完成量。

[![Fused3S F3 warp分工](assets/ics-2025-fused3s-F3-7fcdc00083f32567.png)](papers/ics-2025-fused3s.md)

## [HyPAS · DAC 2026 · 样本外补充](papers/dac-2026-hypas.md)
EDA工具与电路设计表示 · HyPAS增量布局与单元尺寸协同优化（DAC 2026样本外补充） · 4张，不计入固定100篇或其分类覆盖完成量。

[![HyPAS F1 优化范式对比](assets/dac-2026-hypas-F1-7df1a442d4ec7b09.png)](papers/dac-2026-hypas.md)

[![HyPAS F4 硬选择与梯度更新](assets/dac-2026-hypas-F4-6366d6321f00c5b1.png)](papers/dac-2026-hypas.md#f4)

## [LDC · EuroSys 2026 · 样本外补充](papers/eurosys-2026-ldc.md)
文件、存储与缓存软件 · LDC复制存储系统中的逻辑分离缓存（EuroSys 2026样本外补充） · 3张，不计入固定100篇或其分类覆盖完成量。

[![LDC F1 副本缓存组织对比](assets/eurosys-2026-ldc-F1-fb0a7d432fae664f.png)](papers/eurosys-2026-ldc.md)

## [vCXLGen · ASPLOS 2026 · 样本外补充](papers/asplos-2026-vcxlgen.md)

RTL验证、生成与修复工具 / vCXLGen异构缓存一致性协议桥的自动合成与验证（样本外补充） · [F3（p5）：目标系统与协议域](papers/asplos-2026-vcxlgen.md#f3) → F4（p5）→ F6（p7）；不计入固定100篇。

[![vCXLGen F4 事务消息时序](assets/asplos-2026-vcxlgen-F4-59777761ef8bdad6.png)](papers/asplos-2026-vcxlgen.md)

[![vCXLGen F1 共享区域映射与协议互操作问题](assets/asplos-2026-vcxlgen-F1-74980d7cc820b5c6.png)](papers/asplos-2026-vcxlgen.md#f1)

## [LoopPoint · TACO 2026 · 样本外补充](papers/taco-2026-looppoint.md)

模拟器与仿真平台 / LoopPoint多线程工作负载抽样模拟与ROIperf硬件验证（TACO扩展版，样本外） · F2（p5）→ F4（p13）；不计入固定100篇。

[![LoopPoint F2 区间选择与模拟流程](assets/taco-2026-looppoint-F2-b5924a78d7c491e0.png)](papers/taco-2026-looppoint.md)

## [XTRA · SOSP 2026 · 样本外补充](papers/sosp-2026-xtra.md)

并发与故障语义模型 / XTRA CXL内存池中的分布式事务同步与缓存一致性（SOSP 2026，样本外） · [F3（p5）](papers/sosp-2026-xtra.md#f3)／[F5（p6）](papers/sosp-2026-xtra.md#f5)；不计入固定100篇。

[![XTRA F3 同步与数据分离架构](assets/sosp-2026-xtra-F3-8a43d513a34f2413.png)](papers/sosp-2026-xtra.md)

[![XTRA F7 软件互斥、布局与同步层级](assets/sosp-2026-xtra-F7-6f3ad0919e531f5e.png)](papers/sosp-2026-xtra.md#f7)

## [CREST · ASPLOS 2026 · 样本外补充](papers/asplos-2026-crest.md)

并发与故障语义模型 / CREST分离式内存事务系统的cell级并发控制（样本外补充） · [F5（p5）](papers/asplos-2026-crest.md#f5)、[F6（p6）](papers/asplos-2026-crest.md#f6)、[F7（p6）](papers/asplos-2026-crest.md#f7)、[F9（p8）](papers/asplos-2026-crest.md#f9)；不计入固定100篇。

[![CREST F1 资源边界与事务顺序](assets/asplos-2026-crest-F1-aecfd41715684eca.png)](papers/asplos-2026-crest.md#f1)

[![CREST F5 事务架构](assets/asplos-2026-crest-F5-63832b623bf1967b.png)](papers/asplos-2026-crest.md#f5)

## [ReDON · ACM TODAES 2026 · 样本外补充](papers/todaes-2026-redon.md)

专用加速器与可重构/存内计算平台 / ReDON循环衍射光学神经处理器（样本外补充） · 3张非实验图，范围与页码见论文图卡；不计入固定100篇。

[![ReDON F2 软件与光电硬件对应](assets/todaes-2026-redon-F2-c604ae5143df274d.png)](papers/todaes-2026-redon.md#f2)

[![ReDON F13 三类误差模型](assets/todaes-2026-redon-F13-de39ca94e106c8f5.png)](papers/todaes-2026-redon.md#f13)

## [PIPM · ASPLOS 2026 · 样本外补充](papers/asplos-2026-pipm.md)

缓存、地址转换与DRAM系统 / 多主机CXL共享内存的部分与增量页迁移（样本外补充） · 7张非实验图；[完整图号与读图路径](papers/asplos-2026-pipm.md)，不计入固定100篇。

[![PIPM F6 目录与重映射](assets/asplos-2026-pipm-F6-4ba81c7e9fa7bba7.png)](papers/asplos-2026-pipm.md#f6)

[![PIPM F3 迁移后页面的两类访问](assets/asplos-2026-pipm-F3-d710c6f7e8e6cda6.png)](papers/asplos-2026-pipm.md#f3)

[![PIPM F2 分层目录与条件供数](assets/asplos-2026-pipm-F2-f32d0f78200150a8.png)](papers/asplos-2026-pipm.md#f2)

[![PIPM F8 朴素方案的本地访问绕行](assets/asplos-2026-pipm-F8-9d848ffd776bf861.png)](papers/asplos-2026-pipm.md#f8)

## [ISAMORE · ASPLOS 2026 · 样本外补充](papers/asplos-2026-isamore.md)
编译器、语言与中间表示 · 可复用定制指令识别工具 · 7张

[![ISAMORE F4：从领域程序、DSL 与 e-graph 到阶段优化、模式及定制指令的工具流程。](assets/asplos-2026-isamore-F4-bdcd2fd23cc6d75e.png)](papers/asplos-2026-isamore.md#f4)

## [gem5 Resources · ISPASS 2026 / arXiv v2 · 样本外补充](papers/ispass-2026-gem5-reproducible.md)
模拟器与仿真平台 · 全系统工作负载标准化与客体—宿主事件 · 1张

[![gem5 Resources F2：磁盘镜像构造与启动 hypercall 工作流两面板，标明可选分支和输入二进制来源。](assets/ispass-2026-gem5-reproducible-F2-1cafc1202dfba282.png)](papers/ispass-2026-gem5-reproducible.md#f2)

## [CXL-ClusterSim · IISWC 2026 / arXiv v1 · 样本外补充](papers/iiswc-2026-cxlclustersim.md)
模拟器与仿真平台 · CXL 内存池化和共享全系统模拟器 · 3张

[![CXL-ClusterSim F1：本地多核缓存与 DDR、CXL 类互连及远端 DDR 控制器；叠加 gem5 和 SST 的模拟责任边界。](assets/iiswc-2026-cxlclustersim-F1-d02c4daa194e1c81.png)](papers/iiswc-2026-cxlclustersim.md#f1)

## [OpenCXD · MASCOTS 2025 / arXiv v1 · 样本外补充](papers/mascots-2025-opencxd.md)
模拟器与仿真平台 · CXL-SSD 目标与实物设备在环评估 · 2张

[![OpenCXD F1：虚拟地址映射至主机 DRAM 或 CXL 内存区域，展开 SSD 控制器、DRAM 与 NAND。](assets/mascots-2025-opencxd-F1-7c64a8a604f11270.png)](papers/mascots-2025-opencxd.md#f1) · [F7 在环实现](papers/mascots-2025-opencxd.md#f7)

## [DeepServe · USENIX ATC 2025 / arXiv v3 · 样本外补充](papers/atc-2025-deepserve.md)
机器学习训练与推理系统 · 服务/资源分层与异步执行 · 2张

[![DeepServe F1：Frontend、JE/TE、RTC 群组、预热池、集群管理器与三代 NPU 资源形态。](assets/atc-2025-deepserve-F1-dc4a65a36530d511.png)](papers/atc-2025-deepserve.md#f1) · [F2 引擎与泳道](papers/atc-2025-deepserve.md#f2)

## [MuchiSim · ISPASS 2024 / arXiv v2 · 样本外补充](papers/ispass-2024-muchisim.md)
模拟器与仿真平台 · 多芯粒多核系统的层级硬件与网络模拟（样本外） · 1张

[![MuchiSim F1：Tile 内部、计算芯粒、封装、节点与集群五层目标硬件抽象。](assets/ispass-2024-muchisim-F1-94156231bf1be12c.png)](papers/ispass-2024-muchisim.md#f1) · [F2 空间活动热图（实验轨）](../docs/experimental-sensitivity.md#muchisim-f2)

## [GNN Stream · GRADES-NDA 2025 · 样本外补充](papers/grades-nda-2025-gnn-stream.md)

[![GNN Stream F3：两跳邻居采样、特征检索、子图组装、异步模型推理及 Kafka 输出。](assets/grades-nda-2025-gnn-stream-F3-e2ef3edac867247f.png)](papers/grades-nda-2025-gnn-stream.md#f3) · [F6 箱线图](../docs/experimental-sensitivity.md#gnn-stream-f6) · [F8 CDF](../docs/experimental-sensitivity.md#gnn-stream-f8)（实验轨）

## [BlockLLM · arXiv v2 · 样本外补充](papers/arxiv-2024-blockllm.md)

[![BlockLLM F1：离线 block zoo、等价关系与 stitch，在线 scheduler、agent、请求与 KV cache。](assets/arxiv-2024-blockllm-F1-203a03d7ce9afbf3.png)](papers/arxiv-2024-blockllm.md#f1) · [![BlockLLM F6：整模型独立部署与块部署，两种请求跨实例时 KV cache 可用性。](assets/arxiv-2024-blockllm-F6-e602866e85cbb38a.png)](papers/arxiv-2024-blockllm.md#f6) · [F17 请求到达与 F18 CDF（实验轨）](../docs/experimental-sensitivity.md#blockllm-f18)

## [2D-ThermAl · arXiv v2 / TCAD DOI · 样本外补充](papers/tcad-2025-thermal.md)

[![2D-ThermAl F2：电路 netlist 和活动表输入 EDA，再由 FEA 生成初始与后续热场。](assets/tcad-2025-thermal-F2-762781101271bc7a.png)](papers/tcad-2025-thermal.md#f2) · [![2D-ThermAl F4：条件图像编码、特征拼接、位置编码、解码、物理损失和多步预测。](assets/tcad-2025-thermal-F4-1c8fcdefcadea7e9.png)](papers/tcad-2025-thermal.md#f4) · [F5/F6 热场与误差验证（实验轨）](../docs/experimental-validation.md#thermal-f5)

## [CaraServe · arXiv v1 · 样本外补充](papers/arxiv-2024-caraserve.md)

[![CaraServe F6：调度器、请求队列、GPU 基础模型、CPU/GPU LoRA、共享内存与全局注册表。](assets/arxiv-2024-caraserve-F6-20f024150a2da06a.png)](papers/arxiv-2024-caraserve.md#f6) · [![CaraServe F7：单层 Transformer、LoRA on GPU? 分支、共享内存和隔离的 CPU LoRA 进程。](assets/arxiv-2024-caraserve-F7-84c6180f0920d7e9.png)](papers/arxiv-2024-caraserve.md#f7) · [![CaraServe F8：Native 和 CaraServe 的 CPU/GPU 泳道、CUDA kernel、MemCpy、Signal 与同步等待块。](assets/arxiv-2024-caraserve-F8-ea01cddc0cdb516b.png)](papers/arxiv-2024-caraserve.md#f8) · [F10 三类时延 CDF 与 F11 分解（实验轨）](../docs/experimental-sensitivity.md#caraserve-f10)

## [Evolving Workloads · arXiv v3 · 样本外补充](papers/arxiv-2026-evolving-workloads.md)

[![Evolving Workloads F2：Prefill、Router、三个 decode worker 和同一 decode step 内按 KV token 负载绘制的屏障等待。](assets/arxiv-2026-evolving-workloads-F2-7b07b04fddc03783.png)](papers/arxiv-2026-evolving-workloads.md#f2) · [![Evolving Workloads F3：k 接纳后与 k+1 接纳前四个 worker 的请求段、Load 和 Count 两列。](assets/arxiv-2026-evolving-workloads-F3-5dfb20360689aa95.png)](papers/arxiv-2026-evolving-workloads.md#f3) · [F4 负载轨迹与 F5 规模比较（实验轨）](../docs/experimental-time.md#evolving-workloads-f4)

## [CoaXiaL · arXiv v1 · 样本外补充](papers/arxiv-2023-coaxial.md)

[![CoaXiaL F4：上图直接连接 DDR，下面以多个 CXL 接口连接 Type-3 设备及其 DDR 内存，芯片内部保留 cores/caches/NoC 抽象。](assets/arxiv-2023-coaxial-F4-a17ea20a2eed311e.png)](papers/arxiv-2023-coaxial.md#f4) · [F2 排队动机与 F6 时延分布（实验轨）](../docs/experimental-components.md#coaxial-f2)

## [Keyformer · arXiv v2 · 样本外补充](papers/arxiv-2024-keyformer.md)

[![Keyformer F2：四面板三次 token 生成迭代，蓝色、绿色和白色方格及选择箭头。](assets/arxiv-2024-keyformer-F2-bfc47cd17227e62d.png)](papers/arxiv-2024-keyformer.md#f2) · [![Keyformer F6：两次 Decoding Step 的 key/recent window、被删 token、分数累积与右侧单个 decoder layer 的 KV 更新路径。](assets/arxiv-2024-keyformer-F6-47997cae7f0f0037.png)](papers/arxiv-2024-keyformer.md#f6) · [F10 访存与额外开销（实验轨）](../docs/experimental-components.md#keyformer-f10)

## [Beyond Binary Priorities · arXiv v1 · 样本外补充](papers/arxiv-2026-beyond-binary.md)

[![Beyond Binary F1：带优先级的请求流、全局 scheduler、多个 Llumlet 与三种箭头。](assets/arxiv-2026-beyond-binary-F1-4698fe63b9b95bcf.png)](papers/arxiv-2026-beyond-binary.md#f1) · [![Beyond Binary F2：35%运行占用、15%队首需求、20%优先级余量、30%虚拟剩余，及freeness公式。](assets/arxiv-2026-beyond-binary-F2-e6771cb00ba26762.png)](papers/arxiv-2026-beyond-binary.md#f2) · [![Beyond Binary F3：四档优先级的容量百分比20.0、7.4、2.7、1.0及指数衰减虚线。](assets/arxiv-2026-beyond-binary-F3-9e8d19b20a4a56b6.png)](papers/arxiv-2026-beyond-binary.md#f3) · [![Beyond Binary F4：A/B 两实例泳道，两个标注复制阶段、最终 commit、切换后在 B 执行。](assets/arxiv-2026-beyond-binary-F4-7f258eb568faceca.png)](papers/arxiv-2026-beyond-binary.md#f4) · [F5 分档时延分布（实验轨）](../docs/experimental-sensitivity.md#beyond-binary-f5)

## [SDR-RDMA · arXiv v2 · 样本外补充](papers/arxiv-2025-sdr-rdma.md)

[![SDR-RDMA F1：左侧从 RDMA 引擎、SDR SDK 到 MPI/CCL 分层，右侧 packet、CQE、bitmap 与应用 buffer。](assets/arxiv-2025-sdr-rdma-F1-d4db0f0d7e947d0f.png)](papers/arxiv-2025-sdr-rdma.md#f1) · [![SDR-RDMA F7：sender SDR QP/UC QP、Inter-DC channel、接收端 DPA 线程、packet bitmap 与 host memory window。](assets/arxiv-2025-sdr-rdma-F7-2ee1a250dc8438a1.png)](papers/arxiv-2025-sdr-rdma.md#f7) · [F5 地址映射](papers/arxiv-2025-sdr-rdma.md#f5) · [F6 迟到包](papers/arxiv-2025-sdr-rdma.md#f6) · [F15/F16 实测包速率（实验轨）](../docs/experimental-cost.md#sdr-rdma-f16)

## [STRAW · arXiv v1 · 样本外补充](papers/arxiv-2025-straw.md)
文件、存储与缓存软件 · NAND 字线级读扰估计与 FTL read reclaim（样本外） · 2张

[![STRAW F6：REC 计数表、相邻/非相邻读取数计算、RPT 参数表与阈值判断。](assets/arxiv-2025-straw-F6-626cfb0e6c85ca1a.png)](papers/arxiv-2025-straw.md)

## [Optical image sensing · arXiv v1 · 样本外补充](papers/arxiv-2022-optical-sensing.md)
专用加速器与可重构/存内计算平台 · 多层非线性光学编码器与数字后端（样本外） · 1个机制子区域（F1(b)，非整图）

[![Optical image sensing F1(b) 子区域：1600 个输入神经元、36 个隐藏神经元、光学非线性、4 个或更少输出神经元及数字后端。](assets/arxiv-2022-optical-sensing-F1-b-1934a9c78409b861.png)](papers/arxiv-2022-optical-sensing.md)

## [PhotoFourier · arXiv v1 · 样本外补充](papers/arxiv-2022-photofourier.md)
专用加速器与可重构/存内计算平台 · JTC 光子 CNN 推理加速器与 CMOS/PIC 双芯粒抽象（样本外） · 4张

[![PhotoFourier F5：左 CMOS 输入/输出电路、中 8 个 PFCU 的双芯粒、右 MRR/PD 器件布局。](assets/arxiv-2022-photofourier-F5-64fd701e9a3a7f3f.png)](papers/arxiv-2022-photofourier.md)

## [OpenRDMA · arXiv v1 · 样本外补充](papers/arxiv-2026-openrdma.md)
互连、网络接口与数据通路 · GPU 原生 RDMA 的 NIC 提交、四路径可靠传输与软硬件重传分工（样本外） · 11张

[![OpenRDMA F2：上 GPU HBM/kernel 和 CPU，中 TX、重传、RX，底部四个 FTile Channel。](assets/arxiv-2026-openrdma-F2-0cf3239e69acc966.png)](papers/arxiv-2026-openrdma.md)

## [PCM · arXiv v1 · 样本外补充](papers/arxiv-2026-pcm.md)
互连、网络接口与数据通路 · 可移植拥塞控制/负载均衡 handler 与 NIC 数据通路的接口及 shell 编译（样本外） · 2张

[![PCM F4：规范 (NUM_ACKS/HIGH_RTT/CWND) 生成 cc_event_hook，快照槽 0–3 与 handler 的访问对应。](assets/arxiv-2026-pcm-F4-02d53b0fa6ed84f6.png)](papers/arxiv-2026-pcm.md)

## [Laser ONN training · arXiv v1 · 样本外补充](papers/arxiv-2025-laser-onn-training.md)
光学模型训练与逆设计系统 · 物理激光神经网络的原位可调权重与误差反馈训练系统（样本外） · 3张

[![Laser ONN F17：SLM 输入/输出权重、DMD、MMF、VCSEL、两探测器差分、示波器及 PC 误差反馈。](assets/arxiv-2025-laser-onn-training-F17-d107f1367b64d943.png)](papers/arxiv-2025-laser-onn-training.md)

## [HBF-EventLab · arXiv v1 · 样本外补充](papers/arxiv-2026-hbf-eventlab.md)
模拟器与仿真平台 · HBF 目标硬件层级、host–device 协同与事务级离散事件模拟（样本外） · 7张

[![HBF-EventLab F1：4 KiB channel-local DLU、Core Die、TSV、NAND Die/Bank/Block/Page 与 Base Die。](assets/arxiv-2026-hbf-eventlab-F1-9c342e18e57ed9f2.png)](papers/arxiv-2026-hbf-eventlab.md)

## [IterSim · arXiv v1 · 样本外补充](papers/arxiv-2026-itersim.md)
模拟器与仿真平台 · 单 GPU 执行仿真、远端通信进度建模与分布式训练性能重建（样本外） · 2张

[![IterSim F2：Target Rank、Offline Prep、Single-GPU Emulation、Tier1/2、物理 GPU 与 PP Stitch。](assets/arxiv-2026-itersim-F2-5370bb3811a0d4dc.png)](papers/arxiv-2026-itersim.md)


## [UNIFERENCE · arXiv v1 · 样本外补充](papers/arxiv-2026-uniference.md)
模拟器与仿真平台 · 分布式推理的离散事件执行、独立逻辑时钟与通信同步（样本外） · 1张

[![UNIFERENCE F1：上方 World/Device/Network 的 Real Time 顺序，下方三个逻辑进程的 Simulation Time。](assets/arxiv-2026-uniference-F1-64b4feae4b422901.png)](papers/arxiv-2026-uniference.md)


## [KIS-S · arXiv v1 · 样本外补充](papers/arxiv-2025-kis-s.md)
模拟器与仿真平台 · 真实单节点 Kubernetes 推理仿真、GPU/CPU 逻辑分区与副本伸缩闭环（样本外） · 1张

[![KIS-S F1：A合成负载、B单节点 KISim、C Kubernetes 控制面与 D KIScaler 伸缩反馈。](assets/arxiv-2025-kis-s-F1-48470a10ad538960.png)](papers/arxiv-2025-kis-s.md)


## [RaS · arXiv v1 · 样本外补充](papers/arxiv-2023-ras-cache.md)
缓存、地址转换与DRAM系统 · 乱序处理器的需求取数与缓存填充解耦、安全地址历史缓冲（样本外） · 2张

[![RaS F2：乱序执行、ROB、L1D、L2、Safe History Buffer 与 NoFill 传播路径。](assets/arxiv-2023-ras-cache-F2-0a6c81e91c5f0e8c.png)](papers/arxiv-2023-ras-cache.md)


## [HI carbon · arXiv v1 · 样本外补充](papers/arxiv-2023-hi-carbon.md)
EDA工具与电路设计表示 · 异构芯粒封装与路由位置的隐含碳成本建模（样本外） · 2张

[![HI carbon F2：RDL Fan-out、局部 silicon bridge、2.5D interposer 与堆叠3D结构。](assets/arxiv-2023-hi-carbon-F2-7b0d959b8f4e85d6.png)](papers/arxiv-2023-hi-carbon.md)


## [Chiplet-Gym · arXiv v1 · 样本外补充](papers/arxiv-2024-chiplet-gym.md)
EDA工具与电路设计表示 · 面向芯粒AI加速器架构、封装和资源配置的联合设计空间优化（样本外） · 5张

[![Chiplet-Gym F4：四种AI芯粒与HBM布置，标出示例最远路径7、7、6、3 hops。](assets/arxiv-2024-chiplet-gym-F4-642707cba2ef3d58.png)](papers/arxiv-2024-chiplet-gym.md)


## [DCRA · arXiv v1 · 样本外补充](papers/arxiv-2023-dcra.md)
专用加速器与可重构/存内计算平台 · 面向不规则稀疏工作负载的可重构芯粒网络与存储配置（样本外） · 4张

[![DCRA F2：红色tile-NoC、蓝色die-NoC、边缘可重构端口，16 tile/维度与4 die/维度示例。](assets/arxiv-2023-dcra-F2-f33c633332063c69.png)](papers/arxiv-2023-dcra.md)

## [ObNoCs · arXiv v1 · 样本外补充](papers/arxiv-2023-obnocs.md)
互连、网络接口与数据通路 · NoC拓扑保护与可编程互连结构（样本外） · 5张

[![ObNoCs F1：五路由器树拓扑、红框标局部，右图展开可编程连接。](assets/arxiv-2023-obnocs-F1-4925e7fb9b2c9643.png)](papers/arxiv-2023-obnocs.md)

## [Modern GPU · MICRO 2025目录 · arXiv v1](papers/micro-2025-modern-gpu.md)
CPU/GPU处理器与执行构件 · 现代NVIDIA GPU核心及其Accel-sim微架构模型 · 2张

[![Modern GPU F3：一个展开sub-core、三个折叠sub-core、共享指令/数据存储及固定与可变延迟路径。](assets/micro-2025-modern-gpu-F3-e6a5144383da4169.png)](papers/micro-2025-modern-gpu.md)

## [BALBOA · OSDI 2026目录 · arXiv v1](papers/osdi2026-balboa.md)
互连、网络接口与数据通路 · 可扩展RoCE RDMA卸载引擎 · 2张

[![BALBOA F2：IP、UDP、InfiniBand层的RX/TX数据与控制流及共享QP状态表。](assets/osdi2026-balboa-F2-239f82d45b36388f.png)](papers/osdi2026-balboa.md)

## [Bodega · OSDI 2026目录 · arXiv v1](papers/osdi2026-bodega.md)
分布式协议与协调构件 · roster lease复制一致性协议 · 2张

[![Bodega F2：grantor/grantee两泳道，Guard、Renew、回复和安全到期条件。](assets/osdi2026-bodega-F2-f11be65544edc850.png)](papers/osdi2026-bodega.md)

## [VTC · OSDI 2026目录 · arXiv v2 PDF](papers/osdi2026-vtc.md)
编译器、语言与中间表示 · 虚拟张量DNN编译器 · 7张

[![VTC F6：MatMul、Split、Reshape、ScatterND计算图及张量候选指向边。](assets/osdi2026-vtc-F6-e02b2585e2c6d334.png)](papers/osdi2026-vtc.md)

## [Ramulator 2.0 · arXiv v1 · 样本外补充](papers/arxiv-2023-ramulator2.md)
模拟器与仿真平台 · 模块化周期级DRAM模拟器接口与组件调用（样本外） · 1张 · **CC BY-NC-SA 4.0（非商业／相同许可共享）**

[![Ramulator 2.0 F1：白框具体实现、灰框抽象接口，彩色箭头区分请求、命令及其他软件调用。](assets/arxiv-2023-ramulator2-F1-810cead58c27544e.png)](papers/arxiv-2023-ramulator2.md#f1)

## [gem5 20.0+ · arXiv v1 · 历史补充](papers/arxiv-2020-gem5-20.md)
模拟器与仿真平台 · 全系统／系统调用模拟边界、模块化模拟器、联合模拟（2020年历史补充） · 3张

[![gem5 20.0+ F3：三组软件硬件层级，右侧两组标出被模拟系统范围。](assets/arxiv-2020-gem5-20-F3-1b3cf7edee9d402d.png)](papers/arxiv-2020-gem5-20.md#f3)

## [Asterinas · ATC 2025目录 · arXiv v1](papers/atc2025-asterinas.md)
操作系统、内存分配与硬件管理层 · Asterinas Rust framekernel操作系统 · 5张非实验图

[![Asterinas F1：单体内核、微内核和framekernel三种组织，TCB与非TCB颜色、快慢路径。](assets/atc2025-asterinas-F1-12de5e6aa2fcd3dc.png)](papers/atc2025-asterinas.md)

## [SCALE-Sim v3 · arXiv v2 · 样本外补充](papers/arxiv-2025-scalesim-v3.md)
模拟器与仿真平台 · 脉动阵列多核映射、共享L2与多bank布局 · 4张

[![SCALE-Sim v3 F2：同样的四核网格分别沿Sr／Sc、Sr／T和T／Sc分区。](assets/arxiv-2025-scalesim-v3-F2-705c0ea43af3629b.png)](papers/arxiv-2025-scalesim-v3.md#f2)

## [SCALE-Sim TPU · arXiv v1 · 样本外补充](papers/arxiv-2026-scalesim-tpu.md)
模拟器与仿真平台 · TPU脉动阵列与逐元素操作延迟建模工具 · 1张

[![SCALE-Sim TPU F1：JAX或PyTorch转为StableHLO，解析后分流至逐元素学习模型及GEMM／卷积的SCALE-Sim与解析模型。](assets/arxiv-2026-scalesim-tpu-F1-40f95444faf031b9.png)](papers/arxiv-2026-scalesim-tpu.md#f1)

## [Processor Timing Validation · WCET 2023 · 样本外补充](papers/wcet-2023-processor-timing.md)
模拟器与仿真平台 · 形式处理器时序模型的自动模拟器生成与轨迹验证 · 1张

[![WCET 2023 F2：上部Verilog参考模拟产生事件与提交轨迹，模型模拟器回放事件并比较提交；下部由形式模型生成模拟器。](assets/wcet-2023-processor-timing-F2-dfe0f9ae958876c2.png)](papers/wcet-2023-processor-timing.md#f2)

## [Pydrofoil · ECOOP 2025 · 样本外补充](papers/ecoop-2025-pydrofoil.md)
模拟器与仿真平台 · Sail指令集模拟器的静态编译、运行时JIT与模拟内存状态 · 3张

[![Pydrofoil F1：Sail模型经frontend、JIB、backend、C程序与C编译器，形成运行在host的ISS；X binary从下方输入。](assets/ecoop-2025-pydrofoil-F1-b5cead3716936965.png)](papers/ecoop-2025-pydrofoil.md#f1)

## [Ossim · arXiv v1 · 样本外补充](papers/arxiv-2026-ossim.md)
模拟器与仿真平台 · 宿主OS协调原生VM、设备模型与网络模型的集群级仿真 · 4张

[![Ossim F1：左侧Live VM内的应用、系统软件、vCPU和VirtIO设备，右侧用户态建模组件与控制面，底部宿主内核IPC、调度、协调及内存管理。](assets/arxiv-2026-ossim-F1-e5d5bca13b4e8767.png)](papers/arxiv-2026-ossim.md#f1)

## [G-Power · DAC 2026 · 样本外补充](papers/dac-2026-gpower.md)
模拟器与仿真平台 · GPU体系结构事件驱动的功率建模与跨芯片模型迁移 · 2张

[![G-Power F3：上半部对一个目标query与三组key计算余弦相似度并筛选，下半部将保留的模型按相似度聚合。](assets/dac-2026-gpower-F3-db307aacb08cf1e1.png)](papers/dac-2026-gpower.md#f3)

## [Parallel GPU · arXiv v1 · 样本外补充](papers/arxiv-2025-parallel-gpu.md)
模拟器与仿真平台 · GPU模拟器目标硬件层次与宿主SM并行化 · 2张

[![F2多SM与互连、含两子分区的memory partition及VRAM；红色轮廓圈选SM。](assets/arxiv-2025-parallel-gpu-F2-746c6b7191b6fdd7.png)](papers/arxiv-2025-parallel-gpu.md#f2)

## [HyDRA · arXiv v1 · 样本外补充](papers/arxiv-2026-hydra.md)
缓存、地址转换与DRAM系统 · 异构SoC共享LLC、加速器重用预测与deadline约束旁路 · 5张

[![F1八个CPU核、加速器、共享LLC控制器和下一级内存；两条蓝色旁路。](assets/arxiv-2026-hydra-F1-c967554e3fa5778c.png)](papers/arxiv-2026-hydra.md#f1)

## [ServerlessLLM · arXiv v2 · 样本外补充](papers/arxiv-2024-serverlessllm.md)
机器学习训练与推理系统 · Serverless LLM推理的多层checkpoint加载、迁移与启动感知调度 · 5张

[![F1 controller中的request router与loading scheduler、GPU server内推理进程、存储及推理循环。](assets/arxiv-2024-serverlessllm-F1-debcc35bfc34818f.png)](papers/arxiv-2024-serverlessllm.md#f1)

## [Occamy Offload · arXiv v1 · 样本外补充](papers/arxiv-2025-occamy-offload.md)
专用加速器与可重构/存内计算平台 · Occamy RISC-V异构SoC内的主机offload、互连多播与完成同步 · 6张

[![F1 Distributor、Redistributor、CPU interface与处理元素PE的抽象连接。](assets/arxiv-2025-occamy-offload-F1-5b0f3acc48a676c5.png)](papers/arxiv-2025-occamy-offload.md#f1)

## [TeraPool · arXiv v1 · 样本外补充](papers/arxiv-2026-terapool.md)
CPU/GPU处理器与执行构件 · 1024核RISC-V共享L1存储集群、三级互连与高带宽主存接口 · 7张

[![F1(a)共享L1/core及本地NoC整体扩容；(b)增加多个集群并由global NoC连接。](assets/arxiv-2026-terapool-F1-47a0f13e8da366d4.png)](papers/arxiv-2026-terapool.md#f1)

## [ACALSim · arXiv v1 · 样本外补充](papers/arxiv-2026-acalsim.md)
模拟器与仿真平台 · 模块化并行离散事件仿真、线程调度与SST多GPU协同 · 5张

[![F1 SimTop内Thread/TaskManager、共享资源、SimBase模块、SimChannel与SimPort。](assets/arxiv-2026-acalsim-F1-07b4cb1843ce51a8.png)](papers/arxiv-2026-acalsim.md#f1)

## [VR-Pipe](papers/hpca-2025-vrpipe.md)
CPU/GPU处理器与执行构件 · VR-Pipe GPU固定功能图形流水线 · 6张

[![OpenGL 渲染流水线、可编程核与固定功能单元以及中间数据](assets/hpca-2025-vrpipe-F2-b08ee575a50c81ef.png)](papers/hpca-2025-vrpipe.md#f2)

## [XTask](papers/ipdps2025-xtask.md)
运行时与调度系统 · XTask/XGOMP OpenMP任务运行时 · 1张

[![四核上的 XQueue：每个消费者包含一个 Master 和三个 Auxiliary，四个生产者连接目标队列](assets/ipdps2025-xtask-F2-4c10871d11bfca8c.png)](papers/ipdps2025-xtask.md#f2)

## [CHIPSIM](papers/arxiv-2025-chipsim.md)
模拟器与仿真平台 · 多模型芯粒系统计算／通信／热联合模拟器 · 5张

[![非mesh芯粒系统抽象：芯粒、NoI、interposer、ReRAM、SRAM](assets/arxiv-2025-chipsim-F1-fdda80a12f17c4aa.png)](papers/arxiv-2025-chipsim.md#f1)

## [Memory Integration](papers/iiswc-2026-memory-integration.md)
模拟器与仿真平台 · ZSim与周期级内存模拟器的集成、三层观测与时钟/依赖一致性 · 5张

[![内存模拟器、内存接口、CPU模拟器及三种延迟观测起点](assets/iiswc-2026-memory-integration-F1-c88d24b6c62d3a04.png)](papers/iiswc-2026-memory-integration.md#f1)

## [MQNS](papers/arxiv-2025-mqns.md)
模拟器与仿真平台 · 量子中继网络离散事件模拟、时间调度与软件模块 · 2张

[![四节点纠缠生成与交换时序，图面左Asynchronous、右Synchronous](assets/arxiv-2025-mqns-F1-706d3cd5ed03610d.png)](papers/arxiv-2025-mqns.md#f1)

## [TokenSimV3](papers/arxiv-2026-tokensim-v3.md)
模拟器与仿真平台 · 多节点Agentic LLM推理服务、分层KV Cache与硬件软件联合仿真 · 3张

[![多轮Agent依赖图、异构注意力缓存组和L1 GPU HBM、L2 host DRAM、L3共享存储层次](assets/arxiv-2026-tokensim-v3-F1-d4246fdd31d22dd7.png)](papers/arxiv-2026-tokensim-v3.md#f1)

## [MASS](papers/arxiv-2025-mass-ladder.md)
互连、网络接口与数据通路 · 神经形态加速器动态分段梯形总线、脉冲通信映射与调度 · 3张

[![MASS设计流程，Cluster Mapping、Scheduler、Path Routing连接仿真器内三个配置模块与Performance Metrics](assets/arxiv-2025-mass-ladder-F3-19bfaa7f681f736a.png)](papers/arxiv-2025-mass-ladder.md#f3)

## [gem5-CIMD](papers/arxiv-2026-gem5-cimd.md)
模拟器与仿真平台 · 基于 gem5 的 DRAM 子阵列内计算、ISA 至控制器的请求与地址映射 · 1张

[![gem5-CIMD 从输入应用、标准库及 x86 扩展到 CPU 缓存、控制器和 DRAM 子阵列，另画 CIM allocator 及多级页表](assets/arxiv-2026-gem5-cimd-F2-9b56987007bb3001.png)](papers/arxiv-2026-gem5-cimd.md#f2)

## [Naviq](papers/arxiv-2026-naviq.md)
模拟器与仿真平台 · 面向 Versal FPGA SoC 的混合 C++／RTL 周期级 NoC、内存及加速器全系统模拟 · 3张

[![用户JSON/Vivado配置、测试控制器、C++ NoC模型及gem5内存、C++或Verilator节点](assets/arxiv-2026-naviq-F2-7941799e4bac3680.png)](papers/arxiv-2026-naviq.md#f2)

## [FoldSim](papers/arxiv-2026-foldsim.md)
模拟器与仿真平台 · RTL目标硬件层次折叠、宿主FPGA共享逻辑、静态调度与状态虚拟化 · 5张

[![FireSim空间复制、FireAxe分区、FoldSim层次折叠的概念框和面积/时序下界](assets/arxiv-2026-foldsim-F3-1b47d8d2544b5421.png)](papers/arxiv-2026-foldsim.md#f3)

## [GPU-Locality](papers/arxiv-2026-gpu-locality.md)
模拟器与仿真平台 · 多芯粒GPU GEMM 局部性功能仿真 · 2张

[![四个 GPU 芯粒、各自 HBM 和共享硅中介层，红箭头对比本地与远程访问](assets/arxiv-2026-gpu-locality-F1-bbf8dd47590b00e6.png)](papers/arxiv-2026-gpu-locality.md#f1)

## [DRAM-Cache](papers/arxiv-2023-dram-cache.md)
模拟器与仿真平台 · gem5 全系统 DRAM cache 与远端内存模型 · 3张

[![DRAM cache manager 中ORB、CRB、WB Buffer、状态机与近远内存控制器](assets/arxiv-2023-dram-cache-F1-b7861b0c0acda9c1.png)](papers/arxiv-2023-dram-cache.md#f1)

## [VC-HBM](papers/arxiv-2026-verti-channel-hbm.md)
缓存、地址转换与DRAM系统 · 3D memory-on-processor 的垂直 HBM channel 与热/数据路径局部性 · 1张

[![16通道HBM三维叠层，虚线突出CH3/CU3并放大两个pseudo-channel内四个bank domain与MUX](assets/arxiv-2026-verti-channel-hbm-F1-4e3d485fdf7f4f6a.png)](papers/arxiv-2026-verti-channel-hbm.md#f1)

## [Duet](papers/arxiv-2026-duet.md)
专用加速器与可重构/存内计算平台 · LLM decoding FC/KV内块流水线与可分裂systolic array · 5张

[![左图small PE/high BW与large PE array/low BW两设备，右图单PE阵列与共享内存的FC/KV分配](assets/arxiv-2026-duet-F3-b914b4e677ad0e31.png)](papers/arxiv-2026-duet.md#f3)

## [Rill](papers/arxiv-2026-rill.md)
操作系统、内存分配与硬件管理层 · Agent microVM 的Linux主机/guest内存回收、压缩与SSD按页恢复 · 1张

[![三列控制信号、host memory/ZRAM/SSD、page fault路径，红色p追踪单4 KiB页](assets/arxiv-2026-rill-F2-45c20ba62724acf4.png)](papers/arxiv-2026-rill.md#f2)

## [NexKV](papers/arxiv-2026-nexkv.md)
机器学习训练与推理系统 · SmartNIC 管理的远端 KV 上下文存储与选择性取回 · 5张

[![计算节点与 SmartNIC 管理 JBOF 的连接图](assets/arxiv-2026-nexkv-F1-88432aab0c4ed9aa.png)](papers/arxiv-2026-nexkv.md#f1)

## [FedSim](papers/arxiv-2026-fedsim.md)
模拟器与仿真平台 · 地理分布式联邦学习的离散事件仿真与协议对比 · 2张

[![实验配置、协议层、Ray工作池、评价围绕离散事件调度器](assets/arxiv-2026-fedsim-F1-6a35dd4a0d8adcb7.png)](papers/arxiv-2026-fedsim.md#f1)

## [QTSS](papers/arxiv-2026-qtss.md)
运行时与调度系统 · 量子处理器的设备本地时分共享、门调度与区域映射 · 3张

[![用户、编译服务器、设备本地运行时、FPGA控制器及云端备用路径](assets/arxiv-2026-qtss-F1-74a2b56feaf599b2.png)](papers/arxiv-2026-qtss.md#f1)

## [TensorBridge](papers/arxiv-2026-tensorbridge.md)
矩阵与张量计算内核 · Hopper GPU 上原生 NVFP4 权重到 FP8 Tensor Core 的寄存器桥接与矩阵内核 · 7张

[![GEMM tile到CTA、SM和载入、反量化、MMA三级](assets/arxiv-2026-tensorbridge-F3-19d187e5149da468.png)](papers/arxiv-2026-tensorbridge.md#f3)

## [AgentFS](papers/arxiv-2026-agentfs.md)
文件、存储与缓存软件 · 基于KVM MicroVM的宿主用户态版本化文件系统 · 4张

[![RL rollout与迭代编码两种有状态沙箱生命周期](assets/arxiv-2026-agentfs-F1-b04430f38ed611cf.png)](papers/arxiv-2026-agentfs.md#f1)

## [CoverPipe](papers/arxiv-2026-coverpipe.md)
机器学习训练与推理系统 · 低带宽下的流水并行训练与跨stage残差通信 · 2张

[![1F1B四stage分别有计算、发送、接收泳道，显示残差重叠转发](assets/arxiv-2026-coverpipe-F1-a74844a96419632d.png)](papers/arxiv-2026-coverpipe.md#f1)

## [SBox](papers/arxiv-2026-sbox.md)
内存保护与资源隔离构件 · 用户态沙箱系统调用拦截与可信认证边界 · 1张

[![CPU、用户进程、内核和可信监控组件及快慢两条系统调用路线](assets/arxiv-2026-sbox-F1-e3d76197784aad98.png)](papers/arxiv-2026-sbox.md#f1)

## [AMISim](papers/arxiv-2026-amisim.md)
模拟器与仿真平台 · 模拟矩阵求逆电路与跨层建模框架 · 5张

[![正值全局反馈 INV 与 kj-shift 扩展实值求逆电路](assets/arxiv-2026-amisim-F1-d7c3c78d108c18d0.png)](papers/arxiv-2026-amisim.md#f1)

## [Decompresso](papers/arxiv-2026-decompresso.md)
专用加速器与可重构/存内计算平台 · 面向规则分块程序的片上数据压缩、编码解码及编译协同 · 6张

[![DRAM、核间网络、路由器、本地 L1 SRAM 与矩阵单元上的三种解压位置](assets/arxiv-2026-decompresso-F1-2a5885934fa41807.png)](papers/arxiv-2026-decompresso.md#f1)

## [Page-Parcels](papers/arxiv-2026-page-parcels.md)
缓存、地址转换与DRAM系统 · 无损LLM权重与KV压缩的物理内存组织 · 5张

[![浮点数字段重编码、chunk parcel格式、53行page parcel以及64位chunk vector](assets/arxiv-2026-page-parcels-F2-4ae9c3ca84df195d.png)](papers/arxiv-2026-page-parcels.md#f2)

## [HyperRPCBench](papers/arxiv-2026-rpc-accel-sched.md)
运行时与调度系统 · RPC组件专用加速器调度、代表负载和运行时建模 · 8张

[![gRPC client stub、serialization、可选compression/encryption、网络和逆向恢复](assets/arxiv-2026-rpc-accel-sched-F1-f5c66bcb2562c618.png)](papers/arxiv-2026-rpc-accel-sched.md#f1)

## [ArchEval](papers/arxiv-2026-archeval.md)
程序与网络分析、测试、追踪工具 · 体系结构设计任务的评估基准、约束验证和工具查询测量 · 1张

[![多位任务作者提供五种元素、coding agents、checks、GitHub PR、maintainer复核与基准集合](assets/arxiv-2026-archeval-F4-a6b6218cdbd8879c.png)](papers/arxiv-2026-archeval.md#f4)

## [MOCHA](papers/arxiv-2026-mocha.md)
专用加速器与可重构/存内计算平台 · 混合键合3D DRAM-on-logic加速器、封装制造与生命周期碳模型 · 3张

[![并列单片DRAM-on-logic、3D芯粒及带硅中介层的3.5D CoWoS封装透视图](assets/arxiv-2026-mocha-F1-49212dcabd56bb34.png)](papers/arxiv-2026-mocha.md#f1)

## [BulkCommit](papers/arxiv-2026-bulkcommit.md)
互连、网络接口与数据通路 · 信贷流控与窗口提交接口、四指针循环SRAM和tile缓冲容量 · 7张

[![Sender credit counter/TX gate、前向retimer、接收FIFO、返回retimer的闭环路径](assets/arxiv-2026-bulkcommit-F1-1a716bfe3db7a1a6.png)](papers/arxiv-2026-bulkcommit.md#f1)

## [Unison](papers/arxiv-2026-unison.md)
机器学习训练与推理系统 · CXL共享内存池上的强化学习训练offload、权重同步、条带映射与稀疏更新 · 6张

[![上veRL的reload/gather/broadcast，下Unison共同池存储权重、梯度和优化器state，rollout读新权重](assets/arxiv-2026-unison-F1-89b6071081562ece.png)](papers/arxiv-2026-unison.md#f1)

## [LUTRAM](papers/arxiv-2026-lutram.md)
专用加速器与可重构/存内计算平台 · FPGA脉动阵列的矩阵分块、LUTRAM移位寄存器供给与HLS资源配置 · 4张

[![4×4 A/B矩阵与两种A行tile、B列tile的示例配对](assets/arxiv-2026-lutram-F1-3798523763f46c19.png)](papers/arxiv-2026-lutram.md#f1)

## [BlackwellStudy](papers/arxiv-2026-blackwell-study.md)
CPU/GPU处理器与执行构件 · Blackwell GPU tensor memory、GEMM epilogue、缓存复用与多GPU互连的分层微基准评估 · 2张

[![TMEM accumulator经tcgen05.ld加载至registers conversion，直写或经SMEM/TMA写global](assets/arxiv-2026-blackwell-study-F1-7e56994aba0d3faa.png)](papers/arxiv-2026-blackwell-study.md#f1)

## [LLMCodec](papers/arxiv-2026-llm-codec.md)
专用加速器与可重构/存内计算平台 · GPU/TPU HBM路径内的KV-cache量化IP、Hadamard与分离码本、面积与误差权衡 · 2张

[![H100共享L2之后与TPU HBM-facing DMA扩展并列，编码/解码和non-KV bypass路径](assets/arxiv-2026-llm-codec-F4-5880626a410f8904.png)](papers/arxiv-2026-llm-codec.md#f4)

## [BRACE](papers/arxiv-2026-brace.md)
机器学习训练与推理系统 · 多Agent推理服务中发送端预测、接收端选择性KV重算与通信成本 · 1张

[![发送端消息/特征、token scorer、distortion predictor、plan selector、KV/TEXT路径以及接收端selective prefill；下为离线profiling](assets/arxiv-2026-brace-F3-36584e7f22806306.png)](papers/arxiv-2026-brace.md#f3)

## [ReFlex](papers/arxiv-2026-reflex.md)
分布式协议与协调构件 · Rust分布式系统优化实现、ghost log与规约精化验证 · 4张

[![Spec S0→S4与Impl C0→C6两行，虚线上映射](assets/arxiv-2026-reflex-F2-151f04c6e629e416.png)](papers/arxiv-2026-reflex.md#f2)

## [AMXXMX](papers/arxiv-2026-amx-xmx.md)
CPU/GPU处理器与执行构件 · Intel Xeon AMX与XMX矩阵乘加数值路径、舍入与位精确模型 · 1张

[![TDPBF16PS单输出元素k32，偶数X奇数Y从0起步，x+y及加c分开，d反馈到下一指令](assets/arxiv-2026-amx-xmx-F1-05796553d21f06c4.png)](papers/arxiv-2026-amx-xmx.md#f1)

## [NDGuard](papers/arxiv-2026-ndguard.md)
机器学习训练与推理系统 · 边缘NPU推理非确定性、HVX/HMX读写交接及应用决策隔离 · 1张

[![传感器事实经检索、belief、模型重排、gate、bounded merge得到发布决策，设备状态另由事实直达](assets/arxiv-2026-ndguard-F14-fa8f1ed97aba99ff.png)](papers/arxiv-2026-ndguard.md#f14)

## [StimForge](papers/arxiv-2026-stimforge.md)
RTL验证、生成与修复工具 · RTL覆盖闭合、模拟器反馈、训练阶段分支采样与共享轨迹信用分配 · 1张

[![三栏policy/coverage grader循环、停滞节点分支树、leaf reward归一及训练反馈，底部明确推理无树](assets/arxiv-2026-stimforge-F1-058a8f436140e7d9.png)](papers/arxiv-2026-stimforge.md#f1)

## [HeterogeneityDSE](papers/arxiv-2026-heterogeneity.md)
模拟器与仿真平台 · AI/HPC异构系统等功率设计空间搜索与约束感知解析评估器 · 1张

[![左搜索基线或LLM团队，中validator及解析器，右得分与方法学，拒绝和合法反馈路径](assets/arxiv-2026-heterogeneity-F1-b8c04f31064eb8ff.png)](papers/arxiv-2026-heterogeneity.md#f1)

## [GraceMN5](papers/arxiv-2026-grace-mn5.md)
CPU/GPU处理器与执行构件 · MareNostrum 5 Grace与Sapphire Rapids节点的实机性能、能耗与并行效率 · 1张

[![全局效率分成并行效率及计算可扩展性，后者及通信子指标灰色表示未使用](assets/arxiv-2026-grace-mn5-F1-b40328795298a2a7.png)](papers/arxiv-2026-grace-mn5.md#f1)

## [DeRTL](papers/arxiv-2026-dertl.md)
RTL验证、生成与修复工具 · RTL生成流程的结构、协议、功能契约与IR反馈验证修复 · 3张

[![左三契约，中RTL coder与SMT测试流，右候选RTL/IR trace对照及回放修复](assets/arxiv-2026-dertl-F1-3b0ac44642c75b3c.png)](papers/arxiv-2026-dertl.md#f1)

## [PragmasTensix](papers/arxiv-2026-tensix-pragmas.md)
编译器、语言与中间表示 · Tenstorrent Blackhole目标芯片、Tensix计算引擎和HPC编译器抽象 · 2张

[![p150网格、上下DRAM banks与PCIe入口，单Tensix放大到5个baby RISC-V、计算引擎及SRAM](assets/arxiv-2026-tensix-pragmas-F1-3211ac67120a4acc.png)](papers/arxiv-2026-tensix-pragmas.md#f1)

## [EPYCPower](papers/arxiv-2026-epyc-power.md)
CPU/GPU处理器与执行构件 · Zen4/Zen5 EPYC的CCX/CCD共享缓存及OpenFOAM节点数与MPI绑定性能预测 · 1张

[![Genoa/Genoa-X/Turin各8core CCX，Turin-c 16core，Genoa-X加64MB 3D L3](assets/arxiv-2026-epyc-power-F1-3ae33bc19d3f0439.png)](papers/arxiv-2026-epyc-power.md#f1)

## [Gyres](papers/arxiv-2026-gyres.md)
文件、存储与缓存软件 · VeroFS文件系统模块层级、生成验证流程和逐步演化开销 · 1张

[![memory/disk到block、WAL、page、file/dir、fs_ops模块及L1至L5抽象对齐](assets/arxiv-2026-gyres-F4-40d7ade39ccc9668.png)](papers/arxiv-2026-gyres.md#f4)

## [SnapWeave](papers/arxiv-2026-snapweave.md)
文件、存储与缓存软件 · 虚拟机快照谱系、Linux页缓存共享、缺页路由及内存回收 · 4张

[![同一磁盘extent上两不同inode的重复page cache与canonical source共享](assets/arxiv-2026-snapweave-F1-0bb22cc585ef3b16.png)](papers/arxiv-2026-snapweave.md#f1)

## [HeteroDiLoCo](papers/arxiv-2026-heterogeneous-diloco.md)
机器学习训练与推理系统 · 异构规模GPU集群的DiLoCo局部FSDP、leader同步及模型收敛 · 3张

[![两层local optimizer组、500 steps后外层交换，右侧同步流程框](assets/arxiv-2026-heterogeneous-diloco-F1-34d559e009fe6a36.png)](papers/arxiv-2026-heterogeneous-diloco.md#f1)

## [MoESuika](papers/arxiv-2026-moe-suika.md)
机器学习训练与推理系统 · MoE专家CPU/GPU卸载、量化draft条件压缩、KV增量镜像 · 2张

[![draft model预测、prefetch/slot管理、CPU sidecar bank、GPU cache/QS/恢复scratch与target](assets/arxiv-2026-moe-suika-F5-a5a6bd31d9d10e3b.png)](papers/arxiv-2026-moe-suika.md#f5)

## [PerfGuard](papers/arxiv-2026-perfguard.md)
操作系统、内存分配与硬件管理层 · Linux内核策略的运行时监测、归因、修复和eBPF采样 · 2张

[![kernel内其他策略、target policy及环境，PerfGuard property评估与repair反馈](assets/arxiv-2026-perfguard-F5-1f914e5e91fa222a.png)](papers/arxiv-2026-perfguard.md#f5)

## [SelfSamplingGVR](papers/arxiv-2026-self-sampling-gvr.md)
CPU/GPU处理器与执行构件 · 长上下文稀疏注意力GPU Top-K选择、内存sector与CTA执行计划 · 6张

[![非增阶梯C(t)、真实边界τ、T可行区、K/E/D(T)分解](assets/arxiv-2026-self-sampling-gvr-F1-172f261d4cbfa901.png)](papers/arxiv-2026-self-sampling-gvr.md#f1)

## [MIA](papers/arxiv-2026-mia-advisor.md)
机器学习训练与推理系统 · Agentic LLM分层KV缓存、工具返回时间预测与offload/prefetch调度 · 4张

[![HBM/RAM A/B/C三快照，offload/prefetch及时、过早、过晚六时间线](assets/arxiv-2026-mia-advisor-F1-a37b54aec62cf331.png)](papers/arxiv-2026-mia-advisor.md#f1)

## [RampMeter](papers/arxiv-2026-rampmeter.md)
机器学习训练与推理系统 · Agentic LLM服务KV容量、前缀复用与亚稳态崩溃防护 · 3张

[![左A/B/C占据GPU KV、D等待；右A offload至host且返回reuse](assets/arxiv-2026-rampmeter-F2-f6051aab8e8e1a55.png)](papers/arxiv-2026-rampmeter.md#f2)

## [FPGATangent](papers/arxiv-2026-fpga-tangent.md)
专用加速器与可重构/存内计算平台 · FPGA单精度数学函数：有限精度、定点切片与DSP数据通路 · 3张

[![数轴长刻度为浮点数，短刻度为中点，FR和CR箭头，ULP及even标记](assets/arxiv-2026-fpga-tangent-F1-2d099cb4e43deb29.png)](papers/arxiv-2026-fpga-tangent.md#f1)

## [ShortPrompts](papers/arxiv-2026-short-prompts.md)
机器学习训练与推理系统 · Agentic LLM服务前缀缓存、请求释放策略及亚稳态失效 · 2张

[![暖态、180s burst、原负载冷态、降载恢复；灰运行、绿idle cache、红burst、白空闲](assets/arxiv-2026-short-prompts-F1-cede98514030f3b4.png)](papers/arxiv-2026-short-prompts.md#f1)

## [RushHour](papers/arxiv-2026-rushhour.md)
运行时与调度系统 · HPC工作流运行时、pilot job内恢复与修复正确性验证 · 2张

[![login node上的workflow、router/WMS/records/policy/context/correctness checker/repairer，compute nodes的workers与environment reader，LLM外部服务](assets/arxiv-2026-rushhour-F1-da4eaffec7c116cf.png)](papers/arxiv-2026-rushhour.md#f1)

## [LPFid](papers/arxiv-2026-lpfid.md)
操作系统、内存分配与硬件管理层 · Linux livepatch二进制模块、参考编译与修复一致性检查 · 3张

[![运行内核与已加载模块双栏，wrapper/clone及replacement表，红未使用/绿重定向](assets/arxiv-2026-lpfid-F1-f47d373ca306690b.png)](papers/arxiv-2026-lpfid.md#f1)

## [ROOTRTL](papers/arxiv-2026-root-rtl.md)
RTL验证、生成与修复工具 · RTL等价重写、综合指导的轨迹提取与学习 · 1张

[![三阶段e-class虚线、蓝新增term、红修改class，乘法及shift等价示例](assets/arxiv-2026-root-rtl-F1-abb295b2cfdd5484.png)](papers/arxiv-2026-root-rtl.md#f1)

## [SFFS](papers/arxiv-2026-sffs.md)
矩阵与张量计算内核 · FP8 softmax、稀疏attention算术与矩阵块跳过 · 1张

[![FP8 QK scores、max/shift、compare before rounding、EXP bypass、P8 row sum及bitmap block sparse、rescale accumulate](assets/arxiv-2026-sffs-F1-c6ed0389fd335800.png)](papers/arxiv-2026-sffs.md#f1)

## [HiVaGRPO](papers/arxiv-2026-hiva-grpo.md)
RTL验证、生成与修复工具 · Verilog生成训练、仿真奖励与难度校准 · 1张

[![1360问题、8rollout分类、hint/variant校准；在线B8 G8原组保留，K≤2 extra groups，GRPO丢弃无spread组](assets/arxiv-2026-hiva-grpo-F1-aa574a02c4392d1e.png)](papers/arxiv-2026-hiva-grpo.md#f1)

## [SubCubicLLM](papers/arxiv-2026-subcubic-llm.md)
矩阵与张量计算内核 · LLM sub-cubic矩阵乘、精度融合、GPU通信与调度 · 4张

[![B,S request、CPU RAM weights In-Sum、PCIe、GPU HBM weights/KVCache/In-Sums及cubic cutoff](assets/arxiv-2026-subcubic-llm-F1-ee22e8c3fcf4f1b4.png)](papers/arxiv-2026-subcubic-llm.md#f1)

## [MACS](papers/arxiv-2026-macs-ssd.md)
文件、存储与缓存软件 · 可编程计算存储SSD、多site I/O数据流与内带宽 · 3张

[![host/device/flash 双图、f1/f2/f3位置、原始与处理数据、虚线控制流](assets/arxiv-2026-macs-ssd-F1-e759659cfbf645fc.png)](papers/arxiv-2026-macs-ssd.md#f1)

## [Sisyphus](papers/arxiv-2026-sisyphus.md)
程序与网络分析、测试、追踪工具 · Agentic coding CPU微架构剖析、运行轨迹回放与验证 · 1张

[![蓝live run、橙replay、Trajectory Recorder、Model Gateway、CPU harness/tool domain、Replay Engine/Profiler](assets/arxiv-2026-sisyphus-F2-12d788054d021c5e.png)](papers/arxiv-2026-sisyphus.md#f2)

## [TopKVector](papers/arxiv-2026-topk-vector.md)
矩阵与张量计算内核 · 向量处理器近似 top-k 多级筛选、寄存器融合与参数化硬件成本模型 · 3张

[![三列相同12项输入，桶内K′筛选、最终exact K，末尾三种成本维度](assets/arxiv-2026-topk-vector-F3-1381f79f294a9cdb.png)](papers/arxiv-2026-topk-vector.md#f3)

## [LoopXPU](papers/arxiv-2026-loop-xpu.md)
机器学习训练与推理系统 · 手机异构 CPU/NPU/GPU 上的循环语言模型跨循环自投机解码与 KV 管理 · 7张

[![三段挑战：错误候选、NPU变批成本、重复前缀和workspace、GPU/NPU共享LPDDR](assets/arxiv-2026-loop-xpu-F1-c3a82bf1249420aa.png)](papers/arxiv-2026-loop-xpu.md#f1)

## [EdgeLoopSpec](papers/arxiv-2026-edge-loop-spec.md)
机器学习训练与推理系统 · 边缘 GPU 循环Transformer投机流水线与跨循环共享KV、显存流量及能耗 · 3张

[![上24层堆栈复用4LI；下LoopSpec和DtV八步相同一错draft示例、访问数/accepted tokens](assets/arxiv-2026-edge-loop-spec-F2-a7d04c7aaf1fe66d.png)](papers/arxiv-2026-edge-loop-spec.md#f2)

## [ScorePlace](papers/arxiv-2026-scoreplace.md)
EDA工具与电路设计表示 · 物理反馈驱动的芯片宏单元布局生成、预算内布线评估与冻结模型跨电路细化 · 1张

[![上self-generated candidates、budget acquisition、post-GRT eval、Pareto archive、score learning；下held-out circuit、frozen diffusion、合法化和选择](assets/arxiv-2026-scoreplace-F1-db02aba2d5882db9.png)](papers/arxiv-2026-scoreplace.md#f1)

## [Lightspeed](papers/arxiv-2026-lightspeed.md)
程序与网络分析、测试、追踪工具 · CUDA kernel 搜索优化器、配对测量验收和代码域合并 · 3张

[![round0 seed lines、每轮LLM控制、focus workload、lane、stitch与record；底部配对验收和隔离](assets/arxiv-2026-lightspeed-F1-900afb28f81574ad.png)](papers/arxiv-2026-lightspeed.md#f1)

## [SHINE](papers/arxiv-2026-shine.md)
运行时与调度系统 · RF能量采集、间歇供电下传感流与HDC推理运行时 · 1张

[![正常选择、输入采集、块级HDC搜索、发布或临时推理；低能量、检查点、待机、断电和唤醒的不同颜色路径](assets/arxiv-2026-shine-F2-146d5d615dda03c9.png)](papers/arxiv-2026-shine.md#f2)

## [ENDURE](papers/arxiv-2026-endure.md)
程序与网络分析、测试、追踪工具 · PE阵列间歇硬件故障的软件注入模型、训练异常检测 · 3张

[![PE坐标、B各元素、Input SRAM送A、累加方向向下、C写回Accumulator SRAM](assets/arxiv-2026-endure-F1-bc6fa748a6480268.png)](papers/arxiv-2026-endure.md#f1)

## [CoordFlow](papers/arxiv-2026-coordflow.md)
互连、网络接口与数据通路 · 多GPU PCIe拓扑、端口互斥及LLM推理通信调度 · 7张

[![PIX单级共享switch、PXB多switch、NODE不同host bridge；橙/蓝分流](assets/arxiv-2026-coordflow-F1-662c6e3ae436ecb2.png)](papers/arxiv-2026-coordflow.md#f1)

## [StarInfer](papers/arxiv-2026-starinfer.md)
机器学习训练与推理系统 · 机架内GPU内存池化、跨副本KV和权重共享通信 · 4张

[![a两副本各自完整weights与KV、b卸载到共享host/SSD、c跨GPU共享KV和部分weights及chunk调度](assets/arxiv-2026-starinfer-F1-60af30569a900c74.png)](papers/arxiv-2026-starinfer.md#f1)

## [Sandglass](papers/arxiv-2026-sandglass.md)
运行时与调度系统 · GPU共享资源窗口、跨内核可复用策略和进程级执行协议 · 2张

[![SM数量-时间示意，132/16 SMs、触发100us、响应50us内](assets/arxiv-2026-sandglass-F3-02286a1a71da93ff.png)](papers/arxiv-2026-sandglass.md#f3)

## [OPSStencil](papers/arxiv-2026-ops-stencil.md)
运行时与调度系统 · 结构化网格stencil的GPU block形状选择、MPI域划分与运行时通信 · 2张

[![Fortran/C/C++、共同Loop表示、三类代码生成模板、conventional compiler、二进制、MPI decomposition、OPS runtime selector三模式](assets/arxiv-2026-ops-stencil-F1-5a646573b1a27e7f.png)](papers/arxiv-2026-ops-stencil.md#f1)

## [HEPscore](papers/arxiv-2026-hepscore-energy.md)
程序与网络分析、测试、追踪工具 · HEPscore软件能量测量、整机参考计量边界与跨接口适配 · 3张

[![Load、供电线、电流电压ADC、能量计算模块、UART隔离、Arduino与USB回传](assets/arxiv-2026-hepscore-energy-F1-daa1222c84e15281.png)](papers/arxiv-2026-hepscore-energy.md#f1)

## [MobiDraft](papers/arxiv-2026-mobidraft.md)
机器学习训练与推理系统 · 手机SoC扩散Transformer投机去噪与GPU/NPU协同执行 · 6张

[![Kryo CPU、Adreno GPU、Hexagon NPU、Scalar/HVX/HMX、VTCM、NoC、DRAM controller、共享graph buffers](assets/arxiv-2026-mobidraft-F5-744a98b3cf42fc15.png)](papers/arxiv-2026-mobidraft.md#f5)

## [CoPack](papers/arxiv-2026-copack-agents.md)
机器学习训练与推理系统 · Linux沙箱与LLM推理共置的内存回收、KV调度及NVMe共享 · 1张

[![agent沙箱、PhaseMapSHM共享状态、vLLM KV offload/scheduler与共享NVMe门控](assets/arxiv-2026-copack-agents-F1-3a3b06f42407bea8.png)](papers/arxiv-2026-copack-agents.md#f1)

## [PallasBench](papers/arxiv-2026-pallasbench.md)
矩阵与张量计算内核 · TPU TensorCore/SparseCore生产级Pallas内核与Agent优化评测 · 3张

[![JAXBench与PallasBench各自输入、Agent、Harness、基线转换、聚合方式](assets/arxiv-2026-pallasbench-F1-61d82aedc2331ee9.png)](papers/arxiv-2026-pallasbench.md#f1)

## [LMSysDojo](papers/arxiv-2026-lmsysdojo.md)
机器学习训练与推理系统 · 分析型代理训练集群角色与推理引擎前缀缓存机制 · 2张

[![driver与node agent/pool holder、policy服务器、trainer、measure pool、CPU worker seats，蓝虚框借入节点](assets/arxiv-2026-lmsysdojo-F19-5864994bc15c67a6.png)](papers/arxiv-2026-lmsysdojo.md#f19)

## [PortBench](papers/arxiv-2026-portbench.md)
程序与网络分析、测试、追踪工具 · CPU至GPU代码迁移正确性与效率评测工具 · 1张

[![CPU sandbox公开任务与agent，main.cu边界，H100 verifier隐藏任务、compile、hidden checks、paired timing及三类结果](assets/arxiv-2026-portbench-F1-82348ae4c091c64e.png)](papers/arxiv-2026-portbench.md#f1)

## [CubeSat-DPU](papers/arxiv-2026-cubesat-dpu.md)
专用加速器与可重构/存内计算平台 · 民用地球观测嵌入式FPGA双DPU与APU分工 · 2张

[![图中不同颜色表示DPU/APU，实线与虚线标明已在模块测量或尚未联合运行](assets/arxiv-2026-cubesat-dpu-F2-5d6af3d28f38d7a5.png)](papers/arxiv-2026-cubesat-dpu.md#f2)

## [OpenMP-Offload](papers/arxiv-2026-openmp-offloading.md)
运行时与调度系统 · 节点内多GPU OpenMP Offloading通信与任务调度 · 7张

[![3D域四GPU层、interior/halo/ghost plane及固定k平面展平](assets/arxiv-2026-openmp-offloading-F1-770d8bb8d36c083c.png)](papers/arxiv-2026-openmp-offloading.md#f1)

## [SpiNNaker2](papers/arxiv-2026-spinnaker2-chip.md)
专用加速器与可重构/存内计算平台 · 神经形态152 PE芯片、四核Quad、事件互连及数值/矩阵加速 · 7张

[![多个SpiNNaker2芯片、片间event link、中心event router、绿色示例路线](assets/arxiv-2026-spinnaker2-chip-F1-a689b3712c5c8468.png)](papers/arxiv-2026-spinnaker2-chip.md#f1)

## [TDiff](papers/arxiv-2026-unseen-delta.md)
程序与网络分析、测试、追踪工具 · 跨编译器性能差异的微架构计数器层级、事件采样与二进制性能验证 · 3张

[![两种编译器生成小循环及红色依赖标注，对应的绿执行灰停顿时序，循环迭代间隔](assets/arxiv-2026-unseen-delta-F1-4ff15f770a3e05d7.png)](papers/arxiv-2026-unseen-delta.md#f1)

## [gem5-RISC-V-H](papers/carrv-2024-gem5-riscv-h.md)
模拟器与仿真平台 · RISC-V H 扩展的 ISA 地址转换抽象、gem5 中断处理及虚拟化评估 · 3张

[![Hypervisor (H) 与 Registers、VM Load/Store Instructions、Memory Management Fence Instructions 的三个分支](assets/carrv-2024-gem5-riscv-h-F1-e502ba9d3de398f2.png)](papers/carrv-2024-gem5-riscv-h.md#f1)

## [Concorde](papers/arxiv-2025-concorde.md)
模拟器与仿真平台 · CPU微架构性能预测的资源级解析特征、离线预计算和轻量ML · 2张

[![程序x、架构参数p、各资源分析模型A、性能分布特征z′ 与轻量ML输出CPI](assets/arxiv-2025-concorde-F2-782fa4a015b1b50a.png)](papers/arxiv-2025-concorde.md#f2)

## [GPGPU-Parallel](papers/parma-ditam-2026-gpgpu-parallel.md)
模拟器与仿真平台 · GPGPU目标抽象硬件层次与按SIMT cluster并行的宿主仿真 · 1张

[![两组GPC内含SM-to-SM网络及多个SIMT core clusters，向下连接共享互连与内存分区](assets/parma-ditam-2026-gpgpu-parallel-F1-61c4575f092749e8.png)](papers/parma-ditam-2026-gpgpu-parallel.md#f1)

## [Vector-CGRA](papers/parma-ditam-2026-vectorized-cgra.md)
专用加速器与可重构/存内计算平台 · 异构向量CGRA上的LLM映射、向量计算及性能建模 · 1张

[![按N分组的权重矩阵W与激活x，跨循环逐元素乘累加到Row Buffer，输出行向量再归约](assets/parma-ditam-2026-vectorized-cgra-F3-3ec431bd10e336fe.png)](papers/parma-ditam-2026-vectorized-cgra.md#f3)

## [WCET-HLS](papers/ecrts-2026-wcet-hls.md)
模拟器与仿真平台 · HLS生成处理器的推测流水线、时序抽象及静态WCET分析 · 4张

[![C代码、对应Gated-SSA、插入红色延迟和FSM控制的IR](assets/ecrts-2026-wcet-hls-F1-0256f1c70d04644a.png)](papers/ecrts-2026-wcet-hls.md#f1)

## [GPU-WCET](papers/ecrts-2025-gpu-wcet.md)
模拟器与仿真平台 · GPU Warp调度、时序抽象和保守WCET分析 · 6张

[![CFG、路径分析、单Warp分析、Block分析和Kernel分析，颜色区分工作状态](assets/ecrts-2025-gpu-wcet-F1-086b9c5aa20c8872.png)](papers/ecrts-2025-gpu-wcet.md#f1)

## [DAMA](papers/ecrts-2025-dama.md)
缓存、地址转换与DRAM系统 · 共享内存资源的双仲裁机制与可预测预取 · 3张

[![四条LTC请求的到达、成为最老请求和完成，分离δ排队与β处理延迟](assets/ecrts-2025-dama-F1-9d4d159618718a08.png)](papers/ecrts-2025-dama.md#f1)

## [DAAT-MCS](papers/ecrts-2026-daat-mcs.md)
缓存、地址转换与DRAM系统 · 共享LLC物理页着色、Hypervisor测量与干扰配置选择 · 2张

[![左四核私有L1与共享LLC/主存，右两路组相联缓存与主存块，下方7位地址分段](assets/ecrts-2026-daat-mcs-F1-9d8fc2da495156ed.png)](papers/ecrts-2026-daat-mcs.md#f1)

## [CacheFlow](papers/ecrts-2026-cacheflow.md)
缓存、地址转换与DRAM系统 · 缓存抢占延迟（CRPD）上界、释放时序与最大流约束建模 · 5张

[![Source、Culprits、ECBs、UCBs、Victims、Sink 六层节点与有向边](assets/ecrts-2026-cacheflow-F1-c16727af18aa4192.png)](papers/ecrts-2026-cacheflow.md#f1)

## [Accio](papers/nines-2026-accio.md)
互连、网络接口与数据通路 · 处理器与操作系统协同的POSIX I/O快速路径、阻塞恢复及FPGA原型 · 3张

[![左侧两个主机四层泳道及通信链路，右侧阻塞接收方与中断、调度器](assets/nines-2026-accio-F2-094d7f51485f975e.png)](papers/nines-2026-accio.md#f2)

## [DySM](papers/ecrts-2026-dysm.md)
运行时与调度系统 · GPU空间共享、TPC/SM动态资源控制及CUDA stream调度边界 · 1张

[![左侧TPC包含两个SM、各SM warp scheduler和CUDA cores；右侧任务、stream、channels；中部monitor/controller/actuator蓝色闭环](assets/ecrts-2026-dysm-F2-835a34a1eec04659.png)](papers/ecrts-2026-dysm.md#f2)

## [ProcSimProfile](papers/frontiers-2025-procsim.md)
模拟器与仿真平台 · gem5全系统仿真的分箱计数、指令事件与代码区域性能诊断 · 1张

[![上方ROI 0至T全段事件聚合，下方同样事件点按等宽B0至B3分箱](assets/frontiers-2025-procsim-F1-0c3a15a7deb6a481.png)](papers/frontiers-2025-procsim.md#f1)

## [dcSim](papers/nines-2026-dcsim.md)
互连、网络接口与数据通路 · 数据中心探测式传输的本地队列、ECMP路径与时序抽象 · 3张

[![四队列SIM、SIM-ACK、DATA-ACK、DATA，SIM经过token bucket后与其余队列合入一个优先仲裁器及速率C出口](assets/nines-2026-dcsim-F1-d1c77bc097197fc9.png)](papers/nines-2026-dcsim.md#f1)

## [CC4CS](papers/parma-ditam-2025-cc4cs.md)
EDA工具与电路设计表示 · HW/SW协同设计的控制数据流图及跨目标性能度量方法 · 2张

[![左侧B0–B4控制流、分支及循环，右侧B2放大为乘加减功能单元依赖及虚线层级，γ2延迟标注](assets/parma-ditam-2025-cc4cs-F1-22dc2d5c628ae433.png)](papers/parma-ditam-2025-cc4cs.md#f1)

## [OpenVADL-QEMU](papers/samos-2025-openvadl-qemu.md)
模拟器与仿真平台 · 从处理器描述生成QEMU功能性ISS及其中间表示、翻译流程 · 5张

[![VADL Specification经Frontend到VIAM，分支生成汇编链接器、编译器、QEMU、Architecture Synthesis及硬件和近似周期模拟器](assets/samos-2025-openvadl-qemu-F1-011e9770d63ac179.png)](papers/samos-2025-openvadl-qemu.md#f1)

## [Parendi](papers/asplos-2025-parendi.md)
模拟器与仿真平台 · Graphcore IPU宿主上的并行RTL依赖图划分、BSP周期与fiber负载不平衡 · 2张

[![read与write寄存器间的灰白组合逻辑节点、三fiber与两个进程的分组；宿主两线程交替计算和通信及RTL cycle](assets/asplos-2025-parendi-F3-8ef737bfc6ed64e9.png)](papers/asplos-2025-parendi.md#f3)

## [Retention-AXI](papers/arxiv-2026-retention-axi.md)
缓存、地址转换与DRAM系统 · 可选择数据保留时间的RISC-V/AXI存储控制器、缓存行状态与位级转置 · 4张

[![nvRAM IP包围AXI converter和memory driver，五个AXI通道及FSM/Next State](assets/arxiv-2026-retention-axi-F3-75e110e6542aefd3.png)](papers/arxiv-2026-retention-axi.md#f3)

## [JUQCS-50](papers/arxiv-2026-juqcs50.md)
模拟器与仿真平台 · 基于CPU/GPU异构超算的全状态向量量子电路仿真 · 4张

[![四个GH200超级芯片的CPU核、LPDDR5、GPU、HBM3、节点内互连与网络接口](assets/arxiv-2026-juqcs50-F1-f53a08b5befcd9f2.png)](papers/arxiv-2026-juqcs50.md#f1)

## [Punxa](papers/ell-2025-punxa.md)
模拟器与仿真平台 · 教学用RISC-V单周期和多周期处理器系统模型、可观察系统状态与软硬件接口 · 2张

[![RISC-V Algorithmic Model、整数及浮点寄存器、CSR/TLB、符号追踪与栈、行为总线、PLIC/UART/CLINT/SparseMemory](assets/ell-2025-punxa-F1-b223aec43465f590.png)](papers/ell-2025-punxa.md#f1)

## [LAMINA](papers/parma-ditam-2026-lamina.md)
编译器、语言与中间表示 · 量子/经典异构编译与资源调度接口、跨MLIR方言转换及GPU仿真后端 · 1张

[![QRM CI Scheduler、Pass Runner与Pass DB、FoMaC、QDMI、LAMINA QDMI Device到HPC Resource Scheduler及不同GPU厂商](assets/parma-ditam-2026-lamina-F2-d352e6b0f3a1de61.png)](papers/parma-ditam-2026-lamina.md#f2)

## [BWMA](papers/parma-ditam-2024-bwma.md)
专用加速器与可重构/存内计算平台 · 面向SA/SIMD加速器kernel尺寸的Transformer分块内存布局与访问局部性 · 5张

[![左侧encoder层、右侧单head的Q/K/V投影和GEMM、转置、Softmax；灰填充与虚线框区分计算类型](assets/parma-ditam-2024-bwma-F1-959dc9069c7325aa.png)](papers/parma-ditam-2024-bwma.md#f1)

## [GRROF](papers/ecrts-2023-grrof.md)
缓存、地址转换与DRAM系统 · 实时多核的多层存储访问延迟界、全局Round-Robin Oldest First协调仲裁 · 4张

[![(a)多核私有L1、分立请求/响应总线、banked LLC、MC、DRAM，(b)–(h)七种读与回写路径](assets/ecrts-2023-grrof-F1-da1f2dfb1a9115e6.png)](papers/ecrts-2023-grrof.md#f1)

## [DUEPCO](papers/ecrts-2022-duepco.md)
缓存、地址转换与DRAM系统 · 实时多核缓存一致性与分离请求/响应总线的协调仲裁 · 5张

[![私有L1、多核、分离REQ/RESP总线、独立LLC bank及Global Request Queue](assets/ecrts-2022-duepco-F1-e3e83ffa0f58958d.png)](papers/ecrts-2022-duepco.md#f1)

## [PCC](papers/ecrts-2022-pcc.md)
缓存、地址转换与DRAM系统 · 逻辑统一snooping总线与COTS缓存一致性的可预测集成 · 4张

[![TDM、RR、WRR、HRR四面板，对同一分析核C2显示总线与分配顺序](assets/ecrts-2022-pcc-F1-ae7a095dbcc3df25.png)](papers/ecrts-2022-pcc.md#f1)

## [Adjacent LSTM](papers/parma-ditam-2023-adjacent-lstm.md)
缓存、地址转换与DRAM系统 · 异构DRAM/NVM页面放置与冷热预测 · 1张

[![历史epoch矩阵，Critical Page Selector分到LSTM/history两预测器，预测值汇聚、冷热分组与DRAM/NVM放置](assets/parma-ditam-2023-adjacent-lstm-F1-5ad3070bed0e94e5.png)](papers/parma-ditam-2023-adjacent-lstm.md#f1)

## [MLDD-Regulator](papers/ecrts-2023-mlddr.md)
缓存、地址转换与DRAM系统 · MPSoC访存延迟分布与实时任务隔离 · 4张

[![蓝色隔离运行、红色争用、绿色允许退化目标的定性概率图](assets/ecrts-2023-mlddr-F1-fc093575a839aa7d.png)](papers/ecrts-2023-mlddr.md#f1)

## [MonTM](papers/parma-ditam-2023-montm.md)
CPU/GPU处理器与执行构件 · 多核处理器热管理、DTM互连与硬件Slack监测 · 2张

[![e0到e3四个热预警状态，升温与降温各自阈值](assets/parma-ditam-2023-montm-F2-db2edfa3641c6df6.png)](papers/parma-ditam-2023-montm.md#f2)

## [FPGA-Graph](papers/parma-ditam-2024-fpga-graph.md)
专用加速器与可重构/存内计算平台 · GridGraph划分、单FPGA图处理与Hadoop集群抽象 · 3张

[![六顶点有向样例图及P=2时四组有向边块](assets/parma-ditam-2024-fpga-graph-F1-3a9e2b76ab62a2c7.png)](papers/parma-ditam-2024-fpga-graph.md#f1)

## [ZeroCopy-VM](papers/parma-ditam-2024-zero-copy-vm.md)
操作系统、内存分配与硬件管理层 · 虚拟机迁移、远端字节寻址共享内存与页表切换 · 3张

[![源与目标VMM的pre-copy、VM状态转移、post-copy及VM和服务状态](assets/parma-ditam-2024-zero-copy-vm-F1-00f266bbc1d2bd15.png)](papers/parma-ditam-2024-zero-copy-vm.md#f1)

## [GPU-MemAlloc](papers/parma-ditam-2025-gpu-memalloc.md)
操作系统、内存分配与硬件管理层 · CUDA分配工具、Host/Device预分配池与GPU性能表征 · 2张

[![分析报告、UM/ZC单池、传统分配双池、API拦截与条件分支](assets/parma-ditam-2025-gpu-memalloc-F1-0c8b53bba709df0f.png)](papers/parma-ditam-2025-gpu-memalloc.md#f1)

## [TrueFloat-ODE](papers/parma-ditam-2025-truefloat-ode.md)
EDA工具与电路设计表示 · HLS定制浮点函数级精度、类型转换与综合QoR · 1张

[![solve→RKF45Step、interpolateResult、内部memcpy及子步骤、computeF和数学函数](assets/parma-ditam-2025-truefloat-ode-F3-15ce88aff4e4cec0.png)](papers/parma-ditam-2025-truefloat-ode.md#f3)

## [HiPART](papers/parma-ditam-2025-hipart.md)
运行时与调度系统 · 任务映射、GPU事件同步与实时执行 · 2张

[![任务依赖图由Allocation映射至AQ队列；Dispatching连接Th_i与Multicore platform](assets/parma-ditam-2025-hipart-F5-6f41575a0c92294a.png)](papers/parma-ditam-2025-hipart.md#f5)
