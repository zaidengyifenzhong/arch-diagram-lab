# 架构与机制图：怎样把系统讲清楚？

[首页](../README.md) · [实验数据图](experimental-figures.md) · [按研究对象找图](../catalog/by-object.md#design-by-object)

精选 **240 个案例、670 张原图卡**，复用非实验图库已发布资产，不增加原图或固定样本覆盖。各页保留完整图片、读法、精确版本与署名许可。

## 先按问题看图

点击预览进入对应缩略图组，再沿“读法”进入完整案例。

| 问题入口 | 一张原图预览 |
|---|---|
| [硬件还是工具](design-browse.md#browse-hardware-tool) | [<img src="../gallery/assets/arxiv-2026-tensorbridge-F3-19d187e5149da468.png" alt="GEMM tile到CTA、SM和载入、反量化、MMA三级" width="240">](design-browse.md#browse-hardware-tool) |
| [资源与系统边界](design-browse.md#browse-structure) | [<img src="../gallery/assets/arxiv-2026-decompresso-F1-2a5885934fa41807.png" alt="DRAM、核间网络、路由器、本地 L1 SRAM 与矩阵单元上的三种解压位置" width="240">](design-browse.md#browse-structure) |
| [数据流与任务映射](design-browse.md#browse-flow) | [<img src="../gallery/assets/arxiv-2026-decompresso-F2-fc5dc85e64bfb5d1.png" alt="operand tile 中 segment、record、seek point、压缩数据与原始格式对照" width="240">](design-browse.md#browse-flow) |
| [软件接口与运行时](design-browse-runtime.md#browse-software-cards) | [<img src="../gallery/assets/arxiv-2026-openmp-offloading-F5-96d597fb9e47eba2.png" alt="一host线程与两线程条件、host DRAM、两GPU VRAM、HtoD/DtoH/P2P方向" width="240">](design-browse-runtime.md#browse-software-cards) |
| [协议与状态表示](design-browse-runtime.md#browse-state-cards) | [<img src="../gallery/assets/arxiv-2026-coverpipe-F1-a74844a96419632d.png" alt="1F1B四stage分别有计算、发送、接收泳道，显示残差重叠转发" width="240">](design-browse-runtime.md#browse-state-cards) |
| [仿真与执行工作流](design-browse-runtime.md#browse-simulation-cards) | [<img src="../gallery/assets/arxiv-2026-foldsim-F7-278c920fc6f3217e.png" alt="HBM2/HBM3/GDDR6目标参数表、可写configuration registers及目标请求队列/日历与宿主HBM" width="240">](design-browse-runtime.md#browse-simulation-cards) |

## 完整案例分册

- [系统边界、协议与资源表示](design-systems.md)：65 张完整原图卡。
- [系统边界、协议与资源表示（续）](design-systems-continued.md)：67 张完整原图卡。
- [系统边界、协议与资源表示（第三册）](design-systems-continued-2.md)：66 张完整原图卡。
- [系统边界、协议与资源表示（第四册）](design-systems-continued-3.md)：66 张完整原图卡。
- [系统边界、协议与资源表示（第五册）](design-systems-continued-4.md)：3 张完整原图卡。
- [硬件组织、接口与工作划分](design-organization.md)：67 张完整原图卡。
- [执行、表示与工具流程](design-execution.md)：73 张完整原图卡。
- [数据域、专用系统与验证](design-specialized.md)：57 张完整原图卡。
- [数据域、专用系统与验证（续）](design-specialized-continued.md)：72 张完整原图卡。
- [数据表示、存储层次与处理路径](design-data-paths.md)：71 张完整原图卡。
- [仿真框架、目标模型与执行平台](design-simulators.md)：63 张完整原图卡。

[硬件、资源与数据流缩略图](design-browse.md) · [硬件资源与系统边界（续）](design-browse-structure-continued.md) · [软件、协议与仿真缩略图及按名称导航](design-browse-runtime.md) · [软件与仿真（续）](design-browse-runtime-continued.md) · [协议状态（续）](design-browse-state-continued.md) · [读图练习](exercises.md)

[单列技术资料：CloudSim Plus 工具模块／模拟对象对读](../technical/README.md#cloudsimplus-f1)（作者白皮书原图；不计论文图库或设计精选）

## 旧链接兼容入口

既有书签仍定位到下面的原 ID；点击对应链接进入新页。GitHub Markdown 不执行自动重定向。

<a id="架构与机制图怎样把系统讲清楚"></a>
[架构与机制图怎样把系统讲清楚](design-browse.md#架构与机制图怎样把系统讲清楚)

<a id="browse-design"></a>
[browse-design](design-browse.md#browse-design)

<a id="按问题扫图"></a>
[按问题扫图](design-browse.md#按问题扫图)

<a id="browse-hardware-tool"></a>
[browse-hardware-tool](design-browse.md#browse-hardware-tool)

<a id="硬件连接还是工具流程先看框里装什么"></a>
[硬件连接还是工具流程先看框里装什么](design-browse.md#硬件连接还是工具流程先看框里装什么)

<a id="browse-structure"></a>
[browse-structure](design-browse.md#browse-structure)

<a id="硬件资源实现结构与系统边界"></a>
[硬件资源实现结构与系统边界](design-browse.md#硬件资源实现结构与系统边界)

<a id="browse-flow"></a>
[browse-flow](design-browse.md#browse-flow)

<a id="流水线与跨层数据流"></a>
[流水线与跨层数据流](design-browse.md#流水线与跨层数据流)

<a id="browse-software"></a>
[browse-software](design-browse.md#browse-software)

<a id="软件接口与运行时"></a>
[软件接口与运行时](design-browse.md#软件接口与运行时)

<a id="browse-state"></a>
[browse-state](design-browse.md#browse-state)

<a id="协议事件与状态表示"></a>
[协议事件与状态表示](design-browse.md#协议事件与状态表示)

<a id="browse-simulation"></a>
[browse-simulation](design-browse.md#browse-simulation)

<a id="仿真工具与执行工作流"></a>
[仿真工具与执行工作流](design-browse.md#仿真工具与执行工作流)

<a id="browse-structure-continued"></a>
[browse-structure-continued](design-browse-structure-continued.md#browse-structure-continued)

<a id="browse-state-cards-continued"></a>
[browse-state-cards-continued](design-browse-state-continued.md#browse-state-cards-continued)

<a id="browse-software-cards-continued"></a>
[browse-software-cards-continued](design-browse-runtime-continued.md#browse-software-cards-continued)

<a id="browse-simulation-cards-continued"></a>
[browse-simulation-cards-continued](design-browse-runtime-continued.md#browse-simulation-cards-continued)

<a id="browse-software-cards"></a>
[browse-software-cards](design-browse-runtime.md#browse-software-cards)

<a id="browse-state-cards"></a>
[browse-state-cards](design-browse-runtime.md#browse-state-cards)

<a id="browse-simulation-cards"></a>
[browse-simulation-cards](design-browse-runtime.md#browse-simulation-cards)

<a id="overview"></a>
[overview](design-systems.md#overview)

<a id="1-架构总览位置映射搬运分开画"></a>
[1-架构总览位置映射搬运分开画](design-systems.md#1-架构总览位置映射搬运分开画)

<a id="pipm-topology-evidence"></a>
[pipm-topology-evidence](design-systems.md#pipm-topology-evidence)

<a id="先定位内存再选择要数的事件"></a>
[先定位内存再选择要数的事件](design-systems.md#先定位内存再选择要数的事件)

<a id="pipm-resource-events"></a>
[pipm-resource-events](design-systems.md#pipm-resource-events)

<a id="对读原图资源位置与迁移事件不能共用一种箭头"></a>
[对读原图资源位置与迁移事件不能共用一种箭头](design-systems.md#对读原图资源位置与迁移事件不能共用一种箭头)

<a id="pipeline"></a>
[pipeline](design-systems.md#pipeline)

<a id="2-pipeline数据与反馈不共用一个模糊箭头"></a>
[2-pipeline数据与反馈不共用一个模糊箭头](design-systems.md#2-pipeline数据与反馈不共用一个模糊箭头)

<a id="chiplet-boundaries"></a>
[chiplet-boundaries](design-systems.md#chiplet-boundaries)

<a id="dice-model-parameters"></a>
[dice-model-parameters](design-systems.md#dice-model-parameters)

<a id="模型总览数据表示与参数依赖分开画"></a>
[模型总览数据表示与参数依赖分开画](design-systems.md#模型总览数据表示与参数依赖分开画)

<a id="dice-router-feedback"></a>
[dice-router-feedback](design-systems.md#dice-router-feedback)

<a id="dice-encoding-layout"></a>
[dice-encoding-layout](design-systems.md#dice-encoding-layout)

<a id="protocol"></a>
[protocol](design-systems.md#protocol)

<a id="3-时序协议消息顺序与状态分支分两张"></a>
[3-时序协议消息顺序与状态分支分两张](design-systems.md#3-时序协议消息顺序与状态分支分两张)

<a id="bridge-synthesis-panels"></a>
[bridge-synthesis-panels](design-systems.md#bridge-synthesis-panels)

<a id="先分开怎样构造与构造出了什么"></a>
[先分开怎样构造与构造出了什么](design-systems.md#先分开怎样构造与构造出了什么)

<a id="vcxlgen-verification-abstraction"></a>
[vcxlgen-verification-abstraction](design-systems.md#vcxlgen-verification-abstraction)

<a id="protocol-branches"></a>
[protocol-branches](design-systems.md#protocol-branches)

<a id="对读原图从消息泳道转到状态分支"></a>
[对读原图从消息泳道转到状态分支](design-systems.md#对读原图从消息泳道转到状态分支)

<a id="representation"></a>
[representation](design-systems.md#representation)

<a id="4-局部机制与表示不要让字段图冒充完整预算"></a>
[4-局部机制与表示不要让字段图冒充完整预算](design-systems.md#4-局部机制与表示不要让字段图冒充完整预算)

<a id="lvm-hardware-placement"></a>
[lvm-hardware-placement](design-systems.md#lvm-hardware-placement)

<a id="模型与访问硬件把存放边界画出来"></a>
[模型与访问硬件把存放边界画出来](design-systems.md#模型与访问硬件把存放边界画出来)

<a id="lvm-insertion-before-after"></a>
[lvm-insertion-before-after](design-systems.md#lvm-insertion-before-after)

<a id="前后对照保留对象身份再标改变的位置"></a>
[前后对照保留对象身份再标改变的位置](design-systems.md#前后对照保留对象身份再标改变的位置)

<a id="workflow"></a>
[workflow](design-systems.md#workflow)

<a id="5-方法工作流抽样对象与测量边界另画"></a>
[5-方法工作流抽样对象与测量边界另画](design-systems.md#5-方法工作流抽样对象与测量边界另画)

<a id="simulator-vs-rtl"></a>
[simulator-vs-rtl](design-systems.md#simulator-vs-rtl)

<a id="6-仿真工具与硬件实现同一语义不是同一个结构"></a>
[6-仿真工具与硬件实现同一语义不是同一个结构](design-systems.md#6-仿真工具与硬件实现同一语义不是同一个结构)

<a id="assassyn-target-and-tool"></a>
[assassyn-target-and-tool](design-systems.md#assassyn-target-and-tool)

<a id="先看-f2目标流水线怎样对应到两种表达"></a>
[先看-f2目标流水线怎样对应到两种表达](design-systems.md#先看-f2目标流水线怎样对应到两种表达)

<a id="再看-f3从语言到两个后端"></a>
[再看-f3从语言到两个后端](design-systems.md#再看-f3从语言到两个后端)

<a id="f9生成的周期精确仿真器"></a>
[f9生成的周期精确仿真器](design-systems.md#f9生成的周期精确仿真器)

<a id="f10生成-rtl-所需的微架构支持"></a>
[f10生成-rtl-所需的微架构支持](design-systems.md#f10生成-rtl-所需的微架构支持)

<a id="assassyn-array-mapping"></a>
[assassyn-array-mapping](design-systems.md#assassyn-array-mapping)

<a id="f5阵列层级与代码映射"></a>
[f5阵列层级与代码映射](design-systems.md#f5阵列层级与代码映射)

<a id="assassyn-call-lowering"></a>
[assassyn-call-lowering](design-systems.md#assassyn-call-lowering)

<a id="同一小例子逐步显露隐藏的实现"></a>
[同一小例子逐步显露隐藏的实现](design-systems.md#同一小例子逐步显露隐藏的实现)

<a id="assassyn-arbiter-rewrite"></a>
[assassyn-arbiter-rewrite](design-systems.md#assassyn-arbiter-rewrite)

<a id="f8共享资源与编译改写"></a>
[f8共享资源与编译改写](design-systems.md#f8共享资源与编译改写)

<a id="cache-placement"></a>
[cache-placement](design-systems.md#cache-placement)

<a id="7-缓存分层逻辑池与物理落点分开"></a>
[7-缓存分层逻辑池与物理落点分开](design-systems.md#7-缓存分层逻辑池与物理落点分开)

<a id="metadata-structure"></a>
[metadata-structure](design-systems.md#metadata-structure)

<a id="8-元数据服务系统分工与局部结构分两层"></a>
[8-元数据服务系统分工与局部结构分两层](design-systems.md#8-元数据服务系统分工与局部结构分两层)

<a id="optical-mapping"></a>
[optical-mapping](design-systems.md#optical-mapping)

<a id="9-光电计算算子映射与物理反馈分层表达"></a>
[9-光电计算算子映射与物理反馈分层表达](design-systems.md#9-光电计算算子映射与物理反馈分层表达)

<a id="redon-error-locations"></a>
[redon-error-locations](design-systems.md#redon-error-locations)

<a id="误差来源先画作用对象再谈数值大小"></a>
[误差来源先画作用对象再谈数值大小](design-systems.md#误差来源先画作用对象再谈数值大小)

<a id="xtra-coordination"></a>
[xtra-coordination](design-systems.md#xtra-coordination)

<a id="10-共享内存协调元数据与应用数据分开"></a>
[10-共享内存协调元数据与应用数据分开](design-systems.md#10-共享内存协调元数据与应用数据分开)

<a id="xtra-structure-scaling"></a>
[xtra-structure-scaling](design-systems.md#xtra-structure-scaling)

<a id="cxlclustersim-target-boundary"></a>
[cxlclustersim-target-boundary](design-systems.md#cxlclustersim-target-boundary)

<a id="cxlclustersim-roi-timeline"></a>
[cxlclustersim-roi-timeline](design-systems.md#cxlclustersim-roi-timeline)

<a id="opencxd-target-vs-hybrid"></a>
[opencxd-target-vs-hybrid](design-systems.md#opencxd-target-vs-hybrid)

<a id="deepserve-executor-hierarchy"></a>
[deepserve-executor-hierarchy](design-systems.md#deepserve-executor-hierarchy)

<a id="muchisim-target-hierarchy"></a>
[muchisim-target-hierarchy](design-systems.md#muchisim-target-hierarchy)

<a id="gnn-stream-pipeline"></a>
[gnn-stream-pipeline](design-systems.md#gnn-stream-pipeline)

<a id="blockllm-block-zoo"></a>
[blockllm-block-zoo](design-systems.md#blockllm-block-zoo)

<a id="caraserve-cpu-gpu"></a>
[caraserve-cpu-gpu](design-systems.md#caraserve-cpu-gpu)

<a id="evolving-workloads-state"></a>
[evolving-workloads-state](design-systems.md#evolving-workloads-state)

<a id="coaxial-target-architecture"></a>
[coaxial-target-architecture](design-systems.md#coaxial-target-architecture)

<a id="keyformer-attention-state"></a>
[keyformer-attention-state](design-systems.md#keyformer-attention-state)

<a id="beyond-binary-scheduler-migration"></a>
[beyond-binary-scheduler-migration](design-systems.md#beyond-binary-scheduler-migration)

<a id="sdr-rdma-stack-offload"></a>
[sdr-rdma-stack-offload](design-systems.md#sdr-rdma-stack-offload)

<a id="straw-read-reclaim"></a>
[straw-read-reclaim](design-systems.md#straw-read-reclaim)

<a id="optical-sensing-bottleneck"></a>
[optical-sensing-bottleneck](design-systems.md#optical-sensing-bottleneck)

<a id="photofourier-pfcu"></a>
[photofourier-pfcu](design-systems.md#photofourier-pfcu)

<a id="openrdma-gpu-nic"></a>
[openrdma-gpu-nic](design-systems.md#openrdma-gpu-nic)

<a id="case-rill"></a>
[case-rill](design-systems-continued.md#case-rill)

<a id="case-nexkv"></a>
[case-nexkv](design-systems-continued.md#case-nexkv)

<a id="case-qtss"></a>
[case-qtss](design-systems-continued.md#case-qtss)

<a id="case-agentfs"></a>
[case-agentfs](design-systems-continued.md#case-agentfs)

<a id="case-coverpipe"></a>
[case-coverpipe](design-systems-continued.md#case-coverpipe)

<a id="case-sbox"></a>
[case-sbox](design-systems-continued.md#case-sbox)

<a id="case-brace"></a>
[case-brace](design-systems-continued.md#case-brace)

<a id="case-reflex"></a>
[case-reflex](design-systems-continued.md#case-reflex)

<a id="case-ndguard"></a>
[case-ndguard](design-systems-continued.md#case-ndguard)

<a id="case-stimforge"></a>
[case-stimforge](design-systems-continued.md#case-stimforge)

<a id="case-heterogeneity-dse"></a>
[case-heterogeneity-dse](design-systems-continued.md#case-heterogeneity-dse)

<a id="case-dertl"></a>
[case-dertl](design-systems-continued.md#case-dertl)

<a id="case-gyres"></a>
[case-gyres](design-systems-continued.md#case-gyres)

<a id="case-snapweave"></a>
[case-snapweave](design-systems-continued.md#case-snapweave)

<a id="case-heterogeneous-diloco"></a>
[case-heterogeneous-diloco](design-systems-continued.md#case-heterogeneous-diloco)

<a id="case-moe-suika"></a>
[case-moe-suika](design-systems-continued.md#case-moe-suika)

<a id="case-perfguard"></a>
[case-perfguard](design-systems-continued.md#case-perfguard)

<a id="case-mia-advisor"></a>
[case-mia-advisor](design-systems-continued.md#case-mia-advisor)

<a id="case-rampmeter"></a>
[case-rampmeter](design-systems-continued.md#case-rampmeter)

<a id="case-short-prompts"></a>
[case-short-prompts](design-systems-continued.md#case-short-prompts)

<a id="case-rushhour"></a>
[case-rushhour](design-systems-continued.md#case-rushhour)

<a id="case-lpfid"></a>
[case-lpfid](design-systems-continued.md#case-lpfid)

<a id="case-macs-ssd"></a>
[case-macs-ssd](design-systems-continued.md#case-macs-ssd)

<a id="case-sisyphus"></a>
[case-sisyphus](design-systems-continued.md#case-sisyphus)

<a id="case-loop-xpu"></a>
[case-loop-xpu](design-systems-continued.md#case-loop-xpu)

<a id="case-edge-loop-spec"></a>
[case-edge-loop-spec](design-systems-continued.md#case-edge-loop-spec)

<a id="case-lightspeed"></a>
[case-lightspeed](design-systems-continued-2.md#case-lightspeed)

<a id="case-shine"></a>
[case-shine](design-systems-continued-2.md#case-shine)

<a id="case-endure"></a>
[case-endure](design-systems-continued-2.md#case-endure)

<a id="case-coordflow"></a>
[case-coordflow](design-systems-continued-2.md#case-coordflow)

<a id="case-starinfer"></a>
[case-starinfer](design-systems-continued-2.md#case-starinfer)

<a id="case-sandglass"></a>
[case-sandglass](design-systems-continued-2.md#case-sandglass)

<a id="case-opsstencil"></a>
[case-opsstencil](design-systems-continued-2.md#case-opsstencil)

<a id="case-hepscore-energy"></a>
[case-hepscore-energy](design-systems-continued-2.md#case-hepscore-energy)

<a id="case-mobidraft"></a>
[case-mobidraft](design-systems-continued-2.md#case-mobidraft)

<a id="case-copack-agents"></a>
[case-copack-agents](design-systems-continued-2.md#case-copack-agents)

<a id="case-pallasbench"></a>
[case-pallasbench](design-systems-continued-2.md#case-pallasbench)

<a id="case-lmsysdojo-fleet-hashing"></a>
[case-lmsysdojo-fleet-hashing](design-systems-continued-2.md#case-lmsysdojo-fleet-hashing)

<a id="case-portbench-evaluation"></a>
[case-portbench-evaluation](design-systems-continued-2.md#case-portbench-evaluation)

<a id="case-cubesat-dpu"></a>
[case-cubesat-dpu](design-systems-continued-2.md#case-cubesat-dpu)

<a id="case-openmp-offload"></a>
[case-openmp-offload](design-systems-continued-2.md#case-openmp-offload)

<a id="case-spinnaker2-chip"></a>
[case-spinnaker2-chip](design-systems-continued-2.md#case-spinnaker2-chip)

<a id="case-unseen-delta"></a>
[case-unseen-delta](design-systems-continued-2.md#case-unseen-delta)

<a id="case-gem5-riscv-h"></a>
[case-gem5-riscv-h](design-systems-continued-2.md#case-gem5-riscv-h)

<a id="case-concorde"></a>
[case-concorde](design-systems-continued-2.md#case-concorde)

<a id="case-gpgpu-parallel"></a>
[case-gpgpu-parallel](design-systems-continued-2.md#case-gpgpu-parallel)

<a id="case-vector-cgra"></a>
[case-vector-cgra](design-systems-continued-2.md#case-vector-cgra)

<a id="case-daat-mcs"></a>
[case-daat-mcs](design-systems-continued-2.md#case-daat-mcs)

<a id="case-cacheflow"></a>
[case-cacheflow](design-systems-continued-3.md#case-cacheflow)

<a id="case-accio"></a>
[case-accio](design-systems-continued-3.md#case-accio)

<a id="case-dysm"></a>
[case-dysm](design-systems-continued-3.md#case-dysm)

<a id="case-procsim-profile"></a>
[case-procsim-profile](design-systems-continued-3.md#case-procsim-profile)

<a id="case-dcsim"></a>
[case-dcsim](design-systems-continued-3.md#case-dcsim)

<a id="case-cc4cs"></a>
[case-cc4cs](design-systems-continued-3.md#case-cc4cs)

<a id="case-openvadl-qemu"></a>
[case-openvadl-qemu](design-systems-continued-3.md#case-openvadl-qemu)

<a id="case-parendi-bsp"></a>
[case-parendi-bsp](design-systems-continued-3.md#case-parendi-bsp)

<a id="case-retention-axi"></a>
[case-retention-axi](design-systems-continued-3.md#case-retention-axi)

<a id="case-juqcs50"></a>
[case-juqcs50](design-systems-continued-3.md#case-juqcs50)

<a id="case-punxa"></a>
[case-punxa](design-systems-continued-3.md#case-punxa)

<a id="case-lamina"></a>
[case-lamina](design-systems-continued-3.md#case-lamina)

<a id="case-bwma"></a>
[case-bwma](design-systems-continued-3.md#case-bwma)

<a id="case-grrof"></a>
[case-grrof](design-systems-continued-3.md#case-grrof)

<a id="case-duepco"></a>
[case-duepco](design-systems-continued-3.md#case-duepco)

<a id="case-pcc"></a>
[case-pcc](design-systems-continued-3.md#case-pcc)

<a id="case-adjacent-lstm"></a>
[case-adjacent-lstm](design-systems-continued-3.md#case-adjacent-lstm)

<a id="case-mlddr"></a>
[case-mlddr](design-systems-continued-3.md#case-mlddr)

<a id="case-montm"></a>
[case-montm](design-systems-continued-3.md#case-montm)

<a id="case-fpga-graph"></a>
[case-fpga-graph](design-systems-continued-3.md#case-fpga-graph)

<a id="case-zero-copy-vm"></a>
[case-zero-copy-vm](design-systems-continued-3.md#case-zero-copy-vm)

<a id="case-gpu-memalloc"></a>
[case-gpu-memalloc](design-systems-continued-3.md#case-gpu-memalloc)

<a id="case-truefloat-ode"></a>
[case-truefloat-ode](design-systems-continued-4.md#case-truefloat-ode)

<a id="case-hipart"></a>
[case-hipart](design-systems-continued-4.md#case-hipart)

<a id="hardware-vs-tool"></a>
[hardware-vs-tool](design-organization.md#hardware-vs-tool)

<a id="11-硬件拓扑先画资源与连接不借工具流程当芯片图"></a>
[11-硬件拓扑先画资源与连接不借工具流程当芯片图](design-organization.md#11-硬件拓扑先画资源与连接不借工具流程当芯片图)

<a id="从-f3-的-tile-放大到-f7-的部件连接"></a>
[从-f3-的-tile-放大到-f7-的部件连接](design-organization.md#从-f3-的-tile-放大到-f7-的部件连接)

<a id="quartz-task-composition"></a>
[quartz-task-composition](design-organization.md#quartz-task-composition)

<a id="从操作到任务颜色身份与收发边界一起保留"></a>
[从操作到任务颜色身份与收发边界一起保留](design-organization.md#从操作到任务颜色身份与收发边界一起保留)

<a id="quartz-partition-compute"></a>
[quartz-partition-compute](design-organization.md#quartz-partition-compute)

<a id="两列固定参与者两行改变观察问题"></a>
[两列固定参与者两行改变观察问题](design-organization.md#两列固定参与者两行改变观察问题)

<a id="quartz-data-dependencies"></a>
[quartz-data-dependencies](design-organization.md#quartz-data-dependencies)

<a id="quartz-partition-colors"></a>
[quartz-partition-colors](design-organization.md#quartz-partition-colors)

<a id="同一输入的两种分配保持位置改变颜色"></a>
[同一输入的两种分配保持位置改变颜色](design-organization.md#同一输入的两种分配保持位置改变颜色)

<a id="software-boundaries"></a>
[software-boundaries](design-organization.md#software-boundaries)

<a id="12-软件分层接口边界不要画成硬件连接"></a>
[12-软件分层接口边界不要画成硬件连接](design-organization.md#12-软件分层接口边界不要画成硬件连接)

<a id="fix-representation-vocabulary"></a>
[fix-representation-vocabulary](design-organization.md#fix-representation-vocabulary)

<a id="先定义表示词汇再展开依赖"></a>
[先定义表示词汇再展开依赖](design-organization.md#先定义表示词汇再展开依赖)

<a id="dependency-vs-order"></a>
[dependency-vs-order](design-organization.md#dependency-vs-order)

<a id="依赖表示与执行先后先看箭头连的是什么"></a>
[依赖表示与执行先后先看箭头连的是什么](design-organization.md#依赖表示与执行先后先看箭头连的是什么)

<a id="fix-runtime-boundaries"></a>
[fix-runtime-boundaries](design-organization.md#fix-runtime-boundaries)

<a id="从接口分层转到运行时职责"></a>
[从接口分层转到运行时职责](design-organization.md#从接口分层转到运行时职责)

<a id="cell-conflict"></a>
[cell-conflict](design-organization.md#cell-conflict)

<a id="13-字段与事件新旧值为什么不能混读"></a>
[13-字段与事件新旧值为什么不能混读](design-organization.md#13-字段与事件新旧值为什么不能混读)

<a id="thread-block-ownership"></a>
[thread-block-ownership](design-organization.md#thread-block-ownership)

<a id="14-工作划分同一行由几个线程块负责"></a>
[14-工作划分同一行由几个线程块负责](design-organization.md#14-工作划分同一行由几个线程块负责)

<a id="fused3s-warp-storage"></a>
[fused3s-warp-storage](design-organization.md#fused3s-warp-storage)

<a id="层级变了颜色的含义也要重新说明"></a>
[层级变了颜色的含义也要重新说明](design-organization.md#层级变了颜色的含义也要重新说明)

<a id="fused3s-layout-comparison"></a>
[fused3s-layout-comparison](design-organization.md#fused3s-layout-comparison)

<a id="两条比较维度算子分列布局分行"></a>
[两条比较维度算子分列布局分行](design-organization.md#两条比较维度算子分列布局分行)

<a id="directory-listing-timeline"></a>
[directory-listing-timeline](design-organization.md#directory-listing-timeline)

<a id="15-增量优化目录枚举在哪里重叠工作"></a>
[15-增量优化目录枚举在哪里重叠工作](design-organization.md#15-增量优化目录枚举在哪里重叠工作)

<a id="23-流水化画出谁在等谁能先继续"></a>
[23-流水化画出谁在等谁能先继续](design-organization.md#23-流水化画出谁在等谁能先继续)

<a id="crest-pools-workflow"></a>
[crest-pools-workflow](design-organization.md#crest-pools-workflow)

<a id="先分清资源边界与事务阶段"></a>
[先分清资源边界与事务阶段](design-organization.md#先分清资源边界与事务阶段)

<a id="transaction-block-overlap"></a>
[transaction-block-overlap](design-organization.md#transaction-block-overlap)

<a id="crest-local-remote"></a>
[crest-local-remote](design-organization.md#crest-local-remote)

<a id="先定位版本再展开等待"></a>
[先定位版本再展开等待](design-organization.md#先定位版本再展开等待)

<a id="crest-order-detection"></a>
[crest-order-detection](design-organization.md#crest-order-detection)

<a id="从草稿到可审阅的图组"></a>
[从草稿到可审阅的图组](design-organization.md#从草稿到可审阅的图组)

<a id="chiplet-gym-package-mapping"></a>
[chiplet-gym-package-mapping](design-organization.md#chiplet-gym-package-mapping)

<a id="dcra-hierarchical-torus-package"></a>
[dcra-hierarchical-torus-package](design-organization.md#dcra-hierarchical-torus-package)

<a id="openrdma-path-endpoint"></a>
[openrdma-path-endpoint](design-organization.md#openrdma-path-endpoint)

<a id="obnocs-topology-switch"></a>
[obnocs-topology-switch](design-organization.md#obnocs-topology-switch)

<a id="modern-gpu-shared-local"></a>
[modern-gpu-shared-local](design-organization.md#modern-gpu-shared-local)

<a id="balboa-rx-tx-state"></a>
[balboa-rx-tx-state](design-organization.md#balboa-rx-tx-state)

<a id="bodega-lease-classification"></a>
[bodega-lease-classification](design-organization.md#bodega-lease-classification)

<a id="vtc-candidate-points-to"></a>
[vtc-candidate-points-to](design-organization.md#vtc-candidate-points-to)

<a id="vtc-realized-kernels"></a>
[vtc-realized-kernels](design-organization.md#vtc-realized-kernels)

<a id="vtc-layout-mapping"></a>
[vtc-layout-mapping](design-organization.md#vtc-layout-mapping)

<a id="dcc-front-ir-backend"></a>
[dcc-front-ir-backend](design-organization.md#dcc-front-ir-backend)

<a id="sage-guide-data-array"></a>
[sage-guide-data-array](design-organization.md#sage-guide-data-array)

<a id="chime-layout-overlap"></a>
[chime-layout-overlap](design-organization.md#chime-layout-overlap)

<a id="chime-conceptual-rooflines"></a>
[chime-conceptual-rooflines](design-organization.md#chime-conceptual-rooflines)

<a id="rteaal-select-rank"></a>
[rteaal-select-rank](design-organization.md#rteaal-select-rank)

<a id="ramulator2-interface-implementation"></a>
[ramulator2-interface-implementation](design-organization.md#ramulator2-interface-implementation)

<a id="gem5-20-model-boundary"></a>
[gem5-20-model-boundary](design-organization.md#gem5-20-model-boundary)

<a id="chiplet-gym-pe-array-abstraction"></a>
[chiplet-gym-pe-array-abstraction](design-organization.md#chiplet-gym-pe-array-abstraction)

<a id="xtask-xqueue"></a>
[xtask-xqueue](design-organization.md#xtask-xqueue)

<a id="fault-channels"></a>
[fault-channels](design-execution.md#fault-channels)

<a id="16-跨层往返功能完成与目标计时分开表达"></a>
[16-跨层往返功能完成与目标计时分开表达](design-execution.md#16-跨层往返功能完成与目标计时分开表达)

<a id="virtuoso-trace-adapter"></a>
[virtuoso-trace-adapter](design-execution.md#virtuoso-trace-adapter)

<a id="接入现有工具画出适配过程与原有输入"></a>
[接入现有工具画出适配过程与原有输入](design-execution.md#接入现有工具画出适配过程与原有输入)

<a id="allocator-lifecycle"></a>
[allocator-lifecycle](design-execution.md#allocator-lifecycle)

<a id="17-生命周期把触发操作与分支条件写在边上"></a>
[17-生命周期把触发操作与分支条件写在边上](design-execution.md#17-生命周期把触发操作与分支条件写在边上)

<a id="allocator-layout-labels"></a>
[allocator-layout-labels](design-execution.md#allocator-layout-labels)

<a id="同一组编号跨区域出现布局先于状态"></a>
[同一组编号跨区域出现布局先于状态](design-execution.md#同一组编号跨区域出现布局先于状态)

<a id="target-vs-scheduling"></a>
[target-vs-scheduling](design-execution.md#target-vs-scheduling)

<a id="18-目标时序与宿主调度同叫线程别共用时间轴"></a>
[18-目标时序与宿主调度同叫线程别共用时间轴](design-execution.md#18-目标时序与宿主调度同叫线程别共用时间轴)

<a id="omnisim-requirement-matrix"></a>
[omnisim-requirement-matrix](design-execution.md#omnisim-requirement-matrix)

<a id="分类表先交代条件再读线程流程"></a>
[分类表先交代条件再读线程流程](design-execution.md#分类表先交代条件再读线程流程)

<a id="vector-register-mapping"></a>
[vector-register-mapping](design-execution.md#vector-register-mapping)

<a id="19-逻辑状态到寄存器同名数据跨越存储边界"></a>
[19-逻辑状态到寄存器同名数据跨越存储边界](design-execution.md#19-逻辑状态到寄存器同名数据跨越存储边界)

<a id="vector-predicate-example"></a>
[vector-predicate-example](design-execution.md#vector-predicate-example)

<a id="从条件语句到逐位置示例保留谓词这一行"></a>
[从条件语句到逐位置示例保留谓词这一行](design-execution.md#从条件语句到逐位置示例保留谓词这一行)

<a id="success-and-fallback"></a>
[success-and-fallback](design-execution.md#success-and-fallback)

<a id="20-直接返回与失败后补救把分支条件留在图上"></a>
[20-直接返回与失败后补救把分支条件留在图上](design-execution.md#20-直接返回与失败后补救把分支条件留在图上)

<a id="logical-tree-to-arrays"></a>
[logical-tree-to-arrays](design-execution.md#logical-tree-to-arrays)

<a id="21-逻辑树到数组同一对象不同存储表示"></a>
[21-逻辑树到数组同一对象不同存储表示](design-execution.md#21-逻辑树到数组同一对象不同存储表示)

<a id="rteaal-input-output"></a>
[rteaal-input-output](design-execution.md#rteaal-input-output)

<a id="配置表示与产物给工作流的两端明确类型"></a>
[配置表示与产物给工作流的两端明确类型](design-execution.md#配置表示与产物给工作流的两端明确类型)

<a id="rteaal-format-diff"></a>
[rteaal-format-diff](design-execution.md#rteaal-format-diff)

<a id="先比较声明再看具体表示"></a>
[先比较声明再看具体表示](design-execution.md#先比较声明再看具体表示)

<a id="create-commit-boundary"></a>
[create-commit-boundary](design-execution.md#create-commit-boundary)

<a id="22-写入到提交用编号连接状态与指针变化"></a>
[22-写入到提交用编号连接状态与指针变化](design-execution.md#22-写入到提交用编号连接状态与指针变化)

<a id="parameter-sharing"></a>
[parameter-sharing](design-execution.md#parameter-sharing)

<a id="24-参数共享结构减少了哪一维自由度"></a>
[24-参数共享结构减少了哪一维自由度](design-execution.md#24-参数共享结构减少了哪一维自由度)

<a id="nic-boundaries"></a>
[nic-boundaries](design-execution.md#nic-boundaries)

<a id="25-网络接口先定位边界再追收发方向"></a>
[25-网络接口先定位边界再追收发方向](design-execution.md#25-网络接口先定位边界再追收发方向)

<a id="netsparse-entry-transfer"></a>
[netsparse-entry-transfer](design-execution.md#netsparse-entry-transfer)

<a id="从数据位置到通信关系保留条目与端点的身份"></a>
[从数据位置到通信关系保留条目与端点的身份](design-execution.md#从数据位置到通信关系保留条目与端点的身份)

<a id="netsparse-rig-ports"></a>
[netsparse-rig-ports](design-execution.md#netsparse-rig-ports)

<a id="局部放大时保留三个方向的接口"></a>
[局部放大时保留三个方向的接口](design-execution.md#局部放大时保留三个方向的接口)

<a id="netsparse-packet-fields"></a>
[netsparse-packet-fields](design-execution.md#netsparse-packet-fields)

<a id="包内字段与队列条件分开画"></a>
[包内字段与队列条件分开画](design-execution.md#包内字段与队列条件分开画)

<a id="netsparse-switch-paths"></a>
[netsparse-switch-paths](design-execution.md#netsparse-switch-paths)

<a id="同一结构里分开追踪两条路径"></a>
[同一结构里分开追踪两条路径](design-execution.md#同一结构里分开追踪两条路径)

<a id="netsparse-network-scale"></a>
[netsparse-network-scale](design-execution.md#netsparse-network-scale)

<a id="从部件内部退到网络分组与省略同时可见"></a>
[从部件内部退到网络分组与省略同时可见](design-execution.md#从部件内部退到网络分组与省略同时可见)

<a id="netsparse-segment-selection"></a>
[netsparse-segment-selection](design-execution.md#netsparse-segment-selection)

<a id="字段选择逻辑与存储段分层画"></a>
[字段选择逻辑与存储段分层画](design-execution.md#字段选择逻辑与存储段分层画)

<a id="tensor-layout-contract"></a>
[tensor-layout-contract](design-execution.md#tensor-layout-contract)

<a id="26-编译表示同一张量不等于同一流接口"></a>
[26-编译表示同一张量不等于同一流接口](design-execution.md#26-编译表示同一张量不等于同一流接口)

<a id="streamtensor-generation-boundary"></a>
[streamtensor-generation-boundary](design-execution.md#streamtensor-generation-boundary)

<a id="人工输入自动产物与目标系统分开画"></a>
[人工输入自动产物与目标系统分开画](design-execution.md#人工输入自动产物与目标系统分开画)

<a id="streamtensor-nested-rewrite"></a>
[streamtensor-nested-rewrite](design-execution.md#streamtensor-nested-rewrite)

<a id="编译变换保留容器再追踪局部操作"></a>
[编译变换保留容器再追踪局部操作](design-execution.md#编译变换保留容器再追踪局部操作)

<a id="streamtensor-token-model"></a>
[streamtensor-token-model](design-execution.md#streamtensor-token-model)

<a id="从逐-token-示意到容量模型保留跨面板对应"></a>
[从逐-token-示意到容量模型保留跨面板对应](design-execution.md#从逐-token-示意到容量模型保留跨面板对应)

<a id="register-lifetime"></a>
[register-lifetime](design-execution.md#register-lifetime)

<a id="27-处理器机制动机不用了与确认不用了分开画"></a>
[27-处理器机制动机不用了与确认不用了分开画](design-execution.md#27-处理器机制动机不用了与确认不用了分开画)

<a id="atr-hardware-modifications"></a>
[atr-hardware-modifications](design-execution.md#atr-hardware-modifications)

<a id="将生命周期概念放回硬件结构"></a>
[将生命周期概念放回硬件结构](design-execution.md#将生命周期概念放回硬件结构)

<a id="atr-bulk-marking-pipeline"></a>
[atr-bulk-marking-pipeline](design-execution.md#atr-bulk-marking-pipeline)

<a id="28-电路表示同一节点何时从算子变为中间值"></a>
[28-电路表示同一节点何时从算子变为中间值](design-execution.md#28-电路表示同一节点何时从算子变为中间值)

<a id="trace-input-roles"></a>
[trace-input-roles](design-execution.md#trace-input-roles)

<a id="circuit-node-roles"></a>
[circuit-node-roles](design-execution.md#circuit-node-roles)

<a id="trace-graph-sequence"></a>
[trace-graph-sequence](design-execution.md#trace-graph-sequence)

<a id="同一计算的两种表示按层对齐"></a>
[同一计算的两种表示按层对齐](design-execution.md#同一计算的两种表示按层对齐)

<a id="capability-pipeline"></a>
[capability-pipeline](design-execution.md#capability-pipeline)

<a id="29-内存保护检查放进哪一级数据通路"></a>
[29-内存保护检查放进哪一级数据通路](design-execution.md#29-内存保护检查放进哪一级数据通路)

<a id="cheri-host-device-system"></a>
[cheri-host-device-system](design-execution.md#cheri-host-device-system)

<a id="从局部检查返回系统两条路径不抹平中间部件"></a>
[从局部检查返回系统两条路径不抹平中间部件](design-execution.md#从局部检查返回系统两条路径不抹平中间部件)

<a id="store-flush-semantics"></a>
[store-flush-semantics](design-execution.md#store-flush-semantics)

<a id="30-并发语义箭头终点保证写到了哪里"></a>
[30-并发语义箭头终点保证写到了哪里](design-execution.md#30-并发语义箭头终点保证写到了哪里)

<a id="cxl-topology-contrast"></a>
[cxl-topology-contrast](design-execution.md#cxl-topology-contrast)

<a id="先比连接组织再读操作语义"></a>
[先比连接组织再读操作语义](design-execution.md#先比连接组织再读操作语义)

<a id="serving-plan-runtime"></a>
[serving-plan-runtime](design-execution.md#serving-plan-runtime)

<a id="31-推理系统离线生成与运行时切换分开画"></a>
[31-推理系统离线生成与运行时切换分开画](design-execution.md#31-推理系统离线生成与运行时切换分开画)

<a id="sandwich-stage-tradeoff"></a>
[sandwich-stage-tradeoff](design-execution.md#sandwich-stage-tradeoff)

<a id="阶段取舍用相同标记对齐四种方案"></a>
[阶段取舍用相同标记对齐四种方案](design-execution.md#阶段取舍用相同标记对齐四种方案)

<a id="sandwich-resource-tree"></a>
[sandwich-resource-tree](design-execution.md#sandwich-resource-tree)

<a id="从资源层次到配置截面"></a>
[从资源层次到配置截面](design-execution.md#从资源层次到配置截面)

<a id="trace-attribution"></a>
[trace-attribution](design-execution.md#trace-attribution)

<a id="32-剖析工具记录事件与事后归因分开画"></a>
[32-剖析工具记录事件与事后归因分开画](design-execution.md#32-剖析工具记录事件与事后归因分开画)

<a id="uctrace-layer-paths"></a>
[uctrace-layer-paths](design-execution.md#uctrace-layer-paths)

<a id="uctrace-recording-flow"></a>
[uctrace-recording-flow](design-execution.md#uctrace-recording-flow)

<a id="loopfrog-buffer-boundary"></a>
[loopfrog-buffer-boundary](design-execution.md#loopfrog-buffer-boundary)

<a id="33-系统新增部件到内部状态先定位再展开"></a>
[33-系统新增部件到内部状态先定位再展开](design-execution.md#33-系统新增部件到内部状态先定位再展开)

<a id="loopfrog-loop-window"></a>
[loopfrog-loop-window](design-execution.md#loopfrog-loop-window)

<a id="同色循环块结构图与执行窗口分开画"></a>
[同色循环块结构图与执行窗口分开画](design-execution.md#同色循环块结构图与执行窗口分开画)

<a id="loopfrog-read-selection"></a>
[loopfrog-read-selection](design-execution.md#loopfrog-read-selection)

<a id="从部件布局转到逐项读取的例子"></a>
[从部件布局转到逐项读取的例子](design-execution.md#从部件布局转到逐项读取的例子)

<a id="grains-host-device"></a>
[grains-host-device](design-execution.md#grains-host-device)

<a id="34-计算型-ssd请求跨边界数据与元数据分别定位"></a>
[34-计算型-ssd请求跨边界数据与元数据分别定位](design-execution.md#34-计算型-ssd请求跨边界数据与元数据分别定位)

<a id="dcc-workflow-backends"></a>
[dcc-workflow-backends](design-execution.md#dcc-workflow-backends)

<a id="35-编译流程到后端层级工具产物不是硬件通道"></a>
[35-编译流程到后端层级工具产物不是硬件通道](design-execution.md#35-编译流程到后端层级工具产物不是硬件通道)

<a id="dcc-draft-trace"></a>
[dcc-draft-trace](design-execution.md#dcc-draft-trace)

<a id="把总流程落到一个可追踪的候选生成例子"></a>
[把总流程落到一个可追踪的候选生成例子](design-execution.md#把总流程落到一个可追踪的候选生成例子)

<a id="cxlnic-structure-polling"></a>
[cxlnic-structure-polling](design-execution.md#cxlnic-structure-polling)

<a id="36-网络接口部件连接与轮询事件分开画"></a>
[36-网络接口部件连接与轮询事件分开画](design-execution.md#36-网络接口部件连接与轮询事件分开画)

<a id="cxlnic-role-request-map"></a>
[cxlnic-role-request-map](design-execution.md#cxlnic-role-request-map)

<a id="图上定位表中命名保留每面板的角色"></a>
[图上定位表中命名保留每面板的角色](design-execution.md#图上定位表中命名保留每面板的角色)

<a id="chassis-target-description"></a>
[chassis-target-description](design-execution.md#chassis-target-description)

<a id="37-目标描述类型近似语义与成本分开标"></a>
[37-目标描述类型近似语义与成本分开标](design-execution.md#37-目标描述类型近似语义与成本分开标)

<a id="chassis-representation-cycles"></a>
[chassis-representation-cycles](design-execution.md#chassis-representation-cycles)

<a id="表示关系有环不等于程序正在循环"></a>
[表示关系有环不等于程序正在循环](design-execution.md#表示关系有环不等于程序正在循环)

<a id="chassis-candidate-loop"></a>
[chassis-candidate-loop](design-execution.md#chassis-candidate-loop)

<a id="主路径与候选改进回路围绕同一个中间集合画"></a>
[主路径与候选改进回路围绕同一个中间集合画](design-execution.md#主路径与候选改进回路围绕同一个中间集合画)

<a id="same-input-new-path"></a>
[same-input-new-path](design-execution.md#same-input-new-path)

<a id="38-开篇对照固定同一入口突出新增路径"></a>
[38-开篇对照固定同一入口突出新增路径](design-execution.md#38-开篇对照固定同一入口突出新增路径)

<a id="revelator-os-hardware"></a>
[revelator-os-hardware](design-execution.md#revelator-os-hardware)

<a id="从动机对照到跨层实现保留两个请求入口"></a>
[从动机对照到跨层实现保留两个请求入口](design-execution.md#从动机对照到跨层实现保留两个请求入口)

<a id="revelator-filter-example"></a>
[revelator-filter-example](design-execution.md#revelator-filter-example)

<a id="多条件过滤候选标记与数量限制分开画"></a>
[多条件过滤候选标记与数量限制分开画](design-execution.md#多条件过滤候选标记与数量限制分开画)

<a id="revelator-nested-paths"></a>
[revelator-nested-paths](design-execution.md#revelator-nested-paths)

<a id="嵌套遍历范围括号与路径端点分开读"></a>
[嵌套遍历范围括号与路径端点分开读](design-execution.md#嵌套遍历范围括号与路径端点分开读)

<a id="isamore-instruction-flow"></a>
[isamore-instruction-flow](design-execution.md#isamore-instruction-flow)

<a id="isamore-egraph-patterns"></a>
[isamore-egraph-patterns](design-execution.md#isamore-egraph-patterns)

<a id="isamore-vector-pruning"></a>
[isamore-vector-pruning](design-execution.md#isamore-vector-pruning)

<a id="isamore-pair-sampling"></a>
[isamore-pair-sampling](design-execution.md#isamore-pair-sampling)

<a id="isamore-dsl-graph"></a>
[isamore-dsl-graph](design-execution.md#isamore-dsl-graph)

<a id="isamore-motivation-comparison"></a>
[isamore-motivation-comparison](design-execution.md#isamore-motivation-comparison)

<a id="isamore-bitlinear-pattern"></a>
[isamore-bitlinear-pattern](design-execution.md#isamore-bitlinear-pattern)

<a id="gem5-image-boot-workflow"></a>
[gem5-image-boot-workflow](design-execution.md#gem5-image-boot-workflow)

<a id="domain-to-store"></a>
[domain-to-store](design-specialized.md#domain-to-store)

<a id="39-数据分块域点不同不代表存储区域不同"></a>
[39-数据分块域点不同不代表存储区域不同](design-specialized.md#39-数据分块域点不同不代表存储区域不同)

<a id="diffuse-ir-example"></a>
[diffuse-ir-example](design-specialized.md#diffuse-ir-example)

<a id="diffuse-partition-dependencies"></a>
[diffuse-partition-dependencies](design-specialized.md#diffuse-partition-dependencies)

<a id="依赖图两侧保留它所依赖的数据分区"></a>
[依赖图两侧保留它所依赖的数据分区](design-specialized.md#依赖图两侧保留它所依赖的数据分区)

<a id="hypas-paradigm-paths"></a>
[hypas-paradigm-paths](design-specialized.md#hypas-paradigm-paths)

<a id="40-方法对照共享输入输出按路径区分范式"></a>
[40-方法对照共享输入输出按路径区分范式](design-specialized.md#40-方法对照共享输入输出按路径区分范式)

<a id="hypas-stage-handoff"></a>
[hypas-stage-handoff](design-specialized.md#hypas-stage-handoff)

<a id="从范式对照到阶段交接"></a>
[从范式对照到阶段交接](design-specialized.md#从范式对照到阶段交接)

<a id="hypas-model-gradients"></a>
[hypas-model-gradients](design-specialized.md#hypas-model-gradients)

<a id="目标电路模型前向计算与梯度回传分层表达"></a>
[目标电路模型前向计算与梯度回传分层表达](design-specialized.md#目标电路模型前向计算与梯度回传分层表达)

<a id="41-执行改写共享原始对象并列两种变换"></a>
[41-执行改写共享原始对象并列两种变换](design-specialized.md#41-执行改写共享原始对象并列两种变换)

<a id="tally-thread-hierarchy"></a>
[tally-thread-hierarchy](design-specialized.md#tally-thread-hierarchy)

<a id="tally-kernel-transform"></a>
[tally-kernel-transform](design-specialized.md#tally-kernel-transform)

<a id="tally-scheduling-conditions"></a>
[tally-scheduling-conditions](design-specialized.md#tally-scheduling-conditions)

<a id="qpilot-movable-grid"></a>
[qpilot-movable-grid](design-specialized.md#qpilot-movable-grid)

<a id="42-可重构硬件保留实体编号分开位置与作用范围"></a>
[42-可重构硬件保留实体编号分开位置与作用范围](design-specialized.md#42-可重构硬件保留实体编号分开位置与作用范围)

<a id="chime-placement-pipeline"></a>
[chime-placement-pipeline](design-specialized.md#chime-placement-pipeline)

<a id="43-异构推理先画设备分工再展开部件与流水"></a>
[43-异构推理先画设备分工再展开部件与流水](design-specialized.md#43-异构推理先画设备分工再展开部件与流水)

<a id="sage-integration-boundaries"></a>
[sage-integration-boundaries](design-specialized.md#sage-integration-boundaries)

<a id="44-集成选择保持功能名称改变它所属的系统边界"></a>
[44-集成选择保持功能名称改变它所属的系统边界](design-specialized.md#44-集成选择保持功能名称改变它所属的系统边界)

<a id="sage-read-write-roles"></a>
[sage-read-write-roles](design-specialized.md#sage-read-write-roles)

<a id="读写分面反向传输不等于职责完全对称"></a>
[读写分面反向传输不等于职责完全对称](design-specialized.md#读写分面反向传输不等于职责完全对称)

<a id="sage-unit-paths"></a>
[sage-unit-paths](design-specialized.md#sage-unit-paths)

<a id="部署边界之内单元寄存器与处理路径分层"></a>
[部署边界之内单元寄存器与处理路径分层](design-specialized.md#部署边界之内单元寄存器与处理路径分层)

<a id="pccheck-version-placement"></a>
[pccheck-version-placement](design-specialized.md#pccheck-version-placement)

<a id="45-并发检查点版本归属与存放层级同时保留"></a>
[45-并发检查点版本归属与存放层级同时保留](design-specialized.md#45-并发检查点版本归属与存放层级同时保留)

<a id="pccheck-chunk-overlap"></a>
[pccheck-chunk-overlap](design-specialized.md#pccheck-chunk-overlap)

<a id="从整块时序到分块重叠保留同一对象的下标"></a>
[从整块时序到分块重叠保留同一对象的下标](design-specialized.md#从整块时序到分块重叠保留同一对象的下标)

<a id="radshield-protection-boundaries"></a>
[radshield-protection-boundaries](design-specialized.md#radshield-protection-boundaries)

<a id="46-软件容错保护动作与条件边界分开标注"></a>
[46-软件容错保护动作与条件边界分开标注](design-specialized.md#46-软件容错保护动作与条件边界分开标注)

<a id="step-stream-buffer-shapes"></a>
[step-stream-buffer-shapes](design-specialized.md#step-stream-buffer-shapes)

<a id="47-流式表示形状缓冲对象与参考输入分开画"></a>
[47-流式表示形状缓冲对象与参考输入分开画](design-specialized.md#47-流式表示形状缓冲对象与参考输入分开画)

<a id="step-three-shapes"></a>
[step-three-shapes](design-specialized.md#step-three-shapes)

<a id="分支与汇合给每种形状自己的标注行"></a>
[分支与汇合给每种形状自己的标注行](design-specialized.md#分支与汇合给每种形状自己的标注行)

<a id="mage-debug-evidence"></a>
[mage-debug-evidence](design-specialized.md#mage-debug-evidence)

<a id="48-rtl-调试用同名信号串起证据与修改位置"></a>
[48-rtl-调试用同名信号串起证据与修改位置](design-specialized.md#48-rtl-调试用同名信号串起证据与修改位置)

<a id="rights-trigger-location"></a>
[rights-trigger-location](design-specialized.md#rights-trigger-location)

<a id="49-断言定位触发点与错误点使用不同标记"></a>
[49-断言定位触发点与错误点使用不同标记](design-specialized.md#49-断言定位触发点与错误点使用不同标记)

<a id="compass-check-refine"></a>
[compass-check-refine](design-specialized.md#compass-check-refine)

<a id="50-验证流程检查对象属性与细化回路分开画"></a>
[50-验证流程检查对象属性与细化回路分开画](design-specialized.md#50-验证流程检查对象属性与细化回路分开画)

<a id="prism-queue-roles"></a>
[prism-queue-roles](design-specialized.md#prism-queue-roles)

<a id="51-防护队列存放角色选择与条件出口分别标注"></a>
[51-防护队列存放角色选择与条件出口分别标注](design-specialized.md#51-防护队列存放角色选择与条件出口分别标注)

<a id="dram-zoom-levels"></a>
[dram-zoom-levels](design-specialized.md#dram-zoom-levels)

<a id="52-dram-层级逐级放大时保留对象名与引线范围"></a>
[52-dram-层级逐级放大时保留对象名与引线范围](design-specialized.md#52-dram-层级逐级放大时保留对象名与引线范围)

<a id="zkflex-software-array-core"></a>
[zkflex-software-array-core](design-specialized.md#zkflex-software-array-core)

<a id="53-协同架构软件流程硬件阵列与局部构件分层"></a>
[53-协同架构软件流程硬件阵列与局部构件分层](design-specialized.md#53-协同架构软件流程硬件阵列与局部构件分层)

<a id="stackengine-pipeline-labels"></a>
[stackengine-pipeline-labels](design-specialized.md#stackengine-pipeline-labels)

<a id="54-处理器概览部件路径窗口与阶段标注分开读"></a>
[54-处理器概览部件路径窗口与阶段标注分开读](design-specialized.md#54-处理器概览部件路径窗口与阶段标注分开读)

<a id="thermal-data-model"></a>
[thermal-data-model](design-specialized.md#thermal-data-model)

<a id="pcm-handler-shell"></a>
[pcm-handler-shell](design-specialized.md#pcm-handler-shell)

<a id="laser-onn-training-loop"></a>
[laser-onn-training-loop](design-specialized.md#laser-onn-training-loop)

<a id="openrdma-flag-credit"></a>
[openrdma-flag-credit](design-specialized.md#openrdma-flag-credit)

<a id="openrdma-mprdma-lineage"></a>
[openrdma-mprdma-lineage](design-specialized.md#openrdma-mprdma-lineage)

<a id="hbf-eventlab-target-model"></a>
[hbf-eventlab-target-model](design-specialized.md#hbf-eventlab-target-model)

<a id="hbf-eventlab-address-lifetimes"></a>
[hbf-eventlab-address-lifetimes](design-specialized.md#hbf-eventlab-address-lifetimes)

<a id="hbf-eventlab-eligibility-policies"></a>
[hbf-eventlab-eligibility-policies](design-specialized.md#hbf-eventlab-eligibility-policies)

<a id="sdr-rdma-address-late-packet"></a>
[sdr-rdma-address-late-packet](design-specialized.md#sdr-rdma-address-late-packet)

<a id="itersim-single-gpu-boundary"></a>
[itersim-single-gpu-boundary](design-specialized.md#itersim-single-gpu-boundary)

<a id="uniference-logical-time"></a>
[uniference-logical-time](design-specialized.md#uniference-logical-time)

<a id="kis-s-control-loop"></a>
[kis-s-control-loop](design-specialized.md#kis-s-control-loop)

<a id="hbf-eventlab-interleave"></a>
[hbf-eventlab-interleave](design-specialized.md#hbf-eventlab-interleave)

<a id="sdr-rdma-completion-reliability"></a>
[sdr-rdma-completion-reliability](design-specialized.md#sdr-rdma-completion-reliability)

<a id="ras-cache-fill-boundary"></a>
[ras-cache-fill-boundary](design-specialized.md#ras-cache-fill-boundary)

<a id="hi-carbon-package-boundary"></a>
[hi-carbon-package-boundary](design-specialized.md#hi-carbon-package-boundary)

<a id="chiplet-gym-hardware-tool-boundary"></a>
[chiplet-gym-hardware-tool-boundary](design-specialized.md#chiplet-gym-hardware-tool-boundary)

<a id="case-duet"></a>
[case-duet](design-specialized-continued.md#case-duet)

<a id="case-tensorbridge"></a>
[case-tensorbridge](design-specialized-continued.md#case-tensorbridge)

<a id="case-decompresso"></a>
[case-decompresso](design-specialized-continued.md#case-decompresso)

<a id="case-page-parcels"></a>
[case-page-parcels](design-specialized-continued.md#case-page-parcels)

<a id="case-mocha"></a>
[case-mocha](design-specialized-continued.md#case-mocha)

<a id="case-bulkcommit"></a>
[case-bulkcommit](design-specialized-continued.md#case-bulkcommit)

<a id="case-unison"></a>
[case-unison](design-specialized-continued.md#case-unison)

<a id="case-lutram"></a>
[case-lutram](design-specialized-continued.md#case-lutram)

<a id="case-blackwell-study"></a>
[case-blackwell-study](design-specialized-continued.md#case-blackwell-study)

<a id="case-llm-codec"></a>
[case-llm-codec](design-specialized-continued.md#case-llm-codec)

<a id="case-amx-xmx"></a>
[case-amx-xmx](design-specialized-continued.md#case-amx-xmx)

<a id="case-grace-mn5"></a>
[case-grace-mn5](design-specialized-continued.md#case-grace-mn5)

<a id="case-pragmas-tensix"></a>
[case-pragmas-tensix](design-specialized-continued.md#case-pragmas-tensix)

<a id="case-epyc-power"></a>
[case-epyc-power](design-specialized-continued.md#case-epyc-power)

<a id="case-self-sampling-gvr"></a>
[case-self-sampling-gvr](design-specialized-continued.md#case-self-sampling-gvr)

<a id="case-fpga-tangent"></a>
[case-fpga-tangent](design-specialized-continued.md#case-fpga-tangent)

<a id="case-root-rtl"></a>
[case-root-rtl](design-specialized-continued.md#case-root-rtl)

<a id="case-sffs"></a>
[case-sffs](design-specialized-continued.md#case-sffs)

<a id="case-hiva-grpo"></a>
[case-hiva-grpo](design-specialized-continued.md#case-hiva-grpo)

<a id="case-subcubic-llm"></a>
[case-subcubic-llm](design-specialized-continued.md#case-subcubic-llm)

<a id="case-topk-vector"></a>
[case-topk-vector](design-specialized-continued.md#case-topk-vector)

<a id="case-scoreplace"></a>
[case-scoreplace](design-specialized-continued.md#case-scoreplace)

<a id="grains-background-mapping"></a>
[grains-background-mapping](design-data-paths.md#grains-background-mapping)

<a id="grains-three-lookup-paths"></a>
[grains-three-lookup-paths](design-data-paths.md#grains-three-lookup-paths)

<a id="grains-data-semantics"></a>
[grains-data-semantics](design-data-paths.md#grains-data-semantics)

<a id="sage-encoding-before-hardware"></a>
[sage-encoding-before-hardware](design-data-paths.md#sage-encoding-before-hardware)

<a id="asterinas-trust-vs-tool"></a>
[asterinas-trust-vs-tool](design-data-paths.md#asterinas-trust-vs-tool)

<a id="scale-sim-v3-target-mapping"></a>
[scale-sim-v3-target-mapping](design-data-paths.md#scale-sim-v3-target-mapping)

<a id="beyond-binary-virtual-capacity"></a>
[beyond-binary-virtual-capacity](design-data-paths.md#beyond-binary-virtual-capacity)

<a id="obnocs-topology-small-multiples"></a>
[obnocs-topology-small-multiples](design-data-paths.md#obnocs-topology-small-multiples)

<a id="scale-sim-tpu-workflow"></a>
[scale-sim-tpu-workflow](design-data-paths.md#scale-sim-tpu-workflow)

<a id="wcet-processor-timing-replay"></a>
[wcet-processor-timing-replay](design-data-paths.md#wcet-processor-timing-replay)

<a id="pydrofoil-compile-runtime"></a>
[pydrofoil-compile-runtime](design-data-paths.md#pydrofoil-compile-runtime)

<a id="ossim-live-modeled-time"></a>
[ossim-live-modeled-time](design-data-paths.md#ossim-live-modeled-time)

<a id="ossim-table2-e2e"></a>
[ossim-table2-e2e](design-data-paths.md#ossim-table2-e2e)

<a id="gpower-model-transfer"></a>
[gpower-model-transfer](design-data-paths.md#gpower-model-transfer)

<a id="step-hierarchical-tiling"></a>
[step-hierarchical-tiling](design-data-paths.md#step-hierarchical-tiling)

<a id="parallel-gpu-hardware-and-host"></a>
[parallel-gpu-hardware-and-host](design-data-paths.md#parallel-gpu-hardware-and-host)

<a id="hydra-llc-bypass"></a>
[hydra-llc-bypass](design-data-paths.md#hydra-llc-bypass)

<a id="serverlessllm-storage-and-migration"></a>
[serverlessllm-storage-and-migration](design-data-paths.md#serverlessllm-storage-and-migration)

<a id="occamy-offload-from-topology-to-phases"></a>
[occamy-offload-from-topology-to-phases](design-data-paths.md#occamy-offload-from-topology-to-phases)

<a id="terapool-shared-l1-and-hbm"></a>
[terapool-shared-l1-and-hbm](design-data-paths.md#terapool-shared-l1-and-hbm)

<a id="vr-pipe"></a>
[vr-pipe](design-data-paths.md#vr-pipe)

<a id="case-verti-channel-hbm"></a>
[case-verti-channel-hbm](design-data-paths.md#case-verti-channel-hbm)

<a id="case-dama"></a>
[case-dama](design-data-paths.md#case-dama)

<a id="acalsim-framework-vs-target"></a>
[acalsim-framework-vs-target](design-simulators.md#acalsim-framework-vs-target)

<a id="chipsim-target-vs-engine"></a>
[chipsim-target-vs-engine](design-simulators.md#chipsim-target-vs-engine)

<a id="memory-integration-observation"></a>
[memory-integration-observation](design-simulators.md#memory-integration-observation)

<a id="mqns-timing-and-framework"></a>
[mqns-timing-and-framework](design-simulators.md#mqns-timing-and-framework)

<a id="tokensim-v3-design"></a>
[tokensim-v3-design](design-simulators.md#tokensim-v3-design)

<a id="mass-ladder-mapping"></a>
[mass-ladder-mapping](design-simulators.md#mass-ladder-mapping)

<a id="gem5-cimd-flow"></a>
[gem5-cimd-flow](design-simulators.md#gem5-cimd-flow)

<a id="naviq-model-vs-target"></a>
[naviq-model-vs-target](design-simulators.md#naviq-model-vs-target)

<a id="foldsim-target-host"></a>
[foldsim-target-host](design-simulators.md#foldsim-target-host)

<a id="case-gpu-locality"></a>
[case-gpu-locality](design-simulators.md#case-gpu-locality)

<a id="case-dram-cache"></a>
[case-dram-cache](design-simulators.md#case-dram-cache)

<a id="case-fedsim"></a>
[case-fedsim](design-simulators.md#case-fedsim)

<a id="case-amisim"></a>
[case-amisim](design-simulators.md#case-amisim)

<a id="case-hyperrpcbench"></a>
[case-hyperrpcbench](design-simulators.md#case-hyperrpcbench)

<a id="case-archeval"></a>
[case-archeval](design-simulators.md#case-archeval)

<a id="case-wcet-hls"></a>
[case-wcet-hls](design-simulators.md#case-wcet-hls)

<a id="case-gpu-wcet"></a>
[case-gpu-wcet](design-simulators.md#case-gpu-wcet)
