# 100篇论文来源目录

**[按研究对象找论文和图](by-object.md)**：分类浏览原图与专门导读，直接在 GitHub 使用。

入口核算与未完成清单：[固定100篇原图／图号级导读覆盖](../docs/catalog-access-coverage.md)。这不是全篇完成率。

当前收录46篇论文的232个非实验图示条目（230个原图条目及2个明确标注的机制子区域／非整图）。实验结果、测量照片及未分离的混合整图不纳入；100篇目录不等于100篇研究或授权完成。

全图库还包含固定100篇之外的补充文献；[当前整体／固定样本／补充数量及全部补充图页](../docs/catalog-access-coverage.md#gallery-summary)由清单自动汇总，不增加本固定样本或其分类覆盖完成量。

另54篇未收录原图，不代表所有来源与权利证据已穷尽。

<!-- source-linked-guides:start -->
<a id="source-linked-reading-guides"></a>

## 原文链接读图指南

以下指南链接原文并提供中文读图说明；仅链接的图不计入图库图片收录。

跨论文方法：[两张机制图怎么对照读](../docs/reading-mechanism-pairs.md)。先问两图保留了什么、改变了什么。

- [DARTH-PUM: A Hybrid Processing-Using-Memory Architecture](#reading-guide-asplos-2026-darth)
- [Parameterized Hardware Design with Latency-Abstract Interfaces](#reading-guide-asplos-2026-lilac)
- [Sequential Specifications for Precise Hardware Exceptions](#reading-guide-asplos-2026-xpdl)
- [ASTERINAS: A Linux ABI-Compatible, Rust-Based Framekernel OS with a Small and Sound TCB](#reading-guide-atc2025-asterinas)
- [FiDe: Reliable and Fast Crash Failure Detection to Boost Datacenter Coordination](#reading-guide-atc2025-fide)
- [LEOCraft: Towards Designing Performant LEO Networks](#reading-guide-atc2025-leocraft)
- [Emulating Space Computing Networks with RHONE](#reading-guide-atc2025-rhone)
- [Voltrix: Sparse Matrix-Matrix Multiplication on Tensor Cores with Asynchronous and Balanced Kernel Optimization](#reading-guide-atc2025-voltrix)
- [XRT: An Accelerator-Aware Runtime for Accelerated Chip Multiprocessors](#reading-guide-atc2025-xrt)
- [DCO-3D: Differentiable Congestion Optimization in 3D ICs](#reading-guide-dac-2025-dco)
- [FastPath: A Hybrid Approach for Efficient Hardware Security Verification](#reading-guide-dac-2025-fastpath)
- [GEM: GPU-Accelerated Emulator-Inspired RTL Simulation](#reading-guide-dac-2025-gem)
- [PacQ: A SIMT Microarchitecture for Efficient Dataflow in Hyper-asymmetric GEMMs](#reading-guide-dac-2025-pacq)
- [ReChisel: Effective Automatic Chisel Code Generation by LLM with Reflection](#reading-guide-dac-2025-rechisel)
- [RUPlace: Optimizing Routability via Unified Placement and Routing Formulation](#reading-guide-dac-2025-ruplace)
- [SimPhony: A Device-Circuit-Architecture Cross-Layer Modeling and Simulation Framework for Heterogeneous Electronic-Photonic AI System](#reading-guide-dac-2025-simphony)
- [SP2RINT: Spatially-Decoupled Physics-Constrained Progressive Inverse Optimization for Diffractive Optical Neural Network Training](#reading-guide-dac-2026-sp2rint)
- [Let-Me-In: (Still) Employing In-pointer Bounds Metadata for Fine-grained GPU Memory Safety](#reading-guide-hpca-2025-lmi)
- [MASCOT: Predicting Memory Dependencies and Opportunities for Speculative Memory Bypassing](#reading-guide-hpca-2025-mascot)
- [PIMnet: A Domain-Specific Network for Efficient Collective Communication in Scalable PIM](#reading-guide-hpca-2025-pimnet)
- [QuCLEAR: Clifford Extraction and Absorption for Quantum Circuit Optimization](#reading-guide-hpca-2025-quclear)
- [No Rush in Executing Atomic Instructions](#reading-guide-hpca-2025-row)
- [VR-Pipe: Streamlining Hardware Graphics Pipeline for Volume Rendering](#reading-guide-hpca-2025-vrpipe)
- [AccelFlow: Orchestrating an On-Package Ensemble of Fine-Grained Accelerators for Microservices](#reading-guide-hpca-2026-accelflow)
- [BARD: Reducing Write Latency of DDR5 Memory by Exploiting Bank-Parallelism](#reading-guide-hpca-2026-bard)
- [DSAssassin: Cross-VM Side-Channel Attacks by Exploiting Intel Data Streaming Accelerator](#reading-guide-hpca-2026-dsassassin)
- [Nugget: Portable Program Snippets](#reading-guide-hpca-2026-nugget)
- [SALT: Track-and-Mitigate Subarrays, Not Rows, for Blast-Radius-Free Rowhammer Defense](#reading-guide-hpca-2026-salt)
- [TraceRTL: Agile Performance Evaluation for Microarchitecture Exploration](#reading-guide-hpca-2026-tracertl)
- [Leveraging Compilation Statistics for Compiler Phase Ordering](#reading-guide-ipdps2025-citroen)
- [Accelerating Tensor-train Decomposition on Graph Neural Networks](#reading-guide-ipdps2025-falcon)
- [Optimizing Fine-Grained Parallelism Through Dynamic Load Balancing on Multi-Socket Many-Core Systems](#reading-guide-ipdps2025-xtask)
- [EvalNet: A Practical Toolchain for Generation and Analysis of Extreme-Scale Interconnects](#reading-guide-ipdps2026-evalnet)
- [I Like To Move It – Computation Instead of Data in the Brain](#reading-guide-ipdps2026-move-brain)
- [BulletTime: Time Dilation for High-Fidelity Tracing](#reading-guide-isca-2026-bullettime)
- [Bumper: Hinting Instruction Usefulness for Robust Unified Caches](#reading-guide-isca-2026-bumper)
- [DICE: Enabling Efficient General-Purpose SIMT Execution with Statically Scheduled Coarse-Grained Reconfigurable Arrays](#reading-guide-isca-2026-dice)
- [HartBreaker: Deterministic Fuzzing of Multi-Hart RISC-V CPUs with Non-Deterministic Programs](#reading-guide-isca-2026-hartbreaker)
- [IroKnight: Ownership-Preserving Neural Acceleration for Inference Serving](#reading-guide-isca-2026-iroknight)
- [Lotus: A Multi-FPGA Task Dataflow Architecture to Accelerate Cycle-Level Simulation](#reading-guide-isca-2026-lotus)
- [RHODES: Robust Optimization for Uncertainty-Aware Design of CO2-Efficient Computing Systems](#reading-guide-isca-2026-rhodes)
- [TUSQ: Tracking, Uncomputation, and Sampling for Noisy Quantum Simulation](#reading-guide-isca-2026-tusq)
- [Drishti: Do Not Forget Slicing While Designing Last-Level Cache Replacement Policies for Many-Core Systems](#reading-guide-micro-2025-drishti)
- [Dissecting and Modeling the Architecture of Modern GPU Cores](#reading-guide-micro-2025-modern-gpu)
- [OmniSim: Simulating Hardware with C Speed and RTL Accuracy for High-Level Synthesis Designs](#reading-guide-micro-2025-omnisim)
- [SHADOW: Simultaneous Multi-Threading Architecture with Asymmetric Threads](#reading-guide-micro-2025-shadow)
- [SMX: Heterogeneous Architecture for Universal Sequence Alignment Acceleration](#reading-guide-micro-2025-smx)
- [Continuation-Centric Computing with Arca](#reading-guide-osdi2026-arca)
- [RoCE BALBOA: Service-Enhanced RDMA Offload Engine for Data Center SmartNICs](#reading-guide-osdi2026-balboa)
- [Bodega: Localized Linearizable Reads at Anywhere Anytime via Roster Leases](#reading-guide-osdi2026-bodega)
- [DeLFS: A Decentralized Log-Structured File System for Manycores](#reading-guide-osdi2026-delfs)
- [FARLock: Asymmetric RDMA Locking Made Fair](#reading-guide-osdi2026-farlock)
- [hS: Speculative Script Reordering at Subprocess Granularity](#reading-guide-osdi2026-hs)
- [Mimesys: Generating Realistic Executable Testing Environments from Resource Usage Traces](#reading-guide-osdi2026-mimesys)
- [μShell: A Microkernel-based FPGA Shell Architecture](#reading-guide-osdi2026-mushell)
- [SBB: Eliminating Centralized Bottlenecks in Userspace Network Runtime](#reading-guide-osdi2026-sbb)
- [VTC: DNN Compilation with Virtual Tensors for Data Movement Elimination](#reading-guide-osdi2026-vtc)
<!-- source-linked-guides:end -->

## Target-Aware Implementation of Real Expressions
研究对象：编译器、语言与中间表示 / Chassis目标感知数值表达式编译器

[原文来源](https://arxiv.org/pdf/2410.14025v3)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

[查看6个已收录图示条目](../gallery/papers/asplos-2025-chassis.md)

同一 arXiv v3 源PDF的独立实验轨：[F7/F8/F9 精度与速度前沿、基线转换](../docs/experimental-sensitivity-continued.md#chassis-f7) · [F10 估计成本与实测时间的散点](../docs/experimental-validation.md#chassis-f10)。F6 已在非实验轨，形态为目标描述对照表，而非性能测量图。

## Composing Distributed Computations Through Task and Kernel Fusion
研究对象：编译器、语言与中间表示 / Diffuse分布式任务与内核融合IR及编译系统

[原文来源](https://rohany.github.io/publications/asplos2025-fusion.pdf)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

[查看8个已收录图示条目](../gallery/papers/asplos-2025-fusion.md)

## PCcheck: Persistent Concurrent Checkpointing for ML
研究对象：运行时与调度系统 / PCcheck持久并发检查点运行时

[原文来源](https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

[查看5个已收录图示条目](../gallery/papers/asplos-2025-pccheck.md)

## Tally: Non-Intrusive Performance Isolation for Concurrent Deep Learning Workloads
研究对象：运行时与调度系统 / Tally GPU共享与优先级调度运行时

[原文来源](https://arxiv.org/pdf/2410.07381v3)
部分原图待许可核验

[查看3个已收录图示条目](../gallery/papers/asplos-2025-tally.md)

同版 [F5–F7](../docs/experimental-validation.md#tally-f5) 三张完整实验原图及读法收录独立轨；[F2 系统架构（物理 p5）](https://arxiv.org/pdf/2410.07381v3#page=5) 含独立框架商标，仍仅原文链接。

## Virtuoso: Enabling Fast and Accurate Virtual Memory Research via an Imitation-based Operating System Simulation Methodology
研究对象：模拟器与仿真平台 / Virtuoso操作系统与体系结构协同仿真平台

[原文来源](https://arxiv.org/pdf/2403.04635v2)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

[查看4个已收录图示条目](../gallery/papers/asplos-2025-virtuoso.md)

## Compass: Navigating the Design Space of Taint Schemes for RTL Security Verification
研究对象：RTL验证、生成与修复工具 / Compass RTL信息流污点验证工具

[原文来源](https://people.csail.mit.edu/mengjia/data/2026.ASPLOS.Compass.pdf)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

[查看4个已收录图示条目](../gallery/papers/asplos-2026-compass.md)

## Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod
研究对象：操作系统、内存分配与硬件管理层 / cxlalloc CXL共享内存分配器

[原文来源](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

[查看6个已收录图示条目](../gallery/papers/asplos-2026-cxlalloc.md)

## A Programming Model for Disaggregated Memory over CXL
研究对象：并发与故障语义模型 / CXL0并发与故障编程语义模型

[原文来源](https://www.cs.tau.ac.il/~orilahav/papers/asplos26.pdf)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

[查看4个已收录图示条目](../gallery/papers/asplos-2026-cxlmodel.md)

<a id="reading-guide-asplos-2026-darth"></a>

## DARTH-PUM: A Hybrid Processing-Using-Memory Architecture
研究对象：专用加速器与可重构/存内计算平台 / DARTH-PUM模拟/数字混合存内计算平台

[原文来源](https://ghose.cs.illinois.edu/papers/26asplos_darthpum.pdf)
原文链接读图指南：采用作者站20页 ASPLOS 2026排版稿，DOI 10.1145/3779212.3790151；不据作者托管地址断言与出版商文件字节相同。页码为该文件物理页。

- [F5：数字 PUM 数据布局（物理p5）](https://ghose.cs.illinois.edu/papers/26asplos_darthpum.pdf#page=5)：追踪一个向量元素的不同位如何分布到不同阵列；这是位流水线的表示示例，不是吞吐测量。
- [F6：动机架构（同页p5）](https://ghose.cs.illinois.edu/papers/26asplos_darthpum.pdf#page=5)：对照数字 PUM、模拟 PUM 与朴素混合方案，先问非 MVM 运算放在哪里。这里展示的是动机比较对象，不应直接当作最终 DARTH-PUM 完整实现；相邻 F7 是吞吐实验，不纳入非实验入口。

本轮依据作者稿可读图注及正文核对图号、页码与作用，未完成新视觉审核，不描述未经核验的配色。只提供原创说明与链接，不上传图像/PDF，也不开展新一轮授权搜索。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

**免安装练习：模拟部分积为什么还要进入数字阵列？片内通路能否给出整机带宽？** 先看 [ISCA 2024 PUM 教程 slide 18](https://pumtooltorial.web.illinois.edu/wp-content/uploads/2024/06/PUMTooltorial-ISCA2024.pdf#page=18) 的模拟 MVM，再沿本作者 ASPLOS 排版稿 [F8（物理p6）](https://ghose.cs.illinois.edu/papers/26asplos_darthpum.pdf#page=6) → [F9（p7）](https://ghose.cs.illinois.edu/papers/26asplos_darthpum.pdf#page=7) → [§6（p12）](https://ghose.cs.illinois.edu/papers/26asplos_darthpum.pdf#page=12) 找计算、传输与评估依据。

<details>
<summary>展开答案：部分积的对齐与累加，以及局部速率的边界</summary>

F9 是非优化例子：模拟阵列按输入位片产生部分积，数字阵列再移位、累加；优化把位对齐移到传输路径，不能把 F9 的移位序列当作优化后的全部执行步骤。F8 连接 ACE 与 DCE 的通路为 8 B/cycle，结合 §6 的模型 1 GHz，仅得该局部通路名义 8 GB/s，不是整机带宽、实测吞吐或运行模拟器的宿主速度。§6 使用改版 MASTODON 与 CrossSim；教程只作预读，不是实验版本，也不能据教程含 SST 内容推断本论文使用 SST。此处沿作者 DOI-bearing 文件的页码，不移用 arXiv 页码或许可。

</details>

<a id="reading-guide-asplos-2026-lilac"></a>

## Parameterized Hardware Design with Latency-Abstract Interfaces
研究对象：编译器、语言与中间表示 / Lilac参数化硬件描述语言与接口类型系统

[原文来源](https://people.csail.mit.edu/rachit/files/pubs/lilac.pdf)
原文链接读图指南：[Lilac 完整图组阅读案例](../docs/reading-lilac-figures.md)逐项解释作者站14页 ASPLOS 2026会议版的 F1–F13，区分机制、代码、形式规则与评估表，不混用13页 arXiv v2。先沿 F3 → F5 → F6 追踪参数来源、延迟对齐和逐拍窗口，再比较 F10 → F11/F12 → F13 的接口、实现与有条件的资源／频率证据。图号为 Figure 的 F8、F13 实际是评估表；正式 Table 1–3 另行编号。

案例提供物理页深链与原创说明，不上传图片或PDF，不变更许可或图库计数。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

## CHERI-SIMT: Implementing Capability Memory Protection in GPUs
研究对象：内存保护与资源隔离构件 / CHERI-SIMT GPU能力内存保护构件

[原文来源](https://www.cl.cam.ac.uk/~tmj32/papers/docs/naylor26-asplos.pdf)
未收录图片不代表获得公开再分发许可。 本图库当前收录5张非实验图：F1、F3、F4、F8、F9。

[查看5个已收录图示条目](../gallery/papers/asplos-2026-naylor.md)

## Radshield: Software Radiation Protection for Commodity Hardware in Space
研究对象：运行时与调度系统 / Radshield软件辐射容错运行时

[原文来源](https://www.asafcidon.com/uploads/5/9/7/0/59701649/radshield.pdf)
未收录图片不代表获得公开再分发许可。 本图库当前收录4张非实验图：F3、F4、F7、F8。

[查看4个已收录图示条目](../gallery/papers/asplos-2026-radshield.md)

## RTeAAL Sim: Using Tensor Algebra to Represent and Accelerate RTL Simulation
研究对象：模拟器与仿真平台 / RTeAAL Sim张量表示RTL仿真器

[原文来源](https://arxiv.org/pdf/2601.18140v1)
同版非实验 F1/F2/F3/F4/F6/F9–F14/F22/F23 已收录，共13张；F5 引用先前 TeAAL 资料，仅链接原文。实验 F7/F8/F15–F21 另见独立实验轨。

[查看13个已收录图示条目](../gallery/papers/asplos-2026-rteaal.md)

独立实验轨收录同版 [F7/F8](../docs/experimental-components-continued.md#rteaal-f7) 与 [F15–F21](../docs/experimental-sensitivity-continued.md#rteaal-f15)，从问题动机的前端瓶颈与编译代价，连接到目标规模、编译选项、跨宿主机归一化与缓存容量对照；不计入非实验覆盖。

## Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism
研究对象：编译器、语言与中间表示 / STeP动态张量程序流式语言抽象

[原文来源](https://weiya711.github.io/publications/asplos2026step.pdf)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

[查看9个已收录图示条目](../gallery/papers/asplos-2026-step.md)

<a id="reading-guide-asplos-2026-xpdl"></a>

## Sequential Specifications for Precise Hardware Exceptions
研究对象：编译器、语言与中间表示 / XPDL精确异常硬件描述语言

[原文来源](https://www.cs.cornell.edu/andru/papers/pdl/xpdl-asplos26.pdf)
原文链接读图指南：使用 Cornell 作者站的15页 PDF，DOI 10.1145/3760250.3762233；图号与物理页只对应这份文件，保留目录既有来源身份。

- [F2（物理第4页）](https://www.cs.cornell.edu/andru/papers/pdl/xpdl-asplos26.pdf#page=4)：先在顺序规格的 decode 中找到 throw(ERR_INV)，它表达当前指令的非法指令异常。
- [F5 → F7（物理第6页）](https://www.cs.cornell.edu/andru/papers/pdl/xpdl-asplos26.pdf#page=6)：F5 的编译结果在 decode 设置布尔 lef 并记录 earg0=ERR_INV；lef 属于单条指令，随数据通路传递。到最终块的异常分支才设置共享一位寄存器 gef，进入异常处理模式。F7 展开观察 gef 的新控制路径，使主流水线主体与异常处理块互斥；不能概括成所有阶段立即冻结，已经进入提交的更老指令仍须完成。
- [F6（物理第6页）](https://www.cs.cornell.edu/andru/papers/pdl/xpdl-asplos26.pdf#page=6)：有额外提交阶段时，padding 延迟 rollback，让更早进入提交的指令完成；若提交块没有新增阶段、与主体末级合并，则不添加 padding。这是逻辑安排，也可用寄存器条件门控实现，方框并不必然对应实体流水级。

读图问题：哪个状态跟着单条指令，哪个表示流水线模式？为什么不能在 decode 立刻清空，方框是否必然意味着多一级硬件？沿 lef → 最终块 → gef 追踪，并检查 rollback 前较老指令的提交条件，就能把异常发现、模式切换和清空时机分开。

简短对照：[GEM 指南](#reading-guide-dac-2025-gem)讨论 RTL 仿真如何在 GPU 上执行；本篇讨论顺序规格如何生成异常实现控制，不是模拟宿主硬件，也不意味着两篇采用相同实现。

作者 PDF 首页是个人／课堂复制条款，不据此认定获准公开再分发。本条仅提供原创说明与原文链接，不上传图片或PDF，不收实验图，图库与固定样本计数不变。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

<a id="reading-guide-atc2025-asterinas"></a>

## ASTERINAS: A Linux ABI-Compatible, Rust-Based Framekernel OS with a Small and Sound TCB
研究对象：操作系统、内存分配与硬件管理层 / Asterinas Rust framekernel操作系统

[原文来源](https://www.usenix.org/system/files/atc25-peng-yuke.pdf)
原文链接读图指南：以下图号与物理页仅针对18页USENIX正式PDF，不推定与其他版次相同。

- [F1（物理p3）](https://www.usenix.org/system/files/atc25-peng-yuke.pdf#page=3)：对照单体内核、微内核和 framekernel：后者仍在同一地址空间，以受信框架的安全接口承接服务与底层资源之间的交互。问哪些操作必须经过框架；这幅架构比较不是性能或安全性证明。

本轮核对可读正文、图注与PDF页定位，未完成新的逐图视觉审核；这里只提供非实验图的入口，不表示全篇已审，不收录图片或PDF，也不改变许可记录。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

[查看5个非实验原图条目](../gallery/papers/atc2025-asterinas.md)（同版 F1/F2/F3/F4/F8）；独立实验轨另取 [17页 arXiv v1](https://arxiv.org/abs/2506.03876v1)（CC BY 4.0），收录 [F5 应用吞吐／延迟](../docs/experimental-sensitivity-reliability.md#asterinas-f5)、[F6 IOMMU策略开销](../docs/experimental-cost-continued.md#asterinas-f6)、[F7 代码量历史与外推](../docs/experimental-time.md#asterinas-f7) 三张完整原图，保留正式版目录身份与原文链接，不互换物理页或许可。

<a id="reading-guide-atc2025-fide"></a>

## FiDe: Reliable and Fast Crash Failure Detection to Boost Datacenter Coordination
研究对象：分布式协议与协调构件 / FiDe数据中心崩溃故障检测协议构件

[原文来源](https://www.usenix.org/system/files/atc25-rovelli.pdf)
原文链接读图指南：采用25页 USENIX ATC 2025正式 PDF（含封面），页码为该文件物理页。

- [F1：架构与进程交互（物理p4）](https://www.usenix.org/system/files/atc25-rovelli.pdf#page=4)：在简化 fat-tree 中区分应用进程、FiDe 进程、控制器与 SDN 交换机，沿多播树追监测通信，再问谁配置网络、谁监测应用。它是部署与交互示意，不是检测时延测量，也不单独证明故障检测可靠性。

本轮依据正式来源可读图注和 §3.1 核对图号、页码与作用，未完成新视觉审核，不描述配色或线型。仅链接原文，不上传图片/PDF，不作新的再分发许可判断。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

## HotRAP: Hot Record Retention and Promotion for LSM-trees with Tiered Storage
研究对象：文件、存储与缓存软件 / HotRAP分层存储LSM键值引擎

[原文来源](https://www.usenix.org/system/files/atc25-qiu.pdf) · [图号导读](../docs/reading-storage-figures.md#hotrap-data-placement)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

<a id="reading-guide-atc2025-leocraft"></a>

## LEOCraft: Towards Designing Performant LEO Networks
研究对象：程序与网络分析、测试、追踪工具 / LEOCraft LEO星座网络设计与分析平台

[原文来源](https://www.usenix.org/system/files/atc25-basak.pdf) · [正式会议记录](https://www.usenix.org/conference/atc25/presentation/basak)
原文链接读图指南：[LEOCraft：比较条件、目标 RTT 与宿主成本](../docs/reading-leocraft-figures.md)。沿正式版 F11→F12→F13（物理p11／印刷798）区分总卫星数、轨道数和相位；再对照 F3／F17 的单壳与多壳条件，以及 F18／F19 的目标 RTT 和另一合成规模工作负载的宿主用时。

本次采用既有初读记录与提供的核对信息；网页工具因文件大小上限未能打开正式 PDF，不声称新完成视觉审核。仅原创文字与原文链接，不新增原图。

已核实USENIX ATC 2025正式会议PDF，26个物理页（含封面），论文集第789–813页。该固定版本已有29幅编号图的初研记录，分别为正文19幅（F1–F19）和附录10幅（F20–F29）；图号及物理页码已核查；不等于独立逐图复核通过或实验复现。原图公开再分发许可仍未核实，当前不收录LEOCraft原图；文中软件制品的MIT许可不等于论文图像许可。

固定PDF SHA-256：`b086803f370e81b568bb83c90329d8e24ebca00bc3c2fe0c91e8982813b15dc9`。

<a id="reading-guide-atc2025-rhone"></a>

## Emulating Space Computing Networks with RHONE
研究对象：模拟器与仿真平台 / RHONE空间计算网络仿真平台

[原文来源](https://www.usenix.org/system/files/atc25-wang-liying.pdf) · [正式会议记录](https://www.usenix.org/conference/atc25/presentation/wang-liying)
原文链接读图指南：仅采用18页 USENIX ATC 2025正式版。

[RHONE：温度、容器份额与验证参照](../docs/reading-rhone-figures.md)沿 F2（物理p6）→ F9／§5.2（p10）→ F8（p9）／F13（p12）阅读。15 °C 是目标芯片温度，3.0 s 是目标应用预期耗时，§5.2 例子的90%是地面容器份额；不要混成卫星 CPU 使用率或宿主耗时。另以 F12 温度验证和 Table 2 宿主开销区分证据角色。

本轮官方 PDF 读取超时，采用既有初读记录与提供的核对信息，不声称本轮完成新视觉核验；只提供原创文字和原文链接。

已核实USENIX ATC 2025正式会议PDF，18个物理页（含封面），论文集第815–831页。该固定版本15幅编号图的初步逐图研究及图号/页码核查已有记录；不等于独立逐图复核通过或实验复现。原图公开再分发许可仍未核实，当前不收录RHONE原图。

固定PDF SHA-256：`14a51d95def5770a321c19ae41ec74f763fd44952269fc13592198c490f04d26`。

## SolFS: An Operation-Log Versioning File System for Hash-free Efficient Mobile Cloud Backup
研究对象：文件、存储与缓存软件 / SolFS操作日志版本化文件系统

[原文来源](https://www.usenix.org/system/files/atc25-pan.pdf) · [图号导读](../docs/reading-storage-figures.md#solfs-version-references)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

<a id="reading-guide-atc2025-voltrix"></a>

## Voltrix: Sparse Matrix-Matrix Multiplication on Tensor Cores with Asynchronous and Balanced Kernel Optimization
研究对象：矩阵与张量计算内核 / Voltrix GPU稀疏矩阵乘法内核

[原文来源](https://www.usenix.org/system/files/atc25-xia.pdf)
原文链接读图指南：本指南保留固定100篇样本中的 Voltrix，图号与物理页码对应 USENIX ATC 2025 的17页正式PDF（含封面）。先问工作分配要均衡什么，再问分区怎样落到 SM 与运行中的调度协调。

- [图4：CTA级工作划分（PDF物理第5页）](https://www.usenix.org/system/files/atc25-xia.pdf#page=5)。对照输出均衡、输入均衡和输入／输出共同均衡三种示意，分别追踪输入块与输出范围。不要把块数相等直接读成实测耗时相等，也不要把示意尺寸当作吞吐测量。
- [图8：与SM对齐且避免原子操作的分区（PDF物理第9页）](https://www.usenix.org/system/files/atc25-xia.pdf#page=9)。先看(a)将输出任务展开并划定起止位置，再看(b)调度器根据剩余任务协调生产者的加载量与消费者的MMA操作数。这里讨论任务分区和执行协调，不是计时结果；图框、阶段和箭头本身不提供加速比。

读图练习：为什么输入任务量接近还不足以说明输出工作量也均衡？在图4找反例，再在图8寻找调度器需要跟踪的边界。阅读本页及邻近页时，将带时间、吞吐等测量单位的评估框与机制示意分开，不把实验结果移作机制步骤。

可继续对照样本外 [Fused3S F3/F4](../gallery/papers/ics-2025-fused3s.md#f3)：从CTA／SM级分区深入同一thread block内的warp任务划分和寄存器布局。Voltrix是SpMM内核，Fused3S融合SDDMM、softmax和SpMM；不假定两篇的输入、分工相同，也不以此比较性能。

本次只链接Voltrix原文并提供原创说明，不上传其图片或PDF，未据此认定原图转载许可。此指南不增加固定样本的原图收录数或分类覆盖完成量。

<a id="reading-guide-atc2025-xrt"></a>

## XRT: An Accelerator-Aware Runtime for Accelerated Chip Multiprocessors
研究对象：运行时与调度系统 / XRT加速器感知请求调度运行时

[原文来源](https://www.usenix.org/system/files/atc25-patel.pdf)
原文链接读图指南：以下图号与物理页码对应 USENIX 的12页 ATC 2025正式 PDF，页码含封面；保留目录既有版本身份和许可标签。

- [F2（物理第4页）](https://www.usenix.org/system/files/atc25-patel.pdf#page=4)：先比较 completion 的责任分工。dispatcher-centric 由 dispatcher 处理加速器完成通知；worker-centric 将完成处理留给各 worker。这是两种组织方式的比较，不等于后续 XRT 成品的数据结构。
- [F5（物理第5页）](https://www.usenix.org/system/files/atc25-patel.pdf#page=5)结合[§5.1（物理第6页）](https://www.usenix.org/system/files/atc25-patel.pdf#page=6)：区分 Monitoring Set 与 Thread Contexts。加速器向前者写 completion record，本地 scheduler 轮询 next expected record；后者保存线程上下文指针，scheduler 利用两者的逻辑对应找到应恢复的线程。完成状态与线程身份不是同一件事。
- [F6／§5.3（物理第6页）](https://www.usenix.org/system/files/atc25-patel.pdf#page=6)：把局部机制放回请求全程。dispatcher 仍分配请求；offload 被接受后，发起线程 yield，让 worker 执行其他请求，scheduler 确认完成后恢复它。若加速器未接受，当前 worker 执行软件实现，不等待未成功发出的任务的完成记录。

对照已有 [SBB 指南](#reading-guide-osdi2026-sbb)：[SBB F5／§4.1（物理第7页）](https://www.usenix.org/system/files/osdi26-hu-kang.pdf#page=7)中的 NIC Rx 队列用户态中断用于到包通知，不是已提交加速任务的完成。[正文步骤5（物理第8页）](https://www.usenix.org/system/files/osdi26-hu-kang.pdf#page=8)则由本地 timer 在处理超过时间片时触发另一中断，保存当前请求状态并重新排队。

读图问题：发出者、触发事件、接收方式分别是什么？按“加速器／任务完成／scheduler 轮询记录”“NIC／包到达／用户态中断”“本地 timer／处理超时／用户态中断”逐项对照，避免把完成、到达和抢占都写成同一种通知。

本条只提供原创解读与原文链接，不写入图片或PDF，不变更许可；原文页面上的实验图不在本次读图范围内，图库与固定样本计数不变。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

## Q-Pilot: Field Programmable Qubit Array Compilation with Flying Ancillas
研究对象：编译器、语言与中间表示 / Q-Pilot可移动中性原子阵列量子编译器

[原文来源](https://scopex-asu.github.io/files/publications/Quant_DAC2024_Gu.pdf)
来源为十页作者扩展稿（16图），不等同六页DAC正式出版版。

[查看8个已收录图示条目](../gallery/papers/dac-2024-qpilot.md)

## CHORD: Composable Hybrid Optical Reconfigurable Diffractive Framework For Optical Neural Network
研究对象：专用加速器与可重构/存内计算平台 / MDR-HDONN可重构混合衍射光学计算系统（CHORD目录的前身来源）

[原文来源](https://scopex-asu.github.io/files/publications/ONN_DAC2025_Gu_DONN.pdf)
链接为MDR-HDONN前身稿，并非已核实的CHORD正式出版版本；不可据此前身推定正式版的图号、配图完整性或结论相同。

<a id="reading-guide-dac-2025-dco"></a>

## DCO-3D: Differentiable Congestion Optimization in 3D ICs
研究对象：EDA工具与电路设计表示 / DCO-3D三维芯片拥塞预测与布局工具

[原文来源](https://gtcad.gatech.edu/www/papers/Hsiao-DAC25-1.pdf)
原文链接读图指南：使用 GaTech 作者站7页 DCO-3D PDF，以下均为该文件的物理页；保留 DAC 2025 论文身份，不额外认定出版社文件等同。沿训练参照 → 优化预测 → 评估比较，辨认同样叫 post-route map 的对象在不同图中的职责。

- [F3／§III（物理第3页）](https://gtcad.gatech.edu/www/papers/Hsiao-DAC25-1.pdf#page=3)：Siamese U-Net 接收布局特征；从 post-route layout 提取的拥塞 map 是训练目标，用来约束预测。先分清输入特征、标签与网络输出，不把预测结果称为已经完成布线的观测。
- [F4／§IV（物理第4页）](https://gtcad.gatech.edu/www/papers/Hsiao-DAC25-1.pdf#page=4)：从 GNN 给出的 soft 单元位置走到 soft 特征图，再到预测拥塞；拥塞与位移、重叠、cutsize 等 loss 一起指导优化。soft 跨层位置表达可微优化中的分配，不等于最终合法化后的物理单元同时占据两层；这条回路也不是每一步都执行完整布线。
- [F5（物理第5页）](https://gtcad.gatech.edu/www/papers/Hsiao-DAC25-1.pdf#page=5)：学习曲线、NRMSE／SSIM 的测试结果分布，以及 ground truth、网络预测与传统方法的拥塞图比较，属于预测器评估。误差、结构相似度和空间图各回答不同问题；它们不替代最终设计的布线与质量检查，也不作为非实验原图收录。

读图问题：post-route 在哪里是训练参照，哪里是优化预测，哪里用于评估？在 F3 找标签与输出的区别，在 F4 找预测到 loss 的反馈，在 F5 找实际参照与预测的并列比较。对照 [RUPlace 指南](#reading-guide-dac-2025-ruplace)，先核对图的生成阶段与含义，再比较优化方式；不能仅凭都画拥塞区域就认定两者观测的是同一种结果。

本条只有原创说明和原文链接，不提取、上传任何整图、子图或 PDF，不沿用此前暂缓的裁图流程；保留现有许可记录，图库与固定样本原图计数不变。

<a id="reading-guide-dac-2025-fastpath"></a>

## FastPath: A Hybrid Approach for Efficient Hardware Security Verification
研究对象：RTL验证、生成与修复工具 / FastPath RTL硬件安全验证工具链

[原文来源](https://kastner.ucsd.edu/wp-content/uploads/2025/06/admin/dac25-fastpath.pdf)
原文链接读图指南：以下图号与物理页仅针对7页作者PDF，不推定与其他版次相同。

- [F1（物理p4）](https://kastner.ucsd.edu/wp-content/uploads/2025/06/admin/dac25-fastpath.pdf#page=4)：沿验证流程区分结构分析、带信息流跟踪的仿真与形式验证各自检查什么。仿真未发现问题不等于形式性质已经成立；这幅图给出方法的组织关系，不是实验结果。

本轮核对可读正文、图注与PDF页定位，未完成新的逐图视觉审核；这里只提供非实验图的入口，不表示全篇已审，不收录图片或PDF，也不改变许可记录。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

<a id="reading-guide-dac-2025-gem"></a>

## GEM: GPU-Accelerated Emulator-Inspired RTL Simulation
研究对象：模拟器与仿真平台 / GEM GPU宿主RTL逻辑仿真器

[原文来源](https://guozz.cn/publication/gemdac-25/gemdac-25.pdf)
原文链接读图指南：图号与物理页码对应作者提供的7页 PDF；保留本目录既有来源和版本身份，不断言与其他分发版本字节相同。阅读时分开被模拟的 RTL／电路、GEM 的 virtual Boolean processor，以及在 GPU 上解释执行的实现。

- [图3：虚拟布尔处理器的执行层（PDF物理第3页）](https://guozz.cn/publication/gemdac-25/gemdac-25.pdf#page=3)。先辨认 boomerang layer 中的位排列与布尔运算，理解 GEM 如何组织映射后的逻辑执行；这不是被模拟芯片的完整拓扑，也不是 GPU 的物理结构全图。
- [图6(4) → 图7：从连接到编码字段（PDF物理第5页）](https://guozz.cn/publication/gemdac-25/gemdac-25.pdf#page=5)。结合 §III-E，从图6(4)的虚线连接追到图7的 boomerang folding 指令布局。正文明确 OR.B 用于旁路操作数 B，以实现这些虚线连接；图7展示的是指令布局示例，并非完整 ISA 文档。

读图问题：看到图6(4)这种连接，如何找到实现它的编码字段？先确认它要求旁路 B，再在图7查找 OR.B，而不是仅凭线形猜测一个新硬件部件。

简短对照：[Lotus 图1／图5指南](#reading-guide-isca-2026-lotus)追踪目标电路带时序的依赖如何落到 Cycle Delta 元数据；GEM 这里追踪连接如何落到布尔运算控制字段。两者不是同一种编码，也不能据此认定被模拟电路或执行平台相同。

本条仅提供原文链接与原创说明，不上传图片或PDF，不将软件许可移用于论文图，不收实验图，不增加图库或固定样本原图数量。

## MAGE: A Multi-Agent Engine for Automated RTL Code Generation
研究对象：RTL验证、生成与修复工具 / MAGE多代理RTL代码生成与调试系统

[原文来源](https://arxiv.org/pdf/2412.07822v1)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

[查看2个已收录图示条目](../gallery/papers/dac-2025-mage.md)

<a id="reading-guide-dac-2025-pacq"></a>

同版独立实验轨：[F2 采样预算与误差分布](../docs/experimental-validation.md#mage-f2) · [F4 候选得分和迭代分布](../docs/experimental-validation.md#mage-f4)。区别过滤后的局部候选误差、候选分数均值和全基准 Pass@1；本预印本 F1/F3 为非实验图，F2/F4 为实验图。

## PacQ: A SIMT Microarchitecture for Efficient Dataflow in Hyper-asymmetric GEMMs
研究对象：CPU/GPU处理器与执行构件 / PacQ低比特GEMM SIMT微架构

[原文来源](https://arxiv.org/pdf/2502.18627v1)
原文链接读图指南：独立使用 arXiv:2502.18627v1 的图号与物理页，保留既有会议身份，不断言与会议版相同。[F3／F4（PDF物理第3页）](https://arxiv.org/pdf/2502.18627v1#page=3)结合[该版 §III](https://arxiv.org/html/2502.18627v1#S3)阅读。

- F3(c)先分两层：左侧块间调取是 weight-stationary，右侧块内计算是 output-stationary，不能把整个基线概括成同一种驻留方式。
- F4沿用 F3 的 tile 大小。(a)(b) 的 P(B4)_k 把权重 B 沿输入特征／缩并维 k 打包；(a)这个例子需要4次 A 取数。(c) 的 P(B4)_n 则沿输出特征 n 打包，复用已取入的激活 A。§III 另说明方案将 tile movement 与 tile computation 都采用 output-stationary；这项整体数据流选择不能说成 F4(c)单独画出的循环。

对照已有 [Fused3S F3](../gallery/papers/ics-2025-fused3s.md#f3)（[正式 PDF物理第7页](https://hpcrl.github.io/ICS2025-webpage/program/Proceedings_ICS25/ics25-70.pdf#page=7)）：split-column 让各 warp 独立计算不同的 S／O 输出分块；split-row 让多个 warp 协作同一块并汇总部分结果。这改变的是线程块内工作分配，不是 INT 权重打包，也不是 PacQ 的同一硬件实现。

读图问题：变的是操作数布局和复用，还是输出分块的责任与归约？在 PacQ F4 追 B 的打包维和 A 的复用；在 Fused3S F3 追谁负责同一输出块、部分结果是否需要汇总。不要仅凭两图都有矩阵块就认定机制相同，或从示意推断性能。

arXiv v1 标注的是非独占分发许可，不据此转载论文图。本条仅提供原文链接，不嵌图、不上传图片或PDF，不收实验图，图库与固定样本计数不变。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

<a id="reading-guide-dac-2025-rechisel"></a>

## ReChisel: Effective Automatic Chisel Code Generation by LLM with Reflection
研究对象：RTL验证、生成与修复工具 / ReChisel Chisel代码生成与反思修复工具

[原文来源](https://arxiv.org/pdf/2505.19734v1)
原文链接读图指南：以下图号与物理页仅针对7页arXiv:2505.19734v1，不推定与其他版次相同。

- [F2（物理p3）](https://arxiv.org/pdf/2505.19734v1#page=3)：沿规格与测试平台、生成器、编译和仿真，再到检查与反馈，找出驱动下一轮修改的信息。流程图展示生成与修订职责，不把测试通过当作所有输入上的正确性证明。

本轮核对可读正文、图注与PDF页定位，未完成新的逐图视觉审核；这里只提供非实验图的入口，不表示全篇已审，不收录图片或PDF，也不改变许可记录。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

## Insights from Rights and Wrongs: A Large Language Model for Solving Assertion Failures in RTL Design
研究对象：RTL验证、生成与修复工具 / AssertSolver RTL断言修复模型与工具链

[原文来源](https://arxiv.org/pdf/2503.04057v1)
未收录图片不代表获得公开再分发许可。 本图库当前收录1张非实验图：F1。

[查看1个已收录图示条目](../gallery/papers/dac-2025-rights.md)

<a id="reading-guide-dac-2025-ruplace"></a>

## RUPlace: Optimizing Routability via Unified Placement and Routing Formulation
研究对象：EDA工具与电路设计表示 / RUPlace芯片全局布局工具

[原文来源](https://magic3007.github.io/data/publications/PLACE_DAC2025_Chen/PLACE_DAC2025_Chen.pdf)
原文链接读图指南：使用作者站7页 RUPlace PDF，以下为该文件的物理页；保留 DAC 2025 论文身份，不据此断言与出版社文件字节或排版一致。先看流程，再区分动机示意、聚类机制和最终评估。

- [F1／§III-A（物理第2页）](https://magic3007.github.io/data/publications/PLACE_DAC2025_Chen/PLACE_DAC2025_Chen.pdf#page=2)：从初始全局布局进入粗粒度 cell inflation，再用 incremental placement 分散单元；密度约束满足后，进入统一布局与布线 formulation 的 ADMM 优化，最后合法化和详细布局。这里的粗粒度改进不意味着把聚类直接当成全局布局对象。
- [F2／F3（物理第3页）](https://magic3007.github.io/data/publications/PLACE_DAC2025_Chen/PLACE_DAC2025_Chen.pdf#page=3)：F2 用位移目标的示意解释动机，不是 benchmark 成绩。F3 中实线表示走线，箭头表示单元移动，红区表示拥塞；先识别各类标记在解释什么，再追移动如何改变走线。
- [F4／§III-D（物理第4页）](https://magic3007.github.io/data/publications/PLACE_DAC2025_Chen/PLACE_DAC2025_Chen.pdf#page=4)：红虚线标示高连接度单元的逐层合并。虚拟聚类为 cell inflation 提供分组，正文明确它不用于全局布局过程；不要把层级树读成待放置的粗粒度芯片结构。
- [F5（物理第6页）](https://magic3007.github.io/data/publications/PLACE_DAC2025_Chen/PLACE_DAC2025_Chen.pdf#page=6)：同一 VORTEX_S 上比较不同工具的拥塞分布，图例量是 routing demand 减 capacity，蓝色较低、白色较高。它是评估图，不收进原图库，也不能单独证明某一个组件造成全部改善。

读图问题：F3 红区、F4 红虚线、F5 浅色分别是什么？依次是拥塞示意、聚类合并关系和按本图图例编码的高 overflow；颜色跨图没有统一含义。对照 [DCO-3D 指南](#reading-guide-dac-2025-dco)：那里把预测拥塞反馈给可微优化；这里先辨认布局／布线联合优化与 inflation 的职责，不能将两篇的拥塞图视为同一阶段或同一算法。

本条只有原创说明和原文链接，不上传图像或 PDF，不复刻评估图；原许可字段及图库计数不变。

<a id="reading-guide-dac-2025-simphony"></a>

## SimPhony: A Device-Circuit-Architecture Cross-Layer Modeling and Simulation Framework for Heterogeneous Electronic-Photonic AI System
研究对象：模拟器与仿真平台 / SimPhony电子-光子系统建模平台

[原文来源](https://scopex-asu.github.io/files/publications/ONN_DAC2025_Gu_SimPhony.pdf)
原文链接读图指南：阅读版本为实验室8页 PDF（首页标 arXiv:2411.13715v1），并参照[该版官方 HTML](https://arxiv.org/html/2411.13715v1)。实验室版署名含 Amir Begovic，DAC 正式记录列 Nicholas Gangi；保留本目录会议身份，不认定版次、作者列表或排版一致。

[完整导读与 F1–F11 角色索引](../docs/reading-simphony-figures.md)：从 F2／F3（物理p3）的累计插入损耗路径，到 F4（p4）的 GEMM 分层累加，再读 F9（p6）的波长／位宽探索；另沿 F6（p5）到 F10(a)（p6）核对面积估算参照。关键路径服务于激光功率需求，不是最长时延；F7／F8 的先前架构模型参照也不同于实际布局面积。

只提供原创文字和原文链接；本次正文／图注核验与未完成的视觉复核范围见完整导读，不新增任何图片或改变许可标签。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

## Sandwich: Joint Configuration Search and Hot-Switching for Efficient CPU LLM Serving
研究对象：机器学习训练与推理系统 / Sandwich CPU LLM推理服务系统（联合配置搜索、动态形状内核生成与阶段热切换）

[原文来源](https://i.cs.hku.hk/~cwu/papers/jtzhao-dac26.pdf)
固定源SHA256 fbfdbb92fe29b3860cbf7012df097e6129f6a466bb965c6bf3b266ac50304409；不声称与出版社字节一致。

[查看3个已收录图示条目](../gallery/papers/dac-2026-sandwich.md)

<a id="reading-guide-dac-2026-sp2rint"></a>

## SP2RINT: Spatially-Decoupled Physics-Constrained Progressive Inverse Optimization for Diffractive Optical Neural Network Training
研究对象：光学模型训练与逆设计系统 / SP2RINT衍射光学模型训练与逆设计框架

原文链接读图指南：本节独立使用 arXiv:2505.18377v2 长版，保留目录既有会议来源与各版身份，不混用短稿图号。本次依据[官方 HTML 的 §III.4、图2与 Algorithm 3](https://arxiv.org/html/2505.18377v2#S3.SS4)核对；[PDF 第7页定位链接](https://arxiv.org/pdf/2505.18377v2#page=7)沿用既有版本记录，本次未重新核验物理页。

- 先看图2的局部 patch，再沿 Algorithm 3 追踪中心 meta-atom i：提取局部结构，经数值求解得到近场响应 r，计算响应对应的行范围，写入初始化为零的近似传递矩阵第 i 列的局部行段。
- 读图问题：为什么只填一段，行与列分别代表什么？列对应被探测的输入 meta-atom i，行对应输出近场响应的采样位置。局部相互作用假设允许在可接受误差下忽略区域外响应；其余未填部分保持零是这种近似的表示，不是证明真实物理响应严格为零。
- 图号边界：v2 图4说明误差来源，图5才评估 patch 大小对应的传递矩阵探测误差与运行时间；不要把图2的机制示意当成误差或加速效果的测量。

本条仅增加原文链接与说明，不上传或提取图片，不改变图3暂缓状态，也不增加图库数量。

已区分三份固定来源：8页作者稿与16页arXiv v2使用Physics-Inspired长标题，7页合作者稿使用目录中的Physics-Constrained会议标题。合作者出版列表将7页稿关联到会议DOI，但未核实与出版社最终版字节、图号或排版相同。仅arXiv v2已核实CC BY 4.0；两份作者稿的原图再分发许可未确认，不移用许可。此项仅核对版本、图注页与许可边界，不代表逐图独审通过或全篇研究完成。三版F3均保留暂缓：机制示意与传输矩阵训练/投影数值示例混合，不能因无坐标轴而判定为纯非实验图。F1/F2及第三方元素也未在此前项中获准公开，SP2RINT目前不收录非实验原图。已取得并按精确arXiv v2重新核对F9–F12，独立实验图轨新增4张：[F9/F10超参数双轴](../docs/experimental-sensitivity-reliability.md#sp2rint-f9)（保留图注选择与可见峰值不一致）、[F11规模与理想并行](../docs/experimental-cost-continued.md#sp2rint-f11)、[F12逐层误差](../docs/experimental-sensitivity-reliability.md#sp2rint-f12)。计入固定样本的实验轨，不改变非实验覆盖。 另收录同版 [F5 patch误差与耗时](../docs/experimental-sensitivity-reliability.md#sp2rint-f5)、[F6空间场](../docs/experimental-validation.md#sp2rint-f6)、[F7下采样与目标对照](../docs/experimental-sensitivity-reliability.md#sp2rint-f7)、[F8迁移训练曲线](../docs/experimental-time.md#sp2rint-f8)，另收录同版 [F13–F16空间场与位置切片](../docs/experimental-validation.md#sp2rint-f13)，同版实验12张（F5–F16）；F1–F4仍仅提供原文定位，其中F3/F4含混合机制与数值示例。

- [8页作者稿](https://scopex-asu.github.io/files/publications/ONN_DAC2026_Gu.pdf)：SP2RINT: Spatially-Decoupled Physics-Inspired ProgRessive INverse OpTimization for Scalable, PDE-Constrained Meta-Optical Neural Network Training。F1/F2/F3分别位于PDF物理页2/4/5。
  SHA-256：`2d7fb0a954ef4fd670b204989e2cc2f0f5bb67139e633e51255e622f1bc0a215`。
- [16页 arXiv v2](https://arxiv.org/pdf/2505.18377v2)：SP2RINT: Spatially-Decoupled Physics-Inspired ProgRessive INverse OpTimization for Scalable, PDE-Constrained Meta-Optical Neural Network Training。F1/F2/F3分别位于PDF物理页3/7/8。
  SHA-256：`436959b85f444c52532879c8adaba8e86525e0c7f27a104be20daae1dec6a463`。
- [7页合作者会议标题稿](https://tsung-wei-huang.github.io/papers/2026-DAC-SP2RINT.pdf)：SP2RINT: Spatially-Decoupled Physics-Constrained ProgRessive INverse OpTimization for Diffractive Optical Neural Network Training。F1/F2/F3分别位于PDF物理页2/4/4。
  SHA-256：`e7316b48fe9fb9ed57e2710d0bdfed28d7a0da5dbebe83949bbfccb9377b7101`。

[arXiv v2许可来源](https://arxiv.org/abs/2505.18377v2)链接到[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；此许可不自动覆盖另两份稿件。[合作者出版列表](https://tsung-wei-huang.github.io/publications/)关联会议DOI `10.1145/3770743.3804033`，不是出版社最终版等同性证明。

作者姓名按各PDF保留：16页v2为Zhaoran Huang，8页及7页稿为Rena Huang；不据此自动合并姓名。上述页码是各PDF物理页，不可互换。

## TRACE: Learning to Compute on Circuit Graphs
研究对象：EDA工具与电路设计表示 / TRACE电路图表示学习模型

[原文来源](https://arxiv.org/pdf/2509.21886v3)
来源为作者预印本，首页会议名和ACM DOI为占位符；不能据此确认正式DAC出版版。稳定目录ID并非出版资格证明。

[查看3个已收录图示条目](../gallery/papers/dac-2026-trace.md) · [F4 逻辑层级分组的模型预测误差](../docs/experimental-validation.md#trace-f4)（同版独立实验轨；表4–6保留原文定位，不按图纳入）。

## ZK-Flex: A Flexible and Scalable Framework for Accelerating Zero-Knowledge Proofs
研究对象：专用加速器与可重构/存内计算平台 / ZK-Flex可重构证明生成加速器

[原文来源](https://arxiv.org/pdf/2606.03046v1)
收录F4/F6/F7三张原图和F2 Step1–3、F3(a–c)两个机制子区域（非整图）；排除运行时间与面积结果。原混合整图仍暂缓。子区域由留存PNG恢复，原PDF摘要仅继承历史记录，本次未重新读取或渲染原PDF。

[查看5个已收录图示条目](../gallery/papers/dac-2026-zkflex.md) · [F8 多指标求值、消融与规模扫描](../docs/experimental-cost-continued.md#zkflex-f8)（同版独立实验轨，现已重新取得并核对源PDF摘要；F1–F3的混合内容不按纯机制整图纳入）。

## Concord: Rethinking Distributed Coherence for Software Caches in Serverless Environments
研究对象：文件、存储与缓存软件 / Concord分布式软件缓存

[原文来源](https://iacoma.cs.uiuc.edu/iacoma-papers/hpca25_1.pdf)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

<a id="reading-guide-hpca-2025-lmi"></a>

## Let-Me-In: (Still) Employing In-pointer Bounds Metadata for Fine-grained GPU Memory Safety
研究对象：内存保护与资源隔离构件 / LMI GPU指针边界保护构件

[原文来源](https://seonjinna.github.io/assets/pdf/LMI_hpca25.pdf)
原文链接读图指南：以下图号与物理页仅针对14页作者PDF，不推定与其他版次相同。

- [F3（物理p6）](https://seonjinna.github.io/assets/pdf/LMI_hpca25.pdf#page=6)：先看同一 warp 的不同线程如何请求不同大小的堆空间，再问分配器必须保留哪一线程对应哪一段空间。这是变长分配的代码／行为示例，不是分配开销测量。

本轮核对可读正文、图注与PDF页定位，未完成新的逐图视觉审核；这里只提供非实验图的入口，不表示全篇已审，不收录图片或PDF，也不改变许可记录。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

<a id="reading-guide-hpca-2025-mascot"></a>

## MASCOT: Predicting Memory Dependencies and Opportunities for Speculative Memory Bypassing
研究对象：CPU/GPU处理器与执行构件 / MASCOT CPU内存依赖预测器

[原文来源](https://webs.um.es/aros/papers/pdfs/kmose-hpca25.pdf)
原文链接读图指南：以下图号与物理页仅针对13页作者PDF，不推定与其他版次相同。

- [F3（物理p4）](https://webs.um.es/aros/papers/pdfs/kmose-hpca25.pdf#page=4)：沿错误依赖预测后的非依赖条目分配，追踪更高上下文如何改变下一次预测。区分预测器状态更新与准确率评估；示例不是对任意程序的准确率保证。

本轮核对可读正文、图注与PDF页定位，未完成新的逐图视觉审核；这里只提供非实验图的入口，不表示全篇已审，不收录图片或PDF，也不改变许可记录。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

<a id="reading-guide-hpca-2025-pimnet"></a>

## PIMnet: A Domain-Specific Network for Efficient Collective Communication in Scalable PIM
研究对象：互连、网络接口与数据通路 / PIMnet分层片内/封装互连

[原文来源](https://bu-icsg.github.io/publications/2025/PIMnet_HPCA_2025.pdf)
原文链接读图指南：以下图号与物理页仅针对16页作者PDF，不推定与其他版次相同。

- [F1（物理p2）](https://bu-icsg.github.io/publications/2025/PIMnet_HPCA_2025.pdf#page=2)：先认普通 DIMM、PIM DIMM 与内部 PIM bank 的层级，定位主机参与的通信路径。这是背景 UPMEM 系统，不把它误称为论文提出的 PIMnet 完整互连。

本轮核对可读正文、图注与PDF页定位，未完成新的逐图视觉审核；这里只提供非实验图的入口，不表示全篇已审，不收录图片或PDF，也不改变许可记录。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

<a id="reading-guide-hpca-2025-quclear"></a>

## QuCLEAR: Clifford Extraction and Absorption for Quantum Circuit Optimization
研究对象：编译器、语言与中间表示 / QuCLEAR量子电路编译工具链

[原文来源](https://arxiv.org/pdf/2408.13316v2)
原文链接读图指南：使用15页 arXiv:2408.13316v2（2025年2月22日），保留 HPCA 2025 目录身份；下列图号与物理页只针对 v2，不认定与会议文件排版或字节相同。按电路示例 → 吸收条件 → 工具链分工阅读。

- [F2（物理第3页）](https://arxiv.org/pdf/2408.13316v2#page=3)，配合[§III 续文（物理第4页）](https://arxiv.org/pdf/2408.13316v2#page=4)：同一四量子比特例子最初测量 XXZZ。Clifford extraction 使第二个 Pauli rotation 的字符串 YYXX 变为 YYII，正文给出的 CNOT 数由12减到8；再把尾部 Clifford 吸收到观测量中，改测 ZIXZ，示例剩4个 CNOT。12→8→4 只是这些示例电路的计数，不是普遍性能保证。提取后若保留尾部 Clifford，完整电路仍保持原酉变换；吸收并省去尾部后，保留的是相应目标观测量的期望，不要求剩余电路产生相同状态向量。
- [F5（物理第4页）](https://arxiv.org/pdf/2408.13316v2#page=4)：上部 (a) 将尾部 Clifford 对 Pauli observable 的作用写成共轭变换，改测新的 observable；下部 (b) 针对尾部 CNOT network，用经典映射处理计算基测量概率。两种读出任务的条件不同，不能把概率重新映射说成任意量子全态都可由测量结果恢复。
- [F6／§IV（物理第5页）](https://arxiv.org/pdf/2408.13316v2#page=5)：沿 CE → CA-Pre → 量子设备执行／测量 → CA-Post 分清责任。CE 把输入拆成优化后的电路及尾部 Clifford；CA-Pre 根据读出任务更新 observable 并准备测量基；执行后的 CA-Post 对应原／新 observable，或处理尾部 CNOT network 导致的概率映射。图示的是编译与执行前后处理的工作流，不是量子设备内部硬件拓扑。

读图问题：少做的设备门去了哪里，为什么要换 observable？在 F2/F5 中分别找电路化简和尾部操作的经典吸收；不能只删除尾部而保持所有读出解释不变。再对照 [TUSQ F5 指南](#reading-guide-isca-2026-tusq)：TUSQ 在经典模拟器中沿状态树应用逆门、复用共享前缀；QuCLEAR 则改写交给量子设备的电路与读出处理。两者都减少重复或可转移的工作，但操作层次不同，不是同一种状态恢复，也不能直接比较示例门数与模拟器运行时间。

本条仅提供原创说明与原文深链，不上传图像、PDF 或实验图，不把代码许可用于论文图像。保留原有许可字段与版本身份，不增加图库条目或固定样本原图覆盖数。

<a id="reading-guide-hpca-2025-row"></a>

## No Rush in Executing Atomic Instructions
研究对象：CPU/GPU处理器与执行构件 / CPU原子RMW执行与竞争预测构件

[原文来源](https://webs.um.es/aros/papers/pdfs/aasgharzadeh-hpca25.pdf)
原文链接读图指南：以下图号与物理页仅针对13页作者PDF，不推定与其他版次相同。

- [F3（物理p3）](https://webs.um.es/aros/papers/pdfs/aasgharzadeh-hpca25.pdf#page=3)：沿无栅栏原子 fetch-and-increment 的队列与执行路径，区分指令提交和内存侧操作。图注明确这是 Free Atomics 参考机制，不是 ROW 最终设计的完整图或实测时间线。

本轮核对可读正文、图注与PDF页定位，未完成新的逐图视觉审核；这里只提供非实验图的入口，不表示全篇已审，不收录图片或PDF，也不改变许可记录。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

图级练习补充：[Free Atomics（ISCA 2022）F11，物理p8](https://webs.um.es/aros/papers/pdfs/aasgharzadeh-isca22.pdf#page=8) 先认出 AQ → [RoW（HPCA 2025）F3，物理p3](https://webs.um.es/aros/papers/pdfs/aasgharzadeh-hpca25.pdf#page=3) 看加锁／解锁路径 → [F7，物理p6](https://webs.um.es/aros/papers/pdfs/aasgharzadeh-hpca25.pdf#page=6) 追锁定与就绪检测窗口 → [F8 与 §IV-C，物理p7](https://webs.um.es/aros/papers/pdfs/aasgharzadeh-hpca25.pdf#page=7) 检查 Core 0 在 T4 收到失效时 AQ 已空的示例。问：队列是否还有条目，与此时是否仍需要处理一致性事件，是同一个判断吗？用图中事件与正文回答，不把示意的 T4 当成普遍时延保证。两篇来源分别保留，采用此前已核验的图级记录；本补记未重新下载、未新增视觉审核或收录图片。

<a id="reading-guide-hpca-2025-vrpipe"></a>

## VR-Pipe: Streamlining Hardware Graphics Pipeline for Volume Rendering

已另收录 [arXiv v1 的 16 张数据原图（F1、F5–F11、F16–F23）及许可](../experimental/credits-hpca-2025-vrpipe.md)，其中 F1 是规格数据而非实测；与下面的作者主页 PDF 不是同一字节版本，不混用证据。 现同一 v1 也收录 [6 张非实验原图（F2、F4、F12–F15）](../gallery/papers/hpca-2025-vrpipe.md)，F3 引自 NVIDIA 材料，仅作原文链接。
研究对象：CPU/GPU处理器与执行构件 / VR-Pipe GPU固定功能图形流水线

[原文来源](https://yong2355.github.io/assets/pdf/hpca25-vr-pipe.pdf)
原文链接读图指南：以下图号与物理页仅针对14页作者PDF，不推定与其他版次相同。

- [F2（物理p2）](https://yong2355.github.io/assets/pdf/hpca25-vr-pipe.pdf#page=2)：沿顶点着色、光栅化、片段着色与光栅操作识别渲染阶段，问哪些工作可编程、哪些由固定功能承担。这是 OpenGL 背景流水线，不把全部阶段当成 VR-Pipe 新增模块。

本轮核对可读正文、图注与PDF页定位，未完成新的逐图视觉审核；这里只提供非实验图的入口，不表示全篇已审，不收录图片或PDF，也不改变许可记录。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

<a id="reading-guide-hpca-2026-accelflow"></a>

## AccelFlow: Orchestrating an On-Package Ensemble of Fine-Grained Accelerators for Microservices
研究对象：专用加速器与可重构/存内计算平台 / AccelFlow封装内加速器编排平台

[原文来源](https://iacoma.cs.uiuc.edu/iacoma-papers/hpca26_1.pdf)
原文链接读图指南：使用 Illinois IACOMA 实验室的17页 HPCA 2026作者 PDF，以下为该文件物理页；保留既有来源身份与许可标签。

- [F6（物理第4页）](https://iacoma.cs.uiuc.edu/iacoma-papers/hpca26_1.pdf#page=4)：辨认目标平台中的核心、加速器、队列、ATM 与 A-DMA。这是论文设想的处理器组织，不是运行模拟器的宿主硬件。
- [F8／§V.2（物理第8页）](https://iacoma.cs.uiuc.edu/iacoma-papers/hpca26_1.pdf#page=8)：输出 dispatcher 先推进 Position Mark（PM），按需解析分支并更新 PM，再判断 End Trace?。未结束则按 PM 转发；结束但尾部含 ATM 地址时，加载后续 trace，再进入转发路径。只有结束且没有 ATM 地址，才安排 A-DMA 将结果写入内存；搬运完成后通知 CPU 并清除输出队列项。
- [F10（同为物理第8页）](https://iacoma.cs.uiuc.edu/iacoma-papers/hpca26_1.pdf#page=8)：把 F8 的动作对应到结构，找到输出队列、output dispatcher、ATM 与 A-DMA；区分读后续 trace、移动数据和发通知的责任。

读图问题：结束当下 trace 就一定通知 CPU 吗？不一定，尾部 ATM 地址可以接上后续 trace；最终返回分支也要等结果搬运完成。再结合[§IV（物理第5页）](https://iacoma.cs.uiuc.edu/iacoma-papers/hpca26_1.pdf#page=5)区分正常完成通知与异常：前者是用户级、非中断通知，不能和发生异常时中断 CPU、交给 OS 的路径混读。

对照已有 [XRT 指南](#reading-guide-atc2025-xrt)：XRT 追踪单次已接受的加速任务完成记录，由本地 scheduler 找到应恢复的线程；这里追踪加速器 trace 的续接、结果写回与最终 CPU 通知。两者的完成范围和控制责任不同，不能仅因都有通知箭头就视为相同实现。

本条仅增加原文链接与原创解读，不上传图片或PDF，不收实验图，不变更图库与固定样本原图计数。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

<a id="reading-guide-hpca-2026-bard"></a>

## BARD: Reducing Write Latency of DDR5 Memory by Exploiting Bank-Parallelism
研究对象：缓存、地址转换与DRAM系统 / BARD LLC写回管理构件

[原文来源](https://fast.cc.gatech.edu/papers/HPCA_2026_3.pdf)
原文链接读图指南：使用 GaTech 作者实验室的15页 HPCA 2026 PDF，以下为该文件物理页；机制正文是 §IV「Bank-Aware Replacement Decisions (BARD)」，保留既有来源身份。

- [F7(a)(b)（物理第6页）](https://fast.cc.gatech.edu/papers/HPCA_2026_3.pdf#page=6)：先由地址映射得到 DRAM bank ID，再索引 LLC 内的 BLP-Tracker 位。LLC 发出写回后置位；子通道所有位均为1时自清零。它据近期写回估计 bank 是否有待处理写请求，不是读取内存控制器 WRQ 得到的精确状态。
- [F8：BARD-E（同页）](https://fast.cc.gatech.edu/papers/HPCA_2026_3.pdf#page=6)：原 LRU 是红色脏行，按 tracker 跳过红、蓝两行，选择绿色脏行为 victim。绿色行离开 LLC，并作为写回进入 WRQ；找不到合适的替代脏行时，回到原 LRU victim。
- [F9：BARD-C（同页）](https://fast.cc.gatech.edu/papers/HPCA_2026_3.pdf#page=6)结合[物理第7页的 §IV-C 正文](https://fast.cc.gatech.edu/papers/HPCA_2026_3.pdf#page=7)：红色干净 victim 静默驱逐，不触发 DRAM 写。绿色脏行则复制内容形成另一个写回请求，清除 dirty bit 后仍留在 LLC；不能把“写回”一律理解为“驱逐”。第7页的实验图不在本指南范围内。

读图练习：哪一行离开 LLC，哪一行写回后仍保留？分别标出 F8 的绿色 victim、F9 的红色 victim 与绿色清洗对象，再检查哪一个动作产生 WRQ 请求。这里讨论的是 LLC／DRAM 的硬件缓存行，不是文件系统缓存或文件持久化。

本条仅提供原创说明与原文链接，不上传图片或PDF，不更改许可、图库或固定样本计数。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

## Fully Parallelized BP Decoding for Quantum LDPC Codes Can Outperform BP-OSD
研究对象：量子纠错解码算法与软件 / BP-SF量子LDPC解码器

[原文来源](https://arxiv.org/pdf/2507.00254v3)
BP-SF · arXiv v3固定版本；不独立断言正式会议身份或出版商版本一致。F1/F4为非实验图；F2/F3/F5–F17为实验图。v3不是最新版。

[查看2个已收录图示条目](../gallery/papers/hpca-2026-bpsf.md) · [F2未收敛率](../docs/experimental-validation.md#bpsf-f2) · [F3精确率和召回率](../docs/experimental-validation.md#bpsf-f3) · [F12复杂度](../docs/experimental-sensitivity-continued.md#bpsf-f12) · [F13条件时延](../docs/experimental-sensitivity-continued.md#bpsf-f13) · [F14均值曲线](../docs/experimental-time.md#bpsf-f14) · [F15 CPU长尾](../docs/experimental-time.md#bpsf-f15) · [F16 GPU估计长尾](../docs/experimental-time.md#bpsf-f16) · [F5–F11与F17误差率系列](../docs/experimental-sensitivity-reliability.md#bpsf-f5)（同版共15张实验图；F1/F4非实验计数不变）。

<a id="reading-guide-hpca-2026-dsassassin"></a>

## DSAssassin: Cross-VM Side-Channel Attacks by Exploiting Intel Data Streaming Accelerator
研究对象：内存保护与资源隔离构件 / DSA共享资源隔离边界

[原文来源](https://i.benx.dev/assets/hpca26dsassassin.pdf)
原文链接读图指南：以下图号与物理页仅针对15页作者PDF，不推定与其他版次相同。

- [F1（物理p3）](https://i.benx.dev/assets/hpca26dsassassin.pdf#page=3)：先定位 CPU、DSA、地址翻译与 PCIe 路径，区分提交描述符和处理内存请求的角色。架构概览用于认识组件边界，不是攻击成功率或安全性验证。

本轮核对可读正文、图注与PDF页定位，未完成新的逐图视觉审核；这里只提供非实验图的入口，不表示全篇已审，不收录图片或PDF，也不改变许可记录。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

<a id="reading-guide-hpca-2026-nugget"></a>

## Nugget: Portable Program Snippets
研究对象：程序与网络分析、测试、追踪工具 / Nugget可移植程序片段工具链

[原文来源](https://arxiv.org/pdf/2509.02873v2)
原文链接读图指南：本小节只使用 arXiv:2509.02873v2 的 [§3 与 F1 图注](https://arxiv.org/html/2509.02873v2#S3)，保留目录的正式 HPCA 论文身份；不把 arXiv 页首元数据题名替换为正式题名，也不据此认定两版排版或字节相同。

- F1 是程序片段采样工作流：先区分通常只需一次的准备与区间分析，以及可以重复的样本生成与验证。验证不理想时回到样本重选，不把每次验证都画成必然重跑准备阶段，也不把这张流程图当作仿真器硬件结构或性能曲线。
- 读图问题：如果当前样本未通过所需验证，应回到哪一段，哪些前期工作通常可以保留？沿图中的反馈关系回答，再用 §3 的说明核对。

本轮使用已核验的图注与出处编写静态入口，未下载PDF或重新视觉审核，不嵌入图片，不改变第三方素材的暂缓审核状态或现有许可记录，也不增加原图数量。

非实验 F1 含单独图标，仍仅原文链接；本次取得同版 arXiv v2 PDF，F2–F11（十张实验原图） 可在[独立实验轨](../docs/experimental-cost-continued.md#nugget-f2)查看原图及署名。并不增加固定样本非实验覆盖。

跨论文对照：[LoopPoint TACO 2026扩展版原图F2/F4](../gallery/papers/taco-2026-looppoint.md)。Nugget F1 先问样本如何生成、验证及重选；LoopPoint F2 区分代表区间选择与模拟执行，F4 则说明 ROIperf 如何在真实机器上划定测量起止。两者不是同一工具，也不假定验证对象与指标相同；测量边界示意不等于性能结果。LoopPoint 为固定100篇之外的补充，本篇目前仅在独立实验轨收录 F2–F11（十张实验原图）。

## SAGe: A Lightweight Algorithm-Architecture Co-Design for Mitigating the Data Preparation Bottleneck in Large-Scale Genome Sequence Analysis
研究对象：专用加速器与可重构/存内计算平台 / SAGe基因组数据解压加速平台

[原文来源](https://arxiv.org/pdf/2504.03732v4)
SAGe · arXiv v4固定版本；源PDF哈希与既有许可记录匹配；不独立断言正式会议身份或出版商版本一致。收录F3/F5/F6/F8/F9/F11/F12；F2含仪器照片，保持原文链接 [F2](https://arxiv.org/pdf/2504.03732v4#page=3)，不作为体系结构原图；其余实验图独立归轨。

[查看7个已收录图示条目](../gallery/papers/hpca-2026-sage.md)；独立实验轨：[F4/F13/F14/F15](../docs/experimental-sensitivity-continued.md#sage-f4)、[F16](../docs/experimental-cost-continued.md#sage-f16)、[F18](../docs/experimental-components-continued.md#sage-f18)（6张原图，含理想基线、阶段与端到端吞吐量、规模变化、能耗及离线时间）。 另收录 [F7](../docs/experimental-validation.md#sage-f7)、[F10](../docs/experimental-validation.md#sage-f10) 的数据特征分布与 [F17](../docs/experimental-components-continued.md#sage-f17) 的累积优化分解；另收录 [F1](../docs/experimental-time.md#sage-f1) 的瓶颈对比时间线；同版实验轨合计10张，与7张非实验原图分轨，F2只保留原文链接。

<a id="reading-guide-hpca-2026-salt"></a>

## SALT: Track-and-Mitigate Subarrays, Not Rows, for Blast-Radius-Free Rowhammer Defense
研究对象：缓存、地址转换与DRAM系统 / SALT DRAM子阵列刷新构件

[原文来源](https://fast.cc.gatech.edu/papers/HPCA_2026_1.pdf)
原文链接读图指南：以下图号与物理页仅针对16页作者PDF，不推定与其他版次相同。

- [F4（物理p6）](https://fast.cc.gatech.edu/papers/HPCA_2026_1.pdf#page=6)：沿单个子阵列的 ACtr、BPtr 与刷新动作，追问收到 ABO 后由哪个状态选择待刷新的 bundle、哪个状态继续推进。这里是控制机制示意，不是防护效果测量。

本轮核对可读正文、图注与PDF页定位，未完成新的逐图视觉审核；这里只提供非实验图的入口，不表示全篇已审，不收录图片或PDF，也不改变许可记录。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

<a id="reading-guide-hpca-2026-tracertl"></a>

## TraceRTL: Agile Performance Evaluation for Microarchitecture Exploration
研究对象：模拟器与仿真平台 / TraceRTL trace驱动RTL性能模型与加速评估平台

[原文来源](https://tutorial.xiangshan.cc/hpca26/slides/tracertl_hpca2026.pdf)
原文链接读图指南：以下使用 XiangShan 站的15页 HPCA 2026版，图号与物理页仅对应这份文件；不与另一个17页 TBench 期刊版混用，也不声称两版字节相同。

- [F2／§IV-A（物理第4页）](https://tutorial.xiangshan.cc/hpca26/slides/tracertl_hpca2026.pdf#page=4)：目标 RTL 的分支预测器提出请求区间 [0x100,0x110)，TraceReader 从记录中提供连续区间 [0x100,0x10c)。取交集后送往 RTL backend 的是 PC 0x100、0x104、0x108；记录中的下一条 0x200 不在请求范围内。这个基础示例不表示能模拟任意错误路径；正文指出起点不匹配时交集为空，并在 §IV-A3 给出改进。
- [F7／§V（物理第8页）](https://tutorial.xiangshan.cc/hpca26/slides/tracertl_hpca2026.pdf#page=8)：区分较早的原型、trace-driven 仿真与性能反馈循环，以及后续功能验证、execution-driven 仿真与进一步迭代。早期性能探索不等于完整功能正确性验证，F7 是开发流程示意而非性能结果图。

读图问题：哪一部分决定请求区间，哪一部分供应数据？沿分支预测器 → 取指请求 → TraceReader → 区间交集追踪，再检查 backend 实际收到哪些指令；不要把记录中“下一条”直接当作当前请求内的指令。

对照 [Assassyn F9](../gallery/papers/isca-2025-assassyn.md#f9)／[F10](../gallery/papers/isca-2025-assassyn.md#f10)：那里区分生成的 Rust 仿真器与 SystemVerilog RTL；这里区分目标 RTL 的请求行为、trace 数据供应和评估流程，不把 RTL 当作模拟器的宿主，也不暗示两篇使用相同实现。

本条只提供原创说明与原文链接，不上传图片或PDF。期刊版的文章与单图许可须按各自范围独立核验，不能移用于本 HPCA 版；本条不作新的图片再分发授权判断，图库与固定样本原图计数不变。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

整篇延伸：[TraceRTL F1–F16：接口、验证与设计趋势](../docs/reading-tracertl-figures.md)。使用同一15页会议版；保留上面的 F2／F7 短读，并明确本次逐图渲染核验的限制。

<a id="reading-guide-ipdps2025-citroen"></a>

## Leveraging Compilation Statistics for Compiler Phase Ordering
研究对象：编译器、语言与中间表示 / CITROEN编译遍序调优工具

[原文来源](https://eprints.whiterose.ac.uk/id/eprint/224241/1/ipdps25-1.pdf)
原文链接读图指南：保留 IPDPS 2025 论文身份（DOI 10.1109/IPDPS64566.2025.00054）及既有 White Rose 来源。本指南另用13页作者版《Leveraging Compilation Statistics for Compiler Phase Ordering》，以下均为该版物理页；不混用带封面的14页 White Rose 文件，也不假定两者字节相同。建议 F2 → F5 → F4，先看遍序动机，再追候选与实测反馈。

- [F2（作者版物理第2页）](https://zwang4.github.io/publications/ipdps25-1.pdf#page=2)：cBench 的 telecom_gsm 示例中，mem2reg 后接 SLP 可完成所示向量化，而在两者间插入 instcombine 后未向量化。它说明特定代码里 pass 的相互作用，是动机示例，不是汇总性能结果；不能推广为 instcombine 总会妨碍向量化。
- [F5／§III-B（物理第4页）](https://zwang4.github.io/publications/ipdps25-1.pdf#page=4)：从当前已找到的最优组合 A:a、B:b 出发，一支只改 A 并固定 B，另一支只改 B 并固定 A。正文中 m 个模块各生成 q 个候选序列，m×q 描述这一轮候选配置的生成数量；不是各模块选择的笛卡尔乘积，也不是运行二进制测时的次数，不额外断言去重后的唯一组合数。
- [F4／§III-B–C（物理第4页）](https://zwang4.github.io/publications/ipdps25-1.pdf#page=4)：把图与正文合读：候选序列先用于编译并收集统计，代价模型据统计预测性能及不确定性，acquisition function 再选择要查询的配置。被选中的配置进入 Task Function，运行生成的二进制取得执行时间，然后反馈更新训练数据、代价模型与候选生成器。编译统计是特征，预测不是测量；进入候选池不表示已逐个运行。

读图问题：本轮哪条反馈路径第一次携带新测得的运行时间？从 Task Function 实际运行之后的输出开始追到 Update／Training set，而不是从 Surrogate model 的预测输出开始；模型已有训练数据不等于新候选也已测时。可对照 [DCO-3D 指南](#reading-guide-dac-2025-dco)：两者都应分清预测与观测，但 DCO-3D 把预测拥塞用于可微优化，CITROEN 用预测及不确定性挑选下一次实测配置，不能视为同一反馈机制。

本条仅提供原创说明和作者原文深链，不复制代码片段、图像或 PDF，不收录实验图；原许可字段、图库计数及固定100篇身份均不变。

<a id="reading-guide-ipdps2025-falcon"></a>

## Accelerating Tensor-train Decomposition on Graph Neural Networks
研究对象：机器学习训练与推理系统 / FALCON张量分解GNN训练框架

[原文来源](https://issl-uk.com/publication/ipdps25/ipdps25.pdf)
原文链接读图指南：以下图号与物理页仅针对12页作者PDF，不推定与其他版次相同。

- [F6（物理p4）](https://issl-uk.com/publication/ipdps25/ipdps25.pdf#page=4)：先区分一次性的图预处理与反复运行的训练流程，再定位 TT 嵌入表及其更新。问重排输入与训练梯度分别发生在哪里；流程中的数据变换不是性能曲线。

本轮核对可读正文、图注与PDF页定位，未完成新的逐图视觉审核；这里只提供非实验图的入口，不表示全篇已审，不收录图片或PDF，也不改变许可记录。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

<a id="reading-guide-ipdps2025-xtask"></a>

## Optimizing Fine-Grained Parallelism Through Dynamic Load Balancing on Multi-Socket Many-Core Systems

现已通过正常 HTTPS 获取精确 arXiv v2 PDF，并收录 [10 张数据原图（F1、F3–F11）及逐图来源](../experimental/credits-ipdps2025-xtask.md) 和 [F2 队列组织原图](../gallery/papers/ipdps2025-xtask.md#f2)。下方为此前未取得 PDF 时的 HTML 导读记录，非当前来源状态；正式会议版字节一致性仍未断言。
研究对象：运行时与调度系统 / XTask/XGOMP OpenMP任务运行时

[原文来源](https://datasys.cs.iit.edu/publications/2025_IPDPS-gnu-xtask-paper.pdf)
原文链接读图指南：保留 IPDPS 2025 目录身份及既有会议来源；本次解读依据 arXiv:2502.05293v2（2025年3月19日）的官方 HTML，不断言与会议版字节或图号相同。

[阅读 v2 图2及 §II-B XQueue](https://arxiv.org/html/2502.05293v2)：图注说明四核系统中的 Pi 为生产者、Ci 为消费者。队列按目标消费者组织：Pi 写自己的 Master，或写另一 worker 中专供 Pi 投递的 Auxiliary。不能把这些跨 worker 的辅助队列统称为生产者本地队列。每条队列的项目是任务指针，SPSC 的读写双方须分别辨认。

Ci 取任务时先查自己的 Master，空了才查自己的 Auxiliary，取到后直接执行；不存在先把任务搬到某个全局 Master 再统一消费的步骤。生产者从 Master 开始轮转选择投递队列，若选中的队列已满，则立即执行该任务。图2是组织与访问关系示意，不是相邻图1的运行时间比较，也不是图3的负载测量。

读图问题：若 Pi 把任务交给另一 worker 的 Ci，任务指针进入谁的哪一条队列，Ci 怎样取得它？沿生产者 → 目标消费者所属的专用 Auxiliary → 消费者追踪，再用“先 Master、后 Auxiliary”核对读取次序，不把队列名称误读成全局主线程。

获取与收录边界：本次正常 PDF 下载在代理隧道阶段返回403，未收到 PDF 字节，因此没有核验 PDF 哈希、实际裁图边界或逐图第三方素材。本条仅根据可读 HTML 写说明，未提取或上传图2、任何实验图或 PDF；也不声称重新核验了 PDF 物理页。HTML 标有 CC BY 4.0，但不能替代本批未完成的文件与图片核验；现有许可字段和原图库计数不变。

<a id="reading-guide-ipdps2026-evalnet"></a>

## EvalNet: A Practical Toolchain for Generation and Analysis of Extreme-Scale Interconnects
研究对象：程序与网络分析、测试、追踪工具 / EvalNet网络拓扑生成与分析工具链

[原文来源](https://spcl.ethz.ch/Publications/.pdf/besta-evalnet.pdf)
原文链接读图指南：保留 IPDPS 2026 正式来源（[DOI 10.1109/IPDPS65963.2026.00072](https://doi.org/10.1109/IPDPS65963.2026.00072)），另用 [arXiv:2105.12663v5](https://arxiv.org/abs/2105.12663v5) 的 55 页阅读版。以下所有图号与物理 PDF 页码仅针对 v5，未认定它与 15 页会议版相同，不混用两版图号、页码或许可。

建议选 Slim Fly，按 F2 → F1 → F3 阅读：先确定网络抽象保留什么，再追踪它进入工具链的位置，最后选择一个可评估的问题。

- [F2：拓扑导航（v5 物理第 3 页）](https://arxiv.org/pdf/2105.12663v5#page=3)。找到 Slim Fly，并结合本页网络模型理解输入：路由器抽象为点，路由器间全双工物理链路抽象为无向边，服务器作为端点隐含建模。问“这个点是路由器还是服务器”，避免把网络图直接当成完整机器部署图。
- [F1：工具链总览（v5 物理第 2 页）](https://arxiv.org/pdf/2105.12663v5#page=2)。从拓扑生成开始追踪所选网络，区分直接对图进行路径分析，与通过转换接口交给外部工具进行流级或包级模拟。EvalNet 连接这些评估环节，不应把整套工具链说成一个新包级模拟器。
- [F3：指标导航（v5 物理第 4 页）](https://arxiv.org/pdf/2105.12663v5#page=4)。先选“两个路由器之间有多少条最短路径”作为图分析问题，再与“给定工作负载下的吞吐量”区分；后者需要明确流量和评估方法，可沿 F1 的外接流级或包级模拟路径追问。F3 列出可评估指标及用途，不是各拓扑的成绩或性能排名。

读者练习：为 Slim Fly 写下一个输入抽象、一个工具链入口和一个指标，并说明得到它需要图分析还是带工作负载的模拟。只有先区分问题与方法，才适合讨论结果；这些导航图本身不提供实验成绩。

权利边界：arXiv 的非独占分发许可不是图库再分发许可，不能用软件许可替代论文图像授权。本条只链接原文并提供原创说明，不上传任何图片或 PDF，不增加论文条目或原图库图数。

<a id="reading-guide-ipdps2026-move-brain"></a>

## I Like To Move It – Computation Instead of Data in the Brain
研究对象：模拟器与仿真平台 / MSP分布式脑结构可塑性模拟器

[原文来源](https://arxiv.org/pdf/2509.26193v2)
原文链接读图指南：以下图号与物理页仅针对12页arXiv:2509.26193v2，不推定与其他版次相同。

- [F1（物理p3）](https://arxiv.org/pdf/2509.26193v2#page=3)：从第一个进程的视角辨认分布式树如何组织，区分树节点及其进程归属。图用简化的二叉树说明数据结构，不应按题名把它读成生物神经元连接图。

本轮核对可读正文、图注与PDF页定位，未完成新的逐图视觉审核；这里只提供非实验图的入口，不表示全篇已审，不收录图片或PDF，也不改变许可记录。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

## ucTrace: A Multi-Layer Profiling Tool for UCX-driven Communication
研究对象：程序与网络分析、测试、追踪工具 / ucTrace UCX通信剖析工具

[原文来源](https://arxiv.org/pdf/2602.19084v1)
图像来自13页arXiv v1作者稿；元数据备注写11页，但PDF含参考文献共13页。以PDF和citation_author中的5位作者署名，不使用网页简介错误的作者人数。 本图库当前收录2张非实验图：F1、F2。 独立实验轨另收录同一精确PDF的[F5通信矩阵与进程图](../docs/experimental-components-continued.md#uctrace-f5)、[F6矩阵通信模式](../docs/experimental-components-continued.md#uctrace-f6)及[F7 NUMA配置对照](../docs/experimental-validation.md#uctrace-f7)，这些是ucTrace采样对应的实证通信图，并非硬件拓扑或额外非实验图。 另收录[F4 eager/RNDV传输分解](../docs/experimental-components-continued.md#uctrace-f4)和[F8 GROMACS多配置通信图](../docs/experimental-sensitivity-continued.md#uctrace-f8)；F3混合界面截图仍只作[原文定位](https://arxiv.org/pdf/2602.19084v1#page=4)。

[查看2个已收录图示条目](../gallery/papers/ipdps2026-uctrace.md)

## High-performance Vector-length Agnostic Quantum Circuit Simulations on ARM Processors
研究对象：模拟器与仿真平台 / Qsim-SVE量子状态向量模拟器

[原文来源](https://arxiv.org/pdf/2602.09604v3)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

[查看4个已收录图示条目](../gallery/papers/ipdps2026-vla-quantum.md) · [F2自动向量化与非向量化时间](../docs/experimental-cost-continued.md#vla-quantum-f2) · [F6随qubit规模变化的实测时间与组内加速比](../docs/experimental-sensitivity-continued.md#vla-quantum-f6)。同一作者稿，实验轨独立。 另见[F7/F8分平台指令组成](../docs/experimental-components-continued.md#vla-quantum-f7)与[F9 SVE内部指令类别](../docs/experimental-components-continued.md#vla-quantum-f9)。 [F10/F11门融合参数与算术强度](../docs/experimental-sensitivity-continued.md#vla-quantum-f10) · [F12逐项关闭优化的消融](../docs/experimental-components-continued.md#vla-quantum-f12)。 [F13固定问题规模的强扩展](../docs/experimental-sensitivity-continued.md#vla-quantum-f13) · [F14 CPU/GPU耗时交叉](../docs/experimental-sensitivity-continued.md#vla-quantum-f14) · [F15不同线程预算的耗时](../docs/experimental-cost-continued.md#vla-quantum-f15)。同版F1–F15均已有独立入口：非实验4图、实验11图。

<a id="reading-guide-isca-2026-bullettime"></a>

## BulletTime: Time Dilation for High-Fidelity Tracing
研究对象：程序与网络分析、测试、追踪工具 / BulletTime行为保真追踪框架

[原文来源](https://www.anuragkhandelwal.com/papers/bullettime.pdf)
原文链接读图指南：以下图号与物理页码对应作者页面提供的15页 IEEE 排版 PDF，保留本目录原有来源与版本身份记录，不据此声明与其他分发版本字节相同。

- [图1：追踪延迟改变交错顺序（PDF物理第1页）](https://www.anuragkhandelwal.com/papers/bullettime.pdf#page=1)。对照应用线程与系统守护进程的相对进度：追踪引入不对称、突发的延迟，会改变它们的交错，而不只是让总运行时间变长。
- [图3：用时间膨胀恢复相对进度的目标（PDF物理第2页）](https://www.anuragkhandelwal.com/papers/bullettime.pdf#page=2)。追踪补偿延迟如何放慢应用与系统线程，使其跟上最慢线程的步调。该示意解释设计目标，不是所有实现均逐操作完全保序的证明。

边界必须结合正文读：[§III-B 算法从物理第6页开始](https://www.anuragkhandelwal.com/papers/bullettime.pdf#page=6)，而[物理第7页的窗口化正确性说明](https://www.anuragkhandelwal.com/papers/bullettime.pdf#page=7)明确区分 L=1 的锁步与 L>1 的窗口：后者允许相对未追踪执行的窗内重排，算法论证把重排限制在单窗内，跨窗仍保序。不要将此算法边界扩写成实际系统无条件完全保序。

对照 [Mimesys 图5读图指南](#reading-guide-osdi2026-mimesys)：移动一个块，在两篇分别破坏／保留什么？在 BulletTime 中，改变块的相对位置可能改变关键操作交错，需检查是否越过窗口边界；在 Mimesys 中，同一核同一窗口内换序而保留各 stressor 的分配时长仍符合生成安排，目标并非复现原线程事件顺序。两篇都画执行安排，但保留的约束不同。

本次只链接原文与原创说明，不附图片或PDF，未认定论文图片可再分发，不增加固定样本或图库的原图收录量。

<a id="reading-guide-isca-2026-bumper"></a>

## Bumper: Hinting Instruction Usefulness for Robust Unified Caches
研究对象：缓存、地址转换与DRAM系统 / Bumper统一L2指令行管理构件

[原文来源](https://gvavou5.github.io/Documents/Bumper_ISCA26.pdf)
原文链接读图指南：以下图号与物理页仅针对17页作者PDF，不推定与其他版次相同。

- [F9（物理p7）](https://gvavou5.github.io/Documents/Bumper_ISCA26.pdf#page=7)：跟随提交产生的提示，经 L1I 的 send_hint 状态到 L2C 的提升动作，问为什么不必对同一行的每条指令都发送提示。此图是微架构控制路径，不是缓存命中率结果。

本轮核对可读正文、图注与PDF页定位，未完成新的逐图视觉审核；这里只提供非实验图的入口，不表示全篇已审，不收录图片或PDF，也不改变许可记录。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

## CHIME: A Case for Efficient Long-Context Attention-FC Disaggregated Inference with DIMM-PIM
研究对象：专用加速器与可重构/存内计算平台 / CHIME GPU–DIMM-PIM推理平台

[原文来源](https://arxiv.org/pdf/2504.17584v2)
CHIME · arXiv v2固定版本；源PDF哈希与既有许可记录匹配；不独立断言正式会议身份或出版商版本一致。非实验F1/F2/F5/F6–F10与独立实验轨F3/F4/F11–F17共17张同版原图；F2/F5是无数值坐标的定性模型示意，不等同于定量实验。

[查看8个已收录图示条目](../gallery/papers/isca-2026-chime.md)；独立实验轨：[F11/F12/F13](../docs/experimental-sensitivity-continued.md#chime-f11)、[F14](../docs/experimental-components-continued.md#chime-f14)、[F15](../docs/experimental-sensitivity-continued.md#chime-f15)、[F16](../docs/experimental-cost-continued.md#chime-f16)、[F3/F4](../docs/experimental-sensitivity-continued.md#chime-f3)、[F17](../docs/experimental-time.md#chime-f17)（9张原图，含建模等高图、归一化、扩展、消融、调度、通信开销、能耗及代表批次时间线）。

## DCC: Data-Centric Compilation of Machine Learning Kernels for Processing-In-Memory Architectures
研究对象：编译器、语言与中间表示 / DCC PIM内核编译器

[原文来源](https://arxiv.org/pdf/2511.15503v5)
固定arXiv v5，现存PDF与旧研究记录同SHA；不声称出版商版本一致。收录F1/F3/F4/F5/F6/F7六张非实验图；F2与F8以后不进入非实验轨。

[查看6个已收录非实验图示条目](../gallery/papers/isca-2026-dcc.md) · [F2计算与数据重排时间分解](../docs/experimental-components-continued.md#dcc-f2) · [F8/F9两种PIM后端的GPU归一化性能](../docs/experimental-sensitivity-continued.md#dcc-f8) · [F10编译器相对后端增益](../docs/experimental-sensitivity-continued.md#dcc-f10) · [F11/F12端到端及多GPU推理分解](../docs/experimental-components-continued.md#dcc-f11) · [F13计算与重排时间](../docs/experimental-components-continued.md#dcc-f13) · [F14能耗模型分解](../docs/experimental-cost-continued.md#dcc-f14) · [F15在线选择冷启动](../docs/experimental-time.md#dcc-f15)。同版F1–F15均已收录（非实验6图、实验9图）。

## DejaVu: Why You Should Write to Your DRAM Rows Twice, Carefully
研究对象：缓存、地址转换与DRAM系统 / DRAM写入历史相关物理行为

[原文来源](https://arxiv.org/pdf/2606.22297)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

<a id="reading-guide-isca-2026-dice"></a>

## DICE: Enabling Efficient General-Purpose SIMT Execution with Statically Scheduled Coarse-Grained Reconfigurable Arrays
研究对象：专用加速器与可重构/存内计算平台 / DICE通用SIMT CGRA执行平台

[原文来源](https://arxiv.org/pdf/2605.05496)
原文链接读图指南：以下图号与物理页仅针对16页arXiv:2605.05496v1（本次所读页脚标明版本），不推定与其他版次相同。

- [F1（物理p2）](https://arxiv.org/pdf/2605.05496v1#page=2)：比较 GPU SIMD 与 CGRA 中线程和计算资源的对应：前者线程绑定 lane，后者线程经过执行不同操作的 PE。读的是执行组织方式，不把示意排布当成实测周期。

本轮核对可读正文、图注与PDF页定位，未完成新的逐图视觉审核；这里只提供非实验图的入口，不表示全篇已审，不收录图片或PDF，也不改变许可记录。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

## DICE: Detailed Inter-Chiplet End-to-End PHY Modeling for Accurate Chiplet Simulation

[独立图号导读：64 B／108 B 与目标／宿主时间](../docs/reading-dicephy-figures.md)

研究对象：模拟器与仿真平台 / 芯粒互连PHY运行时模型

[原文来源](https://arxiv.org/pdf/2607.24221v2)
图7的密集网表尚未通过完整可读性审核。 本图库当前收录5张非实验图：F1、F2、F4、F6、F11。

[查看5个已收录图示条目](../gallery/papers/isca-2026-dicephy.md)

同一 arXiv v2 另收录独立实验轨 [F3 目标系统延迟和IPC](../docs/experimental-components-continued.md#dicephy-f3)、[F12 真实核间最大延迟验证](../docs/experimental-validation.md#dicephy-f12)、[F21 宿主机模拟开销](../docs/experimental-components-continued.md#dicephy-f21)、[F22 延迟分布及IPC](../docs/experimental-time.md#dicephy-f22)、[F23 线程配置对照](../docs/experimental-components-continued.md#dicephy-f23)。目标系统周期、真实硬件测量和宿主机时间应分开。 另收录 [F5/F9/F13/F14 多条件错误率](../docs/experimental-sensitivity-continued.md#dicephy-f5)、[F8 电压样本](../docs/experimental-components-continued.md#dicephy-f8) 及 [F10 条件收敛分布](../docs/experimental-sensitivity-continued.md#dicephy-f10)，区别对数刻度、未绘数据及失败样本筛选。 [F15–F20](../docs/experimental-sensitivity-continued.md#dicephy-f15) 对照链路速率、IOD延迟与缓存共享范围，分别读平均包延迟和应用执行时间。此版本17张实验原图全部收录；F7是综合网表可视化，原图仍保留[原文定位](https://arxiv.org/pdf/2607.24221v2#page=5)。

## GRAINS: Storage-Aware Algorithm-Architecture Co-Design Enabling High-Performance and Low-Cost Graph-Based Genome Analysis
研究对象：专用加速器与可重构/存内计算平台 / 基因图查询计算型SSD

[原文来源](https://arxiv.org/pdf/2606.26468v1)
GRAINS · ISCA 2026正式发表记录已核实（DOI 10.1109/ISCA66397.2026.00066；正式题名语序与预印本不同）；本站图号、物理页、署名和许可仍以arXiv v1为准，未核对出版商版逐图一致性。非实验轨收录F1/F2/F3/F6/F7/F8/F9/F10/F11/F12。

正式题名：*GRAINS: Enabling High-Performance and Low-Cost Graph-Based Genome Analysis via Storage-Aware Algorithm-Architecture Co-Design*；ISCA 2026，pp.785–809。[DOI](https://doi.org/10.1109/ISCA66397.2026.00066) · [会议日程](https://www.iscaconf.org/isca2026/program/) · [ETH 出版记录](https://www.research-collection.ethz.ch/entities/publication/5422dba2-a0db-40d4-8ee4-7f20d55e78ee)。这是书目记录，不是原图来源替换。

[查看10个已收录图示条目](../gallery/papers/isca-2026-grains.md)

同版独立实验轨收录 [F4/F5](../docs/experimental-sensitivity-continued.md#grains-f4)，对照输入规模与数据库规模的存储 I/O 开销；不计入非实验覆盖。 另收录 [F15/F16](../docs/experimental-components-continued.md#grains-f15) 的时间分解与累积消融，以及 [F18](../docs/experimental-cost-continued.md#grains-f18) 的理想内存基准。 另收录 [F13/F14](../docs/experimental-cost-continued.md#grains-f13) 查询规模与系统配置比较及 [F17](../docs/experimental-sensitivity-reliability.md#grains-f17) SSD扩展。 另收录 [F19/F20](../docs/experimental-cost-continued.md#grains-f19)，分别评估无比对与带比对的映射任务；同版非实验10张、实验10张，F1–F20全部原图已作图页核对和分轨收录，不等于复现论文实验。

<a id="reading-guide-isca-2026-hartbreaker"></a>

## HartBreaker: Deterministic Fuzzing of Multi-Hart RISC-V CPUs with Non-Deterministic Programs
研究对象：RTL验证、生成与修复工具 / 多hart RISC-V RTL模糊测试框架

[原文来源](https://comsec-files.ethz.ch/papers/hartbreaker_isca26.pdf)
原文链接读图指南：以下图号与物理页仅针对16页作者PDF，不推定与其他版次相同。

- [F1（物理p2）](https://comsec-files.ethz.ch/papers/hartbreaker_isca26.pdf#page=2)：对照各 hart 的程序顺序与一个可能的全局内存顺序，问哪些局部先后关系必须保留。该 RVWMO 示例说明允许的排序，不是多核性能测量，也不是唯一的全局顺序。

本轮核对可读正文、图注与PDF页定位，未完成新的逐图视觉审核；这里只提供非实验图的入口，不表示全篇已审，不收录图片或PDF，也不改变许可记录。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

<a id="reading-guide-isca-2026-iroknight"></a>

## IroKnight: Ownership-Preserving Neural Acceleration for Inference Serving
研究对象：专用加速器与可重构/存内计算平台 / 保密推理NPU

[原文来源](https://iroknight.ai/iroknight-isca-2026.pdf)
原文链接读图指南：以下图号与物理页仅针对18页作者托管 To Appear ISCA 2026 稿，不推定与其他版次相同。

- [F2（物理p3）](https://iroknight.ai/iroknight-isca-2026.pdf#page=3)：从自注意力、专家路由和专家前馈网络识别 MoE 层的运算组成，再区分矩阵与向量操作。此图给出设计要处理的计算对象，不把它当作密码机制实现图或安全性证明。

本轮核对可读正文、图注与PDF页定位，未完成新的逐图视觉审核；这里只提供非实验图的入口，不表示全篇已审，不收录图片或PDF，也不改变许可记录。

已核实与目录标题一致的18页作者托管稿，首页以“To Appear”标注将发表于ISCA 2026。这是固定作者稿，不声称与出版社最终版在字节、图号或排版上相同。该稿14幅编号图的初研记录及图号/物理页码核查已有记录；不等于独立逐图复核通过、实验复现或独立安全性证明。原图公开再分发许可仍未核实，当前不收录IroKnight原图。

固定PDF SHA-256：`49a2c1ec66b035b94a15dd1e02edb9f9f2fbcfdd9c9bf0f5ebe3d3f76e04302a`。

## Loaded Dice: Solving the Non-Selection Problem for Scalable Probabilistic RowHammer Defense
研究对象：缓存、地址转换与DRAM系统 / PrISM DRAM行扰动防护构件

[原文来源](https://arxiv.org/pdf/2605.17358v1)
图像来自17页arXiv v1作者稿；按该版本的图号、指标和设置解读，不宣称与出版社PDF字节一致。

[查看2个已收录图示条目](../gallery/papers/isca-2026-loadeddice.md)

<a id="reading-guide-isca-2026-lotus"></a>

## Lotus: A Multi-FPGA Task Dataflow Architecture to Accelerate Cycle-Level Simulation
研究对象：模拟器与仿真平台 / 多FPGA周期级模拟执行平台

[原文来源](https://people.csail.mit.edu/sanchez/papers/2026.lotus.isca.pdf)
原文链接读图指南：以下图号与物理页码对应 MIT 作者提供的 14 页版本，不据此断言与出版社版本字节或排版一致。建议按 F1(a) → F1(b) → F2 → F4/F5 阅读，区分被模拟的目标电路、任务表示与实际运行模拟器的 FPGA 平台。

- [图 1(a)／1(b)：目标电路到任务数据流（PDF 物理第 2 页）](https://people.csail.mit.edu/sanchez/papers/2026.lotus.isca.pdf#page=2)。图 1(a) 是被模拟的两级电路，图 1(b) 将其表达为任务数据流模型。线与寄存器分别成为跨越 0／1 个目标仿真周期的边；这里的周期差说明目标电路的依赖关系，不是 FPGA 时钟频率。
- [图 2／图 3：运行平台与任务代码（PDF 物理第 4 页）](https://people.csail.mit.edu/sanchez/papers/2026.lotus.isca.pdf#page=4)。图 2 展开执行模型的 FPGA、tile 与 core，图 3 展示任务代码。它们说明任务怎样在模拟执行平台上运行，不能把这些 FPGA 或 core 当成图 1(a) 的目标电路部件。
- [图 4／图 5：任务单元与配置映射（PDF 物理第 5 页）](https://people.csail.mit.edu/sanchez/papers/2026.lotus.isca.pdf#page=5)。先用图 4 定位 task unit，再看图 5 如何把图 1(b) 的同一任务图映到一个 tile，展示配置时的任务和依赖元数据。可追踪从乘法任务到加法任务的一条跨周期边：output-token 元数据的 index 0 指向 taskId 2，Cycle Delta 为 1；图中 task 0 是乘法任务，此处不进一步指定它对应哪个系数。

读者练习：把图 1 中的一条寄存器依赖追到图 5 的目标任务与 Cycle Delta，说明“跨一个目标仿真周期”怎样保存在配置中。再区分目标电路的寄存器与运行平台为保存跨周期输入而设置的存储：前者是被模拟的状态，后者服务于模拟执行，二者不能仅因都存数据就视为同一层硬件。

简短对照：按 [RTeAAL Sim exact arXiv v1](https://arxiv.org/html/2601.18140v1)，[F1](../gallery/papers/asplos-2026-rteaal.md#f1)是传统 CPU 编译式 RTL 模拟基线：RTL → 数据流图 → C++ next-state code；提出的方法见已收录的 [F14](../gallery/papers/asplos-2026-rteaal.md#f14)，由 FIRRTL 与 kernel 配置生成 OIM 张量和可执行模拟 kernel。比较的是表示选择，不是性能，也不假定两篇模拟同一设计。

继续阅读：[Lotus：从设计定位评估对照](../docs/check-simulator-evidence.md#lotus-design-evidence)。

权利与范围：未核实 MIT 作者版图像的再分发许可。本条仅链接原文并提供原创读图说明，不上传 Lotus 图片或 PDF，不收实验图，不增加原图库图数；示意映射不替代性能评估或正确性证明。

## Revelator: Rapid Data Fetching via System-Software-Guided Hash-based Speculative Address Translation
研究对象：缓存、地址转换与DRAM系统 / 软硬协同虚拟地址翻译子系统

[原文来源](https://arxiv.org/pdf/2508.02007v2)
Revelator · arXiv v2固定版本；不独立断言正式会议身份或出版商版本一致。本轮仅F1/F4/F5/F6/F8/F9，其余图未在本轮审核范围。许可为CC0 1.0，不是CC BY。

[查看6个已收录图示条目](../gallery/papers/isca-2026-revelator.md)

<a id="reading-guide-isca-2026-rhodes"></a>

## RHODES: Robust Optimization for Uncertainty-Aware Design of CO2-Efficient Computing Systems
研究对象：EDA工具与电路设计表示 / 异构SoC设计空间优化工具

[原文来源](https://mariamelgamal.com/assets/pdf/RHODES_ISCA2026.pdf)
原文链接读图指南：保留 ISCA 2026 目录身份，本次实际核验作者站仓库固定提交中的15页 PDF；首页题名为 RHODES: Robust Optimization for Uncertainty-Aware Design of CO2-Efficient Computing Systems，作者为 Mariam Elgamal、Abdulrahman Mahmoud、Gu-Yeon Wei、David Brooks、Gage Hills。不额外断言与出版社文件相同。

版本依据：[固定 GitHub PDF](https://github.com/mariamelgamal/mariamelgamal.github.io/blob/606ec1de136d059e1100e26b882bfd329ed5e16b/assets/pdf/RHODES_ISCA2026.pdf)，blob `63dc7a18a3a3b39d2157e93795a2fde15a20418c`，PDF SHA-256 `f0db5c923cab881ada8f1660bcc827c9dc2522de803f7b660caf7e3ca6dfe478`。下列作者站深链用于打开原页，页码按已核验快照的物理页记录；若作者站更新，以固定 Git 文件为版本参照。

- [F4 与 Table I（物理第4页）](https://mariamelgamal.com/assets/pdf/RHODES_ISCA2026.pdf#page=4)：先沿输入参数、不确定性分类与集合、鲁棒优化、求解器追到设计结果，再辨认右侧 Monte Carlo 评估区。Table I 区分输入、决策变量与输出；框架同时接收设计约束和优化目标。F4 是总体框架，但也含结果示意，不把整个面板当作纯硬件架构或纯机制原图。
- [F8／§III-D（物理第8页）](https://mariamelgamal.com/assets/pdf/RHODES_ISCA2026.pdf#page=8)：这幅 Figure 实际是三种优化目标及约束的公式概览，不是连线图。分别识别最小总碳、碳约束下的执行时间优化、以及碳延迟积优化；目标与约束会交换角色，不能把三种问题统称为“最小功耗”。
- [Table III、F9、F10（物理第9页）](https://mariamelgamal.com/assets/pdf/RHODES_ISCA2026.pdf#page=9)，续见[§V-A（物理第10页）](https://mariamelgamal.com/assets/pdf/RHODES_ISCA2026.pdf#page=10)：Table III 交代评估口径，F9 展示 Monte Carlo 使用的合成参数分布，F10 在 lavaMD 场景下对照已选 nominal 与 robust SoC。先固定设计身份，再看纳入不确定性后的评估，不能理解为每抽一个参数样本就重新优化硬件；正文说明两种优化都未接触这些验证用 Monte Carlo。这里比较的是模型假设下的设计，不是实机碳排放测量。

读图问题：F4 中哪些信息决定“选哪个设计”，哪些步骤回答“选好之后表现怎样”？用 F8 写清目标和约束，再到 F9/F10 检查验证分布、工作负载与指标。论文以 Monte Carlo 的 p95 总碳评估设计；本文不把图中的改善倍数解释为逐样本配对比值的95分位，也不借作者 artifact 的独立实现替代本图定义。对未证实的比值计算细节不作延伸。

可对照 [RUPlace](#reading-guide-dac-2025-ruplace) 与 [DCO-3D](#reading-guide-dac-2025-dco)：同样先分清优化机制和评估，但 RHODES 在不确定碳参数下选择系统设计，另两篇处理布局与拥塞；对象、约束和验证量均不同。

本条仅提供原创说明和链接，不上传 PDF、图像、混合图或实验面板，不复刻结果表。许可字段、固定100篇身份及图库原图计数均不变。

<a id="reading-guide-isca-2026-tusq"></a>

## TUSQ: Tracking, Uncomputation, and Sampling for Noisy Quantum Simulation
研究对象：模拟器与仿真平台 / 含噪量子电路经典模拟器

[原文来源](https://arxiv.org/pdf/2508.04880v3)
原文链接读图指南：以下使用15页 arXiv:2508.04880v3（2026年5月16日）；图号和物理页仅对应这一版本，不与 IEEE 会议版混用，也不认定两版相同。按 F5 的可逆回溯 → F6 的非可逆边与缓存阅读。

- [F5 A/B（物理第5页）](https://arxiv.org/pdf/2508.04880v3#page=5)：A 是经 ECM 处理、采样后待模拟的含噪线路实例；B 把共同前缀组织成树，边对应门，节点对应该处的仿真状态向量，不是硬件互连。绿色深度优先路线从 S1 沿逆门回到共享节点 d，再走向 S6，复用根到 d 的前缀计算；金色路线则对各叶子多次从根执行。回退是模拟器对状态向量的操作，不是让真实量子硬件倒流。
- [F6 A/B（物理第7页）](https://arxiv.org/pdf/2508.04880v3#page=7)：把电路中途测量对应到树中红色、标有 ≈ 的非可逆边。这种边不能靠逆门恢复；进入前保存状态，需要跨它回溯时从 LIFO 缓存恢复。A 的线路与 B 的遍历是两种视角，不要把测量画成普通可逆门。
- [F6 C 与 §III-B2（图在物理第7页）](https://arxiv.org/pdf/2508.04880v3#page=7)，续见[物理第8页正文](https://arxiv.org/pdf/2508.04880v3#page=8)：例子有两层测量却只有一个缓存槽，因此选择各分支离叶最近的合适测量前节点；例如保存 S2 而非 S0。在能够缓存的节点处对子树使用 DFTT+Caching，其余前缀仍需从根走到该子树。不能据此推断一个槽总能达到某种性能。
- [F6 D/E（物理第7页）](https://arxiv.org/pdf/2508.04880v3#page=7)：D 才是随缓存容量变化的性能恢复评估，正文说明其按所需操作数估算，并非实际执行全部遍历的计时；E 则是有余量内存时并行处理子树的机制。两者分别回答“评估怎样变化”和“怎样组织并行”，不把整幅混合图当作纯机制图。

读图问题：从 S1 回到 d 用什么，跨非可逆边时为什么不同，恢复所需信息在哪里？前者沿路径应用逆门，后者无法从测量后状态直接逆推，须取回测量前保存的状态向量。先在 F5 找共享前缀，再在 F6 找缓存的保存／恢复位置，区分树中计算状态与宿主上的存储。

权利与范围：arXiv 的分发许可不等于本图库的公开图像再分发授权。本条只有原创说明和原文链接；混合图整图及子图均不提取、不上传，不保存 PDF，不增加图片或固定样本原图覆盖计数。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

## ATR: Out-of-Order Register Release Exploiting Atomic Regions
研究对象：CPU/GPU处理器与执行构件 / 乱序CPU物理寄存器管理单元

[原文来源](https://hlitz.github.io/papers/atr.pdf)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

[查看6个已收录图示条目](../gallery/papers/micro-2025-atr.md)

## ColumnDisturb: Understanding Column-based Read Disturbance in Real DRAM Chips and Implications for Future Systems
研究对象：缓存、地址转换与DRAM系统 / 真实DRAM芯片及列方向读扰动

[原文来源](https://arxiv.org/pdf/2510.14750)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

[查看2个已收录图示条目](../gallery/papers/micro-2025-columndisturb.md)

## Re-architecting End-host Networking with CXL: Coherence, Memory, and Offloading
研究对象：互连、网络接口与数据通路 / CXL一致性网络接口与端主机数据通路

[原文来源](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf)
本图库当前收录6张非实验图：F1、F2、F5、F6、F8、F9。来源为15页作者托管ACM会议排版稿；不声称与出版社字节一致。仅限非商业使用，改编须以相同许可共享。

[查看6个已收录图示条目](../gallery/papers/micro-2025-cxlnic.md)

<a id="reading-guide-micro-2025-drishti"></a>

## Drishti: Do Not Forget Slicing While Designing Last-Level Cache Replacement Policies for Many-Core Systems
研究对象：缓存、地址转换与DRAM系统 / 多核切片LLC替换预测子系统

[原文来源](https://www.cse.iitb.ac.in/~biswa/MICRO25.pdf)
原文链接读图指南：以下图号与物理页仅针对14页作者PDF，不推定与其他版次相同。

- [F1（物理p3）](https://www.cse.iitb.ac.in/~biswa/MICRO25.pdf#page=3)：沿同一 PC 的访问分散到不同 LLC slice，再看各 slice 的 sampled cache 如何训练自己的预测器。这是 Mockingjay 的背景组织与局部视角示例，不是 Drishti 完整方案；同页相邻实验图不属于本入口。

本轮核对可读正文、图注与PDF页定位，未完成新的逐图视觉审核；这里只提供非实验图的入口，不表示全篇已审，不收录图片或PDF，也不改变许可记录。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

## Understanding and Mitigating Covert Channel and Side Channel Vulnerabilities Introduced by RowHammer Defenses
研究对象：缓存、地址转换与DRAM系统 / DRAM RowHammer防护构件及其时间泄漏

[原文来源](https://arxiv.org/pdf/2503.17891)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

[查看1个已收录图示条目](../gallery/papers/micro-2025-leakyhammer.md)

## LoopFrog: In-Core Hint-Based Loop Parallelization
研究对象：CPU/GPU处理器与执行构件 / 支持threadlet的单核乱序处理器

[原文来源](https://www.cl.cam.ac.uk/~tmj32/papers/docs/erdos25-micro.pdf)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

[查看4个已收录图示条目](../gallery/papers/micro-2025-loopfrog.md)

## Learning to Walk: Architecting Learned Virtual Memory Translation
研究对象：缓存、地址转换与DRAM系统 / 学习式虚拟内存翻译子系统

[原文来源](https://www.pdl.cmu.edu/PDL-FTP/BigLearning/kzhao-MICRO25.pdf)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

[查看6个已收录图示条目](../gallery/papers/micro-2025-lvm.md)

<a id="reading-guide-micro-2025-modern-gpu"></a>

## Dissecting and Modeling the Architecture of Modern GPU Cores
研究对象：CPU/GPU处理器与执行构件 / 现代NVIDIA GPU核心及其Accel-sim微架构模型

[原文来源](https://upcommons.upc.edu/server/api/core/bitstreams/3d75bf4b-84c5-4901-a435-413ba8036f1b/content)
原文链接读图指南：本小节使用作者预印本 arXiv:2503.20481v1，题名为 Analyzing Modern NVIDIA GPU cores；目录保留正式 MICRO 论文的身份与题名。以下物理页只属于该预印本，不移用旧 UPC 存档页码，也不声称两版字节或图号一致。

- [F1：Accel-Sim 基线（v1 PDF物理p2）](https://arxiv.org/pdf/2503.20481v1#page=2) → [F3：作者推断的 SM 设计（v1 PDF物理p5）](https://arxiv.org/pdf/2503.20481v1#page=5)：从共享 L1 继续追踪到每个子核心各自的 L0 指令缓存与 stream buffer，区分共享资源和子核心局部资源。F3 是作者提出的微架构解释，不把它当作厂商公开的完整内部设计。
- 可直接打开作者原生图稿：[F1](https://arxiv.org/html/2503.20481v1/Rev_literature.png)、[F3](https://arxiv.org/html/2503.20481v1/Rev_ourCore.png)，并到 [§6](https://arxiv.org/html/2503.20481v1#S6) 对照模拟器实现。读图问题：请求经过哪些共享结构，哪些状态在各子核心分别维护？先沿资源归属作答，再用实现文字核对，不从方框大小推断容量或性能。

本轮取得精确 arXiv v1 PDF（15页、833867字节），版本页明确CC BY 4.0。F2/F3（p5）已逐图核对并[收录原图](../gallery/papers/micro-2025-modern-gpu.md)；F1仍仅原文链接。新增2个固定样本非实验图示条目，不意味着全篇或正式会议版全部收录。 独立实验轨已收录同一预印本 [F4 GPU warp 发射周期（物理p6）](../docs/experimental-time.md#modern-gpu-f4)与[F5 RTX A6000模拟误差排序（物理p10）](../docs/experimental-validation.md#modern-gpu-f5)，分别说明局部行为实测与整体模型验证；不计入非实验条目。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

## NetSparse: In-Network Acceleration of Distributed Sparse Kernels
研究对象：互连、网络接口与数据通路 / SNIC与交换机协同的稀疏通信数据通路

[原文来源](https://gergerog.github.io/files/micro25-3.pdf)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

[查看10个已收录图示条目](../gallery/papers/micro-2025-netsparse.md)

<a id="reading-guide-micro-2025-omnisim"></a>

## OmniSim: Simulating Hardware with C Speed and RTL Accuracy for High-Level Synthesis Designs
研究对象：模拟器与仿真平台 / HLS功能与周期联合模拟器

[原文来源](https://arxiv.org/pdf/2508.19299v1)
原文链接读图指南：[OmniSim 八图导读：图复用、编译复用与时间口径](../docs/reading-omnisim-figures.md)。仅用13页 arXiv:2508.19299v1 作者稿，不断言与会议版字节相同。沿 F4例5（p4）→ §7.2（p10）→ Table 6（p12）区分查询约束、旧图与已编译程序的复用，再由 F2 到 F8 区分输出、目标周期和宿主耗时；保留 F8 标签不一致及本轮视觉核验范围说明。 [F8三面板实验图现已独立收录](../docs/experimental-validation.md#omnisim-f8)，F2已从与F8相同的当前精确PDF重新裁切；F3/F4/F5/F7继续保留历史源哈希，不混同文件身份。

部分原图待许可核验

[查看5个已收录图示条目](../gallery/papers/micro-2025-omnisim.md)

## Quartz: A Reconfigurable, Distributed-Memory Accelerator for Sparse Applications
研究对象：专用加速器与可重构/存内计算平台 / 分布式SRAM可重构稀疏加速器

[原文来源](https://people.csail.mit.edu/emer/media/papers/2020s/2025/2025.10.micro.quartz.pdf)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

[查看11个已收录图示条目](../gallery/papers/micro-2025-quartz.md)

<a id="reading-guide-micro-2025-shadow"></a>

## SHADOW: Simultaneous Multi-Threading Architecture with Asymmetric Threads
研究对象：CPU/GPU处理器与执行构件 / 非对称SMT处理器核心

[原文来源](https://tyler-utah.github.io/files/shadow.pdf)
原文链接读图指南：使用作者站14页 SHADOW PDF，保留 MICRO 2025 目录身份；以下是该文件物理页，不额外认定与出版社文件相同。先看同核流水线，再用小例子区分执行完成与释放队列槽位。

- [F5（物理第4页）](https://tyler-utah.github.io/files/shadow.pdf#page=4)：示例配置为同一核心中的1个乱序（OoO）线程与4个顺序（InO）线程。沿流水线辨认乱序路径的重命名／ROB，与顺序路径的 FIFO；这是所建模的硬件组织，不是运行模拟器的宿主结构。
- [F9（物理第6页）](https://tyler-utah.github.io/files/shadow.pdf#page=6)，配合[§3.12（物理第8页）](https://tyler-utah.github.io/files/shadow.pdf#page=8)：这里缩小为仅乱序与1乱序＋1顺序的对照，不沿用 F5 的线程数量。(a) 中年轻指令即使执行完，仍须等较老指令按序提交后才能释放自己的 ROB 槽位；ROB 内箭头是唤醒所用的数据依赖，head 指最老提交槽，tail 指下一分配槽。(b) 中乱序线程仍用 ROB，顺序线程从循环 FIFO 发射并绕过 ROB。它是解释资源占用的指令示例，不是实测性能结果。
- [§4 与 Table 1（物理第8页）](https://tyler-utah.github.io/files/shadow.pdf#page=8)：gem5 是模型工具，F5 是被建模的硬件。阅读后续结果时保留模拟条件，不能改称真机测量；本指南不展示或复刻结果图表。

配对练习：格子装什么、哪一事件让格子腾空、线表示什么？先对 F9 回答：ROB 格子跟踪指令，按序提交使槽位可释放，箭头表达数据依赖；InO FIFO 则服务于按序发射，不占用 ROB。再读 [XTask／XGOMP 图2指南](#reading-guide-ipdps2025-xtask)：那里队列装跨 worker 传递的软件任务指针，消费者先查自己的 Master、再查自己的 Auxiliary，取出后立即执行；任务出队不等于任务完成，也不遵循 ROB 中老指令先提交的槽位释放规则。XTask 图中的生产／消费关系不能当成 SHADOW 的指令数据依赖。

本条只含原创说明和原文链接，不上传图像、表格或 PDF，不改变许可字段、图库数量或固定样本原图覆盖。

<a id="reading-guide-micro-2025-smx"></a>

## SMX: Heterogeneous Architecture for Universal Sequence Alignment Acceleration
研究对象：专用加速器与可重构/存内计算平台 / 序列比对ISA扩展与协处理器

[原文来源](https://www.csl.cornell.edu/~cbatten/pdfs/doblas-smx-micro2025.pdf)
原文链接读图指南：以下图号与物理页仅针对16页作者PDF，不推定与其他版次相同。

- [F3（物理p3）](https://www.csl.cornell.edu/~cbatten/pdfs/doblas-smx-micro2025.pdf#page=3)：对照序列对齐结果、DP 矩阵、回溯矩阵与替换评分矩阵，区分求分数和追出对齐路径。它是小规模算法示例，不是 SMX 硬件拓扑或数据集上的准确率结果。

本轮核对可读正文、图注与PDF页定位，未完成新的逐图视觉审核；这里只提供非实验图的入口，不表示全篇已审，不收录图片或PDF，也不改变许可记录。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

## One Flew over the Stack Engine’s Nest: Practical Microarchitectural Attacks on the Stack Engine
研究对象：CPU/GPU处理器与执行构件 / 商用CPU栈引擎及其隐藏状态

[原文来源](https://comsec-files.ethz.ch/papers/stackengine_micro25.pdf)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

[查看3个已收录图示条目](../gallery/papers/micro-2025-stackengine.md)

## StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs
研究对象：编译器、语言与中间表示 / 流式张量编译器与itensor IR

[原文来源](https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf)
来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

[查看8个已收录图示条目](../gallery/papers/micro-2025-streamtensor.md)

<a id="reading-guide-osdi2026-arca"></a>

## Continuation-Centric Computing with Arca
研究对象：运行时与调度系统 / continuation中心的隔离执行运行时

[原文来源](https://www.usenix.org/system/files/osdi26-srivatsan.pdf)
原文链接读图指南：以下图号与物理页码固定对应 USENIX 的 18 页正式 PDF。作者个人页另有 17 页 PDF，不能混用两个版本的物理页号。建议先看图 1 理解函数为何分段，再看图 2 追踪 I/O 请求由谁翻译和执行。

- [图 1：纯计算片段与 I/O 边界（PDF 物理第 4 页）](https://www.usenix.org/system/files/osdi26-srivatsan.pdf#page=4)。阴影区域表示纯计算片段，无阴影部分表示 I/O 操作。沿一次逻辑函数的执行寻找 I/O 边界，理解它为何被分成多个计算片段。读图问题：哪一步会把函数分段？应定位到 I/O 操作，而不是把阴影变化当成测量出的耗时差异。
- [图 2：通用接口实现示例（PDF 物理第 5 页）](https://www.usenix.org/system/files/osdi26-srivatsan.pdf#page=5)。沿 WASI → musl/POSIX → 用户态适配器 → 内核根 effect handler → VirtIO → 云提供方追踪请求，区分接口适配、内核处理与最终由云提供方执行 I/O 的职责。虚线标示用户态与内核的边界，读图时要同时看调用路径和请求跨越的边界。图 2 是通用接口实现示例，不是对图 1 模板示例的逐步回放。

把两图连起来时，可以问：“图 1 的哪一步会把函数分段？图 2 里这种请求由谁翻译、最终由谁执行？”前一张解释计算与 I/O 的划分，后一张解释请求穿过的接口与执行层次；不要假定两图中的步骤一一对应。

排除说明：[图 6（PDF 物理第 13 页）](https://www.usenix.org/system/files/osdi26-srivatsan.pdf#page=13)虽外形像流程图，实际是基准计时分解。该基准直接使用提供方 API，不是图 2 的 POSIX 兼容路径，因此不把它作为本次非实验机制图的阅读对象，也不将其计时用于解释图 2 各层开销。

本次只发布原文链接与原创读图说明，不附图片或 PDF，不增加原图库图数；链接不表示已取得原图转载许可，也不代表完成整篇论文逐图研究或实验复现。

<a id="reading-guide-osdi2026-balboa"></a>

## RoCE BALBOA: Service-Enhanced RDMA Offload Engine for Data Center SmartNICs
研究对象：互连、网络接口与数据通路 / 可扩展RoCE RDMA卸载引擎

[原文来源](https://www.usenix.org/system/files/osdi26-heer.pdf)
原文链接读图指南：以下图号与物理页码仅对应 16 页的 arXiv:2507.20412v1。该预印本题名为 RoCE BALBOA: Service-enhanced Data Center RDMA for SmartNICs，与本目录保留的正式会议题名不同；不混用两个版本的图号、页码或许可。预印本作者为 Maximilian Jakob Heer、Benjamin Ramhorst、Yu Zhu、Luhao Liu、Zhiyi Hu、Jonas Dann、Gustavo Alonso，来源见 [固定 v1 记录](https://arxiv.org/abs/2507.20412v1)。

建议按 F1 总览 → F2 收发流水线 → F3 支撑机制阅读：先确定服务位于何处，再追踪分组如何经过收发路径，最后回看配套模块怎样支撑这些路径。

- [图 1：FPGA/RoCE 总览与示例服务槽（PDF 物理第 4 页）](https://arxiv.org/pdf/2507.20412v1#page=4)。先辨认 FPGA 与 RoCE 的整体组织，再找到示例服务槽，理解服务与网络处理路径之间的位置关系。总览图交代组织方式，不直接证明吞吐率或时延收益。
- [图 2：Rx/Tx 分组处理流水线（PDF 物理第 5 页）](https://arxiv.org/pdf/2507.20412v1#page=5)。分开追踪接收与发送方向，按分组流向阅读处理阶段；随后回到图 1，辨认流水线在整体设计中的位置。阶段的布局用于解释处理顺序，不应当作实测耗时比例。
- [图 3：三个配套模块与支撑机制（PDF 物理第 5 页）](https://arxiv.org/pdf/2507.20412v1#page=5)。结合全部子图阅读三个模块，先看各自承担的职责，再联系图 2 的收发处理路径。不要只挑一个子图代表整幅图，也不要把模块间联系误读为实验结果。

读者练习：在图 1 中定位一个服务槽，再到图 2 追踪相关收发方向，最后用图 3 的完整子图解释其配套机制。三图依次提供整体组织、处理路径和支撑机制，示意本身不替代性能评估或正确性论证。实验轨另收录 [F4 消息尺度扫描](../docs/experimental-sensitivity-continued.md#balboa-f4)、[F5 硬件分项计时](../docs/experimental-components-continued.md#balboa-f5) 与 [F6 多QP带宽分配](../docs/experimental-components-continued.md#balboa-f6)；同版 [F10 预处理吞吐](../docs/experimental-sensitivity-continued.md#balboa-f10)和[F11 GPU内存路径延迟](../docs/experimental-cost-continued.md#balboa-f11)，对照条件不同；[F7主机与NIC双指标](../docs/experimental-cost-continued.md#balboa-f7)、[F8附加服务开关](../docs/experimental-cost-continued.md#balboa-f8)均在同版独立实验轨；F9测试设置仅链接原文。该版7张实验原图不计入非实验覆盖。

版本与收录边界：固定 v1 页面所列 CC BY 4.0 许可仅用于该预印本版本，不延伸到正式会议版。本轮取得精确 arXiv v1 PDF（16页、1216058字节），F2/F3（p5）已逐图核对并[收录原图](../gallery/papers/osdi2026-balboa.md)；F1图标来源未独立核实，仍仅原文链接。新增2个固定样本非实验图示条目，非正式会议版全篇覆盖。

正式版补充阅读（独立于上述 arXiv v1）：[OSDI F2（物理p7）](https://www.usenix.org/system/files/osdi26-heer.pdf#page=7) → [F3（物理p8）](https://www.usenix.org/system/files/osdi26-heer.pdf#page=8)。先沿 RX 分组与控制信息追到作者 artifact 的 `roce_stack.sv`，再把 F3 的流控、重传与校验职责分别对照 `rdma_flow.sv`、`rdma_mux_retrans.sv`、`icrc.sv`。[仓库结构说明](https://github.com/fpgasystems/BALBOA_AE#repo-structure)仍沿用 CREED 名称；这是实现职责对照，不表示预印本和正式版的图号、页码或许可通用。本补记只对照正式版与artifact的职责，不收录正式版图片。

<a id="reading-guide-osdi2026-bodega"></a>

## Bodega: Localized Linearizable Reads at Anywhere Anytime via Roster Leases
研究对象：分布式协议与协调构件 / roster lease复制一致性协议

[原文来源](https://www.usenix.org/system/files/osdi26-hu-guanzhou.pdf)
原文链接读图指南：主阅读路径的图号与物理页码对应 arXiv:2509.07158v1；另列正式版图 2 作术语与起算条件对照。预印本标题为 Bodega: Serving Linearizable Reads Locally from Anywhere at Anytime via Roster Leases，作者为 Guanzhou Hu、Andrea C. Arpaci-Dusseau、Remzi H. Arpaci-Dusseau。该版本将实现平台称为 Vineyard；本目录保留既有会议记录，不将预印本标题、实现描述、图号或许可视为正式会议版的同一内容。

建议按图 3 → 图 2 → 图 5 阅读：先定位与已有方案的区别，再理解基础租约承诺，最后看多副本如何组合。

- [图 3：既有线性一致读方案的分类决策图（PDF 物理第 3 页）](https://arxiv.org/pdf/2509.07158v1#page=3)。沿分类问题比较读响应可以发生在哪里、是否依赖外部成员信息，以及写干扰带来的限制。这是方案分类视图，不是册租约拓扑图。
- [图 2：标准双节点租约（PDF 物理第 3 页）](https://arxiv.org/pdf/2509.07158v1#page=3)。v1 正文把后续阶段称为 endow（即 renew），图中消息名为 Renew／RenewReply。guard 建立首次 Renew 的接收窗口：grantee 仅在窗口内及时收到它（图中 C < A′）才开始认为持有租约，不能把收到 Guard 当作持有租约。后续及时的续租消息与回复往返使租约延续；回复丢失也不表示 grantor 可立即解除承诺。撤销可主动发起，失联则等待安全到期；图中间距不是测得的延迟。
- [图 5：多副本册租约工作例（PDF 物理第 6 页）](https://arxiv.org/pdf/2509.07158v1#page=6)。对照图注追踪多副本间的消息与状态，把图 2 的基础承诺放回多副本组合中理解。这里展示的是工作例，不是性能曲线，也不能仅凭图例证明协议正确性。

版本对照：[OSDI 正式版图 2 与 §2.2（PDF 物理第 4 页）](https://www.usenix.org/system/files/osdi26-hu-guanzhou.pdf#page=4)使用 guard／renew 术语，并明确区分起点：grantor 从发出首个 Renew 起认为租约已授出，grantee 从在 guard 窗口内及时收到首个 Renew 起认为租约已持有；两者都不是从 Guard 的发送／接收起算。正式版图注将紫色区间解释为对应一方认为租约已授出／持有的时段。两版均要求授出方的到期不早于接收方；不能将 guard 窗口与持有租约的区间混为一谈。

补充阅读：[作者静态教学文章](https://www.josehu.com/technical/2026/07/07/distributed-lease-and-consensus.html)。读图自问：成功建立与 guard 消息／回复缺失、建立失败的例子中，接收方表示“持有租约”的阴影区是否出现？判断依据应是首个 Renew 是否在接收窗口内到达，而不是 Guard 是否曾发出。本指南仅引用文章说明，未验证交互播放。


可复用的读图方法：分类图回答“方案处于什么位置”，基础时序图解释“承诺怎样建立与解除”，多副本工作例再展示“承诺怎样组合”。本轮取得精确 arXiv v1 PDF（32页、2556101字节），版本页为 CC BY 4.0，F2/F3（p3）已逐图核对并[收录原图](../gallery/papers/osdi2026-bodega.md)，F5图标来源未独立核实仍仅链接。新增2个固定样本非实验图示条目；该许可不延伸到正式会议版。 独立实验轨另收录同一 v1 PDF [F9 延迟CDF](../docs/experimental-sensitivity-continued.md#bodega-f9)、[F10 干扰写后的读完成时间](../docs/experimental-time.md#bodega-f10)、[F11 写比例扫描](../docs/experimental-sensitivity-continued.md#bodega-f11)和[F12 值大小扫描](../docs/experimental-sensitivity-continued.md#bodega-f12)，均为物理p10，与下段正式版编号分开。 另收录同一预印本物理p11的[F13 故障与正常变更](../docs/experimental-time.md#bodega-f13)、[F14 响应者集合](../docs/experimental-sensitivity-continued.md#bodega-f14)、[F15 键覆盖率](../docs/experimental-sensitivity-continued.md#bodega-f15)、[F16 YCSB及一致性基线](../docs/experimental-cost-continued.md#bodega-f16)；补充同版 [F7 真实WAN与仿真地理延迟设置](../docs/experimental-validation.md#bodega-f7)、[F8 分地域、写比例与指标的对照结果](../docs/experimental-sensitivity-reliability.md#bodega-f8)，实验轨共10张；[F1（p1）](https://arxiv.org/pdf/2509.07158v1#page=1)、[F4（p5）](https://arxiv.org/pdf/2509.07158v1#page=5)、[F5（p6）](https://arxiv.org/pdf/2509.07158v1#page=6)、[F6（p7）](https://arxiv.org/pdf/2509.07158v1#page=7) 含来源未独立核实的图标，仍仅原文链接。附录 [F17（p19）](https://arxiv.org/pdf/2509.07158v1#page=19) 为按条件和目的组织的协议伪代码而非硬件/机制图卡；可用于核对 F2 的时序条件，保留原文入口。

可选练习：机制等待与绘图时间轴。以下另用 **USENIX OSDI 2026正式版**：[F4（物理p6）](https://www.usenix.org/system/files/osdi26-hu-guanzhou.pdf#page=6) → [F6(e)（p9）](https://www.usenix.org/system/files/osdi26-hu-guanzhou.pdf#page=9) → [F12（p13）](https://www.usenix.org/system/files/osdi26-hu-guanzhou.pdf#page=13)。在稳定 roster 下，非 leader 响应者若尚不能确认相关写会提交，就在本地保留依赖该写的读，待获得提交信息再释放；可选 early accept 通知帮助更早获得所需信息。先找等待结束的条件，再看特定 WAN 设置中单次干扰写周围的读延迟；F12 不是协议在所有环境中的通用效果，图注把横轴说明为读完成时间。

只读对照[作者固定提交中的绘图脚本](https://github.com/josehu07/summerset/blob/16c6f352c6597bbf532198ec906a718321f9abcc/scripts/bodega/bench_rlats_on_write.py#L332)：数据先相对基准时间平移，合并客户端记录后排序，另建 time_list 并作对齐与延迟序列处理。练习：为什么不能用图上横坐标直接回答“读客户端启动几秒后触发写”？因为绘图轴基于处理、对齐后的数据，不是启动至触发的原始计时。这里不调和论文与脚本的具体秒数，也未证明此固定脚本就是论文数据的精确来源；未运行 artifact。可接着做 [Ossim 的模拟时间／宿主时间练习](../docs/check-simulator-evidence.md#ossim-time-axes)，区分机制顺序、被测系统时间与画图坐标。本段核对正文、图注和脚本文本，不声称本轮重新完成视觉审核。

<a id="reading-guide-osdi2026-delfs"></a>

## DeLFS: A Decentralized Log-Structured File System for Manycores
研究对象：文件、存储与缓存软件 / 多核日志结构文件系统

[原文来源](https://www.usenix.org/system/files/osdi26-ahn.pdf)
原文链接读图指南：仅对应 [OSDI 正式 PDF 的物理第 6 页](https://www.usenix.org/system/files/osdi26-ahn.pdf#page=6)。本例适合学习两张不同视角的机制图怎样用相同编号对齐，而非从图形长度估计性能。

- 图 4 与图 5 用同一套红色编号表示同一次脏页刷写。先沿图 4 读操作顺序，再按相同编号到图 5 查找每一步涉及的结构与资源；两图是同一过程的互补视角，不是两条互不相关的流程。
- 步骤 4 可作为对照练习：在操作顺序中找到它，再到结构视图查看如何从本核当前段取得可写块并推进偏移。编号把“发生什么”与“在哪些结构上发生”连接起来。
- 图 6 另起一套编号，解释当前段耗尽、且本核没有空闲段时如何跨核找段。先确认触发条件，再沿它自己的步骤阅读，不要把其编号接在图 4、图 5 的刷写步骤之后。

图 4 的横向宽度不是实测时延；这些机制示意也不替代性能评估或正确性论证。可复用的组织方式是让操作视图与结构视图共享事件编号，再把资源不足时的处理单独展开并重新编号。

权利边界：尚未核实该论文原图的转载许可；本次只链接原文并提供原创读图说明，不附图片或 PDF，不增加图库图数，也不代表整篇论文逐图研究完成。

<a id="reading-guide-osdi2026-farlock"></a>

## FARLock: Asymmetric RDMA Locking Made Fair
研究对象：分布式协议与协调构件 / 非对称RDMA分布式锁

[原文来源](https://www.usenix.org/system/files/osdi26-hu-yuehao.pdf)
原文链接读图指南：以下图号与物理页码固定对应 USENIX 的 16 页 OSDI 正式 PDF。按图 1 → 图 4 → 图 5 阅读，先比较队列组织的取舍，再用同一到达示例观察锁的交接，最后辨认实现所需字段。

- [图 1：单队列与本地／远程双队列的取舍（PDF 物理第 4 页）](https://www.usenix.org/system/files/osdi26-hu-yuehao.pdf#page=4)。对照早期方案怎样组织等待者，辨认单队列与分开的本地、远程队列各自带来的取舍。先记下 A–E 的到达示例，作为阅读图 4 时的共同参照。
- [图 4：双队列与全局票号下的锁交接（PDF 物理第 6 页）](https://www.usenix.org/system/files/osdi26-hu-yuehao.pdf#page=6)。图 4 保留图 1 的 A–E 场景，在本地／远程双队列之外加入全局票号，用来说明跨队列的交接次序。把等待者、所在队列与票号对齐，追踪接下来由谁获得锁；不要仅根据队列画在上方或下方推断优先级。示例中的到达顺序和等待数字不是普遍的真实时间保证，也不是实测性能结果。
- [图 5：锁与队列节点字段（PDF 物理第 7 页）](https://www.usenix.org/system/files/osdi26-hu-yuehao.pdf#page=7)。分别找出两个队尾指针、票号和交接字段，结合源图图注核对颜色所区分的语义。这张图放大实现结构，不是 A–E 场景的又一次回放；字段的位置与分组用于理解职责，不能当成执行时间线。

读者练习：在同一 A–E 场景里，图 4 增加了哪项信息来化解跨队列的顺序问题？关键是全局票号：先保留本地／远程队列的区分，再观察票号怎样为跨队列交接提供顺序信息。可与本目录的 [Bodega 指南](#reading-guide-osdi2026-bodega)对照：FARLock 解释谁接着获得锁，Bodega 解释承诺何时建立、维持和结束。

图 2、图 3 是测量图，排除在本次非实验机制读图指南之外。示例与字段图不替代性能评估或正确性证明。

权利边界：尚未确认会议论文图像的再分发授权。本次仅发布原文链接与原创说明，不复制图或 PDF，不增加原图库图数，也不代表整篇论文逐图研究或实验复现完成。

<a id="reading-guide-osdi2026-hs"></a>

## hS: Speculative Script Reordering at Subprocess Granularity
研究对象：运行时与调度系统 / 子进程粒度投机脚本运行时

[原文来源](https://www.usenix.org/system/files/osdi26-liargkovas.pdf)
原文链接读图指南：以下图号与物理页码固定对应 USENIX 的 18 页 OSDI 正式 PDF。按图 2 → 图 3 → 图 4 阅读，先分清系统职责，再对照投机执行尝试，最后理解命令实例的状态转移。需要区分三个层次：脚本区段、该轮循环的命令实例、该实例的每次执行尝试（attempt）。

可选预读：以下两步使用另行发布的 48 页演讲稿，页码不与正式论文混用。

1. 看[演讲稿物理第 34 页](https://www.usenix.org/system/files/osdi26_slides-liargkovas.pdf#page=34)，找执行器记录的读集合 R、写集合 W，以及沙箱中的文件系统改动 Δ；追踪这些执行效果怎样交给编排器。
2. 看[演讲稿物理第 39 页](https://www.usenix.org/system/files/osdi26_slides-liargkovas.pdf#page=39)，从脚本索取结果的阻塞请求，找到编排器的等待、提交、重启三类动作。这是决策选项，不表示该页同时演示了三种结果。再回到[正式论文图 3（物理第 5 页）](https://www.usenix.org/system/files/osdi26-liargkovas.pdf#page=5)，找同一轮 h 实例的三次执行尝试。

- [图 2：系统职责与组织（PDF 物理第 4 页）](https://www.usenix.org/system/files/osdi26-liargkovas.pdf#page=4)。先辨认解释器与程序骨架，再沿编排器和执行器之间的联系阅读：程序如何被组织、执行如何被安排、命令如何执行。这些职责解释了图 3 为什么需要并排展示控制流、执行顺序和编排器快照。
- [图 3 与 §2.2：控制流、执行尝试与快照（PDF 物理第 5 页）](https://www.usenix.org/system/files/osdi26-liargkovas.pdf#page=5)。控制流图的节点表示脚本区段；某轮循环中的命令实例可以有多次执行尝试。同一轮的 h 有三次尝试：首次因缺少 g 生成的索引而作废，第二次又受到 e 写数据库的影响而作废，第三次才提交。应把这三次尝试与依赖变化、编排器快照对照，不能因 attempt 或快照出现新标签就判定状态机身份已经更换。
- [图 4：命令实例的状态转移（PDF 物理第 6 页）](https://www.usenix.org/system/files/osdi26-liargkovas.pdf#page=6)，结合 [§3.1（PDF 物理第 7 页）](https://www.usenix.org/system/files/osdi26-liargkovas.pdf#page=7)阅读。依赖冲突时，处于 SE 或 SF 的实例可以回到就绪 R 并重新发起执行。因此一次尝试作废并不意味着该命令实例必须被替换；图 4 描述的是实例可经历的状态变化，图 3 展示的是具体执行尝试。

读者问题：为什么同一个 h 在左边只出现一次，时间线却反复出现；这些出现是否都是新实例？左边表示脚本区段，图 3 同一轮的 h 则是一个命令实例的三次尝试，前两次因依赖冲突作废、第三次提交。先确定所属循环与实例，再数执行尝试，不能仅按快照标签或时间线上的重复出现来判定新实例。

读图时把执行图中的位置理解为顺序，把状态图中的箭头理解为带条件的转移；这些示意不是性能测量，也不能仅凭例子证明正确性。本次不收实验性能图，只发布原文链接与原创说明，不复制图片或 PDF，不增加原图库图数，也不据此声称已取得原图转载许可。

<a id="reading-guide-osdi2026-mimesys"></a>

## Mimesys: Generating Realistic Executable Testing Environments from Resource Usage Traces
研究对象：程序与网络分析、测试、追踪工具 / 资源轨迹驱动的可执行负载生成器

[原文来源](https://www.usenix.org/system/files/osdi26-kim-donghyun.pdf)
原文链接读图指南（USENIX 正式 PDF）：按图 2 → 图 3 → 图 5 阅读，依次回答“谁用”“工具怎样生成中间表示”“这个表示如何落到可执行行为”。Mimesys 为真机生成测试负载，不等于模拟目标硬件。

- [图 2：使用工作流（PDF 第 5 页）](https://www.usenix.org/system/files/osdi26-kim-donghyun.pdf#page=5)。先沿运营方与开发方两侧读：运营方从生产资源使用轨迹生成可执行负载，开发方按硬件条件选取负载，再让它与目标程序共同运行。关注轨迹、生成的负载和目标程序各处在哪一步，避免把整幅图误读成硬件模拟器结构图。
- [图 3：配比生成与训练路径（PDF 第 7 页）](https://www.usenix.org/system/files/osdi26-kim-donghyun.pdf#page=7)。从当前窗口的目标资源轨迹及上一窗口的压力任务配比出发，追踪本窗口配比如何生成。图中还画出了训练路径；阅读时区分训练过程与生成本窗口配比的路径。这里的关键中间表示是压力任务配比，而非目标硬件结构。
- [图 5：从配比到执行安排（PDF 第 9 页）](https://www.usenix.org/system/files/osdi26-kim-donghyun.pdf#page=9)。把配比矩阵与实体 CPU 各核的示例安排对应起来。数值表示压力任务占窗口时长的比例，不是资源利用率实测值；窗口内任务顺序可以打乱，而各任务的时长保持不变。

可复用的图组组织方式：先交代使用者与使用流程，再展开工具如何生成中间表示，最后用具体执行安排说明表示怎样落地。三张图分别解释使用、生成和执行，不要求把它们合并成一张系统总览图。图 4 是实测分布，不纳入本次非实验读图指南；本指南也不代表实验复现或整篇论文逐图研究完成。

权利边界：尚未核实论文图像的公开再分发许可；代码仓库的 Apache 2.0 许可不能据此用于会议 PDF。本条只链接原文，不附图片或 PDF，不增加图库图示条目。

对照 [BulletTime 图1／图3读图指南](#reading-guide-isca-2026-bullettime)：移动一个块，在两篇分别破坏／保留什么？图5与同页正文要求保留每核各 stressor 在窗口内的分配时长，允许窗口内打乱执行顺序；这不是重放原线程事件顺序。BulletTime 则关注追踪扰动下的相对进度与关键操作交错，并须结合其窗口化算法的保序边界阅读。

<a id="reading-guide-osdi2026-mushell"></a>

## μShell: A Microkernel-based FPGA Shell Architecture
研究对象：操作系统、内存分配与硬件管理层 / 模块化FPGA shell及其管理层

[原文来源](https://www.usenix.org/system/files/osdi26-chen-jiyang.pdf)
原文链接读图指南：采用25页 USENIX OSDI 2026正式 PDF（含封面），页码为该文件物理页。

- [F7：系统总览（物理p6）](https://www.usenix.org/system/files/osdi26-chen-jiyang.pdf#page=6)：从 guest 应用和 μShell API 找到特权 μShell OS，再定位 FPGA 内各 vFPGA 与 CEU，区分软件配置职责和硬件能力检查。读图问题：应用要连接两块硬件逻辑时，由谁安排连接、由谁执行访问限制？结合 §3.1 阅读，不把总览框图当作隔离正确性的证明。F3–F6 的测量／分析结果不作为本入口的非实验图。

本轮依据正式来源可读图注和正文核对图号、页码与角色，未完成新视觉审核，不猜配色或箭头几何。仅链接原文，不上传图片/PDF，不改变许可标签。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

<a id="reading-guide-osdi2026-sbb"></a>

## SBB: Eliminating Centralized Bottlenecks in Userspace Network Runtime
研究对象：运行时与调度系统 / 去中心化用户态网络运行时

[原文来源](https://www.usenix.org/system/files/osdi26-hu-kang.pdf)
原文链接读图指南：以下图号与物理页码固定对应 USENIX 的 18 页 OSDI 正式 PDF。按图 1 → 图 5 → 图 6 阅读，先比较运行时的组织方式，再辨认中断来源，最后追踪请求处理阶段。

- [图 1：四种用户态网络运行时的组织方式（PDF 物理第 2 页）](https://www.usenix.org/system/files/osdi26-hu-kang.pdf#page=2)。对照四种组织方式中集中组件是否存在，辨认请求处理由哪些组件承担。这张图用于理解设计差异，不能从组件数量或布局直接推断性能收益。
- [图 5：工作者、队列与中断来源（PDF 物理第 7 页）](https://www.usenix.org/system/files/osdi26-hu-kang.pdf#page=7)。沿工作者与队列的联系阅读，并区分两类中断：网卡负责请求到达通知，定时器用于请求处理期间的抢占。先按来源和用途理解事件，再看它与请求路径的关系，避免将到达通知与抢占当作同一种控制动作。
- [图 6：请求处理的阶段（PDF 物理第 9 页）](https://www.usenix.org/system/files/osdi26-hu-kang.pdf#page=9)。逐阶段核对中断的启用范围：网卡中断在接收阶段启用，定时器中断仅在应用处理阶段启用。不要把某一阶段的中断状态扩展到其他阶段，也不要将两类中断混读。

图 5 的事件号 2、5 与图 6 的步骤编号各自局部有效，不能按相同数字跨图对齐。读者练习：用中断语义而非编号，找出两图对应的请求阶段。可先找到“到达通知”并对应接收阶段，再找到“抢占”并对应应用处理阶段；结构图解释事件来自哪里，阶段图解释它在何时启用。

排除说明：同在 PDF 物理第 7 页的图 4 是仿真结果，不纳入本次非实验机制读图指南。原文页链接包含该图，不表示它也被收录；机制示意也不能代替实验性能证据。

权利边界：尚未核实论文图像的转载许可。本次只发布原文链接与原创说明，不上传图像或 PDF，不增加原图库图数，不代表整篇论文逐图研究或实验复现完成。

<a id="reading-guide-osdi2026-vtc"></a>

## VTC: DNN Compilation with Virtual Tensors for Data Movement Elimination
研究对象：编译器、语言与中间表示 / 虚拟张量DNN编译器

[原文来源](https://www.usenix.org/system/files/osdi26-hu-muyan.pdf)
原文链接读图指南：以 USENIX 正式18页 PDF 为主，以下物理页码含封面；保留目录原有来源与许可标签。

- [F6 → F7(b)（物理第9页）](https://www.usenix.org/system/files/osdi26-hu-muyan.pdf#page=9)：先从 F6 的计算图转到虚拟张量机会图（VTOG）。节点是张量，候选边 u→v 表示 u 可成为 v 的虚拟张量；不是已经选定的实现。F7(b)另用一组冲突示例：边1与2可共存，边3分别与两者冲突，不能把它接成 F6 的下一步执行。
- [F8（物理第10页）](https://www.usenix.org/system/files/osdi26-hu-muyan.pdf#page=10)：回到 F6 的例子，比较三个合法的 points-to 策略，而非算法已经选中的结果。策略3没有边，表示全部张量保留物理表示；K Cache 是输入，在这些策略中都保持物理表示。

可选对照：这里选择的是存储映射。只看[正式版 F8（物理第10页）](https://www.usenix.org/system/files/osdi26-hu-muyan.pdf#page=10)，挑一个有边的策略，问每条指向边最终落在哪个已有物理张量；三个策略是同一计算图中间张量视图的可选表示，不是三次实验结果。再读另一个系统 SANDHI 的[固定 artifact 配置第一组](https://github.com/VimaGupta345/sandhi-artifact/blob/2b24887e8cd2de9c3fdf8897bf91451be514c87b/serving/specs/ds2_spec.json#L1-L13)，问跨模型共享的对象是什么：配置将 `deepseek-coder-7b-instruct-v1.5` 与 `deepseek-math-7b-instruct` 的 `layer: 26`、`mlp.down_proj` 权重组件列在同一共享组。前者追一个计算图中的虚拟指向关系，后者指定跨模型的组件共享；不能把这份 JSON 当作 VTC 的实现或 SANDHI 的论文插图，也不能据配置认定原始权重相同、准确率不变或测量结果成立。本练习不运行 artifact。

读图练习：从候选出边到兼容选择，为什么没有边不等于没有张量或程序没有依赖？这里选择的是虚拟指向关系；没有选择这种关系，张量仍可存放于物理内存，原计算图的依赖也没有因此消失。合法策略与最终性能选择是两个问题。

版本对照：[arXiv:2604.09558v2 §5](https://arxiv.org/html/2604.09558v2#S5)中相应内容为 F7／F8／F9。只对照候选、冲突与合法策略的语义，不沿用正式版图号、页码或假定几何布局相同。本轮另取得精确 arXiv v2 PDF（17页，856004字节，版本页 CC BY 4.0）。实际 PDF 图号为 F6/F7/F8、物理p8/p8/p9，与 HTML F7/F8/F9编号不同；这三张原图已逐图核对并[收录](../gallery/papers/osdi2026-vtc.md)，不把HTML编号沿用到PDF。新增3个固定样本非实验条目；本轮又收录F11/F12（物理p13）两张应用实例，分别是C3K2计算依赖与EfficientViT生成kernel、最终映射。又收录F3（物理p5）与F5（物理p7）两个张量存储映射示意，累计7个固定样本非实验条目，区别于实测F9/F10。另在独立实验轨收录 [PDF F9（物理p12）](../docs/experimental-cost-continued.md#vtc-f9) 与 [PDF F10（物理p13）](../docs/experimental-components-continued.md#vtc-f10)，分别比较组件延迟和绝对毫秒分解，注意表1的组件范围与表3的vLLM基线；实验图不增加非实验覆盖。 [PDF F1规格派生比率](../docs/experimental-cost-continued.md#vtc-f1)与[PDF F2动机混合图](../docs/experimental-components-continued.md#vtc-f2)亦在数据图轨保留；前者非运行实测，后者含计算图与分段实测数字，不计入非实验条目。F4总览含独立图标，暂用[精确原文p6定位](https://arxiv.org/pdf/2604.09558v2#page=6)。

来源链接用于定位；不据此声称与出版社版本字节、图号或排版一致。

