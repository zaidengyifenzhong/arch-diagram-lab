# 按研究对象找论文和图

[返回主页](../README.md) · [完整来源目录](README.md) · [覆盖口径与缺口](../docs/catalog-access-coverage.md)

GitHub 原生 Markdown 导航，无需运行 HTML。由 `python -m scripts.build_object_navigation` 生成；分类与具体对象取自 catalog/papers.json，入口复用覆盖报告的数据。

固定样本 100 个唯一 ID、19 个原始研究对象组：44 篇有原图（224 条），64 篇有专门图号导读，重叠 10 篇，至少一种入口 98 篇。

原图链接在 GitHub 图页直接展示已发布资产；专门导读链接提供原文图号／页码及解读，不等于已收图或全篇完成。样本外补充不进入本页计数。

实验原图按精确论文 ID 和版本接入各组下方，图号直达含图片的读法与署名。样本外实验图单列；不计入上方固定样本原图／导读数字，也不收录仅有原文链接的案例。[两轨去重覆盖及同源对读统计](../docs/catalog-access-coverage.md#dual-track-coverage)。

<a id="design-by-object"></a>
## 按研究对象直达设计精选

精选 296 张既有原图，不是全库 397 条的完整列表，也不新增覆盖。缩略图打开原图页（含来源许可），图号链接进入精选读法；固定样本与样本外逐项标明。

| 研究对象／一张精选预览 | 本类全部精选图卡 |
|---|---|
| **编译器、语言与中间表示**<br>[<img src="../gallery/assets/isca-2025-assassyn-F2-f8f1595bc593dab5.png" alt="Assassyn · ISCA 2025 F2" width="180">](../gallery/papers/isca-2025-assassyn.md#f2) | [Assassyn · ISCA 2025 F2](../docs/design-systems.md#assassyn-target-and-tool)（样本外） · [Assassyn · ISCA 2025 F3](../docs/design-systems.md#assassyn-target-and-tool)（样本外） · [Assassyn · ISCA 2025 F9](../docs/design-systems.md#assassyn-target-and-tool)（样本外） · [Assassyn · ISCA 2025 F10](../docs/design-systems.md#assassyn-target-and-tool)（样本外） · [Assassyn · ISCA 2025 F5](../docs/design-systems.md#assassyn-array-mapping)（样本外） · [Assassyn · ISCA 2025 F7](../docs/design-systems.md#assassyn-call-lowering)（样本外） · [Assassyn · ISCA 2025 F8](../docs/design-systems.md#assassyn-arbiter-rewrite)（样本外） · [VTC · OSDI 2026目录 · arXiv v2 PDF F6](../docs/design-organization.md#vtc-candidate-points-to)（固定样本） · [VTC · OSDI 2026目录 · arXiv v2 PDF F7](../docs/design-organization.md#vtc-candidate-points-to)（固定样本） · [VTC · OSDI 2026目录 · arXiv v2 PDF F8](../docs/design-organization.md#vtc-candidate-points-to)（固定样本） · [VTC · OSDI 2026目录 · arXiv v2 PDF F11](../docs/design-organization.md#vtc-realized-kernels)（固定样本） · [VTC · OSDI 2026目录 · arXiv v2 PDF F12](../docs/design-organization.md#vtc-realized-kernels)（固定样本） · [VTC · OSDI 2026目录 · arXiv v2 PDF F3](../docs/design-organization.md#vtc-layout-mapping)（固定样本） · [VTC · OSDI 2026目录 · arXiv v2 PDF F5](../docs/design-organization.md#vtc-layout-mapping)（固定样本） · [DCC · arXiv v5 F6](../docs/design-organization.md#dcc-front-ir-backend)（固定样本） · [DCC · arXiv v5 F7](../docs/design-organization.md#dcc-front-ir-backend)（固定样本） · [StreamTensor · MICRO 2025 F1](../docs/design-execution.md#tensor-layout-contract)（固定样本） · [StreamTensor · MICRO 2025 F5](../docs/design-execution.md#tensor-layout-contract)（固定样本） · [StreamTensor · MICRO 2025 F3](../docs/design-execution.md#streamtensor-generation-boundary)（固定样本） · [StreamTensor · MICRO 2025 F7](../docs/design-execution.md#streamtensor-nested-rewrite)（固定样本） · [StreamTensor · MICRO 2025 F8](../docs/design-execution.md#streamtensor-token-model)（固定样本） · [DCC · arXiv v5 F3](../docs/design-execution.md#dcc-workflow-backends)（固定样本） · [DCC · arXiv v5 F4](../docs/design-execution.md#dcc-workflow-backends)（固定样本） · [DCC · arXiv v5 F5](../docs/design-execution.md#dcc-draft-trace)（固定样本） · [Chassis · ASPLOS 2025 / arXiv v3 F3](../docs/design-execution.md#chassis-target-description)（固定样本） · [Chassis · ASPLOS 2025 / arXiv v3 F4](../docs/design-execution.md#chassis-representation-cycles)（固定样本） · [Chassis · ASPLOS 2025 / arXiv v3 F1](../docs/design-execution.md#chassis-candidate-loop)（固定样本） · [ISAMORE · ASPLOS 2026 · 样本外补充 F4](../docs/design-execution.md#isamore-instruction-flow)（样本外） · [ISAMORE · ASPLOS 2026 · 样本外补充 F3](../docs/design-execution.md#isamore-egraph-patterns)（样本外） · [ISAMORE · ASPLOS 2026 · 样本外补充 F9](../docs/design-execution.md#isamore-vector-pruning)（样本外） · [ISAMORE · ASPLOS 2026 · 样本外补充 F8](../docs/design-execution.md#isamore-pair-sampling)（样本外） · [ISAMORE · ASPLOS 2026 · 样本外补充 F6](../docs/design-execution.md#isamore-dsl-graph)（样本外） · [ISAMORE · ASPLOS 2026 · 样本外补充 F1](../docs/design-execution.md#isamore-motivation-comparison)（样本外） · [ISAMORE · ASPLOS 2026 · 样本外补充 F13](../docs/design-execution.md#isamore-bitlinear-pattern)（样本外） · [Diffuse / Fusion · ASPLOS 2025 F2](../docs/design-specialized.md#diffuse-ir-example)（固定样本） · [Diffuse / Fusion · ASPLOS 2025 F3](../docs/design-specialized.md#diffuse-ir-example)（固定样本） · [Diffuse / Fusion · ASPLOS 2025 F4](../docs/design-specialized.md#diffuse-partition-dependencies)（固定样本） · [Q-Pilot · arXiv v3 / DAC 2024 F2](../docs/design-specialized.md#qpilot-movable-grid)（固定样本） · [STeP · ASPLOS 2026 F3](../docs/design-specialized.md#step-stream-buffer-shapes)（固定样本） · [STeP · ASPLOS 2026 F6](../docs/design-specialized.md#step-three-shapes)（固定样本） |
| **运行时与调度系统**<br>[<img src="../gallery/assets/eurosys-2026-fix-F5-ddd4b5a650504c29.png" alt="Fix · EuroSys 2026 · 样本外补充 F5" width="180">](../gallery/papers/eurosys-2026-fix.md#f5) | [Fix · EuroSys 2026 · 样本外补充 F5](../docs/design-organization.md#software-boundaries)（样本外） · [Fix · EuroSys 2026 · 样本外补充 F1](../docs/design-organization.md#fix-representation-vocabulary)（样本外） · [Fix · EuroSys 2026 · 样本外补充 F4](../docs/design-organization.md#dependency-vs-order)（样本外） · [Fix · EuroSys 2026 · 样本外补充 F6](../docs/design-organization.md#fix-runtime-boundaries)（样本外） · [Tally · ASPLOS 2025 F1](../docs/design-specialized.md#tally-thread-hierarchy)（固定样本） · [Tally · ASPLOS 2025 F3](../docs/design-specialized.md#tally-kernel-transform)（固定样本） · [Tally · ASPLOS 2025 F4](../docs/design-specialized.md#tally-scheduling-conditions)（固定样本） · [PCcheck · ASPLOS 2025 F5](../docs/design-specialized.md#pccheck-version-placement)（固定样本） · [PCcheck · ASPLOS 2025 F7](../docs/design-specialized.md#pccheck-chunk-overlap)（固定样本） · [Radshield · ASPLOS 2026 F3](../docs/design-specialized.md#radshield-protection-boundaries)（固定样本） |
| **模拟器与仿真平台**<br>[<img src="../gallery/assets/isca-2026-dicephy-F1-d575c7e9879a13b4.png" alt="DICE PHY · ISCA 2026 / arXiv v2 F1" width="180">](../gallery/papers/isca-2026-dicephy.md#f1) | [DICE PHY · ISCA 2026 / arXiv v2 F1](../docs/design-systems.md#chiplet-boundaries)（固定样本） · [DICE PHY · ISCA 2026 / arXiv v2 F4](../docs/design-systems.md#chiplet-boundaries)（固定样本） · [DICE PHY · ISCA 2026 / arXiv v2 F2](../docs/design-systems.md#dice-model-parameters)（固定样本） · [DICE PHY · ISCA 2026 / arXiv v2 F11](../docs/design-systems.md#dice-router-feedback)（固定样本） · [DICE PHY · ISCA 2026 / arXiv v2 F6](../docs/design-systems.md#dice-encoding-layout)（固定样本） · [LoopPoint · TACO 2026 · 样本外补充 F2](../docs/design-systems.md#workflow)（样本外） · [CXL-ClusterSim · IISWC 2026 / arXiv v1 · 样本外补充 F1](../docs/design-systems.md#cxlclustersim-target-boundary)（样本外） · [CXL-ClusterSim · IISWC 2026 / arXiv v1 · 样本外补充 F3](../docs/design-systems.md#cxlclustersim-roi-timeline)（样本外） · [CXL-ClusterSim · IISWC 2026 / arXiv v1 · 样本外补充 F4](../docs/design-systems.md#cxlclustersim-roi-timeline)（样本外） · [OpenCXD · MASCOTS 2025 / arXiv v1 · 样本外补充 F1](../docs/design-systems.md#opencxd-target-vs-hybrid)（样本外） · [OpenCXD · MASCOTS 2025 / arXiv v1 · 样本外补充 F7](../docs/design-systems.md#opencxd-target-vs-hybrid)（样本外） · [MuchiSim · ISPASS 2024 / arXiv v2 · 样本外补充 F1](../docs/design-systems.md#muchisim-target-hierarchy)（样本外） · [RTeAAL Sim · ASPLOS 2026 F22](../docs/design-organization.md#rteaal-select-rank)（固定样本） · [RTeAAL Sim · ASPLOS 2026 F23](../docs/design-organization.md#rteaal-select-rank)（固定样本） · [Ramulator 2.0 · arXiv v1 · 样本外补充 F1](../docs/design-organization.md#ramulator2-interface-implementation)（样本外） · [gem5 20.0+ · arXiv v1 · 历史补充 F3](../docs/design-organization.md#gem5-20-model-boundary)（样本外） · [gem5 20.0+ · arXiv v1 · 历史补充 F4](../docs/design-organization.md#gem5-20-model-boundary)（样本外） · [gem5 20.0+ · arXiv v1 · 历史补充 F5](../docs/design-organization.md#gem5-20-model-boundary)（样本外） · [Virtuoso · ASPLOS 2025 / arXiv v2 F4](../docs/design-execution.md#fault-channels)（固定样本） · [Virtuoso · ASPLOS 2025 / arXiv v2 F5](../docs/design-execution.md#fault-channels)（固定样本） · [Virtuoso · ASPLOS 2025 / arXiv v2 F6](../docs/design-execution.md#fault-channels)（固定样本） · [Virtuoso · ASPLOS 2025 / arXiv v2 F7](../docs/design-execution.md#virtuoso-trace-adapter)（固定样本） · [OmniSim · MICRO 2025 F2](../docs/design-execution.md#target-vs-scheduling)（固定样本） · [OmniSim · MICRO 2025 F7](../docs/design-execution.md#target-vs-scheduling)（固定样本） · [OmniSim · MICRO 2025 F3](../docs/design-execution.md#omnisim-requirement-matrix)（固定样本） · [VLA Quantum · IPDPS 2026 / arXiv v3 F4](../docs/design-execution.md#vector-register-mapping)（固定样本） · [VLA Quantum · IPDPS 2026 / arXiv v3 F1](../docs/design-execution.md#vector-predicate-example)（固定样本） · [RTeAAL Sim · ASPLOS 2026 F13](../docs/design-execution.md#logical-tree-to-arrays)（固定样本） · [RTeAAL Sim · ASPLOS 2026 F14](../docs/design-execution.md#rteaal-input-output)（固定样本） · [RTeAAL Sim · ASPLOS 2026 F12](../docs/design-execution.md#rteaal-format-diff)（固定样本） · [gem5 Resources · ISPASS 2026 / arXiv v2 · 样本外补充 F2](../docs/design-execution.md#gem5-image-boot-workflow)（样本外） · [HBF-EventLab · arXiv v1 · 样本外补充 F1](../docs/design-specialized.md#hbf-eventlab-target-model)（样本外） · [HBF-EventLab · arXiv v1 · 样本外补充 F2](../docs/design-specialized.md#hbf-eventlab-target-model)（样本外） · [HBF-EventLab · arXiv v1 · 样本外补充 F3](../docs/design-specialized.md#hbf-eventlab-address-lifetimes)（样本外） · [HBF-EventLab · arXiv v1 · 样本外补充 F4](../docs/design-specialized.md#hbf-eventlab-address-lifetimes)（样本外） · [HBF-EventLab · arXiv v1 · 样本外补充 F5](../docs/design-specialized.md#hbf-eventlab-eligibility-policies)（样本外） · [HBF-EventLab · arXiv v1 · 样本外补充 F6](../docs/design-specialized.md#hbf-eventlab-eligibility-policies)（样本外） · [IterSim · arXiv v1 · 样本外补充 F2](../docs/design-specialized.md#itersim-single-gpu-boundary)（样本外） · [IterSim · arXiv v1 · 样本外补充 F4](../docs/design-specialized.md#itersim-single-gpu-boundary)（样本外） · [UNIFERENCE · arXiv v1 · 样本外补充 F1](../docs/design-specialized.md#uniference-logical-time)（样本外） · [KIS-S · arXiv v1 · 样本外补充 F1](../docs/design-specialized.md#kis-s-control-loop)（样本外） · [HBF-EventLab · arXiv v1 · 样本外补充 F8](../docs/design-specialized.md#hbf-eventlab-interleave)（样本外） · [SCALE-Sim v3 · arXiv v2 · 样本外补充 F2](../docs/design-data-paths.md#scale-sim-v3-target-mapping)（样本外） · [SCALE-Sim v3 · arXiv v2 · 样本外补充 F4](../docs/design-data-paths.md#scale-sim-v3-target-mapping)（样本外） · [SCALE-Sim v3 · arXiv v2 · 样本外补充 F6](../docs/design-data-paths.md#scale-sim-v3-target-mapping)（样本外） · [SCALE-Sim v3 · arXiv v2 · 样本外补充 F11](../docs/design-data-paths.md#scale-sim-v3-target-mapping)（样本外） · [SCALE-Sim TPU · arXiv v1 · 样本外补充 F1](../docs/design-data-paths.md#scale-sim-tpu-workflow)（样本外） · [Processor Timing Validation · WCET 2023 · 样本外补充 F2](../docs/design-data-paths.md#wcet-processor-timing-replay)（样本外） · [Pydrofoil · ECOOP 2025 · 样本外补充 F1](../docs/design-data-paths.md#pydrofoil-compile-runtime)（样本外） · [Pydrofoil · ECOOP 2025 · 样本外补充 F4](../docs/design-data-paths.md#pydrofoil-compile-runtime)（样本外） · [Pydrofoil · ECOOP 2025 · 样本外补充 F8](../docs/design-data-paths.md#pydrofoil-compile-runtime)（样本外） · [Ossim · arXiv v1 · 样本外补充 F1](../docs/design-data-paths.md#ossim-live-modeled-time)（样本外） · [Ossim · arXiv v1 · 样本外补充 F2](../docs/design-data-paths.md#ossim-live-modeled-time)（样本外） · [Ossim · arXiv v1 · 样本外补充 F3](../docs/design-data-paths.md#ossim-live-modeled-time)（样本外） · [Ossim · arXiv v1 · 样本外补充 F4](../docs/design-data-paths.md#ossim-live-modeled-time)（样本外） · [G-Power · DAC 2026 · 样本外补充 F3](../docs/design-data-paths.md#gpower-model-transfer)（样本外） · [G-Power · DAC 2026 · 样本外补充 F4](../docs/design-data-paths.md#gpower-model-transfer)（样本外） |
| **RTL验证、生成与修复工具**<br>[<img src="../gallery/assets/asplos-2026-vcxlgen-F5-152dd5bffb882c66.png" alt="vCXLGen · ASPLOS 2026 · 样本外补充 F5" width="180">](../gallery/papers/asplos-2026-vcxlgen.md#f5) | [vCXLGen · ASPLOS 2026 · 样本外补充 F5](../docs/design-systems.md#bridge-synthesis-panels)（样本外） · [vCXLGen · ASPLOS 2026 · 样本外补充 F8](../docs/design-systems.md#vcxlgen-verification-abstraction)（样本外） · [vCXLGen · ASPLOS 2026 · 样本外补充 F3](../docs/design-systems.md#vcxlgen-verification-abstraction)（样本外） · [vCXLGen · ASPLOS 2026 · 样本外补充 F4](../docs/design-systems.md#vcxlgen-verification-abstraction)（样本外） · [vCXLGen · ASPLOS 2026 · 样本外补充 F6](../docs/design-systems.md#protocol-branches)（样本外） · [MAGE · DAC 2025 / arXiv v1 F3](../docs/design-specialized.md#mage-debug-evidence)（固定样本） · [Rights / AssertSolver · DAC 2025 F1](../docs/design-specialized.md#rights-trigger-location)（固定样本） · [Compass · ASPLOS 2026 F1](../docs/design-specialized.md#compass-check-refine)（固定样本） |
| **操作系统、内存分配与硬件管理层**<br>[<img src="../gallery/assets/asplos-2026-cxlalloc-F4-65ce4d6ec2841890.png" alt="Cxlalloc · ASPLOS 2026 F4" width="180">](../gallery/papers/asplos-2026-cxlalloc.md#f4) | [Cxlalloc · ASPLOS 2026 F4](../docs/design-execution.md#allocator-lifecycle)（固定样本） · [Cxlalloc · ASPLOS 2026 F2](../docs/design-execution.md#allocator-layout-labels)（固定样本） · [Cxlalloc · ASPLOS 2026 F6](../docs/design-execution.md#success-and-fallback)（固定样本） · [Asterinas · ATC 2025目录 · arXiv v1 F1](../docs/design-data-paths.md#asterinas-trust-vs-tool)（固定样本） · [Asterinas · ATC 2025目录 · arXiv v1 F2](../docs/design-data-paths.md#asterinas-trust-vs-tool)（固定样本） · [Asterinas · ATC 2025目录 · arXiv v1 F3](../docs/design-data-paths.md#asterinas-trust-vs-tool)（固定样本） · [Asterinas · ATC 2025目录 · arXiv v1 F4](../docs/design-data-paths.md#asterinas-trust-vs-tool)（固定样本） · [Asterinas · ATC 2025目录 · arXiv v1 F8](../docs/design-data-paths.md#asterinas-trust-vs-tool)（固定样本） |
| **并发与故障语义模型**<br>[<img src="../gallery/assets/asplos-2026-cxlmodel-F1-e11614782937136f.png" alt="CXL model · ASPLOS 2026 F1" width="180">](../gallery/papers/asplos-2026-cxlmodel.md#f1) | [CXL model · ASPLOS 2026 F1](../docs/design-execution.md#store-flush-semantics)（固定样本） · [CXL model · ASPLOS 2026 F4](../docs/design-execution.md#cxl-topology-contrast)（固定样本） |
| **专用加速器与可重构/存内计算平台**<br>[<img src="../gallery/assets/todaes-2026-redon-F2-c604ae5143df274d.png" alt="ReDON · ACM TODAES 2026 · 样本外补充 F2" width="180">](../gallery/papers/todaes-2026-redon.md#f2) | [ReDON · ACM TODAES 2026 · 样本外补充 F2](../docs/design-systems.md#optical-mapping)（样本外） · [ReDON · ACM TODAES 2026 · 样本外补充 F13](../docs/design-systems.md#redon-error-locations)（样本外） · [Optical image sensing · arXiv v1 · 样本外补充 F1](../docs/design-systems.md#optical-sensing-bottleneck)（样本外） · [PhotoFourier · arXiv v1 · 样本外补充 F3](../docs/design-systems.md#photofourier-pfcu)（样本外） · [PhotoFourier · arXiv v1 · 样本外补充 F4](../docs/design-systems.md#photofourier-pfcu)（样本外） · [PhotoFourier · arXiv v1 · 样本外补充 F5](../docs/design-systems.md#photofourier-pfcu)（样本外） · [PhotoFourier · arXiv v1 · 样本外补充 F9](../docs/design-systems.md#photofourier-pfcu)（样本外） · [Quartz · MICRO 2025 F3](../docs/design-organization.md#hardware-vs-tool)（固定样本） · [Quartz · MICRO 2025 F7](../docs/design-organization.md#hardware-vs-tool)（固定样本） · [Quartz · MICRO 2025 F4](../docs/design-organization.md#quartz-task-composition)（固定样本） · [Quartz · MICRO 2025 F6](../docs/design-organization.md#quartz-partition-compute)（固定样本） · [Quartz · MICRO 2025 F9](../docs/design-organization.md#quartz-data-dependencies)（固定样本） · [Quartz · MICRO 2025 F10](../docs/design-organization.md#quartz-partition-colors)（固定样本） · [DCRA · arXiv v1 · 样本外补充 F1](../docs/design-organization.md#dcra-hierarchical-torus-package)（样本外） · [DCRA · arXiv v1 · 样本外补充 F2](../docs/design-organization.md#dcra-hierarchical-torus-package)（样本外） · [DCRA · arXiv v1 · 样本外补充 F3](../docs/design-organization.md#dcra-hierarchical-torus-package)（样本外） · [DCRA · arXiv v1 · 样本外补充 F12](../docs/design-organization.md#dcra-hierarchical-torus-package)（样本外） · [SAGe · arXiv v4 F8](../docs/design-organization.md#sage-guide-data-array)（固定样本） · [CHIME · arXiv v2 F8](../docs/design-organization.md#chime-layout-overlap)（固定样本） · [CHIME · arXiv v2 F9](../docs/design-organization.md#chime-layout-overlap)（固定样本） · [CHIME · arXiv v2 F10](../docs/design-organization.md#chime-layout-overlap)（固定样本） · [CHIME · arXiv v2 F1](../docs/design-organization.md#chime-conceptual-rooflines)（固定样本） · [CHIME · arXiv v2 F2](../docs/design-organization.md#chime-conceptual-rooflines)（固定样本） · [CHIME · arXiv v2 F5](../docs/design-organization.md#chime-conceptual-rooflines)（固定样本） · [ReDON · ACM TODAES 2026 · 样本外补充 F5](../docs/design-execution.md#parameter-sharing)（样本外） · [GRAINS · arXiv v1 F6](../docs/design-execution.md#grains-host-device)（固定样本） · [CHIME · arXiv v2 F6](../docs/design-specialized.md#chime-placement-pipeline)（固定样本） · [CHIME · arXiv v2 F7](../docs/design-specialized.md#chime-placement-pipeline)（固定样本） · [SAGe · arXiv v4 F12](../docs/design-specialized.md#sage-integration-boundaries)（固定样本） · [SAGe · arXiv v4 F5](../docs/design-specialized.md#sage-read-write-roles)（固定样本） · [SAGe · arXiv v4 F11](../docs/design-specialized.md#sage-unit-paths)（固定样本） · [ZK-Flex · DAC 2026 F4](../docs/design-specialized.md#zkflex-software-array-core)（固定样本） · [GRAINS · arXiv v1 F3](../docs/design-data-paths.md#grains-background-mapping)（固定样本） · [GRAINS · arXiv v1 F7](../docs/design-data-paths.md#grains-background-mapping)（固定样本） · [GRAINS · arXiv v1 F9](../docs/design-data-paths.md#grains-background-mapping)（固定样本） · [GRAINS · arXiv v1 F10](../docs/design-data-paths.md#grains-three-lookup-paths)（固定样本） · [GRAINS · arXiv v1 F11](../docs/design-data-paths.md#grains-three-lookup-paths)（固定样本） · [GRAINS · arXiv v1 F12](../docs/design-data-paths.md#grains-three-lookup-paths)（固定样本） · [GRAINS · arXiv v1 F1](../docs/design-data-paths.md#grains-data-semantics)（固定样本） · [GRAINS · arXiv v1 F2](../docs/design-data-paths.md#grains-data-semantics)（固定样本） · [GRAINS · arXiv v1 F8](../docs/design-data-paths.md#grains-data-semantics)（固定样本） · [SAGe · arXiv v4 F3](../docs/design-data-paths.md#sage-encoding-before-hardware)（固定样本） · [SAGe · arXiv v4 F6](../docs/design-data-paths.md#sage-encoding-before-hardware)（固定样本） · [SAGe · arXiv v4 F9](../docs/design-data-paths.md#sage-encoding-before-hardware)（固定样本） |
| **内存保护与资源隔离构件**<br>[<img src="../gallery/assets/asplos-2026-naylor-F8-abbb5d79fa7137c6.png" alt="CHERI-SIMT · ASPLOS 2026 F8" width="180">](../gallery/papers/asplos-2026-naylor.md#f8) | [CHERI-SIMT · ASPLOS 2026 F8](../docs/design-execution.md#capability-pipeline)（固定样本） · [CHERI-SIMT · ASPLOS 2026 F9](../docs/design-execution.md#cheri-host-device-system)（固定样本） |
| **分布式协议与协调构件**<br>[<img src="../gallery/assets/sosp-2026-xtra-F3-8a43d513a34f2413.png" alt="XTRA · SOSP 2026 · 样本外补充 F3" width="180">](../gallery/papers/sosp-2026-xtra.md#f3) | [XTRA · SOSP 2026 · 样本外补充 F3](../docs/design-systems.md#xtra-coordination)（样本外） · [XTRA · SOSP 2026 · 样本外补充 F4](../docs/design-systems.md#xtra-coordination)（样本外） · [XTRA · SOSP 2026 · 样本外补充 F5](../docs/design-systems.md#xtra-coordination)（样本外） · [CREST · ASPLOS 2026 · 样本外补充 F6](../docs/design-organization.md#cell-conflict)（样本外） · [CREST · ASPLOS 2026 · 样本外补充 F7](../docs/design-organization.md#cell-conflict)（样本外） · [CREST · ASPLOS 2026 · 样本外补充 F5](../docs/design-organization.md#crest-pools-workflow)（样本外） · [CREST · ASPLOS 2026 · 样本外补充 F9](../docs/design-organization.md#transaction-block-overlap)（样本外） · [CREST · ASPLOS 2026 · 样本外补充 F8](../docs/design-organization.md#crest-local-remote)（样本外） · [CREST · ASPLOS 2026 · 样本外补充 F10](../docs/design-organization.md#crest-order-detection)（样本外） · [Bodega · OSDI 2026目录 · arXiv v1 F3](../docs/design-organization.md#bodega-lease-classification)（固定样本） · [Bodega · OSDI 2026目录 · arXiv v1 F2](../docs/design-organization.md#bodega-lease-classification)（固定样本） |
| **文件、存储与缓存软件**<br>[<img src="../gallery/assets/eurosys-2026-ldc-F1-fb0a7d432fae664f.png" alt="LDC · EuroSys 2026 · 样本外补充 F1" width="180">](../gallery/papers/eurosys-2026-ldc.md#f1) | [LDC · EuroSys 2026 · 样本外补充 F1](../docs/design-systems.md#cache-placement)（样本外） · [LDC · EuroSys 2026 · 样本外补充 F4](../docs/design-systems.md#cache-placement)（样本外） · [HMFS · SoCC 2025 · 样本外补充 F3](../docs/design-systems.md#metadata-structure)（样本外） · [STRAW · arXiv v1 · 样本外补充 F6](../docs/design-systems.md#straw-read-reclaim)（样本外） · [STRAW · arXiv v1 · 样本外补充 F7](../docs/design-systems.md#straw-read-reclaim)（样本外） · [HMFS · SoCC 2025 · 样本外补充 F6](../docs/design-organization.md#directory-listing-timeline)（样本外） · [HMFS · SoCC 2025 · 样本外补充 F4](../docs/design-execution.md#create-commit-boundary)（样本外） · [HMFS · SoCC 2025 · 样本外补充 F5](../docs/design-execution.md#create-commit-boundary)（样本外） |
| **程序与网络分析、测试、追踪工具**<br>[<img src="../gallery/assets/ipdps2026-uctrace-F1-c08b5a7f0b595400.png" alt="ucTrace · IPDPS 2026 / arXiv v1 F1" width="180">](../gallery/papers/ipdps2026-uctrace.md#f1) | [ucTrace · IPDPS 2026 / arXiv v1 F1](../docs/design-execution.md#uctrace-layer-paths)（固定样本） · [ucTrace · IPDPS 2026 / arXiv v1 F2](../docs/design-execution.md#uctrace-recording-flow)（固定样本） |
| **矩阵与张量计算内核**<br>[<img src="../gallery/assets/ics-2025-fused3s-F2-7e2e1166c3d4aee1.png" alt="Fused3S · ICS 2025 · 样本外补充 F2" width="180">](../gallery/papers/ics-2025-fused3s.md#f2) | [Fused3S · ICS 2025 · 样本外补充 F2](../docs/design-organization.md#thread-block-ownership)（样本外） · [Fused3S · ICS 2025 · 样本外补充 F3](../docs/design-organization.md#fused3s-warp-storage)（样本外） · [Fused3S · ICS 2025 · 样本外补充 F4](../docs/design-organization.md#fused3s-layout-comparison)（样本外） |
| **EDA工具与电路设计表示**<br>[<img src="../gallery/assets/arxiv-2024-chiplet-gym-F2-9e2a8bc77d932c6a.png" alt="Chiplet-Gym · arXiv v1 · 样本外补充 F2" width="180">](../gallery/papers/arxiv-2024-chiplet-gym.md#f2) | [Chiplet-Gym · arXiv v1 · 样本外补充 F2](../docs/design-organization.md#chiplet-gym-package-mapping)（样本外） · [Chiplet-Gym · arXiv v1 · 样本外补充 F5](../docs/design-organization.md#chiplet-gym-package-mapping)（样本外） · [Chiplet-Gym · arXiv v1 · 样本外补充 F1](../docs/design-organization.md#chiplet-gym-pe-array-abstraction)（样本外） · [TRACE · arXiv v3 F1](../docs/design-execution.md#trace-input-roles)（固定样本） · [TRACE · arXiv v3 F2](../docs/design-execution.md#circuit-node-roles)（固定样本） · [TRACE · arXiv v3 F3](../docs/design-execution.md#trace-graph-sequence)（固定样本） · [HyPAS · DAC 2026 · 样本外补充 F1](../docs/design-specialized.md#hypas-paradigm-paths)（样本外） · [HyPAS · DAC 2026 · 样本外补充 F2](../docs/design-specialized.md#hypas-stage-handoff)（样本外） · [HyPAS · DAC 2026 · 样本外补充 F3](../docs/design-specialized.md#hypas-model-gradients)（样本外） · [2D-ThermAl · arXiv v2 / TCAD DOI · 样本外补充 F2](../docs/design-specialized.md#thermal-data-model)（样本外） · [2D-ThermAl · arXiv v2 / TCAD DOI · 样本外补充 F4](../docs/design-specialized.md#thermal-data-model)（样本外） · [HI carbon · arXiv v1 · 样本外补充 F2](../docs/design-specialized.md#hi-carbon-package-boundary)（样本外） · [HI carbon · arXiv v1 · 样本外补充 F4](../docs/design-specialized.md#hi-carbon-package-boundary)（样本外） · [Chiplet-Gym · arXiv v1 · 样本外补充 F4](../docs/design-specialized.md#chiplet-gym-hardware-tool-boundary)（样本外） · [Chiplet-Gym · arXiv v1 · 样本外补充 F6](../docs/design-specialized.md#chiplet-gym-hardware-tool-boundary)（样本外） |
| **CPU/GPU处理器与执行构件**<br>[<img src="../gallery/assets/micro-2025-modern-gpu-F3-e6a5144383da4169.png" alt="Modern GPU · MICRO 2025目录 · arXiv v1 F3" width="180">](../gallery/papers/micro-2025-modern-gpu.md#f3) | [Modern GPU · MICRO 2025目录 · arXiv v1 F3](../docs/design-organization.md#modern-gpu-shared-local)（固定样本） · [Modern GPU · MICRO 2025目录 · arXiv v1 F2](../docs/design-organization.md#modern-gpu-shared-local)（固定样本） · [ATR · MICRO 2025 F3](../docs/design-execution.md#register-lifetime)（固定样本） · [ATR · MICRO 2025 F7](../docs/design-execution.md#atr-hardware-modifications)（固定样本） · [ATR · MICRO 2025 F9](../docs/design-execution.md#atr-bulk-marking-pipeline)（固定样本） · [LoopFrog · MICRO 2025 F3](../docs/design-execution.md#loopfrog-buffer-boundary)（固定样本） · [LoopFrog · MICRO 2025 F4](../docs/design-execution.md#loopfrog-buffer-boundary)（固定样本） · [LoopFrog · MICRO 2025 F2](../docs/design-execution.md#loopfrog-loop-window)（固定样本） · [LoopFrog · MICRO 2025 F5](../docs/design-execution.md#loopfrog-read-selection)（固定样本） · [StackEngine · MICRO 2025 F1](../docs/design-specialized.md#stackengine-pipeline-labels)（固定样本） |
| **机器学习训练与推理系统**<br>[<img src="../gallery/assets/atc-2025-deepserve-F1-dc4a65a36530d511.png" alt="DeepServe · USENIX ATC 2025 / arXiv v3 · 样本外补充 F1" width="180">](../gallery/papers/atc-2025-deepserve.md#f1) | [DeepServe · USENIX ATC 2025 / arXiv v3 · 样本外补充 F1](../docs/design-systems.md#deepserve-executor-hierarchy)（样本外） · [DeepServe · USENIX ATC 2025 / arXiv v3 · 样本外补充 F2](../docs/design-systems.md#deepserve-executor-hierarchy)（样本外） · [GNN Stream · GRADES-NDA 2025 · 样本外补充 F3](../docs/design-systems.md#gnn-stream-pipeline)（样本外） · [BlockLLM · arXiv v2 · 样本外补充 F1](../docs/design-systems.md#blockllm-block-zoo)（样本外） · [BlockLLM · arXiv v2 · 样本外补充 F6](../docs/design-systems.md#blockllm-block-zoo)（样本外） · [CaraServe · arXiv v1 · 样本外补充 F6](../docs/design-systems.md#caraserve-cpu-gpu)（样本外） · [CaraServe · arXiv v1 · 样本外补充 F7](../docs/design-systems.md#caraserve-cpu-gpu)（样本外） · [CaraServe · arXiv v1 · 样本外补充 F8](../docs/design-systems.md#caraserve-cpu-gpu)（样本外） · [Evolving Workloads · arXiv v3 · 样本外补充 F2](../docs/design-systems.md#evolving-workloads-state)（样本外） · [Evolving Workloads · arXiv v3 · 样本外补充 F3](../docs/design-systems.md#evolving-workloads-state)（样本外） · [Keyformer · arXiv v2 · 样本外补充 F2](../docs/design-systems.md#keyformer-attention-state)（样本外） · [Keyformer · arXiv v2 · 样本外补充 F6](../docs/design-systems.md#keyformer-attention-state)（样本外） · [Beyond Binary Priorities · arXiv v1 · 样本外补充 F1](../docs/design-systems.md#beyond-binary-scheduler-migration)（样本外） · [Beyond Binary Priorities · arXiv v1 · 样本外补充 F4](../docs/design-systems.md#beyond-binary-scheduler-migration)（样本外） · [Sandwich · DAC 2026 F5](../docs/design-execution.md#serving-plan-runtime)（固定样本） · [Sandwich · DAC 2026 F1](../docs/design-execution.md#sandwich-stage-tradeoff)（固定样本） · [Sandwich · DAC 2026 F6](../docs/design-execution.md#sandwich-resource-tree)（固定样本） · [Beyond Binary Priorities · arXiv v1 · 样本外补充 F2](../docs/design-data-paths.md#beyond-binary-virtual-capacity)（样本外） · [Beyond Binary Priorities · arXiv v1 · 样本外补充 F3](../docs/design-data-paths.md#beyond-binary-virtual-capacity)（样本外） |
| **光学模型训练与逆设计系统**<br>[<img src="../gallery/assets/arxiv-2025-laser-onn-training-F17-d107f1367b64d943.png" alt="Laser ONN training · arXiv v1 · 样本外补充 F17" width="180">](../gallery/papers/arxiv-2025-laser-onn-training.md#f17) | [Laser ONN training · arXiv v1 · 样本外补充 F17](../docs/design-specialized.md#laser-onn-training-loop)（样本外） · [Laser ONN training · arXiv v1 · 样本外补充 F18](../docs/design-specialized.md#laser-onn-training-loop)（样本外） · [Laser ONN training · arXiv v1 · 样本外补充 F19](../docs/design-specialized.md#laser-onn-training-loop)（样本外） |
| **互连、网络接口与数据通路**<br>[<img src="../gallery/assets/arxiv-2025-sdr-rdma-F1-d4db0f0d7e947d0f.png" alt="SDR-RDMA · arXiv v2 · 样本外补充 F1" width="180">](../gallery/papers/arxiv-2025-sdr-rdma.md#f1) | [SDR-RDMA · arXiv v2 · 样本外补充 F1](../docs/design-systems.md#sdr-rdma-stack-offload)（样本外） · [SDR-RDMA · arXiv v2 · 样本外补充 F7](../docs/design-systems.md#sdr-rdma-stack-offload)（样本外） · [OpenRDMA · arXiv v1 · 样本外补充 F1](../docs/design-systems.md#openrdma-gpu-nic)（样本外） · [OpenRDMA · arXiv v1 · 样本外补充 F2](../docs/design-systems.md#openrdma-gpu-nic)（样本外） · [OpenRDMA · arXiv v1 · 样本外补充 F5](../docs/design-organization.md#openrdma-path-endpoint)（样本外） · [OpenRDMA · arXiv v1 · 样本外补充 F6](../docs/design-organization.md#openrdma-path-endpoint)（样本外） · [OpenRDMA · arXiv v1 · 样本外补充 F7](../docs/design-organization.md#openrdma-path-endpoint)（样本外） · [OpenRDMA · arXiv v1 · 样本外补充 F8](../docs/design-organization.md#openrdma-path-endpoint)（样本外） · [OpenRDMA · arXiv v1 · 样本外补充 F9](../docs/design-organization.md#openrdma-path-endpoint)（样本外） · [OpenRDMA · arXiv v1 · 样本外补充 F10](../docs/design-organization.md#openrdma-path-endpoint)（样本外） · [OpenRDMA · arXiv v1 · 样本外补充 F11](../docs/design-organization.md#openrdma-path-endpoint)（样本外） · [ObNoCs · arXiv v1 · 样本外补充 F1](../docs/design-organization.md#obnocs-topology-switch)（样本外） · [ObNoCs · arXiv v1 · 样本外补充 F2](../docs/design-organization.md#obnocs-topology-switch)（样本外） · [ObNoCs · arXiv v1 · 样本外补充 F4](../docs/design-organization.md#obnocs-topology-switch)（样本外） · [ObNoCs · arXiv v1 · 样本外补充 F9](../docs/design-organization.md#obnocs-topology-switch)（样本外） · [BALBOA · OSDI 2026目录 · arXiv v1 F2](../docs/design-organization.md#balboa-rx-tx-state)（固定样本） · [BALBOA · OSDI 2026目录 · arXiv v1 F3](../docs/design-organization.md#balboa-rx-tx-state)（固定样本） · [NetSparse · MICRO 2025 F4](../docs/design-execution.md#nic-boundaries)（固定样本） · [NetSparse · MICRO 2025 F1](../docs/design-execution.md#netsparse-entry-transfer)（固定样本） · [NetSparse · MICRO 2025 F5](../docs/design-execution.md#netsparse-rig-ports)（固定样本） · [NetSparse · MICRO 2025 F7](../docs/design-execution.md#netsparse-rig-ports)（固定样本） · [NetSparse · MICRO 2025 F6](../docs/design-execution.md#netsparse-packet-fields)（固定样本） · [NetSparse · MICRO 2025 F8](../docs/design-execution.md#netsparse-switch-paths)（固定样本） · [NetSparse · MICRO 2025 F11](../docs/design-execution.md#netsparse-network-scale)（固定样本） · [NetSparse · MICRO 2025 F9](../docs/design-execution.md#netsparse-segment-selection)（固定样本） · [CXL-NIC · MICRO 2025 F5](../docs/design-execution.md#cxlnic-structure-polling)（固定样本） · [CXL-NIC · MICRO 2025 F6](../docs/design-execution.md#cxlnic-structure-polling)（固定样本） · [CXL-NIC · MICRO 2025 F8](../docs/design-execution.md#cxlnic-role-request-map)（固定样本） · [PCM · arXiv v1 · 样本外补充 F3](../docs/design-specialized.md#pcm-handler-shell)（样本外） · [PCM · arXiv v1 · 样本外补充 F4](../docs/design-specialized.md#pcm-handler-shell)（样本外） · [OpenRDMA · arXiv v1 · 样本外补充 F3](../docs/design-specialized.md#openrdma-flag-credit)（样本外） · [OpenRDMA · arXiv v1 · 样本外补充 F4](../docs/design-specialized.md#openrdma-flag-credit)（样本外） · [SDR-RDMA · arXiv v2 · 样本外补充 F5](../docs/design-specialized.md#sdr-rdma-address-late-packet)（样本外） · [SDR-RDMA · arXiv v2 · 样本外补充 F6](../docs/design-specialized.md#sdr-rdma-address-late-packet)（样本外） · [SDR-RDMA · arXiv v2 · 样本外补充 F4](../docs/design-specialized.md#sdr-rdma-completion-reliability)（样本外） · [SDR-RDMA · arXiv v2 · 样本外补充 F8](../docs/design-specialized.md#sdr-rdma-completion-reliability)（样本外） · [ObNoCs · arXiv v1 · 样本外补充 F5](../docs/design-data-paths.md#obnocs-topology-small-multiples)（样本外） |
| **缓存、地址转换与DRAM系统**<br>[<img src="../gallery/assets/asplos-2026-pipm-F6-4ba81c7e9fa7bba7.png" alt="PIPM · ASPLOS 2026 · 样本外补充 F6" width="180">](../gallery/papers/asplos-2026-pipm.md#f6) | [PIPM · ASPLOS 2026 · 样本外补充 F6](../docs/design-systems.md#overview)（样本外） · [PIPM · ASPLOS 2026 · 样本外补充 F1](../docs/design-systems.md#pipm-topology-evidence)（样本外） · [PIPM · ASPLOS 2026 · 样本外补充 F9](../docs/design-systems.md#pipm-resource-events)（样本外） · [LVM · MICRO 2025 F4](../docs/design-systems.md#representation)（固定样本） · [LVM · MICRO 2025 F8](../docs/design-systems.md#representation)（固定样本） · [LVM · MICRO 2025 F7](../docs/design-systems.md#lvm-hardware-placement)（固定样本） · [LVM · MICRO 2025 F5](../docs/design-systems.md#lvm-insertion-before-after)（固定样本） · [CoaXiaL · arXiv v1 · 样本外补充 F4](../docs/design-systems.md#coaxial-target-architecture)（样本外） · [Revelator · arXiv v2 F1](../docs/design-execution.md#same-input-new-path)（固定样本） · [Revelator · arXiv v2 F4](../docs/design-execution.md#revelator-os-hardware)（固定样本） · [Revelator · arXiv v2 F6](../docs/design-execution.md#revelator-filter-example)（固定样本） · [Revelator · arXiv v2 F8](../docs/design-execution.md#revelator-nested-paths)（固定样本） · [Loaded Dice · ISCA 2026 / arXiv v1 F3](../docs/design-specialized.md#prism-queue-roles)（固定样本） · [ColumnDisturb · MICRO 2025 F3](../docs/design-specialized.md#dram-zoom-levels)（固定样本） · [RaS · arXiv v1 · 样本外补充 F2](../docs/design-specialized.md#ras-cache-fill-boundary)（样本外） · [RaS · arXiv v1 · 样本外补充 F3](../docs/design-specialized.md#ras-cache-fill-boundary)（样本外） |
| **量子纠错解码算法与软件**<br>[<img src="../gallery/assets/arxiv-2507.00254v3-bpsf-F4-919d277f6fa24f4c.png" alt="BP-SF · arXiv v3 F4" width="180">](../gallery/papers/hpca-2026-bpsf.md#f4) | [BP-SF · arXiv v3 F4](../docs/design-execution.md#success-and-fallback)（固定样本） |

<a id="experimental-by-object"></a>
## 按研究对象直达实验原图

只列已发布图片，链接直接进入对应图卡；固定样本与样本外分别计数，不计入上方非实验覆盖。

| 研究对象 | 固定样本：篇／图 | 样本外：篇／图 | 第一张真实图卡 |
|---|---|---|---|
| [编译器、语言与中间表示](#experimental-object-编译器、语言与中间表示) | 4／19 | 2／9 | Assassyn: A Unified Abstraction for Architectural Simulation and Implementation · [F17](../docs/experimental-cost.md#assassyn-f17) |
| [运行时与调度系统](#experimental-object-运行时与调度系统) | 1／3 | 1／4 | Fix: externalizing network I/O in serverless computing · [F7](../docs/experimental-cost.md#fix-f7) |
| [模拟器与仿真平台](#experimental-object-模拟器与仿真平台) | 5／55 | 13／63 | Accelerating the Simulation of Parallel Workloads using Loop-Bounded Checkpoints · [F5](../docs/experimental-validation.md#looppoint-f5) |
| [RTL验证、生成与修复工具](#experimental-object-rtl验证、生成与修复工具) | 1／2 | 1／5 | vCXLGen: Automated Synthesis and Verification of CXL Bridges for Heterogeneous Architectures · [F13](../docs/experimental-components.md#vcxlgen-f13) |
| [操作系统、内存分配与硬件管理层](#experimental-object-操作系统、内存分配与硬件管理层) | 2／9 | 0／0 | ASTERINAS: A Linux ABI-Compatible, Rust-Based Framekernel OS with a Small and Sound TCB · [F5](../docs/experimental-sensitivity-reliability.md#asterinas-f5) |
| [并发与故障语义模型](#experimental-object-并发与故障语义模型) | 1／1 | 0／0 | A Programming Model for Disaggregated Memory over CXL · [F5](../docs/experimental-cost-continued.md#cxl0-f5) |
| [专用加速器与可重构/存内计算平台](#experimental-object-专用加速器与可重构-存内计算平台) | 5／36 | 4／24 | ReDON: Recurrent Diffractive Optical Neural Processor with Reconfigurable Self-Modulated Nonlinearity · [F11](../docs/experimental-cost.md#redon-f11) |
| [分布式协议与协调构件](#experimental-object-分布式协议与协调构件) | 1／10 | 2／17 | CREST: High-Performance Contention Resolution for Disaggregated Transactions · [F14](../docs/experimental-components.md#crest-f14) |
| [文件、存储与缓存软件](#experimental-object-文件、存储与缓存软件) | 0／0 | 3／28 | A Logically Disaggregated Cache for Replicated Storage Systems · [F10](../docs/experimental-sensitivity.md#ldc-f10) |
| [程序与网络分析、测试、追踪工具](#experimental-object-程序与网络分析、测试、追踪工具) | 2／15 | 0／0 | Nugget: Portable Program Snippets · [F2](../docs/experimental-cost-continued.md#nugget-f2) |
| [矩阵与张量计算内核](#experimental-object-矩阵与张量计算内核) | 0／0 | 1／4 | Fused3S: Fast Sparse Attention on Tensor Cores · [F7](../docs/experimental-components.md#fused3s-f7) |
| [EDA工具与电路设计表示](#experimental-object-eda工具与电路设计表示) | 1／1 | 4／15 | HyPAS: A Hybrid Optimization Framework for Placement and Sizing Co-Optimization · [F5](../docs/experimental-cost.md#hypas-f5) |
| [CPU/GPU处理器与执行构件](#experimental-object-cpu-gpu处理器与执行构件) | 2／8 | 0／0 | Analyzing Modern NVIDIA GPU cores · [F4](../docs/experimental-time.md#modern-gpu-f4) |
| [机器学习训练与推理系统](#experimental-object-机器学习训练与推理系统) | 0／0 | 7／16 | DeepServe: Serverless Large Language Model Serving at Scale · [F6](../docs/experimental-sensitivity.md#deepserve-f6) |
| [光学模型训练与逆设计系统](#experimental-object-光学模型训练与逆设计系统) | 1／12 | 1／14 | Model-free front-to-end training of a large high performance laser neural network · [F32](../docs/experimental-time.md#laser-onn-f32) |
| [互连、网络接口与数据通路](#experimental-object-互连、网络接口与数据通路) | 1／7 | 4／27 | SDR-RDMA: Software-Defined Reliability Architecture for Planetary Scale RDMA Communication · [F15](../docs/experimental-cost.md#sdr-rdma-f15) |
| [缓存、地址转换与DRAM系统](#experimental-object-缓存、地址转换与dram系统) | 0／0 | 3／13 | PIPM: Partial and Incremental Page Migration for Multi-host CXL Disaggregated Shared Memory · [F15](../docs/experimental-sensitivity.md#pipm-f15) |
| [量子纠错解码算法与软件](#experimental-object-量子纠错解码算法与软件) | 1／15 | 0／0 | Fully Parallelized BP Decoding for Quantum LDPC Codes Can Outperform BP-OSD · [F14](../docs/experimental-time.md#bpsf-f14) |

## 全部固定样本与双轨入口

- [编译器、语言与中间表示（11 篇）](#object-编译器、语言与中间表示) · 含实验原图
- [运行时与调度系统（8 篇）](#object-运行时与调度系统) · 含实验原图
- [模拟器与仿真平台（12 篇）](#object-模拟器与仿真平台) · 含实验原图
- [RTL验证、生成与修复工具（6 篇）](#object-rtl验证、生成与修复工具) · 含实验原图
- [操作系统、内存分配与硬件管理层（3 篇）](#object-操作系统、内存分配与硬件管理层) · 含实验原图
- [并发与故障语义模型（1 篇）](#object-并发与故障语义模型) · 含实验原图
- [专用加速器与可重构/存内计算平台（11 篇）](#object-专用加速器与可重构-存内计算平台) · 含实验原图
- [内存保护与资源隔离构件（3 篇）](#object-内存保护与资源隔离构件)
- [分布式协议与协调构件（3 篇）](#object-分布式协议与协调构件) · 含实验原图
- [文件、存储与缓存软件（4 篇）](#object-文件、存储与缓存软件) · 含实验原图
- [程序与网络分析、测试、追踪工具（6 篇）](#object-程序与网络分析、测试、追踪工具) · 含实验原图
- [矩阵与张量计算内核（1 篇）](#object-矩阵与张量计算内核) · 含实验原图
- [EDA工具与电路设计表示（4 篇）](#object-eda工具与电路设计表示) · 含实验原图
- [CPU/GPU处理器与执行构件（9 篇）](#object-cpu-gpu处理器与执行构件) · 含实验原图
- [机器学习训练与推理系统（2 篇）](#object-机器学习训练与推理系统) · 含实验原图
- [光学模型训练与逆设计系统（1 篇）](#object-光学模型训练与逆设计系统) · 含实验原图
- [互连、网络接口与数据通路（4 篇）](#object-互连、网络接口与数据通路) · 含实验原图
- [缓存、地址转换与DRAM系统（10 篇）](#object-缓存、地址转换与dram系统) · 含实验原图
- [量子纠错解码算法与软件（1 篇）](#object-量子纠错解码算法与软件) · 含实验原图

<a id="object-编译器、语言与中间表示"></a>

## 编译器、语言与中间表示

11 篇；有入口 11/11；原图 7 篇／51 条；专门导读 5 篇；重叠 1 篇。

| 论文（唯一 ID） | 具体研究对象 | GitHub 原图 | 专门图号导读 |
|---|---|---|---|
| Target-Aware Implementation of Real Expressions<br>`asplos-2025-chassis` | Chassis目标感知数值表达式编译器 | [F1](../gallery/papers/asplos-2025-chassis.md#f1) · [F2](../gallery/papers/asplos-2025-chassis.md#f2) · [F3](../gallery/papers/asplos-2025-chassis.md#f3) · [F4](../gallery/papers/asplos-2025-chassis.md#f4) · [F5](../gallery/papers/asplos-2025-chassis.md#f5) · [F6](../gallery/papers/asplos-2025-chassis.md#f6) | 无独立导读 |
| Composing Distributed Computations Through Task and Kernel Fusion<br>`asplos-2025-fusion` | Diffuse分布式任务与内核融合IR及编译系统 | [F1](../gallery/papers/asplos-2025-fusion.md#f1) · [F2](../gallery/papers/asplos-2025-fusion.md#f2) · [F3](../gallery/papers/asplos-2025-fusion.md#f3) · [F4](../gallery/papers/asplos-2025-fusion.md#f4) · [F5](../gallery/papers/asplos-2025-fusion.md#f5) · [F6](../gallery/papers/asplos-2025-fusion.md#f6) · [F7](../gallery/papers/asplos-2025-fusion.md#f7) · [F8](../gallery/papers/asplos-2025-fusion.md#f8) | 无独立导读 |
| Parameterized Hardware Design with Latency-Abstract Interfaces<br>`asplos-2026-lilac` | Lilac参数化硬件描述语言与接口类型系统 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-asplos-2026-lilac) |
| Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism<br>`asplos-2026-step` | STeP动态张量程序流式语言抽象 | [F2](../gallery/papers/asplos-2026-step.md#f2) · [F3](../gallery/papers/asplos-2026-step.md#f3) · [F4](../gallery/papers/asplos-2026-step.md#f4) · [F5](../gallery/papers/asplos-2026-step.md#f5) · [F6](../gallery/papers/asplos-2026-step.md#f6) · [F7](../gallery/papers/asplos-2026-step.md#f7) · [F11](../gallery/papers/asplos-2026-step.md#f11) · [F16](../gallery/papers/asplos-2026-step.md#f16) | 无独立导读 |
| Sequential Specifications for Precise Hardware Exceptions<br>`asplos-2026-xpdl` | XPDL精确异常硬件描述语言 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-asplos-2026-xpdl) |
| Q-Pilot: Field Programmable Qubit Array Compilation with Flying Ancillas<br>`dac-2024-qpilot` | Q-Pilot可移动中性原子阵列量子编译器 | [F1](../gallery/papers/dac-2024-qpilot.md#f1) · [F2](../gallery/papers/dac-2024-qpilot.md#f2) · [F3](../gallery/papers/dac-2024-qpilot.md#f3) · [F4](../gallery/papers/dac-2024-qpilot.md#f4) · [F5](../gallery/papers/dac-2024-qpilot.md#f5) · [F6](../gallery/papers/dac-2024-qpilot.md#f6) · [F7](../gallery/papers/dac-2024-qpilot.md#f7) · [F8](../gallery/papers/dac-2024-qpilot.md#f8) | 无独立导读 |
| QuCLEAR: Clifford Extraction and Absorption for Quantum Circuit Optimization<br>`hpca-2025-quclear` | QuCLEAR量子电路编译工具链 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-hpca-2025-quclear) |
| Leveraging Compilation Statistics for Compiler Phase Ordering<br>`ipdps2025-citroen` | CITROEN编译遍序调优工具 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-ipdps2025-citroen) |
| DCC: Data-Centric Compilation of Machine Learning Kernels for Processing-In-Memory Architectures<br>`isca-2026-dcc` | DCC PIM内核编译器 | [F1](../gallery/papers/isca-2026-dcc.md#f1) · [F3](../gallery/papers/isca-2026-dcc.md#f3) · [F4](../gallery/papers/isca-2026-dcc.md#f4) · [F5](../gallery/papers/isca-2026-dcc.md#f5) · [F6](../gallery/papers/isca-2026-dcc.md#f6) · [F7](../gallery/papers/isca-2026-dcc.md#f7) | 无独立导读 |
| StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs<br>`micro-2025-streamtensor` | 流式张量编译器与itensor IR | [F1](../gallery/papers/micro-2025-streamtensor.md#f1) · [F2](../gallery/papers/micro-2025-streamtensor.md#f2) · [F3](../gallery/papers/micro-2025-streamtensor.md#f3) · [F4](../gallery/papers/micro-2025-streamtensor.md#f4) · [F5](../gallery/papers/micro-2025-streamtensor.md#f5) · [F6](../gallery/papers/micro-2025-streamtensor.md#f6) · [F7](../gallery/papers/micro-2025-streamtensor.md#f7) · [F8](../gallery/papers/micro-2025-streamtensor.md#f8) | 无独立导读 |
| VTC: DNN Compilation with Virtual Tensors for Data Movement Elimination<br>`osdi2026-vtc` | 虚拟张量DNN编译器 | [F6](../gallery/papers/osdi2026-vtc.md#f6) · [F7](../gallery/papers/osdi2026-vtc.md#f7) · [F8](../gallery/papers/osdi2026-vtc.md#f8) · [F11](../gallery/papers/osdi2026-vtc.md#f11) · [F12](../gallery/papers/osdi2026-vtc.md#f12) · [F3](../gallery/papers/osdi2026-vtc.md#f3) · [F5](../gallery/papers/osdi2026-vtc.md#f5) | [图号级导读](../catalog/README.md#reading-guide-osdi2026-vtc) |

<a id="experimental-object-编译器、语言与中间表示"></a>

### 固定样本实验原图（独立轨道，不改变覆盖口径）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **VTC: DNN Compilation with Virtual Tensors for Data Movement Elimination**<br>唯一 ID：`osdi2026-vtc`<br>arXiv:2604.09558v2, 17-page preprint PDF; figures numbered by the PDF rather than HTML or publisher edition | [F9](../docs/experimental-cost-continued.md#vtc-f9) · [F10](../docs/experimental-components-continued.md#vtc-f10) · [F1](../docs/experimental-cost-continued.md#vtc-f1) · [F2](../docs/experimental-components-continued.md#vtc-f2) | [F3](../gallery/papers/osdi2026-vtc.md#f3) · [F5](../gallery/papers/osdi2026-vtc.md#f5) · [F6](../gallery/papers/osdi2026-vtc.md#f6) · [F7](../gallery/papers/osdi2026-vtc.md#f7) · [F8](../gallery/papers/osdi2026-vtc.md#f8) · [F11](../gallery/papers/osdi2026-vtc.md#f11) · [F12](../gallery/papers/osdi2026-vtc.md#f12) |
| **DCC: Data-Centric Compilation of Machine Learning Kernels for Processing-In-Memory Architectures**<br>唯一 ID：`isca-2026-dcc`<br>arXiv:2511.15503v5, 28 August 2026, 19-page author preprint | [F2](../docs/experimental-components-continued.md#dcc-f2) · [F8](../docs/experimental-sensitivity-continued.md#dcc-f8) · [F9](../docs/experimental-sensitivity-continued.md#dcc-f9) · [F10](../docs/experimental-sensitivity-continued.md#dcc-f10) · [F11](../docs/experimental-components-continued.md#dcc-f11) · [F12](../docs/experimental-components-continued.md#dcc-f12) · [F13](../docs/experimental-components-continued.md#dcc-f13) · [F14](../docs/experimental-cost-continued.md#dcc-f14) · [F15](../docs/experimental-time.md#dcc-f15) | [F1](../gallery/papers/isca-2026-dcc.md#f1) · [F3](../gallery/papers/isca-2026-dcc.md#f3) · [F4](../gallery/papers/isca-2026-dcc.md#f4) · [F5](../gallery/papers/isca-2026-dcc.md#f5) · [F6](../gallery/papers/isca-2026-dcc.md#f6) · [F7](../gallery/papers/isca-2026-dcc.md#f7) |
| **Target-Aware Implementation of Real Expressions**<br>唯一 ID：`asplos-2025-chassis`<br>arXiv v3 | [F7](../docs/experimental-sensitivity-continued.md#chassis-f7) · [F8](../docs/experimental-sensitivity-continued.md#chassis-f8) · [F9](../docs/experimental-sensitivity-continued.md#chassis-f9) · [F10](../docs/experimental-validation.md#chassis-f10) | [F1](../gallery/papers/asplos-2025-chassis.md#f1) · [F2](../gallery/papers/asplos-2025-chassis.md#f2) · [F3](../gallery/papers/asplos-2025-chassis.md#f3) · [F4](../gallery/papers/asplos-2025-chassis.md#f4) · [F5](../gallery/papers/asplos-2025-chassis.md#f5) · [F6](../gallery/papers/asplos-2025-chassis.md#f6) |
| **StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs**<br>唯一 ID：`micro-2025-streamtensor`<br>16-page author-hosted MICRO 2025 conference-layout PDF, identical SHA-256 to selected F1–F8 | [F9](../docs/experimental-cost-continued.md#streamtensor-f9) · [F10](../docs/experimental-components-continued.md#streamtensor-f10) | [F1](../gallery/papers/micro-2025-streamtensor.md#f1) · [F2](../gallery/papers/micro-2025-streamtensor.md#f2) · [F3](../gallery/papers/micro-2025-streamtensor.md#f3) · [F4](../gallery/papers/micro-2025-streamtensor.md#f4) · [F5](../gallery/papers/micro-2025-streamtensor.md#f5) · [F6](../gallery/papers/micro-2025-streamtensor.md#f6) · [F7](../gallery/papers/micro-2025-streamtensor.md#f7) · [F8](../gallery/papers/micro-2025-streamtensor.md#f8) |

### 样本外实验原图（不计入固定样本统计）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **Assassyn: A Unified Abstraction for Architectural Simulation and Implementation**<br>唯一 ID：`isca-2025-assassyn`<br>16-page ISCA 2025 author Git proceedings manuscript | [F17](../docs/experimental-cost.md#assassyn-f17) · [F16](../docs/experimental-cost.md#assassyn-f16) · [F11](../docs/experimental-cost.md#assassyn-f11) · [F15](../docs/experimental-validation.md#assassyn-f15) · [F13](../docs/experimental-cost.md#assassyn-f13) · [F12](../docs/experimental-cost.md#assassyn-f12) | [F1](../gallery/papers/isca-2025-assassyn.md#f1) · [F2](../gallery/papers/isca-2025-assassyn.md#f2) · [F3](../gallery/papers/isca-2025-assassyn.md#f3) · [F4](../gallery/papers/isca-2025-assassyn.md#f4) · [F5](../gallery/papers/isca-2025-assassyn.md#f5) · [F7](../gallery/papers/isca-2025-assassyn.md#f7) · [F8](../gallery/papers/isca-2025-assassyn.md#f8) · [F9](../gallery/papers/isca-2025-assassyn.md#f9) · [F10](../gallery/papers/isca-2025-assassyn.md#f10) |
| **Finding Reusable Instructions via E-Graph Anti-Unification**<br>唯一 ID：`asplos-2026-isamore`<br>15-page ASPLOS 2026 author-repository proceedings PDF, fixed commit 5f51b1d432a61d8be01eac0e29445881d80395e2 | [F10](../docs/experimental-cost.md#isamore-f10) · [F11](../docs/experimental-components.md#isamore-f11) · [F12](../docs/experimental-cost.md#isamore-f12) | [F1](../gallery/papers/asplos-2026-isamore.md#f1) · [F3](../gallery/papers/asplos-2026-isamore.md#f3) · [F4](../gallery/papers/asplos-2026-isamore.md#f4) · [F6](../gallery/papers/asplos-2026-isamore.md#f6) · [F8](../gallery/papers/asplos-2026-isamore.md#f8) · [F9](../gallery/papers/asplos-2026-isamore.md#f9) · [F13](../gallery/papers/asplos-2026-isamore.md#f13) |

<a id="object-运行时与调度系统"></a>

## 运行时与调度系统

8 篇；有入口 8/8；原图 3 篇／12 条；专门导读 5 篇；重叠 0 篇。

| 论文（唯一 ID） | 具体研究对象 | GitHub 原图 | 专门图号导读 |
|---|---|---|---|
| PCcheck: Persistent Concurrent Checkpointing for ML<br>`asplos-2025-pccheck` | PCcheck持久并发检查点运行时 | [F3](../gallery/papers/asplos-2025-pccheck.md#f3) · [F4](../gallery/papers/asplos-2025-pccheck.md#f4) · [F5](../gallery/papers/asplos-2025-pccheck.md#f5) · [F6](../gallery/papers/asplos-2025-pccheck.md#f6) · [F7](../gallery/papers/asplos-2025-pccheck.md#f7) | 无独立导读 |
| Tally: Non-Intrusive Performance Isolation for Concurrent Deep Learning Workloads<br>`asplos-2025-tally` | Tally GPU共享与优先级调度运行时 | [F1](../gallery/papers/asplos-2025-tally.md#f1) · [F3](../gallery/papers/asplos-2025-tally.md#f3) · [F4](../gallery/papers/asplos-2025-tally.md#f4) | 无独立导读 |
| Radshield: Software Radiation Protection for Commodity Hardware in Space<br>`asplos-2026-radshield` | Radshield软件辐射容错运行时 | [F3](../gallery/papers/asplos-2026-radshield.md#f3) · [F4](../gallery/papers/asplos-2026-radshield.md#f4) · [F7](../gallery/papers/asplos-2026-radshield.md#f7) · [F8](../gallery/papers/asplos-2026-radshield.md#f8) | 无独立导读 |
| XRT: An Accelerator-Aware Runtime for Accelerated Chip Multiprocessors<br>`atc2025-xrt` | XRT加速器感知请求调度运行时 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-atc2025-xrt) |
| Optimizing Fine-Grained Parallelism Through Dynamic Load Balancing on Multi-Socket Many-Core Systems<br>`ipdps2025-xtask` | XTask/XGOMP OpenMP任务运行时 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-ipdps2025-xtask) |
| Continuation-Centric Computing with Arca<br>`osdi2026-arca` | continuation中心的隔离执行运行时 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-osdi2026-arca) |
| hS: Speculative Script Reordering at Subprocess Granularity<br>`osdi2026-hs` | 子进程粒度投机脚本运行时 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-osdi2026-hs) |
| SBB: Eliminating Centralized Bottlenecks in Userspace Network Runtime<br>`osdi2026-sbb` | 去中心化用户态网络运行时 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-osdi2026-sbb) |

<a id="experimental-object-运行时与调度系统"></a>

### 固定样本实验原图（独立轨道，不改变覆盖口径）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **Tally: Non-Intrusive Performance Isolation for Concurrent Deep Learning Workloads**<br>唯一 ID：`asplos-2025-tally`<br>arXiv:2410.07381v3, 28 February 2025, 17-page ASPLOS conference-layout author manuscript | [F5](../docs/experimental-validation.md#tally-f5) · [F6](../docs/experimental-time.md#tally-f6) · [F7](../docs/experimental-sensitivity-continued.md#tally-f7) | [F1](../gallery/papers/asplos-2025-tally.md#f1) · [F3](../gallery/papers/asplos-2025-tally.md#f3) · [F4](../gallery/papers/asplos-2025-tally.md#f4) |

### 样本外实验原图（不计入固定样本统计）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **Fix: externalizing network I/O in serverless computing**<br>唯一 ID：`eurosys-2026-fix`<br>16-page EuroSys 2026 author-published proceedings PDF | [F7](../docs/experimental-cost.md#fix-f7) · [F9](../docs/experimental-sensitivity.md#fix-f9) · [F8](../docs/experimental-components.md#fix-f8) · [F10](../docs/experimental-cost.md#fix-f10) | [F1](../gallery/papers/eurosys-2026-fix.md#f1) · [F2](../gallery/papers/eurosys-2026-fix.md#f2) · [F3](../gallery/papers/eurosys-2026-fix.md#f3) · [F4](../gallery/papers/eurosys-2026-fix.md#f4) · [F5](../gallery/papers/eurosys-2026-fix.md#f5) · [F6](../gallery/papers/eurosys-2026-fix.md#f6) · [F11](../gallery/papers/eurosys-2026-fix.md#f11) |

<a id="object-模拟器与仿真平台"></a>

## 模拟器与仿真平台

12 篇；有入口 12/12；原图 5 篇／31 条；专门导读 12 篇；重叠 5 篇。

| 论文（唯一 ID） | 具体研究对象 | GitHub 原图 | 专门图号导读 |
|---|---|---|---|
| Virtuoso: Enabling Fast and Accurate Virtual Memory Research via an Imitation-based Operating System Simulation Methodology<br>`asplos-2025-virtuoso` | Virtuoso操作系统与体系结构协同仿真平台 | [F4](../gallery/papers/asplos-2025-virtuoso.md#f4) · [F5](../gallery/papers/asplos-2025-virtuoso.md#f5) · [F6](../gallery/papers/asplos-2025-virtuoso.md#f6) · [F7](../gallery/papers/asplos-2025-virtuoso.md#f7) | [图号级导读](../docs/reading-virtuoso-figures.md) |
| RTeAAL Sim: Using Tensor Algebra to Represent and Accelerate RTL Simulation<br>`asplos-2026-rteaal` | RTeAAL Sim张量表示RTL仿真器 | [F1](../gallery/papers/asplos-2026-rteaal.md#f1) · [F2](../gallery/papers/asplos-2026-rteaal.md#f2) · [F3](../gallery/papers/asplos-2026-rteaal.md#f3) · [F4](../gallery/papers/asplos-2026-rteaal.md#f4) · [F6](../gallery/papers/asplos-2026-rteaal.md#f6) · [F9](../gallery/papers/asplos-2026-rteaal.md#f9) · [F10](../gallery/papers/asplos-2026-rteaal.md#f10) · [F11](../gallery/papers/asplos-2026-rteaal.md#f11) · [F12](../gallery/papers/asplos-2026-rteaal.md#f12) · [F13](../gallery/papers/asplos-2026-rteaal.md#f13) · [F14](../gallery/papers/asplos-2026-rteaal.md#f14) · [F22](../gallery/papers/asplos-2026-rteaal.md#f22) · [F23](../gallery/papers/asplos-2026-rteaal.md#f23) | [图号级导读](../docs/tracing-data-across-figures.md) |
| Emulating Space Computing Networks with RHONE<br>`atc2025-rhone` | RHONE空间计算网络仿真平台 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-atc2025-rhone) |
| GEM: GPU-Accelerated Emulator-Inspired RTL Simulation<br>`dac-2025-gem` | GEM GPU宿主RTL逻辑仿真器 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-dac-2025-gem) |
| SimPhony: A Device-Circuit-Architecture Cross-Layer Modeling and Simulation Framework for Heterogeneous Electronic-Photonic AI System<br>`dac-2025-simphony` | SimPhony电子-光子系统建模平台 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-dac-2025-simphony) |
| TraceRTL: Agile Performance Evaluation for Microarchitecture Exploration<br>`hpca-2026-tracertl` | TraceRTL trace驱动RTL性能模型与加速评估平台 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-hpca-2026-tracertl) |
| I Like To Move It – Computation Instead of Data in the Brain<br>`ipdps2026-move-brain` | MSP分布式脑结构可塑性模拟器 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-ipdps2026-move-brain) |
| High-performance Vector-length Agnostic Quantum Circuit Simulations on ARM Processors<br>`ipdps2026-vla-quantum` | Qsim-SVE量子状态向量模拟器 | [F1](../gallery/papers/ipdps2026-vla-quantum.md#f1) · [F3](../gallery/papers/ipdps2026-vla-quantum.md#f3) · [F4](../gallery/papers/ipdps2026-vla-quantum.md#f4) · [F5](../gallery/papers/ipdps2026-vla-quantum.md#f5) | [图号级导读](../docs/tracing-data-across-figures.md) |
| DICE: Detailed Inter-Chiplet End-to-End PHY Modeling for Accurate Chiplet Simulation<br>`isca-2026-dicephy` | 芯粒互连PHY运行时模型 | [F1](../gallery/papers/isca-2026-dicephy.md#f1) · [F2](../gallery/papers/isca-2026-dicephy.md#f2) · [F4](../gallery/papers/isca-2026-dicephy.md#f4) · [F6](../gallery/papers/isca-2026-dicephy.md#f6) · [F11](../gallery/papers/isca-2026-dicephy.md#f11) | [图号级导读](../docs/reading-dicephy-figures.md) |
| Lotus: A Multi-FPGA Task Dataflow Architecture to Accelerate Cycle-Level Simulation<br>`isca-2026-lotus` | 多FPGA周期级模拟执行平台 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-isca-2026-lotus) |
| TUSQ: Tracking, Uncomputation, and Sampling for Noisy Quantum Simulation<br>`isca-2026-tusq` | 含噪量子电路经典模拟器 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-isca-2026-tusq) |
| OmniSim: Simulating Hardware with C Speed and RTL Accuracy for High-Level Synthesis Designs<br>`micro-2025-omnisim` | HLS功能与周期联合模拟器 | [F2](../gallery/papers/micro-2025-omnisim.md#f2) · [F3](../gallery/papers/micro-2025-omnisim.md#f3) · [F4](../gallery/papers/micro-2025-omnisim.md#f4) · [F5](../gallery/papers/micro-2025-omnisim.md#f5) · [F7](../gallery/papers/micro-2025-omnisim.md#f7) | [图号级导读](../catalog/README.md#reading-guide-micro-2025-omnisim) |

### 样本外原图（不计入固定样本统计）

- **KIS-S · arXiv v1 · 样本外补充**：[F1](../gallery/papers/arxiv-2025-kis-s.md#f1)
- **UNIFERENCE · arXiv v1 · 样本外补充**：[F1](../gallery/papers/arxiv-2026-uniference.md#f1)
- **IterSim · arXiv v1 · 样本外补充**：[F2](../gallery/papers/arxiv-2026-itersim.md#f2) · [F4](../gallery/papers/arxiv-2026-itersim.md#f4)
- **HBF-EventLab · arXiv v1 · 样本外补充**：[F1](../gallery/papers/arxiv-2026-hbf-eventlab.md#f1) · [F2](../gallery/papers/arxiv-2026-hbf-eventlab.md#f2)
- **LoopPoint · TACO 2026 · 样本外补充**：[F2](../gallery/papers/taco-2026-looppoint.md#f2) · [F4](../gallery/papers/taco-2026-looppoint.md#f4)
- **gem5 Resources · ISPASS 2026 / arXiv v2 · 样本外补充**：[F2](../gallery/papers/ispass-2026-gem5-reproducible.md#f2)
- **CXL-ClusterSim · IISWC 2026 / arXiv v1 · 样本外补充**：[F1](../gallery/papers/iiswc-2026-cxlclustersim.md#f1) · [F3](../gallery/papers/iiswc-2026-cxlclustersim.md#f3) · [F4](../gallery/papers/iiswc-2026-cxlclustersim.md#f4)
- **OpenCXD · MASCOTS 2025 / arXiv v1 · 样本外补充**：[F1](../gallery/papers/mascots-2025-opencxd.md#f1) · [F7](../gallery/papers/mascots-2025-opencxd.md#f7)
- **MuchiSim · ISPASS 2024 / arXiv v2 · 样本外补充**：[F1](../gallery/papers/ispass-2024-muchisim.md#f1)

<a id="experimental-object-模拟器与仿真平台"></a>

### 固定样本实验原图（独立轨道，不改变覆盖口径）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **High-performance Vector-length Agnostic Quantum Circuit Simulations on ARM Processors**<br>唯一 ID：`ipdps2026-vla-quantum`<br>arXiv:2602.09604v3, 12 March 2026, 14-page author preprint | [F2](../docs/experimental-cost-continued.md#vla-quantum-f2) · [F6](../docs/experimental-sensitivity-continued.md#vla-quantum-f6) · [F7](../docs/experimental-components-continued.md#vla-quantum-f7) · [F8](../docs/experimental-components-continued.md#vla-quantum-f8) · [F9](../docs/experimental-components-continued.md#vla-quantum-f9) · [F10](../docs/experimental-sensitivity-continued.md#vla-quantum-f10) · [F11](../docs/experimental-sensitivity-continued.md#vla-quantum-f11) · [F12](../docs/experimental-components-continued.md#vla-quantum-f12) · [F13](../docs/experimental-sensitivity-continued.md#vla-quantum-f13) · [F14](../docs/experimental-sensitivity-continued.md#vla-quantum-f14) · [F15](../docs/experimental-cost-continued.md#vla-quantum-f15) | [F1](../gallery/papers/ipdps2026-vla-quantum.md#f1) · [F3](../gallery/papers/ipdps2026-vla-quantum.md#f3) · [F4](../gallery/papers/ipdps2026-vla-quantum.md#f4) · [F5](../gallery/papers/ipdps2026-vla-quantum.md#f5) |
| **OmniSim: Simulating Hardware with C Speed and RTL Accuracy for High-Level Synthesis Designs**<br>唯一 ID：`micro-2025-omnisim`<br>arXiv:2508.19299v1, 25 August 2025, 13-page conference-layout author manuscript; current retrieved PDF bytes distinct from previously recorded nonexperimental source bytes | [F8](../docs/experimental-validation.md#omnisim-f8) | [F2](../gallery/papers/micro-2025-omnisim.md#f2) |
| **RTeAAL Sim: Using Tensor Algebra to Represent and Accelerate RTL Simulation (Extended Version)**<br>唯一 ID：`asplos-2026-rteaal`<br>arXiv:2601.18140v1, 26 January 2026, 20-page Extended Version | [F15](../docs/experimental-sensitivity-continued.md#rteaal-f15) · [F16](../docs/experimental-sensitivity-continued.md#rteaal-f16) · [F17](../docs/experimental-sensitivity-continued.md#rteaal-f17) · [F18](../docs/experimental-sensitivity-continued.md#rteaal-f18) · [F19](../docs/experimental-sensitivity-continued.md#rteaal-f19) · [F20](../docs/experimental-validation.md#rteaal-f20) · [F21](../docs/experimental-sensitivity-continued.md#rteaal-f21) · [F7](../docs/experimental-components-continued.md#rteaal-f7) · [F8](../docs/experimental-sensitivity-continued.md#rteaal-f8) | [F1](../gallery/papers/asplos-2026-rteaal.md#f1) · [F2](../gallery/papers/asplos-2026-rteaal.md#f2) · [F3](../gallery/papers/asplos-2026-rteaal.md#f3) · [F4](../gallery/papers/asplos-2026-rteaal.md#f4) · [F6](../gallery/papers/asplos-2026-rteaal.md#f6) · [F9](../gallery/papers/asplos-2026-rteaal.md#f9) · [F10](../gallery/papers/asplos-2026-rteaal.md#f10) · [F11](../gallery/papers/asplos-2026-rteaal.md#f11) · [F12](../gallery/papers/asplos-2026-rteaal.md#f12) · [F13](../gallery/papers/asplos-2026-rteaal.md#f13) · [F14](../gallery/papers/asplos-2026-rteaal.md#f14) · [F22](../gallery/papers/asplos-2026-rteaal.md#f22) · [F23](../gallery/papers/asplos-2026-rteaal.md#f23) |
| **DICE: Detailed Inter-Chiplet End-to-End PHY Modeling for Accurate Chiplet Simulation**<br>唯一 ID：`isca-2026-dicephy`<br>arXiv v2, accepted manuscript | [F3](../docs/experimental-components-continued.md#dicephy-f3) · [F12](../docs/experimental-validation.md#dicephy-f12) · [F21](../docs/experimental-components-continued.md#dicephy-f21) · [F22](../docs/experimental-time.md#dicephy-f22) · [F23](../docs/experimental-components-continued.md#dicephy-f23) · [F5](../docs/experimental-sensitivity-continued.md#dicephy-f5) · [F8](../docs/experimental-components-continued.md#dicephy-f8) · [F9](../docs/experimental-sensitivity-continued.md#dicephy-f9) · [F10](../docs/experimental-sensitivity-continued.md#dicephy-f10) · [F13](../docs/experimental-sensitivity-continued.md#dicephy-f13) · [F14](../docs/experimental-sensitivity-continued.md#dicephy-f14) · [F15](../docs/experimental-sensitivity-continued.md#dicephy-f15) · [F16](../docs/experimental-sensitivity-continued.md#dicephy-f16) · [F17](../docs/experimental-sensitivity-continued.md#dicephy-f17) · [F18](../docs/experimental-sensitivity-continued.md#dicephy-f18) · [F19](../docs/experimental-sensitivity-continued.md#dicephy-f19) · [F20](../docs/experimental-sensitivity-continued.md#dicephy-f20) | [F1](../gallery/papers/isca-2026-dicephy.md#f1) · [F2](../gallery/papers/isca-2026-dicephy.md#f2) · [F4](../gallery/papers/isca-2026-dicephy.md#f4) · [F6](../gallery/papers/isca-2026-dicephy.md#f6) · [F11](../gallery/papers/isca-2026-dicephy.md#f11) |
| **Virtuoso: Enabling Fast and Accurate Virtual Memory Research via an Imitation-based Operating System Simulation Methodology**<br>唯一 ID：`asplos-2025-virtuoso`<br>ASPLOS 2025 author preprint, arXiv:2403.04635v2 (2025-03-27), 22 physical pages | [F8](../docs/experimental-cost-continued.md#virtuoso-f8) · [F9](../docs/experimental-cost-continued.md#virtuoso-f9) · [F10](../docs/experimental-cost-continued.md#virtuoso-f10) · [F11](../docs/experimental-cost-continued.md#virtuoso-f11) · [F12](../docs/experimental-cost-continued.md#virtuoso-f12) · [F13](../docs/experimental-sensitivity-reliability.md#virtuoso-f13) · [F14](../docs/experimental-components-continued.md#virtuoso-f14) · [F15](../docs/experimental-components-continued.md#virtuoso-f15) · [F16](../docs/experimental-sensitivity-reliability.md#virtuoso-f16) · [F17](../docs/experimental-components-continued.md#virtuoso-f17) · [F18](../docs/experimental-components-continued.md#virtuoso-f18) · [F19](../docs/experimental-sensitivity-reliability.md#virtuoso-f19) · [F20](../docs/experimental-sensitivity-reliability.md#virtuoso-f20) · [F21](../docs/experimental-sensitivity-reliability.md#virtuoso-f21) · [F1](../docs/experimental-components-continued.md#virtuoso-f1) · [F2](../docs/experimental-sensitivity-reliability.md#virtuoso-f2) · [F3](../docs/experimental-sensitivity-reliability.md#virtuoso-f3) | [F4](../gallery/papers/asplos-2025-virtuoso.md#f4) · [F5](../gallery/papers/asplos-2025-virtuoso.md#f5) · [F6](../gallery/papers/asplos-2025-virtuoso.md#f6) · [F7](../gallery/papers/asplos-2025-virtuoso.md#f7) |

### 样本外实验原图（不计入固定样本统计）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **Accelerating the Simulation of Parallel Workloads using Loop-Bounded Checkpoints**<br>唯一 ID：`taco-2026-looppoint`<br>25-page ACM TACO 23(1), Article 37, March 2026 extended author manuscript | [F5](../docs/experimental-validation.md#looppoint-f5) · [F8](../docs/experimental-validation.md#looppoint-f8) · [F11](../docs/experimental-validation.md#looppoint-f11) · [F12](../docs/experimental-validation.md#looppoint-f12) · [F3](../docs/experimental-time.md#looppoint-f3) · [F9](../docs/experimental-validation.md#looppoint-f9) · [F6](../docs/experimental-validation.md#looppoint-f6) · [F1](../docs/experimental-cost.md#looppoint-f1) · [F7](../docs/experimental-validation.md#looppoint-f7) · [F10](../docs/experimental-validation.md#looppoint-f10) | [F2](../gallery/papers/taco-2026-looppoint.md#f2) · [F4](../gallery/papers/taco-2026-looppoint.md#f4) |
| **CXL-ClusterSim: Modeling CXL-based Disaggregated Memory Cluster for Pooling and Sharing using gem5 and SST**<br>唯一 ID：`iiswc-2026-cxlclustersim`<br>arXiv:2605.27745v1, 26 May 2026, 13-page author preprint; IISWC 2026 DOI recorded, publisher binary equivalence not asserted | [F6](../docs/experimental-components.md#cxlclustersim-f6) | [F1](../gallery/papers/iiswc-2026-cxlclustersim.md#f1) · [F3](../gallery/papers/iiswc-2026-cxlclustersim.md#f3) · [F4](../gallery/papers/iiswc-2026-cxlclustersim.md#f4) |
| **OpenCXD: An Open Real-Device-Guided Hybrid Evaluation Framework for CXL-SSDs**<br>唯一 ID：`mascots-2025-opencxd`<br>arXiv:2508.11477v1, 15 August 2025, 8-page author preprint; MASCOTS 2025 DOI recorded, publisher binary equivalence not asserted | [F6](../docs/experimental-sensitivity.md#opencxd-f6) · [F11](../docs/experimental-sensitivity.md#opencxd-f11) · [F3](../docs/experimental-time.md#opencxd-f3) · [F4](../docs/experimental-time.md#opencxd-f4) · [F5](../docs/experimental-components.md#opencxd-f5) · [F10](../docs/experimental-components.md#opencxd-f10) · [F12](../docs/experimental-cost.md#opencxd-f12) | [F1](../gallery/papers/mascots-2025-opencxd.md#f1) · [F7](../gallery/papers/mascots-2025-opencxd.md#f7) |
| **MuchiSim: A Simulation Framework for Design Exploration of Multi-Chip Manycore Systems**<br>唯一 ID：`ispass-2024-muchisim`<br>arXiv:2312.10244v2, 22 April 2024, 13-page author version headed ISPASS 2024; publisher binary equivalence not asserted | [F2](../docs/experimental-sensitivity.md#muchisim-f2) · [F3](../docs/experimental-cost.md#muchisim-f3) · [F4](../docs/experimental-cost.md#muchisim-f4) | [F1](../gallery/papers/ispass-2024-muchisim.md#f1) |
| **HBF-EventLab: A Discrete-Event Simulator for Studying Host-Device Coordination in High Bandwidth Flash**<br>唯一 ID：`arxiv-2026-hbf-eventlab`<br>arXiv:2611.19861v1, 15 November 2026, 15-page preprint | [F7](../docs/experimental-cost.md#hbf-eventlab-f7) · [F12](../docs/experimental-components.md#hbf-eventlab-f12) · [F9](../docs/experimental-cost.md#hbf-eventlab-f9) · [F11](../docs/experimental-time.md#hbf-eventlab-f11) · [F10](../docs/experimental-time.md#hbf-eventlab-f10) | [F1](../gallery/papers/arxiv-2026-hbf-eventlab.md#f1) · [F2](../gallery/papers/arxiv-2026-hbf-eventlab.md#f2) · [F3](../gallery/papers/arxiv-2026-hbf-eventlab.md#f3) · [F4](../gallery/papers/arxiv-2026-hbf-eventlab.md#f4) · [F5](../gallery/papers/arxiv-2026-hbf-eventlab.md#f5) · [F6](../gallery/papers/arxiv-2026-hbf-eventlab.md#f6) · [F8](../gallery/papers/arxiv-2026-hbf-eventlab.md#f8) |
| **IterSim: Rethinking Training Simulation in the Agent Era**<br>唯一 ID：`arxiv-2026-itersim`<br>arXiv:2612.21875v1, 14 December 2026, 17-page preprint | [F6](../docs/experimental-cost.md#itersim-f6) · [F7](../docs/experimental-cost.md#itersim-f7) · [F3](../docs/experimental-time.md#itersim-f3) · [F8](../docs/experimental-validation.md#itersim-f8) · [F9](../docs/experimental-validation.md#itersim-f9) · [F11](../docs/experimental-components.md#itersim-f11) · [F5](../docs/experimental-cost.md#itersim-f5) · [F1](../docs/experimental-validation.md#itersim-f1) · [F10](../docs/experimental-validation.md#itersim-f10) | [F2](../gallery/papers/arxiv-2026-itersim.md#f2) · [F4](../gallery/papers/arxiv-2026-itersim.md#f4) |
| **UNIFERENCE: A Discrete Event Simulation Framework for Developing Distributed AI Models**<br>唯一 ID：`arxiv-2026-uniference`<br>arXiv:2603.26469v1, 27 March 2026, 6-page preprint | [F2](../docs/experimental-time.md#uniference-f2) | [F1](../gallery/papers/arxiv-2026-uniference.md#f1) |
| **KIS-S: A GPU-Aware Kubernetes Inference Simulator with RL-Based Auto-Scaling**<br>唯一 ID：`arxiv-2025-kis-s`<br>arXiv:2507.07932v1, 10 July 2025, 8-page preprint | [F3](../docs/experimental-time.md#kis-s-f3) · [F4](../docs/experimental-cost.md#kis-s-f4) · [F2](../docs/experimental-time.md#kis-s-f2) | [F1](../gallery/papers/arxiv-2025-kis-s.md#f1) |
| **SCALE-Sim v3: A modular cycle-accurate systolic accelerator simulator for end-to-end system analysis**<br>唯一 ID：`arxiv-2025-scalesim-v3`<br>arXiv:2504.15377v2, 9 May 2025; 13-page author preprint | [F3](../docs/experimental-cost-continued.md#scale-sim-v3-f3) · [F9](../docs/experimental-sensitivity-reliability.md#scale-sim-v3-f9) · [F10](../docs/experimental-components-continued.md#scale-sim-v3-f10) · [F5](../docs/experimental-sensitivity-reliability.md#scale-sim-v3-f5) · [F7](../docs/experimental-components-continued.md#scale-sim-v3-f7) · [F8](../docs/experimental-sensitivity-reliability.md#scale-sim-v3-f8) · [F12](../docs/experimental-sensitivity-reliability.md#scale-sim-v3-f12) · [F13](../docs/experimental-sensitivity-reliability.md#scale-sim-v3-f13) · [F15](../docs/experimental-cost-continued.md#scale-sim-v3-f15) | [F2](../gallery/papers/arxiv-2025-scalesim-v3.md#f2) · [F4](../gallery/papers/arxiv-2025-scalesim-v3.md#f4) · [F6](../gallery/papers/arxiv-2025-scalesim-v3.md#f6) · [F11](../gallery/papers/arxiv-2025-scalesim-v3.md#f11) |
| **SCALE-Sim TPU: Validating and Extending SCALE-Sim for TPUs**<br>唯一 ID：`arxiv-2026-scalesim-tpu`<br>arXiv:2603.22535v1, 23 March 2026, 7-page preprint; conference/journal version not asserted byte-identical | [F2](../docs/experimental-validation.md#scale-tpu-f2) · [F3](../docs/experimental-sensitivity-reliability.md#scale-tpu-f3) · [F4](../docs/experimental-validation.md#scale-tpu-f4) · [F5](../docs/experimental-validation.md#scale-tpu-f5) | [F1](../gallery/papers/arxiv-2026-scalesim-tpu.md#f1) |
| **Pydrofoil: Accelerating Sail-Based Instruction Set Simulators**<br>唯一 ID：`ecoop-2025-pydrofoil`<br>ECOOP 2025, LIPIcs 333, article 3, pp. 3:1–3:31, publisher PDF | [F9](../docs/experimental-cost-continued.md#pydrofoil-f9) · [F10](../docs/experimental-components-continued.md#pydrofoil-f10) · [F11](../docs/experimental-components-continued.md#pydrofoil-f11) · [F13](../docs/experimental-cost-continued.md#pydrofoil-f13) · [F14](../docs/experimental-cost-continued.md#pydrofoil-f14) | [F1](../gallery/papers/ecoop-2025-pydrofoil.md#f1) · [F4](../gallery/papers/ecoop-2025-pydrofoil.md#f4) · [F8](../gallery/papers/ecoop-2025-pydrofoil.md#f8) |
| **Ossim: OS-Driven Live Simulation for Cluster-Scale Full-Stack Evaluation**<br>唯一 ID：`arxiv-2026-ossim`<br>arXiv:2611.29173v1, 22 November 2026, 14-page extended version; PDF title omits Extended Version | [F5](../docs/experimental-sensitivity-reliability.md#ossim-f5) · [F6](../docs/experimental-cost-continued.md#ossim-f6) | [F1](../gallery/papers/arxiv-2026-ossim.md#f1) · [F2](../gallery/papers/arxiv-2026-ossim.md#f2) · [F3](../gallery/papers/arxiv-2026-ossim.md#f3) · [F4](../gallery/papers/arxiv-2026-ossim.md#f4) |
| **G-Power: Architecture-level GPU Power Modeling with Aggregated Knowledge Foundations from Known GPUs**<br>唯一 ID：`dac-2026-gpower`<br>DAC 2026 author preprint, arXiv:2608.06870v1 (2026-08-07), 7 physical pages | [F6](../docs/experimental-cost-continued.md#g-power-f6) · [F7](../docs/experimental-validation.md#g-power-f7) · [F8](../docs/experimental-components-continued.md#g-power-f8) · [F5](../docs/experimental-cost-continued.md#g-power-f5) | [F3](../gallery/papers/dac-2026-gpower.md#f3) · [F4](../gallery/papers/dac-2026-gpower.md#f4) |

<a id="object-rtl验证、生成与修复工具"></a>

## RTL验证、生成与修复工具

6 篇；有入口 6/6；原图 3 篇／7 条；专门导读 3 篇；重叠 0 篇。

| 论文（唯一 ID） | 具体研究对象 | GitHub 原图 | 专门图号导读 |
|---|---|---|---|
| Compass: Navigating the Design Space of Taint Schemes for RTL Security Verification<br>`asplos-2026-compass` | Compass RTL信息流污点验证工具 | [F1](../gallery/papers/asplos-2026-compass.md#f1) · [F2](../gallery/papers/asplos-2026-compass.md#f2) · [F3](../gallery/papers/asplos-2026-compass.md#f3) · [F4](../gallery/papers/asplos-2026-compass.md#f4) | 无独立导读 |
| FastPath: A Hybrid Approach for Efficient Hardware Security Verification<br>`dac-2025-fastpath` | FastPath RTL硬件安全验证工具链 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-dac-2025-fastpath) |
| MAGE: A Multi-Agent Engine for Automated RTL Code Generation<br>`dac-2025-mage` | MAGE多代理RTL代码生成与调试系统 | [F1](../gallery/papers/dac-2025-mage.md#f1) · [F3](../gallery/papers/dac-2025-mage.md#f3) | 无独立导读 |
| ReChisel: Effective Automatic Chisel Code Generation by LLM with Reflection<br>`dac-2025-rechisel` | ReChisel Chisel代码生成与反思修复工具 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-dac-2025-rechisel) |
| Insights from Rights and Wrongs: A Large Language Model for Solving Assertion Failures in RTL Design<br>`dac-2025-rights` | AssertSolver RTL断言修复模型与工具链 | [F1](../gallery/papers/dac-2025-rights.md#f1) | 无独立导读 |
| HartBreaker: Deterministic Fuzzing of Multi-Hart RISC-V CPUs with Non-Deterministic Programs<br>`isca-2026-hartbreaker` | 多hart RISC-V RTL模糊测试框架 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-isca-2026-hartbreaker) |

<a id="experimental-object-rtl验证、生成与修复工具"></a>

### 固定样本实验原图（独立轨道，不改变覆盖口径）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **MAGE: A Multi-Agent Engine for Automated RTL Code Generation**<br>唯一 ID：`dac-2025-mage`<br>arXiv v1 author preprint | [F2](../docs/experimental-validation.md#mage-f2) · [F4](../docs/experimental-validation.md#mage-f4) | [F1](../gallery/papers/dac-2025-mage.md#f1) · [F3](../gallery/papers/dac-2025-mage.md#f3) |

### 样本外实验原图（不计入固定样本统计）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **vCXLGen: Automated Synthesis and Verification of CXL Bridges for Heterogeneous Architectures**<br>唯一 ID：`asplos-2026-vcxlgen`<br>20-page ASPLOS 2026 author Git manuscript | [F13](../docs/experimental-components.md#vcxlgen-f13) · [F12](../docs/experimental-sensitivity.md#vcxlgen-f12) · [F11](../docs/experimental-cost.md#vcxlgen-f11) · [F15](../docs/experimental-sensitivity.md#vcxlgen-f15) · [F14](../docs/experimental-sensitivity.md#vcxlgen-f14) | [F1](../gallery/papers/asplos-2026-vcxlgen.md#f1) · [F2](../gallery/papers/asplos-2026-vcxlgen.md#f2) · [F3](../gallery/papers/asplos-2026-vcxlgen.md#f3) · [F4](../gallery/papers/asplos-2026-vcxlgen.md#f4) · [F5](../gallery/papers/asplos-2026-vcxlgen.md#f5) · [F6](../gallery/papers/asplos-2026-vcxlgen.md#f6) · [F8](../gallery/papers/asplos-2026-vcxlgen.md#f8) |

<a id="object-操作系统、内存分配与硬件管理层"></a>

## 操作系统、内存分配与硬件管理层

3 篇；有入口 3/3；原图 2 篇／11 条；专门导读 2 篇；重叠 1 篇。

| 论文（唯一 ID） | 具体研究对象 | GitHub 原图 | 专门图号导读 |
|---|---|---|---|
| Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod<br>`asplos-2026-cxlalloc` | cxlalloc CXL共享内存分配器 | [F1](../gallery/papers/asplos-2026-cxlalloc.md#f1) · [F2](../gallery/papers/asplos-2026-cxlalloc.md#f2) · [F3](../gallery/papers/asplos-2026-cxlalloc.md#f3) · [F4](../gallery/papers/asplos-2026-cxlalloc.md#f4) · [F5](../gallery/papers/asplos-2026-cxlalloc.md#f5) · [F6](../gallery/papers/asplos-2026-cxlalloc.md#f6) | 无独立导读 |
| ASTERINAS: A Linux ABI-Compatible, Rust-Based Framekernel OS with a Small and Sound TCB<br>`atc2025-asterinas` | Asterinas Rust framekernel操作系统 | [F1](../gallery/papers/atc2025-asterinas.md#f1) · [F2](../gallery/papers/atc2025-asterinas.md#f2) · [F3](../gallery/papers/atc2025-asterinas.md#f3) · [F4](../gallery/papers/atc2025-asterinas.md#f4) · [F8](../gallery/papers/atc2025-asterinas.md#f8) | [图号级导读](../catalog/README.md#reading-guide-atc2025-asterinas) |
| μShell: A Microkernel-based FPGA Shell Architecture<br>`osdi2026-mushell` | 模块化FPGA shell及其管理层 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-osdi2026-mushell) |

<a id="experimental-object-操作系统、内存分配与硬件管理层"></a>

### 固定样本实验原图（独立轨道，不改变覆盖口径）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **ASTERINAS: A Linux ABI-Compatible, Rust-Based Framekernel OS with a Small and Sound TCB**<br>唯一 ID：`atc2025-asterinas`<br>arXiv:2506.03876v1, 4 June 2025; 17-page preprint, not asserted publisher-identical; authors in PDF order | [F5](../docs/experimental-sensitivity-reliability.md#asterinas-f5) · [F6](../docs/experimental-cost-continued.md#asterinas-f6) · [F7](../docs/experimental-time.md#asterinas-f7) | [F1](../gallery/papers/atc2025-asterinas.md#f1) · [F2](../gallery/papers/atc2025-asterinas.md#f2) · [F3](../gallery/papers/atc2025-asterinas.md#f3) · [F4](../gallery/papers/atc2025-asterinas.md#f4) · [F8](../gallery/papers/atc2025-asterinas.md#f8) |
| **Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod**<br>唯一 ID：`asplos-2026-cxlalloc`<br>18-page author-hosted ASPLOS 2026 conference-layout PDF identical to F1–F6 source | [F7](../docs/experimental-sensitivity-reliability.md#cxlalloc-f7) · [F8](../docs/experimental-sensitivity-reliability.md#cxlalloc-f8) · [F9](../docs/experimental-sensitivity-reliability.md#cxlalloc-f9) · [F10](../docs/experimental-sensitivity-reliability.md#cxlalloc-f10) · [F11](../docs/experimental-sensitivity-reliability.md#cxlalloc-f11) · [F12](../docs/experimental-cost-continued.md#cxlalloc-f12) | [F1](../gallery/papers/asplos-2026-cxlalloc.md#f1) · [F2](../gallery/papers/asplos-2026-cxlalloc.md#f2) · [F3](../gallery/papers/asplos-2026-cxlalloc.md#f3) · [F4](../gallery/papers/asplos-2026-cxlalloc.md#f4) · [F5](../gallery/papers/asplos-2026-cxlalloc.md#f5) · [F6](../gallery/papers/asplos-2026-cxlalloc.md#f6) |

<a id="object-并发与故障语义模型"></a>

## 并发与故障语义模型

1 篇；有入口 1/1；原图 1 篇／4 条；专门导读 0 篇；重叠 0 篇。

| 论文（唯一 ID） | 具体研究对象 | GitHub 原图 | 专门图号导读 |
|---|---|---|---|
| A Programming Model for Disaggregated Memory over CXL<br>`asplos-2026-cxlmodel` | CXL0并发与故障编程语义模型 | [F1](../gallery/papers/asplos-2026-cxlmodel.md#f1) · [F2](../gallery/papers/asplos-2026-cxlmodel.md#f2) · [F3](../gallery/papers/asplos-2026-cxlmodel.md#f3) · [F4](../gallery/papers/asplos-2026-cxlmodel.md#f4) | 无独立导读 |

<a id="experimental-object-并发与故障语义模型"></a>

### 固定样本实验原图（独立轨道，不改变覆盖口径）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **A Programming Model for Disaggregated Memory over CXL**<br>唯一 ID：`asplos-2026-cxlmodel`<br>18-page author-hosted ASPLOS 2026 conference-layout PDF identical to F1–F4 source | [F5](../docs/experimental-cost-continued.md#cxl0-f5) | [F1](../gallery/papers/asplos-2026-cxlmodel.md#f1) · [F2](../gallery/papers/asplos-2026-cxlmodel.md#f2) · [F3](../gallery/papers/asplos-2026-cxlmodel.md#f3) · [F4](../gallery/papers/asplos-2026-cxlmodel.md#f4) |

<a id="object-专用加速器与可重构-存内计算平台"></a>

## 专用加速器与可重构/存内计算平台

11 篇；有入口 10/11；原图 5 篇／41 条；专门导读 5 篇；重叠 0 篇。

| 论文（唯一 ID） | 具体研究对象 | GitHub 原图 | 专门图号导读 |
|---|---|---|---|
| DARTH-PUM: A Hybrid Processing-Using-Memory Architecture<br>`asplos-2026-darth` | DARTH-PUM模拟/数字混合存内计算平台 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-asplos-2026-darth) |
| CHORD: Composable Hybrid Optical Reconfigurable Diffractive Framework For Optical Neural Network<br>`dac-2025-chord` | MDR-HDONN可重构混合衍射光学计算系统（CHORD目录的前身来源） | 未收录 | 无独立导读 |
| ↳ 来源状态：既有链接是 MDR-HDONN 前身稿，尚不能核定为 CHORD 的相应图。[正式 DOI](https://doi.org/10.1109/DAC63849.2025.11133168)提供检索入口；同作者的[DAC 2025 会议议程](https://62dac.conference-program.com/presentation/?id=RESEARCH147&sess=sess110)沿用 MDR-HDONN 标题，仅作演讲别名（talk alias），不能证明 arXiv 前序版与正式论文图相同，不转用前身图号。 | — | — | — |
| ZK-Flex: A Flexible and Scalable Framework for Accelerating Zero-Knowledge Proofs<br>`dac-2026-zkflex` | ZK-Flex可重构证明生成加速器 | [F4](../gallery/papers/dac-2026-zkflex.md#f4) · [F6](../gallery/papers/dac-2026-zkflex.md#f6) · [F7](../gallery/papers/dac-2026-zkflex.md#f7) · [F2](../gallery/papers/dac-2026-zkflex.md#f2) · [F3](../gallery/papers/dac-2026-zkflex.md#f3) | 无独立导读 |
| AccelFlow: Orchestrating an On-Package Ensemble of Fine-Grained Accelerators for Microservices<br>`hpca-2026-accelflow` | AccelFlow封装内加速器编排平台 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-hpca-2026-accelflow) |
| SAGe: A Lightweight Algorithm-Architecture Co-Design for Mitigating the Data Preparation Bottleneck in Large-Scale Genome Sequence Analysis<br>`hpca-2026-sage` | SAGe基因组数据解压加速平台 | [F5](../gallery/papers/hpca-2026-sage.md#f5) · [F11](../gallery/papers/hpca-2026-sage.md#f11) · [F12](../gallery/papers/hpca-2026-sage.md#f12) · [F8](../gallery/papers/hpca-2026-sage.md#f8) · [F3](../gallery/papers/hpca-2026-sage.md#f3) · [F6](../gallery/papers/hpca-2026-sage.md#f6) · [F9](../gallery/papers/hpca-2026-sage.md#f9) | 无独立导读 |
| CHIME: A Case for Efficient Long-Context Attention-FC Disaggregated Inference with DIMM-PIM<br>`isca-2026-chime` | CHIME GPU–DIMM-PIM推理平台 | [F6](../gallery/papers/isca-2026-chime.md#f6) · [F7](../gallery/papers/isca-2026-chime.md#f7) · [F8](../gallery/papers/isca-2026-chime.md#f8) · [F9](../gallery/papers/isca-2026-chime.md#f9) · [F10](../gallery/papers/isca-2026-chime.md#f10) · [F1](../gallery/papers/isca-2026-chime.md#f1) · [F2](../gallery/papers/isca-2026-chime.md#f2) · [F5](../gallery/papers/isca-2026-chime.md#f5) | 无独立导读 |
| DICE: Enabling Efficient General-Purpose SIMT Execution with Statically Scheduled Coarse-Grained Reconfigurable Arrays<br>`isca-2026-dice` | DICE通用SIMT CGRA执行平台 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-isca-2026-dice) |
| GRAINS: Storage-Aware Algorithm-Architecture Co-Design Enabling High-Performance and Low-Cost Graph-Based Genome Analysis<br>`isca-2026-grains` | 基因图查询计算型SSD | [F6](../gallery/papers/isca-2026-grains.md#f6) · [F3](../gallery/papers/isca-2026-grains.md#f3) · [F7](../gallery/papers/isca-2026-grains.md#f7) · [F9](../gallery/papers/isca-2026-grains.md#f9) · [F10](../gallery/papers/isca-2026-grains.md#f10) · [F11](../gallery/papers/isca-2026-grains.md#f11) · [F12](../gallery/papers/isca-2026-grains.md#f12) · [F1](../gallery/papers/isca-2026-grains.md#f1) · [F2](../gallery/papers/isca-2026-grains.md#f2) · [F8](../gallery/papers/isca-2026-grains.md#f8) | 无独立导读 |
| IroKnight: Ownership-Preserving Neural Acceleration for Inference Serving<br>`isca-2026-iroknight` | 保密推理NPU | 未收录 | [图号级导读](../catalog/README.md#reading-guide-isca-2026-iroknight) |
| Quartz: A Reconfigurable, Distributed-Memory Accelerator for Sparse Applications<br>`micro-2025-quartz` | 分布式SRAM可重构稀疏加速器 | [F2](../gallery/papers/micro-2025-quartz.md#f2) · [F3](../gallery/papers/micro-2025-quartz.md#f3) · [F4](../gallery/papers/micro-2025-quartz.md#f4) · [F5](../gallery/papers/micro-2025-quartz.md#f5) · [F6](../gallery/papers/micro-2025-quartz.md#f6) · [F7](../gallery/papers/micro-2025-quartz.md#f7) · [F8](../gallery/papers/micro-2025-quartz.md#f8) · [F9](../gallery/papers/micro-2025-quartz.md#f9) · [F10](../gallery/papers/micro-2025-quartz.md#f10) · [F11](../gallery/papers/micro-2025-quartz.md#f11) · [F12](../gallery/papers/micro-2025-quartz.md#f12) | 无独立导读 |
| SMX: Heterogeneous Architecture for Universal Sequence Alignment Acceleration<br>`micro-2025-smx` | 序列比对ISA扩展与协处理器 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-micro-2025-smx) |

### 样本外原图（不计入固定样本统计）

- **PhotoFourier · arXiv v1 · 样本外补充**：[F3](../gallery/papers/arxiv-2022-photofourier.md#f3) · [F4](../gallery/papers/arxiv-2022-photofourier.md#f4) · [F5](../gallery/papers/arxiv-2022-photofourier.md#f5) · [F9](../gallery/papers/arxiv-2022-photofourier.md#f9)
- **Optical image sensing · arXiv v1 · 样本外补充**：[F1](../gallery/papers/arxiv-2022-optical-sensing.md#f1)

<a id="experimental-object-专用加速器与可重构-存内计算平台"></a>

### 固定样本实验原图（独立轨道，不改变覆盖口径）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **SAGe: A Lightweight Algorithm-Architecture Co-Design for Mitigating the Data Preparation Bottleneck in Large-Scale Genome Sequence Analysis**<br>唯一 ID：`hpca-2026-sage`<br>arXiv:2504.03732v4, 22 January 2026; not asserted publisher-identical | [F4](../docs/experimental-sensitivity-continued.md#sage-f4) · [F13](../docs/experimental-sensitivity-continued.md#sage-f13) · [F14](../docs/experimental-sensitivity-continued.md#sage-f14) · [F15](../docs/experimental-sensitivity-continued.md#sage-f15) · [F16](../docs/experimental-cost-continued.md#sage-f16) · [F18](../docs/experimental-components-continued.md#sage-f18) · [F7](../docs/experimental-validation.md#sage-f7) · [F10](../docs/experimental-validation.md#sage-f10) · [F17](../docs/experimental-components-continued.md#sage-f17) · [F1](../docs/experimental-time.md#sage-f1) | [F3](../gallery/papers/hpca-2026-sage.md#f3) · [F5](../gallery/papers/hpca-2026-sage.md#f5) · [F6](../gallery/papers/hpca-2026-sage.md#f6) · [F8](../gallery/papers/hpca-2026-sage.md#f8) · [F9](../gallery/papers/hpca-2026-sage.md#f9) · [F11](../gallery/papers/hpca-2026-sage.md#f11) · [F12](../gallery/papers/hpca-2026-sage.md#f12) |
| **CHIME: A Case for Efficient Long-Context Attention-FC Disaggregated Inference with DIMM-PIM**<br>唯一 ID：`isca-2026-chime`<br>arXiv:2504.17584v2, 7 August 2026; not asserted publisher-identical | [F11](../docs/experimental-sensitivity-continued.md#chime-f11) · [F12](../docs/experimental-sensitivity-continued.md#chime-f12) · [F13](../docs/experimental-sensitivity-continued.md#chime-f13) · [F14](../docs/experimental-components-continued.md#chime-f14) · [F15](../docs/experimental-sensitivity-continued.md#chime-f15) · [F16](../docs/experimental-cost-continued.md#chime-f16) · [F3](../docs/experimental-sensitivity-continued.md#chime-f3) · [F4](../docs/experimental-sensitivity-continued.md#chime-f4) · [F17](../docs/experimental-time.md#chime-f17) | [F1](../gallery/papers/isca-2026-chime.md#f1) · [F2](../gallery/papers/isca-2026-chime.md#f2) · [F5](../gallery/papers/isca-2026-chime.md#f5) · [F6](../gallery/papers/isca-2026-chime.md#f6) · [F7](../gallery/papers/isca-2026-chime.md#f7) · [F8](../gallery/papers/isca-2026-chime.md#f8) · [F9](../gallery/papers/isca-2026-chime.md#f9) · [F10](../gallery/papers/isca-2026-chime.md#f10) |
| **GRAINS: Storage-Aware Algorithm-Architecture Co-Design Enabling High-Performance and Low-Cost Graph-Based Genome Analysis**<br>唯一 ID：`isca-2026-grains`<br>arXiv:2606.26468v1, 25 June 2026, 26-page author preprint; not asserted publisher-identical | [F4](../docs/experimental-sensitivity-continued.md#grains-f4) · [F5](../docs/experimental-sensitivity-continued.md#grains-f5) · [F15](../docs/experimental-components-continued.md#grains-f15) · [F16](../docs/experimental-components-continued.md#grains-f16) · [F18](../docs/experimental-cost-continued.md#grains-f18) · [F13](../docs/experimental-cost-continued.md#grains-f13) · [F14](../docs/experimental-cost-continued.md#grains-f14) · [F17](../docs/experimental-sensitivity-reliability.md#grains-f17) · [F19](../docs/experimental-cost-continued.md#grains-f19) · [F20](../docs/experimental-cost-continued.md#grains-f20) | [F1](../gallery/papers/isca-2026-grains.md#f1) · [F2](../gallery/papers/isca-2026-grains.md#f2) · [F3](../gallery/papers/isca-2026-grains.md#f3) · [F6](../gallery/papers/isca-2026-grains.md#f6) · [F7](../gallery/papers/isca-2026-grains.md#f7) · [F8](../gallery/papers/isca-2026-grains.md#f8) · [F9](../gallery/papers/isca-2026-grains.md#f9) · [F10](../gallery/papers/isca-2026-grains.md#f10) · [F11](../gallery/papers/isca-2026-grains.md#f11) · [F12](../gallery/papers/isca-2026-grains.md#f12) |
| **ZK-Flex: A Flexible and Scalable Framework for Accelerating Zero-Knowledge Proofs**<br>唯一 ID：`dac-2026-zkflex`<br>arXiv v1, 2 June 2026, 7 pages; DAC 2026 author manuscript | [F8](../docs/experimental-cost-continued.md#zkflex-f8) | [F2](../gallery/papers/dac-2026-zkflex.md#f2) · [F3](../gallery/papers/dac-2026-zkflex.md#f3) · [F4](../gallery/papers/dac-2026-zkflex.md#f4) · [F6](../gallery/papers/dac-2026-zkflex.md#f6) · [F7](../gallery/papers/dac-2026-zkflex.md#f7) |
| **Quartz: A Reconfigurable, Distributed-Memory Accelerator for Sparse Applications**<br>唯一 ID：`micro-2025-quartz`<br>15-page author-hosted MICRO 2025 conference-layout PDF, source hash identical to F2–F12 | [F1](../docs/experimental-components-continued.md#quartz-f1) · [F13](../docs/experimental-cost-continued.md#quartz-f13) · [F14](../docs/experimental-cost-continued.md#quartz-f14) · [F15](../docs/experimental-cost-continued.md#quartz-f15) · [F16](../docs/experimental-components-continued.md#quartz-f16) · [F17](../docs/experimental-components-continued.md#quartz-f17) | [F2](../gallery/papers/micro-2025-quartz.md#f2) · [F3](../gallery/papers/micro-2025-quartz.md#f3) · [F4](../gallery/papers/micro-2025-quartz.md#f4) · [F5](../gallery/papers/micro-2025-quartz.md#f5) · [F6](../gallery/papers/micro-2025-quartz.md#f6) · [F7](../gallery/papers/micro-2025-quartz.md#f7) · [F8](../gallery/papers/micro-2025-quartz.md#f8) · [F9](../gallery/papers/micro-2025-quartz.md#f9) · [F10](../gallery/papers/micro-2025-quartz.md#f10) · [F11](../gallery/papers/micro-2025-quartz.md#f11) · [F12](../gallery/papers/micro-2025-quartz.md#f12) |

### 样本外实验原图（不计入固定样本统计）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **ReDON: Recurrent Diffractive Optical Neural Processor with Reconfigurable Self-Modulated Nonlinearity**<br>唯一 ID：`todaes-2026-redon`<br>18-page author-hosted ACM TODAES journal manuscript, August 2026; publication fields include placeholders; not the arXiv version | [F11](../docs/experimental-cost.md#redon-f11) · [F9](../docs/experimental-cost.md#redon-f9) · [F4](../docs/experimental-validation.md#redon-f4) · [F8](../docs/experimental-cost.md#redon-f8) · [F10](../docs/experimental-cost.md#redon-f10) · [F3](../docs/experimental-components.md#redon-f3) · [F7](../docs/experimental-sensitivity.md#redon-f7) | [F2](../gallery/papers/todaes-2026-redon.md#f2) · [F5](../gallery/papers/todaes-2026-redon.md#f5) · [F13](../gallery/papers/todaes-2026-redon.md#f13) |
| **Image sensing with multilayer, nonlinear optical neural networks**<br>唯一 ID：`arxiv-2022-optical-sensing`<br>arXiv:2207.14293v1, 27 July 2022, 58-page preprint including supplement; paper PDF byline used, formal journal edition not asserted | [F4](../docs/experimental-cost.md#optical-sensing-f4) | [F1](../gallery/papers/arxiv-2022-optical-sensing.md#f1) |
| **PhotoFourier: A Photonic Joint Transform Correlator-Based Neural Network Accelerator**<br>唯一 ID：`arxiv-2022-photofourier`<br>arXiv:2211.05276v1, 10 November 2022, 14-page preprint; formal HPCA proceedings edition not asserted | [F6](../docs/experimental-components.md#photofourier-f6) · [F7](../docs/experimental-cost.md#photofourier-f7) · [F12](../docs/experimental-components.md#photofourier-f12) · [F13](../docs/experimental-cost.md#photofourier-f13) · [F10](../docs/experimental-components-continued.md#photofourier-f10) · [F11](../docs/experimental-components-continued.md#photofourier-f11) · [F2](../docs/experimental-sensitivity-reliability.md#photofourier-f2) · [F8](../docs/experimental-cost-continued.md#photofourier-f8) | [F3](../gallery/papers/arxiv-2022-photofourier.md#f3) · [F4](../gallery/papers/arxiv-2022-photofourier.md#f4) · [F5](../gallery/papers/arxiv-2022-photofourier.md#f5) · [F9](../gallery/papers/arxiv-2022-photofourier.md#f9) |
| **DCRA: A Distributed Chiplet-based Reconfigurable Architecture for Irregular Applications**<br>唯一 ID：`arxiv-2023-dcra`<br>arXiv:2311.15443v1, 26 November 2023, 15-page preprint | [F8](../docs/experimental-components.md#dcra-f8) · [F9](../docs/experimental-components.md#dcra-f9) · [F4](../docs/experimental-cost.md#dcra-f4) · [F5](../docs/experimental-sensitivity-continued.md#dcra-f5) · [F7](../docs/experimental-sensitivity-continued.md#dcra-f7) · [F10](../docs/experimental-sensitivity-continued.md#dcra-f10) · [F11](../docs/experimental-sensitivity-continued.md#dcra-f11) · [F6](../docs/experimental-sensitivity-continued.md#dcra-f6) | [F1](../gallery/papers/arxiv-2023-dcra.md#f1) · [F2](../gallery/papers/arxiv-2023-dcra.md#f2) · [F3](../gallery/papers/arxiv-2023-dcra.md#f3) · [F12](../gallery/papers/arxiv-2023-dcra.md#f12) |

<a id="object-内存保护与资源隔离构件"></a>

## 内存保护与资源隔离构件

3 篇；有入口 3/3；原图 1 篇／5 条；专门导读 2 篇；重叠 0 篇。

| 论文（唯一 ID） | 具体研究对象 | GitHub 原图 | 专门图号导读 |
|---|---|---|---|
| CHERI-SIMT: Implementing Capability Memory Protection in GPUs<br>`asplos-2026-naylor` | CHERI-SIMT GPU能力内存保护构件 | [F1](../gallery/papers/asplos-2026-naylor.md#f1) · [F3](../gallery/papers/asplos-2026-naylor.md#f3) · [F4](../gallery/papers/asplos-2026-naylor.md#f4) · [F8](../gallery/papers/asplos-2026-naylor.md#f8) · [F9](../gallery/papers/asplos-2026-naylor.md#f9) | 无独立导读 |
| Let-Me-In: (Still) Employing In-pointer Bounds Metadata for Fine-grained GPU Memory Safety<br>`hpca-2025-lmi` | LMI GPU指针边界保护构件 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-hpca-2025-lmi) |
| DSAssassin: Cross-VM Side-Channel Attacks by Exploiting Intel Data Streaming Accelerator<br>`hpca-2026-dsassassin` | DSA共享资源隔离边界 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-hpca-2026-dsassassin) |

<a id="object-分布式协议与协调构件"></a>

## 分布式协议与协调构件

3 篇；有入口 3/3；原图 1 篇／2 条；专门导读 3 篇；重叠 1 篇。

| 论文（唯一 ID） | 具体研究对象 | GitHub 原图 | 专门图号导读 |
|---|---|---|---|
| FiDe: Reliable and Fast Crash Failure Detection to Boost Datacenter Coordination<br>`atc2025-fide` | FiDe数据中心崩溃故障检测协议构件 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-atc2025-fide) |
| Bodega: Localized Linearizable Reads at Anywhere Anytime via Roster Leases<br>`osdi2026-bodega` | roster lease复制一致性协议 | [F2](../gallery/papers/osdi2026-bodega.md#f2) · [F3](../gallery/papers/osdi2026-bodega.md#f3) | [图号级导读](../catalog/README.md#reading-guide-osdi2026-bodega) |
| FARLock: Asymmetric RDMA Locking Made Fair<br>`osdi2026-farlock` | 非对称RDMA分布式锁 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-osdi2026-farlock) |

<a id="experimental-object-分布式协议与协调构件"></a>

### 固定样本实验原图（独立轨道，不改变覆盖口径）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **Bodega: Serving Linearizable Reads Locally from Anywhere at Anytime via Roster Leases**<br>唯一 ID：`osdi2026-bodega`<br>arXiv:2509.07158v1, 32-page preprint PDF; not asserted identical to publisher edition | [F9](../docs/experimental-sensitivity-continued.md#bodega-f9) · [F10](../docs/experimental-time.md#bodega-f10) · [F11](../docs/experimental-sensitivity-continued.md#bodega-f11) · [F12](../docs/experimental-sensitivity-continued.md#bodega-f12) · [F13](../docs/experimental-time.md#bodega-f13) · [F14](../docs/experimental-sensitivity-continued.md#bodega-f14) · [F15](../docs/experimental-sensitivity-continued.md#bodega-f15) · [F16](../docs/experimental-cost-continued.md#bodega-f16) · [F7](../docs/experimental-validation.md#bodega-f7) · [F8](../docs/experimental-sensitivity-reliability.md#bodega-f8) | [F2](../gallery/papers/osdi2026-bodega.md#f2) · [F3](../gallery/papers/osdi2026-bodega.md#f3) |

### 样本外实验原图（不计入固定样本统计）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **CREST: High-Performance Contention Resolution for Disaggregated Transactions**<br>唯一 ID：`asplos-2026-crest`<br>18 physical pages: ACM cover plus 17-page ASPLOS 2026 proceedings author Git PDF | [F14](../docs/experimental-components.md#crest-f14) · [F15](../docs/experimental-components.md#crest-f15) · [F12](../docs/experimental-sensitivity.md#crest-f12) · [F13](../docs/experimental-sensitivity.md#crest-f13) · [F18](../docs/experimental-sensitivity.md#crest-f18) · [F3](../docs/experimental-components.md#crest-f3) · [F16](../docs/experimental-sensitivity.md#crest-f16) · [F4](../docs/experimental-components.md#crest-f4) · [F11](../docs/experimental-sensitivity.md#crest-f11) · [F2](../docs/experimental-sensitivity.md#crest-f2) | [F1](../gallery/papers/asplos-2026-crest.md#f1) · [F5](../gallery/papers/asplos-2026-crest.md#f5) · [F6](../gallery/papers/asplos-2026-crest.md#f6) · [F7](../gallery/papers/asplos-2026-crest.md#f7) · [F8](../gallery/papers/asplos-2026-crest.md#f8) · [F9](../gallery/papers/asplos-2026-crest.md#f9) · [F10](../gallery/papers/asplos-2026-crest.md#f10) |
| **XTRA: Unifying Cache Coherence and Concurrency Control for Distributed Transactions in a CXL Pod**<br>唯一 ID：`sosp-2026-xtra`<br>17-page SOSP 2026 author-published proceedings PDF | [F9](../docs/experimental-sensitivity.md#xtra-f9) · [F10](../docs/experimental-sensitivity.md#xtra-f10) · [F11](../docs/experimental-sensitivity.md#xtra-f11) · [F12](../docs/experimental-cost.md#xtra-f12) · [F2](../docs/experimental-components.md#xtra-f2) · [F8](../docs/experimental-sensitivity.md#xtra-f8) · [F1](../docs/experimental-sensitivity.md#xtra-f1) | [F3](../gallery/papers/sosp-2026-xtra.md#f3) · [F4](../gallery/papers/sosp-2026-xtra.md#f4) · [F5](../gallery/papers/sosp-2026-xtra.md#f5) · [F6](../gallery/papers/sosp-2026-xtra.md#f6) · [F7](../gallery/papers/sosp-2026-xtra.md#f7) |

<a id="object-文件、存储与缓存软件"></a>

## 文件、存储与缓存软件

4 篇；有入口 4/4；原图 0 篇／0 条；专门导读 4 篇；重叠 0 篇。

| 论文（唯一 ID） | 具体研究对象 | GitHub 原图 | 专门图号导读 |
|---|---|---|---|
| HotRAP: Hot Record Retention and Promotion for LSM-trees with Tiered Storage<br>`atc2025-hotrap` | HotRAP分层存储LSM键值引擎 | 未收录 | [图号级导读](../docs/reading-storage-figures.md) |
| SolFS: An Operation-Log Versioning File System for Hash-free Efficient Mobile Cloud Backup<br>`atc2025-solfs` | SolFS操作日志版本化文件系统 | 未收录 | [图号级导读](../docs/reading-storage-figures.md) |
| Concord: Rethinking Distributed Coherence for Software Caches in Serverless Environments<br>`hpca-2025-concord` | Concord分布式软件缓存 | 未收录 | [图号级导读](../docs/reading-storage-figures.md) |
| DeLFS: A Decentralized Log-Structured File System for Manycores<br>`osdi2026-delfs` | 多核日志结构文件系统 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-osdi2026-delfs) |

### 样本外原图（不计入固定样本统计）

- **STRAW · arXiv v1 · 样本外补充**：[F6](../gallery/papers/arxiv-2025-straw.md#f6) · [F7](../gallery/papers/arxiv-2025-straw.md#f7)
- **HMFS · SoCC 2025 · 样本外补充**：[F1](../gallery/papers/socc-2025-hmfs.md#f1) · [F3](../gallery/papers/socc-2025-hmfs.md#f3) · [F4](../gallery/papers/socc-2025-hmfs.md#f4) · [F5](../gallery/papers/socc-2025-hmfs.md#f5) · [F6](../gallery/papers/socc-2025-hmfs.md#f6)
- **LDC · EuroSys 2026 · 样本外补充**：[F1](../gallery/papers/eurosys-2026-ldc.md#f1) · [F4](../gallery/papers/eurosys-2026-ldc.md#f4) · [F5](../gallery/papers/eurosys-2026-ldc.md#f5)

<a id="experimental-object-文件、存储与缓存软件"></a>

### 样本外实验原图（不计入固定样本统计）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **A Logically Disaggregated Cache for Replicated Storage Systems**<br>唯一 ID：`eurosys-2026-ldc`<br>18-page EuroSys 2026 author-published proceedings PDF | [F10](../docs/experimental-sensitivity.md#ldc-f10) · [F8](../docs/experimental-components.md#ldc-f8) · [F14](../docs/experimental-sensitivity.md#ldc-f14) · [F9](../docs/experimental-sensitivity.md#ldc-f9) · [F13](../docs/experimental-cost.md#ldc-f13) · [F11](../docs/experimental-cost.md#ldc-f11) · [F6](../docs/experimental-sensitivity.md#ldc-f6) · [F3](../docs/experimental-components.md#ldc-f3) · [F18](../docs/experimental-components.md#ldc-f18) · [F19](../docs/experimental-components.md#ldc-f19) · [F2](../docs/experimental-components.md#ldc-f2) · [F12](../docs/experimental-sensitivity.md#ldc-f12) · [F7](../docs/experimental-sensitivity.md#ldc-f7) | [F1](../gallery/papers/eurosys-2026-ldc.md#f1) · [F4](../gallery/papers/eurosys-2026-ldc.md#f4) · [F5](../gallery/papers/eurosys-2026-ldc.md#f5) |
| **Accelerating Distributed Filesystem Metadata Service via Decoupling Directory Semantics from Metadata Indexing**<br>唯一 ID：`socc-2025-hmfs`<br>14-page SoCC 2025 author-published proceedings PDF | [F9](../docs/experimental-sensitivity.md#hmfs-f9) · [F10](../docs/experimental-cost.md#hmfs-f10) · [F2](../docs/experimental-components.md#hmfs-f2) · [F12](../docs/experimental-sensitivity.md#hmfs-f12) · [F11](../docs/experimental-sensitivity.md#hmfs-f11) · [F8](../docs/experimental-cost.md#hmfs-f8) · [F14](../docs/experimental-sensitivity.md#hmfs-f14) · [F13](../docs/experimental-sensitivity.md#hmfs-f13) · [F15](../docs/experimental-sensitivity.md#hmfs-f15) · [F7](../docs/experimental-cost.md#hmfs-f7) | [F1](../gallery/papers/socc-2025-hmfs.md#f1) · [F3](../gallery/papers/socc-2025-hmfs.md#f3) · [F4](../gallery/papers/socc-2025-hmfs.md#f4) · [F5](../gallery/papers/socc-2025-hmfs.md#f5) · [F6](../gallery/papers/socc-2025-hmfs.md#f6) |
| **STRAW: A Stress-Aware WL-Based Read Reclaim Technique for High-Density NAND Flash-Based SSDs**<br>唯一 ID：`arxiv-2025-straw`<br>arXiv:2501.02517v1, 5 January 2025, 4-page preprint; formal journal edition not asserted | [F2](../docs/experimental-validation.md#straw-f2) · [F8](../docs/experimental-components.md#straw-f8) · [F9](../docs/experimental-cost.md#straw-f9) · [F3](../docs/experimental-components.md#straw-f3) · [F4](../docs/experimental-validation.md#straw-f4) | [F6](../gallery/papers/arxiv-2025-straw.md#f6) · [F7](../gallery/papers/arxiv-2025-straw.md#f7) |

<a id="object-程序与网络分析、测试、追踪工具"></a>

## 程序与网络分析、测试、追踪工具

6 篇；有入口 6/6；原图 1 篇／2 条；专门导读 5 篇；重叠 0 篇。

| 论文（唯一 ID） | 具体研究对象 | GitHub 原图 | 专门图号导读 |
|---|---|---|---|
| LEOCraft: Towards Designing Performant LEO Networks<br>`atc2025-leocraft` | LEOCraft LEO星座网络设计与分析平台 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-atc2025-leocraft) |
| Nugget: Portable Program Snippets<br>`hpca-2026-nugget` | Nugget可移植程序片段工具链 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-hpca-2026-nugget) |
| EvalNet: A Practical Toolchain for Generation and Analysis of Extreme-Scale Interconnects<br>`ipdps2026-evalnet` | EvalNet网络拓扑生成与分析工具链 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-ipdps2026-evalnet) |
| ucTrace: A Multi-Layer Profiling Tool for UCX-driven Communication<br>`ipdps2026-uctrace` | ucTrace UCX通信剖析工具 | [F1](../gallery/papers/ipdps2026-uctrace.md#f1) · [F2](../gallery/papers/ipdps2026-uctrace.md#f2) | 无独立导读 |
| BulletTime: Time Dilation for High-Fidelity Tracing<br>`isca-2026-bullettime` | BulletTime行为保真追踪框架 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-isca-2026-bullettime) |
| Mimesys: Generating Realistic Executable Testing Environments from Resource Usage Traces<br>`osdi2026-mimesys` | 资源轨迹驱动的可执行负载生成器 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-osdi2026-mimesys) |

<a id="experimental-object-程序与网络分析、测试、追踪工具"></a>

### 固定样本实验原图（独立轨道，不改变覆盖口径）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **Nugget: Portable Program Snippets**<br>唯一 ID：`hpca-2026-nugget`<br>arXiv:2509.02873v2, 31 January 2026, 15-page preprint; not asserted identical to publisher edition | [F2](../docs/experimental-cost-continued.md#nugget-f2) · [F3](../docs/experimental-cost-continued.md#nugget-f3) · [F4](../docs/experimental-sensitivity-continued.md#nugget-f4) · [F5](../docs/experimental-validation.md#nugget-f5) · [F6](../docs/experimental-validation.md#nugget-f6) · [F7](../docs/experimental-validation.md#nugget-f7) · [F8](../docs/experimental-validation.md#nugget-f8) · [F9](../docs/experimental-validation.md#nugget-f9) · [F10](../docs/experimental-validation.md#nugget-f10) · [F11](../docs/experimental-validation.md#nugget-f11) | 未收录同版机制原图 |
| **ucTrace: A Multi-Layer Profiling Tool for UCX-driven Communication**<br>唯一 ID：`ipdps2026-uctrace`<br>arXiv:2602.19084v1, 22 February 2026, 13-page preprint PDF; exact SHA matches existing F1/F2 gallery source | [F5](../docs/experimental-components-continued.md#uctrace-f5) · [F6](../docs/experimental-components-continued.md#uctrace-f6) · [F7](../docs/experimental-validation.md#uctrace-f7) · [F4](../docs/experimental-components-continued.md#uctrace-f4) · [F8](../docs/experimental-sensitivity-continued.md#uctrace-f8) | [F1](../gallery/papers/ipdps2026-uctrace.md#f1) · [F2](../gallery/papers/ipdps2026-uctrace.md#f2) |

<a id="object-矩阵与张量计算内核"></a>

## 矩阵与张量计算内核

1 篇；有入口 1/1；原图 0 篇／0 条；专门导读 1 篇；重叠 0 篇。

| 论文（唯一 ID） | 具体研究对象 | GitHub 原图 | 专门图号导读 |
|---|---|---|---|
| Voltrix: Sparse Matrix-Matrix Multiplication on Tensor Cores with Asynchronous and Balanced Kernel Optimization<br>`atc2025-voltrix` | Voltrix GPU稀疏矩阵乘法内核 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-atc2025-voltrix) |

### 样本外原图（不计入固定样本统计）

- **Fused3S · ICS 2025 · 样本外补充**：[F1](../gallery/papers/ics-2025-fused3s.md#f1) · [F2](../gallery/papers/ics-2025-fused3s.md#f2) · [F3](../gallery/papers/ics-2025-fused3s.md#f3) · [F4](../gallery/papers/ics-2025-fused3s.md#f4)

<a id="experimental-object-矩阵与张量计算内核"></a>

### 样本外实验原图（不计入固定样本统计）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **Fused3S: Fast Sparse Attention on Tensor Cores**<br>唯一 ID：`ics-2025-fused3s`<br>15-page ICS 2025 proceedings PDF from fixed official conference Git commit | [F7](../docs/experimental-components.md#fused3s-f7) · [F8](../docs/experimental-components.md#fused3s-f8) · [F5](../docs/experimental-sensitivity.md#fused3s-f5) · [F6](../docs/experimental-sensitivity.md#fused3s-f6) | [F1](../gallery/papers/ics-2025-fused3s.md#f1) · [F2](../gallery/papers/ics-2025-fused3s.md#f2) · [F3](../gallery/papers/ics-2025-fused3s.md#f3) · [F4](../gallery/papers/ics-2025-fused3s.md#f4) |

<a id="object-eda工具与电路设计表示"></a>

## EDA工具与电路设计表示

4 篇；有入口 4/4；原图 1 篇／3 条；专门导读 3 篇；重叠 0 篇。

| 论文（唯一 ID） | 具体研究对象 | GitHub 原图 | 专门图号导读 |
|---|---|---|---|
| DCO-3D: Differentiable Congestion Optimization in 3D ICs<br>`dac-2025-dco` | DCO-3D三维芯片拥塞预测与布局工具 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-dac-2025-dco) |
| RUPlace: Optimizing Routability via Unified Placement and Routing Formulation<br>`dac-2025-ruplace` | RUPlace芯片全局布局工具 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-dac-2025-ruplace) |
| TRACE: Learning to Compute on Circuit Graphs<br>`dac-2026-trace` | TRACE电路图表示学习模型 | [F1](../gallery/papers/dac-2026-trace.md#f1) · [F2](../gallery/papers/dac-2026-trace.md#f2) · [F3](../gallery/papers/dac-2026-trace.md#f3) | 无独立导读 |
| RHODES: Robust Optimization for Uncertainty-Aware Design of CO2-Efficient Computing Systems<br>`isca-2026-rhodes` | 异构SoC设计空间优化工具 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-isca-2026-rhodes) |

### 样本外原图（不计入固定样本统计）

- **2D-ThermAl · arXiv v2 / TCAD DOI · 样本外补充**：[F2](../gallery/papers/tcad-2025-thermal.md#f2) · [F4](../gallery/papers/tcad-2025-thermal.md#f4)

<a id="experimental-object-eda工具与电路设计表示"></a>

### 固定样本实验原图（独立轨道，不改变覆盖口径）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **TRACE: Learning to Compute on Circuit Graphs**<br>唯一 ID：`dac-2026-trace`<br>arXiv v3; author preprint, venue and ACM DOI placeholders not evidence of publication | [F4](../docs/experimental-validation.md#trace-f4) | [F1](../gallery/papers/dac-2026-trace.md#f1) · [F2](../gallery/papers/dac-2026-trace.md#f2) · [F3](../gallery/papers/dac-2026-trace.md#f3) |

### 样本外实验原图（不计入固定样本统计）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **HyPAS: A Hybrid Optimization Framework for Placement and Sizing Co-Optimization**<br>唯一 ID：`dac-2026-hypas`<br>7-page DAC 2026 author Git proceedings PDF | [F5](../docs/experimental-cost.md#hypas-f5) · [F6](../docs/experimental-cost.md#hypas-f6) | [F1](../gallery/papers/dac-2026-hypas.md#f1) · [F2](../gallery/papers/dac-2026-hypas.md#f2) · [F3](../gallery/papers/dac-2026-hypas.md#f3) · [F4](../gallery/papers/dac-2026-hypas.md#f4) |
| **2D-ThermAl: Physics-Informed Framework for Thermal Analysis of Circuits using Generative AI**<br>唯一 ID：`tcad-2025-thermal`<br>arXiv:2512.01163v2, 2 May 2026, 12-page author manuscript; arXiv metadata links DOI 10.1109/TCAD.2025.3642715; generic LaTeX journal header not treated as publication metadata; publisher binary equivalence not asserted | [F5](../docs/experimental-validation.md#thermal-f5) · [F6](../docs/experimental-validation.md#thermal-f6) | [F2](../gallery/papers/tcad-2025-thermal.md#f2) · [F4](../gallery/papers/tcad-2025-thermal.md#f4) |
| **Towards Sustainable Computing: Assessing the Carbon Footprint of Heterogeneous Systems**<br>唯一 ID：`arxiv-2023-hi-carbon`<br>arXiv:2306.09434v1, 15 June 2023, 9-page preprint; title and version as published on arXiv v1 | [F6](../docs/experimental-components.md#hi-carbon-f6) · [F7](../docs/experimental-components.md#hi-carbon-f7) · [F3](../docs/experimental-components.md#hi-carbon-f3) · [F5](../docs/experimental-components.md#hi-carbon-f5) | [F2](../gallery/papers/arxiv-2023-hi-carbon.md#f2) · [F4](../gallery/papers/arxiv-2023-hi-carbon.md#f4) |
| **Chiplet-Gym: Optimizing Chiplet-based AI Accelerator Design with Reinforcement Learning**<br>唯一 ID：`arxiv-2024-chiplet-gym`<br>arXiv:2406.00858v1, 2 June 2024, 14-page preprint (IEEE journal template, no final volume/issue asserted) | [F11](../docs/experimental-validation.md#chiplet-gym-f11) · [F12](../docs/experimental-components.md#chiplet-gym-f12) · [F7](../docs/experimental-time.md#chiplet-gym-f7) · [F8](../docs/experimental-time.md#chiplet-gym-f8) · [F3](../docs/experimental-components.md#chiplet-gym-f3) · [F9](../docs/experimental-time.md#chiplet-gym-f9) · [F10](../docs/experimental-time.md#chiplet-gym-f10) | [F1](../gallery/papers/arxiv-2024-chiplet-gym.md#f1) · [F2](../gallery/papers/arxiv-2024-chiplet-gym.md#f2) · [F4](../gallery/papers/arxiv-2024-chiplet-gym.md#f4) · [F5](../gallery/papers/arxiv-2024-chiplet-gym.md#f5) · [F6](../gallery/papers/arxiv-2024-chiplet-gym.md#f6) |

<a id="object-cpu-gpu处理器与执行构件"></a>

## CPU/GPU处理器与执行构件

9 篇；有入口 9/9；原图 4 篇／15 条；专门导读 6 篇；重叠 1 篇。

| 论文（唯一 ID） | 具体研究对象 | GitHub 原图 | 专门图号导读 |
|---|---|---|---|
| PacQ: A SIMT Microarchitecture for Efficient Dataflow in Hyper-asymmetric GEMMs<br>`dac-2025-pacq` | PacQ低比特GEMM SIMT微架构 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-dac-2025-pacq) |
| MASCOT: Predicting Memory Dependencies and Opportunities for Speculative Memory Bypassing<br>`hpca-2025-mascot` | MASCOT CPU内存依赖预测器 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-hpca-2025-mascot) |
| No Rush in Executing Atomic Instructions<br>`hpca-2025-row` | CPU原子RMW执行与竞争预测构件 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-hpca-2025-row) |
| VR-Pipe: Streamlining Hardware Graphics Pipeline for Volume Rendering<br>`hpca-2025-vrpipe` | VR-Pipe GPU固定功能图形流水线 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-hpca-2025-vrpipe) |
| ATR: Out-of-Order Register Release Exploiting Atomic Regions<br>`micro-2025-atr` | 乱序CPU物理寄存器管理单元 | [F2](../gallery/papers/micro-2025-atr.md#f2) · [F3](../gallery/papers/micro-2025-atr.md#f3) · [F5](../gallery/papers/micro-2025-atr.md#f5) · [F7](../gallery/papers/micro-2025-atr.md#f7) · [F8](../gallery/papers/micro-2025-atr.md#f8) · [F9](../gallery/papers/micro-2025-atr.md#f9) | 无独立导读 |
| LoopFrog: In-Core Hint-Based Loop Parallelization<br>`micro-2025-loopfrog` | 支持threadlet的单核乱序处理器 | [F2](../gallery/papers/micro-2025-loopfrog.md#f2) · [F3](../gallery/papers/micro-2025-loopfrog.md#f3) · [F4](../gallery/papers/micro-2025-loopfrog.md#f4) · [F5](../gallery/papers/micro-2025-loopfrog.md#f5) | 无独立导读 |
| Dissecting and Modeling the Architecture of Modern GPU Cores<br>`micro-2025-modern-gpu` | 现代NVIDIA GPU核心及其Accel-sim微架构模型 | [F2](../gallery/papers/micro-2025-modern-gpu.md#f2) · [F3](../gallery/papers/micro-2025-modern-gpu.md#f3) | [图号级导读](../catalog/README.md#reading-guide-micro-2025-modern-gpu) |
| SHADOW: Simultaneous Multi-Threading Architecture with Asymmetric Threads<br>`micro-2025-shadow` | 非对称SMT处理器核心 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-micro-2025-shadow) |
| One Flew over the Stack Engine’s Nest: Practical Microarchitectural Attacks on the Stack Engine<br>`micro-2025-stackengine` | 商用CPU栈引擎及其隐藏状态 | [F1](../gallery/papers/micro-2025-stackengine.md#f1) · [F5](../gallery/papers/micro-2025-stackengine.md#f5) · [F6](../gallery/papers/micro-2025-stackengine.md#f6) | 无独立导读 |

<a id="experimental-object-cpu-gpu处理器与执行构件"></a>

### 固定样本实验原图（独立轨道，不改变覆盖口径）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **Analyzing Modern NVIDIA GPU cores**<br>唯一 ID：`micro-2025-modern-gpu`<br>arXiv:2503.20481v1, 15-page preprint PDF; not asserted identical to publisher edition | [F4](../docs/experimental-time.md#modern-gpu-f4) · [F5](../docs/experimental-validation.md#modern-gpu-f5) | [F2](../gallery/papers/micro-2025-modern-gpu.md#f2) · [F3](../gallery/papers/micro-2025-modern-gpu.md#f3) |
| **LoopFrog: In-Core Hint-Based Loop Parallelization**<br>唯一 ID：`micro-2025-loopfrog`<br>14-page MICRO 2025 author manuscript, SHA-256 identical to F2–F5 | [F1](../docs/experimental-sensitivity-reliability.md#loopfrog-f1) · [F6](../docs/experimental-cost-continued.md#loopfrog-f6) · [F7](../docs/experimental-components-continued.md#loopfrog-f7) · [F8](../docs/experimental-components-continued.md#loopfrog-f8) · [F9](../docs/experimental-sensitivity-reliability.md#loopfrog-f9) · [F10](../docs/experimental-sensitivity-reliability.md#loopfrog-f10) | [F2](../gallery/papers/micro-2025-loopfrog.md#f2) · [F3](../gallery/papers/micro-2025-loopfrog.md#f3) · [F4](../gallery/papers/micro-2025-loopfrog.md#f4) · [F5](../gallery/papers/micro-2025-loopfrog.md#f5) |

<a id="object-机器学习训练与推理系统"></a>

## 机器学习训练与推理系统

2 篇；有入口 2/2；原图 1 篇／3 条；专门导读 1 篇；重叠 0 篇。

| 论文（唯一 ID） | 具体研究对象 | GitHub 原图 | 专门图号导读 |
|---|---|---|---|
| Sandwich: Joint Configuration Search and Hot-Switching for Efficient CPU LLM Serving<br>`dac-2026-sandwich` | Sandwich CPU LLM推理服务系统（联合配置搜索、动态形状内核生成与阶段热切换） | [F1](../gallery/papers/dac-2026-sandwich.md#f1) · [F5](../gallery/papers/dac-2026-sandwich.md#f5) · [F6](../gallery/papers/dac-2026-sandwich.md#f6) | 无独立导读 |
| Accelerating Tensor-train Decomposition on Graph Neural Networks<br>`ipdps2025-falcon` | FALCON张量分解GNN训练框架 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-ipdps2025-falcon) |

### 样本外原图（不计入固定样本统计）

- **Beyond Binary Priorities · arXiv v1 · 样本外补充**：[F1](../gallery/papers/arxiv-2026-beyond-binary.md#f1) · [F4](../gallery/papers/arxiv-2026-beyond-binary.md#f4)
- **Keyformer · arXiv v2 · 样本外补充**：[F2](../gallery/papers/arxiv-2024-keyformer.md#f2) · [F6](../gallery/papers/arxiv-2024-keyformer.md#f6)
- **DeepServe · USENIX ATC 2025 / arXiv v3 · 样本外补充**：[F1](../gallery/papers/atc-2025-deepserve.md#f1) · [F2](../gallery/papers/atc-2025-deepserve.md#f2)
- **GNN Stream · GRADES-NDA 2025 · 样本外补充**：[F3](../gallery/papers/grades-nda-2025-gnn-stream.md#f3)
- **BlockLLM · arXiv v2 · 样本外补充**：[F1](../gallery/papers/arxiv-2024-blockllm.md#f1) · [F6](../gallery/papers/arxiv-2024-blockllm.md#f6)
- **CaraServe · arXiv v1 · 样本外补充**：[F6](../gallery/papers/arxiv-2024-caraserve.md#f6) · [F7](../gallery/papers/arxiv-2024-caraserve.md#f7) · [F8](../gallery/papers/arxiv-2024-caraserve.md#f8)
- **Evolving Workloads · arXiv v3 · 样本外补充**：[F2](../gallery/papers/arxiv-2026-evolving-workloads.md#f2) · [F3](../gallery/papers/arxiv-2026-evolving-workloads.md#f3)

<a id="experimental-object-机器学习训练与推理系统"></a>

### 样本外实验原图（不计入固定样本统计）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **DeepServe: Serverless Large Language Model Serving at Scale**<br>唯一 ID：`atc-2025-deepserve`<br>arXiv:2501.14417v3, 9 June 2025, 16-page author preprint; USENIX ATC 2025 title confirmed in technical sessions; publisher binary equivalence not asserted | [F6](../docs/experimental-sensitivity.md#deepserve-f6) · [F4](../docs/experimental-sensitivity.md#deepserve-f4) | [F1](../gallery/papers/atc-2025-deepserve.md#f1) · [F2](../gallery/papers/atc-2025-deepserve.md#f2) |
| **Bridging GNN Inference and Dataflow Stream Processing: Challenges and Opportunities**<br>唯一 ID：`grades-nda-2025-gnn-stream`<br>GRADES-NDA 2025 proceedings PDF hosted by the author at Boston University; 11 physical pages including ACM cover dated 7 January 2026, publication 22 June 2025; exact bytes identified by SHA-256 | [F6](../docs/experimental-sensitivity.md#gnn-stream-f6) · [F8](../docs/experimental-sensitivity.md#gnn-stream-f8) | [F3](../gallery/papers/grades-nda-2025-gnn-stream.md#f3) |
| **BlockLLM: Multi-tenant Finer-grained Serving for Large Language Models**<br>唯一 ID：`arxiv-2024-blockllm`<br>arXiv:2404.18322v2, 23 Sep 2024, 15-page preprint; formal proceedings edition not asserted | [F17](../docs/experimental-time.md#blockllm-f17) · [F18](../docs/experimental-sensitivity.md#blockllm-f18) | [F1](../gallery/papers/arxiv-2024-blockllm.md#f1) · [F6](../gallery/papers/arxiv-2024-blockllm.md#f6) |
| **CaraServe: CPU-Assisted and Rank-Aware LoRA Serving for Generative LLM Inference**<br>唯一 ID：`arxiv-2024-caraserve`<br>arXiv:2401.11240v1, 20 Jan 2024, 14-page preprint; formal proceedings edition not asserted | [F10](../docs/experimental-sensitivity.md#caraserve-f10) · [F11](../docs/experimental-components.md#caraserve-f11) | [F6](../gallery/papers/arxiv-2024-caraserve.md#f6) · [F7](../gallery/papers/arxiv-2024-caraserve.md#f7) · [F8](../gallery/papers/arxiv-2024-caraserve.md#f8) |
| **Load Balancing with Evolving Workloads in Large-Scale Language Model Serving**<br>唯一 ID：`arxiv-2026-evolving-workloads`<br>arXiv:2601.17855v3, 17 Oct 2026, 54-page preprint; formal proceedings edition not asserted | [F4](../docs/experimental-time.md#evolving-workloads-f4) · [F5](../docs/experimental-cost.md#evolving-workloads-f5) | [F2](../gallery/papers/arxiv-2026-evolving-workloads.md#f2) · [F3](../gallery/papers/arxiv-2026-evolving-workloads.md#f3) |
| **Keyformer: KV Cache Reduction through Key Tokens Selection for Efficient Generative Inference**<br>唯一 ID：`arxiv-2024-keyformer`<br>arXiv:2403.09054v2, 6 April 2024, 19-page preprint; formal proceedings edition not asserted | [F10](../docs/experimental-components.md#keyformer-f10) | [F2](../gallery/papers/arxiv-2024-keyformer.md#f2) · [F6](../gallery/papers/arxiv-2024-keyformer.md#f6) |
| **Beyond Binary Priorities: Multi-Tier SLA Scheduling for Large Language Model Serving**<br>唯一 ID：`arxiv-2026-beyond-binary`<br>arXiv:2608.16336v1, 17 August 2026, 13-page preprint; formal proceedings edition not asserted | [F5](../docs/experimental-sensitivity.md#beyond-binary-f5) · [F6](../docs/experimental-sensitivity-reliability.md#beyond-binary-f6) · [F7](../docs/experimental-sensitivity-reliability.md#beyond-binary-f7) · [F8](../docs/experimental-sensitivity-reliability.md#beyond-binary-f8) · [F9](../docs/experimental-sensitivity-reliability.md#beyond-binary-f9) | [F1](../gallery/papers/arxiv-2026-beyond-binary.md#f1) · [F2](../gallery/papers/arxiv-2026-beyond-binary.md#f2) · [F3](../gallery/papers/arxiv-2026-beyond-binary.md#f3) · [F4](../gallery/papers/arxiv-2026-beyond-binary.md#f4) |

<a id="object-光学模型训练与逆设计系统"></a>

## 光学模型训练与逆设计系统

1 篇；有入口 1/1；原图 0 篇／0 条；专门导读 1 篇；重叠 0 篇。

| 论文（唯一 ID） | 具体研究对象 | GitHub 原图 | 专门图号导读 |
|---|---|---|---|
| SP2RINT: Spatially-Decoupled Physics-Constrained Progressive Inverse Optimization for Diffractive Optical Neural Network Training<br>`dac-2026-sp2rint` | SP2RINT衍射光学模型训练与逆设计框架 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-dac-2026-sp2rint) |

### 样本外原图（不计入固定样本统计）

- **Laser ONN training · arXiv v1 · 样本外补充**：[F17](../gallery/papers/arxiv-2025-laser-onn-training.md#f17) · [F18](../gallery/papers/arxiv-2025-laser-onn-training.md#f18) · [F19](../gallery/papers/arxiv-2025-laser-onn-training.md#f19)

<a id="experimental-object-光学模型训练与逆设计系统"></a>

### 固定样本实验原图（独立轨道，不改变覆盖口径）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **SP2RINT: Spatially-Decoupled Physics-Inspired ProgRessive INverse OpTimization for Scalable, PDE-Constrained Meta-Optical Neural Network Training**<br>唯一 ID：`dac-2026-sp2rint`<br>arXiv:2505.18377v2, 30 August 2025, 16-page preprint; not the short conference-title edition | [F9](../docs/experimental-sensitivity-reliability.md#sp2rint-f9) · [F10](../docs/experimental-sensitivity-reliability.md#sp2rint-f10) · [F11](../docs/experimental-cost-continued.md#sp2rint-f11) · [F12](../docs/experimental-sensitivity-reliability.md#sp2rint-f12) · [F5](../docs/experimental-sensitivity-reliability.md#sp2rint-f5) · [F6](../docs/experimental-validation.md#sp2rint-f6) · [F7](../docs/experimental-sensitivity-reliability.md#sp2rint-f7) · [F8](../docs/experimental-time.md#sp2rint-f8) · [F13](../docs/experimental-validation.md#sp2rint-f13) · [F14](../docs/experimental-validation.md#sp2rint-f14) · [F15](../docs/experimental-validation.md#sp2rint-f15) · [F16](../docs/experimental-validation.md#sp2rint-f16) | 未收录同版机制原图 |

### 样本外实验原图（不计入固定样本统计）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **Model-free front-to-end training of a large high performance laser neural network**<br>唯一 ID：`arxiv-2025-laser-onn-training`<br>arXiv:2503.16943v1, 21 March 2025, 59-page preprint | [F32](../docs/experimental-time.md#laser-onn-f32) · [F33](../docs/experimental-components.md#laser-onn-f33) · [F34](../docs/experimental-validation.md#laser-onn-f34) · [F35](../docs/experimental-validation.md#laser-onn-f35) · [F24](../docs/experimental-validation.md#laser-onn-f24) · [F27](../docs/experimental-validation.md#laser-onn-f27) · [F22](../docs/experimental-sensitivity-reliability.md#laser-onn-f22) · [F23](../docs/experimental-cost-continued.md#laser-onn-f23) · [F25](../docs/experimental-sensitivity-reliability.md#laser-onn-f25) · [F26](../docs/experimental-sensitivity-reliability.md#laser-onn-f26) · [F28](../docs/experimental-sensitivity-reliability.md#laser-onn-f28) · [F29](../docs/experimental-sensitivity-reliability.md#laser-onn-f29) · [F30](../docs/experimental-cost-continued.md#laser-onn-f30) · [F31](../docs/experimental-sensitivity-reliability.md#laser-onn-f31) | [F17](../gallery/papers/arxiv-2025-laser-onn-training.md#f17) · [F18](../gallery/papers/arxiv-2025-laser-onn-training.md#f18) · [F19](../gallery/papers/arxiv-2025-laser-onn-training.md#f19) |

<a id="object-互连、网络接口与数据通路"></a>

## 互连、网络接口与数据通路

4 篇；有入口 4/4；原图 3 篇／18 条；专门导读 2 篇；重叠 1 篇。

| 论文（唯一 ID） | 具体研究对象 | GitHub 原图 | 专门图号导读 |
|---|---|---|---|
| PIMnet: A Domain-Specific Network for Efficient Collective Communication in Scalable PIM<br>`hpca-2025-pimnet` | PIMnet分层片内/封装互连 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-hpca-2025-pimnet) |
| Re-architecting End-host Networking with CXL: Coherence, Memory, and Offloading<br>`micro-2025-cxlnic` | CXL一致性网络接口与端主机数据通路 | [F1](../gallery/papers/micro-2025-cxlnic.md#f1) · [F2](../gallery/papers/micro-2025-cxlnic.md#f2) · [F5](../gallery/papers/micro-2025-cxlnic.md#f5) · [F6](../gallery/papers/micro-2025-cxlnic.md#f6) · [F8](../gallery/papers/micro-2025-cxlnic.md#f8) · [F9](../gallery/papers/micro-2025-cxlnic.md#f9) | 无独立导读 |
| NetSparse: In-Network Acceleration of Distributed Sparse Kernels<br>`micro-2025-netsparse` | SNIC与交换机协同的稀疏通信数据通路 | [F1](../gallery/papers/micro-2025-netsparse.md#f1) · [F2](../gallery/papers/micro-2025-netsparse.md#f2) · [F3](../gallery/papers/micro-2025-netsparse.md#f3) · [F4](../gallery/papers/micro-2025-netsparse.md#f4) · [F5](../gallery/papers/micro-2025-netsparse.md#f5) · [F6](../gallery/papers/micro-2025-netsparse.md#f6) · [F7](../gallery/papers/micro-2025-netsparse.md#f7) · [F8](../gallery/papers/micro-2025-netsparse.md#f8) · [F9](../gallery/papers/micro-2025-netsparse.md#f9) · [F11](../gallery/papers/micro-2025-netsparse.md#f11) | 无独立导读 |
| RoCE BALBOA: Service-Enhanced RDMA Offload Engine for Data Center SmartNICs<br>`osdi2026-balboa` | 可扩展RoCE RDMA卸载引擎 | [F2](../gallery/papers/osdi2026-balboa.md#f2) · [F3](../gallery/papers/osdi2026-balboa.md#f3) | [图号级导读](../catalog/README.md#reading-guide-osdi2026-balboa) |

### 样本外原图（不计入固定样本统计）

- **SDR-RDMA · arXiv v2 · 样本外补充**：[F1](../gallery/papers/arxiv-2025-sdr-rdma.md#f1) · [F7](../gallery/papers/arxiv-2025-sdr-rdma.md#f7)
- **OpenRDMA · arXiv v1 · 样本外补充**：[F1](../gallery/papers/arxiv-2026-openrdma.md#f1) · [F2](../gallery/papers/arxiv-2026-openrdma.md#f2)
- **PCM · arXiv v1 · 样本外补充**：[F3](../gallery/papers/arxiv-2026-pcm.md#f3) · [F4](../gallery/papers/arxiv-2026-pcm.md#f4)

<a id="experimental-object-互连、网络接口与数据通路"></a>

### 固定样本实验原图（独立轨道，不改变覆盖口径）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **RoCE BALBOA: Service-enhanced Data Center RDMA for SmartNICs**<br>唯一 ID：`osdi2026-balboa`<br>arXiv:2507.20412v1, 16-page preprint; not asserted identical to publisher edition | [F4](../docs/experimental-sensitivity-continued.md#balboa-f4) · [F5](../docs/experimental-components-continued.md#balboa-f5) · [F6](../docs/experimental-components-continued.md#balboa-f6) · [F10](../docs/experimental-sensitivity-continued.md#balboa-f10) · [F11](../docs/experimental-cost-continued.md#balboa-f11) · [F7](../docs/experimental-cost-continued.md#balboa-f7) · [F8](../docs/experimental-cost-continued.md#balboa-f8) | [F2](../gallery/papers/osdi2026-balboa.md#f2) · [F3](../gallery/papers/osdi2026-balboa.md#f3) |

### 样本外实验原图（不计入固定样本统计）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **SDR-RDMA: Software-Defined Reliability Architecture for Planetary Scale RDMA Communication**<br>唯一 ID：`arxiv-2025-sdr-rdma`<br>arXiv:2505.05366v2, 10 May 2025, 13-page preprint; formal proceedings edition not asserted | [F15](../docs/experimental-cost.md#sdr-rdma-f15) · [F16](../docs/experimental-cost.md#sdr-rdma-f16) · [F2](../docs/experimental-sensitivity.md#sdr-rdma-f2) · [F14](../docs/experimental-cost.md#sdr-rdma-f14) · [F9](../docs/experimental-cost.md#sdr-rdma-f9) · [F10](../docs/experimental-components.md#sdr-rdma-f10) · [F11](../docs/experimental-components.md#sdr-rdma-f11) · [F12](../docs/experimental-cost.md#sdr-rdma-f12) · [F3](../docs/experimental-cost.md#sdr-rdma-f3) · [F13](../docs/experimental-components.md#sdr-rdma-f13) | [F1](../gallery/papers/arxiv-2025-sdr-rdma.md#f1) · [F4](../gallery/papers/arxiv-2025-sdr-rdma.md#f4) · [F5](../gallery/papers/arxiv-2025-sdr-rdma.md#f5) · [F6](../gallery/papers/arxiv-2025-sdr-rdma.md#f6) · [F7](../gallery/papers/arxiv-2025-sdr-rdma.md#f7) · [F8](../gallery/papers/arxiv-2025-sdr-rdma.md#f8) |
| **OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture**<br>唯一 ID：`arxiv-2026-openrdma`<br>arXiv:2611.07559v1, 5 November 2026, 64-page preprint; FPGA prototype under development according to abstract | [F12](../docs/experimental-cost.md#openrdma-f12) · [F13](../docs/experimental-cost.md#openrdma-f13) · [F14](../docs/experimental-cost.md#openrdma-f14) · [F18](../docs/experimental-components.md#openrdma-f18) · [F15](../docs/experimental-cost.md#openrdma-f15) · [F16](../docs/experimental-components.md#openrdma-f16) · [F17](../docs/experimental-components.md#openrdma-f17) | [F1](../gallery/papers/arxiv-2026-openrdma.md#f1) · [F2](../gallery/papers/arxiv-2026-openrdma.md#f2) · [F3](../gallery/papers/arxiv-2026-openrdma.md#f3) · [F4](../gallery/papers/arxiv-2026-openrdma.md#f4) · [F5](../gallery/papers/arxiv-2026-openrdma.md#f5) · [F6](../gallery/papers/arxiv-2026-openrdma.md#f6) · [F7](../gallery/papers/arxiv-2026-openrdma.md#f7) · [F8](../gallery/papers/arxiv-2026-openrdma.md#f8) · [F9](../gallery/papers/arxiv-2026-openrdma.md#f9) · [F10](../gallery/papers/arxiv-2026-openrdma.md#f10) · [F11](../gallery/papers/arxiv-2026-openrdma.md#f11) |
| **PCM: Programmable Congestion Management for Terabit RDMA NICs**<br>唯一 ID：`arxiv-2026-pcm`<br>arXiv:2610.13130v1, 9 October 2026, 16-page preprint | [F6](../docs/experimental-validation.md#pcm-f6) · [F7](../docs/experimental-time.md#pcm-f7) · [F8](../docs/experimental-components.md#pcm-f8) · [F10](../docs/experimental-cost.md#pcm-f10) · [F9](../docs/experimental-cost.md#pcm-f9) · [F11](../docs/experimental-validation.md#pcm-f11) · [F5](../docs/experimental-cost-continued.md#pcm-f5) | [F3](../gallery/papers/arxiv-2026-pcm.md#f3) · [F4](../gallery/papers/arxiv-2026-pcm.md#f4) |
| **ObNoCs: Protecting Network-on-Chip Fabrics Against Reverse-Engineering Attacks**<br>唯一 ID：`arxiv-2023-obnocs`<br>arXiv:2307.05815v1, 11 July 2023, 21-page preprint | [F12](../docs/experimental-sensitivity-continued.md#obnocs-f12) · [F13](../docs/experimental-sensitivity-continued.md#obnocs-f13) · [F14](../docs/experimental-sensitivity-continued.md#obnocs-f14) | [F1](../gallery/papers/arxiv-2023-obnocs.md#f1) · [F2](../gallery/papers/arxiv-2023-obnocs.md#f2) · [F4](../gallery/papers/arxiv-2023-obnocs.md#f4) · [F5](../gallery/papers/arxiv-2023-obnocs.md#f5) · [F9](../gallery/papers/arxiv-2023-obnocs.md#f9) |

<a id="object-缓存、地址转换与dram系统"></a>

## 缓存、地址转换与DRAM系统

10 篇；有入口 9/10；原图 5 篇／17 条；专门导读 4 篇；重叠 0 篇。

| 论文（唯一 ID） | 具体研究对象 | GitHub 原图 | 专门图号导读 |
|---|---|---|---|
| BARD: Reducing Write Latency of DDR5 Memory by Exploiting Bank-Parallelism<br>`hpca-2026-bard` | BARD LLC写回管理构件 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-hpca-2026-bard) |
| SALT: Track-and-Mitigate Subarrays, Not Rows, for Blast-Radius-Free Rowhammer Defense<br>`hpca-2026-salt` | SALT DRAM子阵列刷新构件 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-hpca-2026-salt) |
| Bumper: Hinting Instruction Usefulness for Robust Unified Caches<br>`isca-2026-bumper` | Bumper统一L2指令行管理构件 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-isca-2026-bumper) |
| DejaVu: Why You Should Write to Your DRAM Rows Twice, Carefully<br>`isca-2026-dejavu` | DRAM写入历史相关物理行为 | 未收录 | 无独立导读 |
| ↳ 来源状态：此前正式论文网页读取因文件长度16087357字节超过工具上限而失败，未换路线获取。[作者 ISCA 演讲物理p5](https://people.inf.ethz.ch/omutlu/pub/DejaVu-isca26-talk.pdf#page=5)介绍普通 DRAM 单元与行，[演讲p6](https://people.inf.ethz.ch/omutlu/pub/DejaVu-isca26-talk.pdf#page=6)介绍访问命令及时序背景；只作背景检索入口，不涉及攻击细节，也不计为正式论文图号级导读或补齐覆盖。 | — | — | — |
| Loaded Dice: Solving the Non-Selection Problem for Scalable Probabilistic RowHammer Defense<br>`isca-2026-loadeddice` | PrISM DRAM行扰动防护构件 | [F3](../gallery/papers/isca-2026-loadeddice.md#f3) · [F4](../gallery/papers/isca-2026-loadeddice.md#f4) | 无独立导读 |
| Revelator: Rapid Data Fetching via System-Software-Guided Hash-based Speculative Address Translation<br>`isca-2026-revelator` | 软硬协同虚拟地址翻译子系统 | [F1](../gallery/papers/isca-2026-revelator.md#f1) · [F4](../gallery/papers/isca-2026-revelator.md#f4) · [F5](../gallery/papers/isca-2026-revelator.md#f5) · [F6](../gallery/papers/isca-2026-revelator.md#f6) · [F8](../gallery/papers/isca-2026-revelator.md#f8) · [F9](../gallery/papers/isca-2026-revelator.md#f9) | 无独立导读 |
| ColumnDisturb: Understanding Column-based Read Disturbance in Real DRAM Chips and Implications for Future Systems<br>`micro-2025-columndisturb` | 真实DRAM芯片及列方向读扰动 | [F1](../gallery/papers/micro-2025-columndisturb.md#f1) · [F3](../gallery/papers/micro-2025-columndisturb.md#f3) | 无独立导读 |
| Drishti: Do Not Forget Slicing While Designing Last-Level Cache Replacement Policies for Many-Core Systems<br>`micro-2025-drishti` | 多核切片LLC替换预测子系统 | 未收录 | [图号级导读](../catalog/README.md#reading-guide-micro-2025-drishti) |
| Understanding and Mitigating Covert Channel and Side Channel Vulnerabilities Introduced by RowHammer Defenses<br>`micro-2025-leakyhammer` | DRAM RowHammer防护构件及其时间泄漏 | [F1](../gallery/papers/micro-2025-leakyhammer.md#f1) | 无独立导读 |
| Learning to Walk: Architecting Learned Virtual Memory Translation<br>`micro-2025-lvm` | 学习式虚拟内存翻译子系统 | [F1](../gallery/papers/micro-2025-lvm.md#f1) · [F4](../gallery/papers/micro-2025-lvm.md#f4) · [F5](../gallery/papers/micro-2025-lvm.md#f5) · [F6](../gallery/papers/micro-2025-lvm.md#f6) · [F7](../gallery/papers/micro-2025-lvm.md#f7) · [F8](../gallery/papers/micro-2025-lvm.md#f8) | 无独立导读 |

### 样本外原图（不计入固定样本统计）

- **CoaXiaL · arXiv v1 · 样本外补充**：[F4](../gallery/papers/arxiv-2023-coaxial.md#f4)

<a id="experimental-object-缓存、地址转换与dram系统"></a>

### 样本外实验原图（不计入固定样本统计）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **PIPM: Partial and Incremental Page Migration for Multi-host CXL Disaggregated Shared Memory**<br>唯一 ID：`asplos-2026-pipm`<br>16-page ASPLOS 2026 author-published proceedings PDF | [F15](../docs/experimental-sensitivity.md#pipm-f15) · [F16](../docs/experimental-sensitivity.md#pipm-f16) · [F13](../docs/experimental-components.md#pipm-f13) · [F4](../docs/experimental-components.md#pipm-f4) · [F11](../docs/experimental-components.md#pipm-f11) · [F5](../docs/experimental-components.md#pipm-f5) · [F12](../docs/experimental-components.md#pipm-f12) · [F14](../docs/experimental-sensitivity.md#pipm-f14) · [F10](../docs/experimental-sensitivity.md#pipm-f10) | [F1](../gallery/papers/asplos-2026-pipm.md#f1) · [F2](../gallery/papers/asplos-2026-pipm.md#f2) · [F3](../gallery/papers/asplos-2026-pipm.md#f3) · [F6](../gallery/papers/asplos-2026-pipm.md#f6) · [F7](../gallery/papers/asplos-2026-pipm.md#f7) · [F8](../gallery/papers/asplos-2026-pipm.md#f8) · [F9](../gallery/papers/asplos-2026-pipm.md#f9) |
| **A Case for CXL-Centric Server Processors**<br>唯一 ID：`arxiv-2023-coaxial`<br>arXiv:2305.05033v1, 8 May 2023, 13-page preprint; formal proceedings edition not asserted | [F2](../docs/experimental-components.md#coaxial-f2) · [F6](../docs/experimental-sensitivity.md#coaxial-f6) | [F4](../gallery/papers/arxiv-2023-coaxial.md#f4) |
| **Random and Safe Cache Architecture to Defeat Cache Timing Attacks**<br>唯一 ID：`arxiv-2023-ras-cache`<br>arXiv:2309.16172v1, 28 September 2023, 14-page preprint; formal proceedings edition not asserted | [F7](../docs/experimental-cost.md#ras-cache-f7) · [F8](../docs/experimental-cost.md#ras-cache-f8) | [F2](../gallery/papers/arxiv-2023-ras-cache.md#f2) · [F3](../gallery/papers/arxiv-2023-ras-cache.md#f3) |

<a id="object-量子纠错解码算法与软件"></a>

## 量子纠错解码算法与软件

1 篇；有入口 1/1；原图 1 篇／2 条；专门导读 0 篇；重叠 0 篇。

| 论文（唯一 ID） | 具体研究对象 | GitHub 原图 | 专门图号导读 |
|---|---|---|---|
| Fully Parallelized BP Decoding for Quantum LDPC Codes Can Outperform BP-OSD<br>`hpca-2026-bpsf` | BP-SF量子LDPC解码器 | [F1](../gallery/papers/hpca-2026-bpsf.md#f1) · [F4](../gallery/papers/hpca-2026-bpsf.md#f4) | 无独立导读 |

<a id="experimental-object-量子纠错解码算法与软件"></a>

### 固定样本实验原图（独立轨道，不改变覆盖口径）

| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |
|---|---|---|
| **Fully Parallelized BP Decoding for Quantum LDPC Codes Can Outperform BP-OSD**<br>唯一 ID：`hpca-2026-bpsf`<br>arXiv v3, 10 February 2026, 14 pages; not asserted publisher-identical | [F14](../docs/experimental-time.md#bpsf-f14) · [F15](../docs/experimental-time.md#bpsf-f15) · [F16](../docs/experimental-time.md#bpsf-f16) · [F2](../docs/experimental-validation.md#bpsf-f2) · [F3](../docs/experimental-validation.md#bpsf-f3) · [F12](../docs/experimental-sensitivity-continued.md#bpsf-f12) · [F13](../docs/experimental-sensitivity-continued.md#bpsf-f13) · [F5](../docs/experimental-sensitivity-reliability.md#bpsf-f5) · [F6](../docs/experimental-sensitivity-reliability.md#bpsf-f6) · [F7](../docs/experimental-sensitivity-reliability.md#bpsf-f7) · [F8](../docs/experimental-sensitivity-reliability.md#bpsf-f8) · [F9](../docs/experimental-sensitivity-reliability.md#bpsf-f9) · [F10](../docs/experimental-sensitivity-reliability.md#bpsf-f10) · [F11](../docs/experimental-sensitivity-reliability.md#bpsf-f11) · [F17](../docs/experimental-sensitivity-reliability.md#bpsf-f17) | [F1](../gallery/papers/hpca-2026-bpsf.md#f1) · [F4](../gallery/papers/hpca-2026-bpsf.md#f4) |
