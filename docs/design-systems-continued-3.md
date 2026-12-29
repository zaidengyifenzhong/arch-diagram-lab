# 系统边界、协议与资源表示（第四册）

[设计精选总览](design-figures.md) · [协议与状态缩略图](design-browse-runtime.md#browse-state-cards) · [第三册](design-systems-continued-2.md)

分析模型中的图结构、时序约束与硬件物理结构是不同的对象。

<a id="case-cacheflow"></a>
## 217. CacheFlow：把缓存抢占可能性变成最大流约束

这篇不是仿真器或新缓存结构论文。F1 建立任务、job 及缓存块之间的分析关系；F2/F3 分开画周期确定性与sporadic释放模型下哪些抢占机会真实、可能或被排除；F4/F5 把频次与任务级上界回填为图的瓶颈。[F6–F10 实验轨](../experimental/credits-ecrts-2026-cacheflow.md) 再检验这种形式化表述是否带来较好的可调度性判断与可接受的分析耗时。

### F1：最大流约束网络而非物理缓存互连

[![Source、Culprits、ECBs、UCBs、Victims、Sink 六层节点与有向边](../gallery/assets/ecrts-2026-cacheflow-F1-c16727af18aa4192.png)](../gallery/papers/ecrts-2026-cacheflow.md#f1)

*样本外原图 · CacheFlow · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2026-cacheflow.md#f1) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=4)*

**先看图：** 流过网络的究竟是缓存数据、访问次数，还是延迟上界？为什么首尾边是无穷容量？

<details><summary>核对答案与画法</summary>

§3/F1：流量代表CRPD（时间），边表示可造成额外缓存重载的机会与上界。C/V分别代表抢占者与受害job；E/U代表各job的evicting/useful cache blocks。E2每次驱逐至多造成一次重载，容量BRT；E3仅包含满足任务优先级和缓存块匹配的关系，E4由块的utility×BRT限制可重载总量。首尾∞只是不另加源/汇端容量限制，并非物理无限带宽。最大流是分析区间上的安全CRPD上界，而不是测得的执行时延。

**选图建议：** 把分析图的节点、边、容量、单位写清楚；对容易被误认成硬件的图，注明这是约束网络而不是数据流或真实物理拓扑。

</details>

### F2：确定周期释放下可排除的抢占机会

[![三条任务时间轴，workload、CRPD penalty、实际、潜在及红色剪枝抢占](../gallery/assets/ecrts-2026-cacheflow-F2-6292a8d5156aac92.png)](../gallery/papers/ecrts-2026-cacheflow.md#f2)

*样本外原图 · CacheFlow · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2026-cacheflow.md#f2) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=7)*

**先看图：** 红叉表示重载失败吗？同一时刻释放的高优先级job为什么可以删除相应边？

<details><summary>核对答案与画法</summary>

§4.1/F2、Lemma 12：在Assumption 11（每个job于周期整数倍释放）下，高优先级job的释放必须严格位于受害job释放与绝对截止之间，才能成为抢占候选。同刻释放时高优先级先执行，低优先级尚未开始，红叉排除的是不可能的抢占机会，不是测得的失败或丢包。必要条件不等于一定抢占。原图最后两行均标τ2，按三条时间轴读，不擅自修正原标注；F2是构造示意，不是实际任务trace。

**选图建议：** 在时序图用不同线型区分实际、可能和可排除事件，说明严格不等式与释放模型，不按图中的示例数值外推其他系统。

</details>

### F3：Sporadic任务的保守抢占关系

[![三任务时间轴和实际、潜在及蓝色虚线保守抢占](../gallery/assets/ecrts-2026-cacheflow-F3-032126d675a89aab.png)](../gallery/papers/ecrts-2026-cacheflow.md#f3)

*样本外原图 · CacheFlow · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2026-cacheflow.md#f3) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=9)*

**先看图：** F2与F3是同一工作负载前后测量吗？为什么F3存在更多可能关系？

<details><summary>核对答案与画法</summary>

§4.2/F3：sporadic模型只知道最小释放间隔，不知道完整释放时刻。基础E3须保守涵盖可能发生的高优先级job对低优先级job的抢占；不能直接沿用F2严格周期释放时的剪枝。F3用蓝虚线示意保守关系，而非观测到的额外CRPD。两图任务示例的C值不同，最后两行也仍均标τ2；不能从示例几何长度比较实验效果。

**选图建议：** 两种模型用相同的语义图例而非仅颜色，保留参数与前提差异。实际事件和保守分析边最好用线型区分。

</details>

### F4：按任务频率限制同一受害job的块重载

[![三个culprit job及ECB汇入F频率节点，再连受害UCB及victim job](../gallery/assets/ecrts-2026-cacheflow-F4-537f73fa287be4e6.png)](../gallery/papers/ecrts-2026-cacheflow.md#f4)

*样本外原图 · CacheFlow · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2026-cacheflow.md#f4) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=9)*

**先看图：** F节点代表一个新的硬件Buffer吗？ceil(Rx/pj)×BRT在图中限制哪一组流？

<details><summary>核对答案与画法</summary>

§4.2/F4、Eq.8–9：为抢占任务τj、受害job Jx,y、共同块b建立频率顶点Fj,x,y,b。不同culprit jobs的ECB流先进入F，然后合流边以ceil(Rx/pj)×BRT限额；Rx是受害任务响应时间上界，pj是抢占任务周期/最小释放间隔，BRT是单块重载时间。限制共享流量不是每一入边分别拥有同一预算。F是分析顶点，无物理buffer、吞吐或传输时钟含义。

**选图建议：** 遇到跨多实例共享的上界，画出汇合点及唯一有容量的边。明确容量的分子、分母和单位，避免读者将共享预算误作重复预算。

</details>

### F5：任务级聚合抢占与受害上界

[![双面板：S至aggregate culprit及多个jobs；多个victim jobs至aggregate victim与T](../gallery/assets/ecrts-2026-cacheflow-F5-b5172355462b7f68.png)](../gallery/papers/ecrts-2026-cacheflow.md#f5)

*样本外原图 · CacheFlow · 物理 p11 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2026-cacheflow.md#f5) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=11)*

**先看图：** F5两侧是两种互斥方法吗？∞边怎样与γecb(t)、γucb(t)配合？

<details><summary>核对答案与画法</summary>

§4.3/F5、Eq.10–13：左侧聚合顶点ACj使任务τj所有culprit jobs共同受ECB-Union-Multiset推出的γecb_j(t)源侧容量限制；右侧AVx使同一受害任务的多个jobs共同受UCB-Union-Multiset的γucb_x(t)汇侧容量限制。∞表示各分支不另设独立任务级上界，两种聚合可同时加在基础网络上。Theorem 15讨论在该分析模型内的支配关系，不是实际延迟降低量。

**选图建议：** 用对称局部视图解释源侧共享预算与汇侧共享预算，并指出它们可同时存在；理论上界更紧不能当作实际硬件加速。

</details>

<a id="case-accio"></a>
## 218. Accio：同一硬件底图上的I/O快慢路径与原型实验边界

F2用用户态、内核态、CPU、NIC四层泳道表达快路径和接收阻塞；F3重用同一组件位置表达发送缓冲区满时的慢路径；F4转向真实原型与对照服务器的连接关系。机制图与实验配置图角色不同，不能互相代替。

### F2：跨用户态、内核、CPU和NIC的快路径与阻塞接收

[![左侧两个主机四层泳道及通信链路，右侧阻塞接收方与中断、调度器](../gallery/assets/nines-2026-accio-F2-094d7f51485f975e.png)](../gallery/papers/nines-2026-accio.md#f2)

*样本外原图 · Accio · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/nines-2026-accio.md#f2) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf#page=7)*

**先看图：** 为什么左图Kernel Space显示Skipped，右图却出现调度器？编号和箭头能否直接用来估计微秒延迟？

<details><summary>核对答案与画法</summary>

§3/F2：左侧是连接已建立、OS已初始化缓冲区及硬件状态后的发送与接收快路径：应用检查I/O Connection Table中的就绪状态，NIC协议卸载和DMA推动数据流。右侧接收线程阻塞时，硬件ready queue提示OS，经中断唤醒，OS恢复上下文，线程再读取数据。不是始终绕过内核；控制面建立连接仍需OS参与。编号表达操作顺序而非时钟周期，虚线分隔角色而非导线；本图不呈现具体延迟。

**选图建议：** 跨层路径对比使用相同的硬件组件、纵向分层和操作编号；在图中区分控制状态、DMA数据传输与唤醒信号，不能把不同类型箭头都读成网络流量。

</details>

### F3：TX缓冲区满时的I/O慢路径

[![同样的四层泳道，旧包发送完成、硬件中断、唤醒、新包DMA与发送](../gallery/assets/nines-2026-accio-F3-39de3006466458fc.png)](../gallery/papers/nines-2026-accio.md#f3)

*样本外原图 · Accio · 物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/nines-2026-accio.md#f3) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf#page=8)*

**先看图：** F2(b)和F3有什么相同和不同？TX Old和TX New是一次包传输的两个阶段吗？

<details><summary>核对答案与画法</summary>

§3/F3：应用欲发新数据而TX缓冲区满时先阻塞，NIC完成旧包发送后，专用中断与调度恢复线程，接着发送新包。它与F2(b)同样保留硬件状态表与ready queue，但触发条件由接收数据可用换成发送缓冲区可用；TX Old和TX New是不同操作的包，不是同一包必经的串行传输阶段。

**选图建议：** 重用系统抽象图绘制相邻慢路径，只改变触发事件和动作；标清跨包资源回收与新请求数据传输，避免为每个路径改用完全不同图例。

</details>

### F4：FPGA原型与对照服务器实验连接

[![50MHz FPGA、2.6GHz Server 1、Server 2及QSFP连接](../gallery/assets/nines-2026-accio-F4-e99647abdd3e428c.png)](../gallery/papers/nines-2026-accio.md#f4)

*样本外原图 · Accio · 物理 p14 · CC BY 4.0 · [署名与裁切](../gallery/papers/nines-2026-accio.md#f4) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf#page=14)*

**先看图：** 为何三台设备不是在一张目标架构图里？是否所有三台都参与每次测量？50MHz到2.6GHz能直接换算全部网络延迟吗？

<details><summary>核对答案与画法</summary>

§8.1/F4：FPGA原型经QSFP连接Server1，Server2也经QSFP连接Server1，后者运行UDP echo；客户端在FPGA或Server2上测量包处理时间，echo端处理归入网络而排除。原型50MHz，服务器2.6GHz是不同设备的频率，§8.1–8.2以软件RTT减去NIC硬件RTT，使用服务器实际平均约2GHz而非图中标称2.6GHz，将FPGA内部处理时间除以40作为估计；另以CoreMark比值200作比较，不是全网络RTT缩放或实测服务器Accio。该图是实验配置，不代表F2机制中硬件模块的物理内部构造。

**选图建议：** 原型评估应画清被测端和对照端、共有对端、连接类型、关键频率；报告测量范围与换算假设，避免把实验拓扑当成目标系统抽象。

</details>

<a id="case-dysm"></a>
## 219. DySM：GPU硬件抽象、CUDA streams与联合闭环资源控制

F2左侧把一个TPC放大为两个SM及warp scheduler/CUDA cores；右侧任务、streams、channels为软件与硬件接口；蓝箭头是控制信息反馈，而不是GPU数据流。F1先提供资源分配—执行时间关系的测量，F3–F6再比较控制动态、重叠争用、设定点、执行更新代价。

### F2：TPC/SM硬件层级与多任务MIMO反馈控制

[![左侧TPC包含两个SM、各SM warp scheduler和CUDA cores；右侧任务、stream、channels；中部monitor/controller/actuator蓝色闭环](../gallery/assets/ecrts-2026-dysm-F2-835a34a1eec04659.png)](../gallery/papers/ecrts-2026-dysm.md#f2)

*样本外原图 · DySM · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2026-dysm.md#f2) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.16/LIPIcs.ECRTS.2026.16.pdf#page=7)*

**先看图：** 左侧放大的是TPC还是整个GPU？蓝色箭头运送计算数据吗？TPC mask更新是否能抢占当前运行中的kernel？

<details><summary>核对答案与画法</summary>

§2.2、§3.1–3.2/F2：作者图中称TPC为Thread Processing Cluster，左侧用TPC0放大两个SM，每个SM有warp scheduler、CUDA cores；下面彩色点表达抽象分配，不是实际CUDA core数量或固定物理位置。每任务映射独立CUDA stream，经过有限compute channels及硬件scheduler。蓝色箭头把每个控制周期内完成的jobs平均响应时间除以任务周期，得到相对响应时间RRT，再输入联合MIMO控制器；actuator输出下一周期TPC配置，以mask量化分配。当前kernel在固定mask上非抢占运行至完成，重配置只影响后续释放/launch，不迁移运行中kernel状态。此控制图不直接提供硬件精确拓扑、实测延迟或每个job硬实时保证；本文假设周期任务、相对deadline等于period、无持续过载、任务无数据依赖。

**选图建议：** 同图中用局部放大交代GPU资源粒度，用分色箭头显式区分控制反馈与任务提交；注明控制周期、mask何时生效及共享约束。若要证明控制稳定或截止期表现，再使用实验时间序列而非机制示意。

</details>

<a id="case-procsim-profile"></a>
## 220. ProcSimProfile：从整个ROI计数到时间分箱与代码区域诊断

仿真器增加的既不是一个新的CPU微架构，也不是采样点的硬件布局。F1先定义观测的时间分辨率；F2/F3把指令统计和源代码区域对齐，再改变SIMD延迟；F4/F5比较不同分块大小之下ROB提交与内存控制器请求的时间序列，F6观察另一应用的提交、squash和代码区域。

### F1：ROI总体计数与时间分箱示意

[![上方ROI 0至T全段事件聚合，下方同样事件点按等宽B0至B3分箱](../gallery/assets/frontiers-2025-procsim-F1-0c3a15a7deb6a481.png)](../gallery/papers/frontiers-2025-procsim.md#f1)

*样本外原图 · ProcSimProfile · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/frontiers-2025-procsim.md#f1) · [原文](https://www.frontiersin.org/journals/high-performance-computing/articles/10.3389/fhpcp.2025.1669101/pdf#page=3)*

**先看图：** 两幅图的点相同，为什么下图可能发现上图遗漏的执行阶段？它是否代表CPU事件实际只发生了十次？

<details><summary>核对答案与画法</summary>

§3–3.3/F1：a和b共享同一个ROI和示意事件序列，原有方法跨整段执行聚合；新增方法以固定宽度TB的半开区间[iTB,(i+1)TB)累积事件，i=floor(t/TB)，并在运行中按需增加bins。点及间距是示意，不提供真实事件次数、频率或周期数；四个箱并不限制实现只能有四个窗口。本文具体实验TB=5000 cycles，median filter宽度mw依图而异；标签根据每个窗口高频指令与代码符号匹配、过滤和合并，不能把下图当实际trace或硬件性能计数器布局。其计数扩展覆盖gem5 O3CPU、Classic/Ruby cache及Simple/DRAM controller，评估限64位Arm。

**选图建议：** 同一ROI、同一事件序列的两幅图，仅改变聚合边界，使新增统计保留时间分辨率一目了然；用真实时间序列验证，再明确分箱、平滑及代码标签如何得到。

</details>

<a id="case-dcsim"></a>
## 221. dcSim：交换机队列、全网路径、理想时序与多跳反例

F1从交换机出口的4种队列和仲裁器开始，F2换到三层拓扑展示路径探测及延迟发送；附录F14用同一时间轴说明单输出端的理想周期。[F3原文物理p8](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf#page=8)构造多跳反例：失败的Sim不再产生Data，时间顺序可再次冲突，所以成功探测不构成全网无丢包保证。

### F1：交换机出口与主机的独立队列及优先仲裁

[![四队列SIM、SIM-ACK、DATA-ACK、DATA，SIM经过token bucket后与其余队列合入一个优先仲裁器及速率C出口](../gallery/assets/nines-2026-dcsim-F1-d1c77bc097197fc9.png)](../gallery/papers/nines-2026-dcsim.md#f1)

*样本外原图 · dcSim · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/nines-2026-dcsim.md#f1) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf#page=4)*

**先看图：** 四条队列都经过token bucket吗？图中蓝格和黄格是否表示相同数量的字节？

<details><summary>核对答案与画法</summary>

§2.3/F1：每交换机输出端和主机侧设四个严格优先、非抢占队列（0最高），仅SIM队列经token bucket限速。蓝色探测/ACK短包长度ℓ（例64 B），DATA长度L（例9 KB），每短包队列容量B个包，如12；DATA获余下缓冲区。颜色大小是类型/尺寸示意，不是比例尺，不推出实际占用。C是网络统一假设线速，Eq.1理想忽略ACK下rSim=C/(L/ℓ+1)，Eq.2对近对称通信加ACK开销；速率限制意在避免高优先探测挤占数据。

**选图建议：** 局部硬件图明确队列类别、深度单位、仲裁优先级和共享出口；限定哪些路径经过限速，不能把理想仲裁变成实测带宽。

</details>

### F2：同一三层拓扑上的探测、确认及数据路径

[![S、D和三层网络，红SIM1因队列满丢弃，绿SIM2成功，蓝SIM-ACK2沿任意返回路，随后首个Data沿绿路径](../gallery/assets/nines-2026-dcsim-F2-5d42e9fd9997aaf0.png)](../gallery/papers/nines-2026-dcsim.md#f2)

*样本外原图 · dcSim · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/nines-2026-dcsim.md#f2) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf#page=6)*

**先看图：** SIM-ACK2是否表示第二个Data必须先发？返回蓝路径和后续Data路径相同吗？

<details><summary>核对答案与画法</summary>

§2.4/F2：源端有两个ready Data时发送两个探测，源端随机端口改变ECMP路径；红Sim1遇满队列丢弃，绿Sim2成功，D的返回ACK可能经蓝色任意路径。源按成功ACK把Sim2与队首第一个Data绑定，复用其源端口/路径，由tSim+RTTmax定时调度发送，不按探测编号绑定同编号Data。示例编号表达逻辑顺序，箭头不是同时传输或实际测量时间，拓扑只是示意；F3的反例说明成功探测并不保证同路径Data一定成功。

**选图建议：** 在同一拓扑上分色标记尝试、成功路径、反馈路径，编号表示依赖而不是周期；明确路径复用与队首绑定的独立关系。

</details>

### F14：附录单端口token bucket的理想服务时序

[![without DATA与with DATA的两条时间轴，蓝短包、延迟RTTmax、L/C空档与黄色DATA](../gallery/assets/nines-2026-dcsim-F14-c8141bd2ba6cbbaf.png)](../gallery/papers/nines-2026-dcsim.md#f14)

*样本外原图 · dcSim · 物理 p21 · CC BY 4.0 · [署名与裁切](../gallery/papers/nines-2026-dcsim.md#f14) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf#page=21)*

**先看图：** 黄色块是无DATA时间轴的原始空闲区填充吗？这张图能证明多跳网络从不丢包吗？

<details><summary>核对答案与画法</summary>

附录A Theorem1/F14：假定单输出队列，忽略ACK、流无限且队列在首包后持续非空，token bucket初始有多个token，允许短包初始突发；稳态探测间隔(ℓ+L)/C，无Data时留下L/C空档；Data经RTTmax后到达，非抢占服务并与探测逐渐交替，从而在该理想假设下总速率趋近C。实际多跳情况的F3必须另外阅读，成功探测不能推出Data零丢包，也不能把图中横轴距离或蓝/黄矩形长度直接测量。

**选图建议：** 理想调度性质适合并排两条共享时间轴，标记关键间隔、初始突发及稳态；证明范围写在图旁，反例与真实实验单独展示。

</details>

<a id="case-cc4cs"></a>
## 222. CC4CS：从基本块内的关键路径到跨HW/SW的统一度量

先辨认F1哪一层是程序控制流、哪一层是基本块内部数据依赖，再用F2明确性能模型训练所依赖的分子和分母分别从何而来。它没有展示主机中运行仿真器的线程/进程结构，也没有给出实际处理器的硬件布局。F3拟合各目标的CC4CS分布，Table 3用测试集验证预测；离线刻画和在线估算的成本需要分开。

### F1：控制数据流与基本块内部功能单元依赖图

[![左侧B0–B4控制流、分支及循环，右侧B2放大为乘加减功能单元依赖及虚线层级，γ2延迟标注](../gallery/assets/parma-ditam-2025-cc4cs-F1-22dc2d5c628ae433.png)](../gallery/papers/parma-ditam-2025-cc4cs.md#f1)

*样本外原图 · CC4CS · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2025-cc4cs.md#f1) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.3/OASIcs.PARMA-DITAM.2025.3.pdf#page=5)*

**先看图：** 左侧B1与B3回环和右侧三个层级是否都代表时钟周期？右侧整幅图是否是芯片物理连线？

<details><summary>核对答案与画法</summary>

§3.2/F1：左为C函数的基本块控制流，B1→B3→B1可表示循环，B2放大为功能单元数据流。右侧乘法、减法、加法依赖在汇合运算前形成最长依赖路径；γ2标注B2总延迟。正文模型从未调度DFG分析FU并忽略寄存器和MUX延迟；Eq.2以是否属最长路径的指示量加权FU延迟。时钟周期公式以无多周期、流水或链式为假设，图中虚线层级不直接对应实际周期，方框非核心或芯片物理布置。

**选图建议：** 用左侧基本块概览和局部放大图连接不同抽象层次；对边与延迟标注说明语义和假设，勿把DAG层级当作实际调度周期。

</details>

### F2：统一度量的双数据采集路径图

[![CC4CS分式，时钟周期经目标编译/综合和HDL simulator或ISS获取，C语句执行数通过程序profiling获取](../gallery/assets/parma-ditam-2025-cc4cs-F2-58ffaf44a76188d4.png)](../gallery/papers/parma-ditam-2025-cc4cs.md#f2)

*样本外原图 · CC4CS · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2025-cc4cs.md#f2) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.3/OASIcs.PARMA-DITAM.2025.3.pdf#page=7)*

**先看图：** 分子和分母由同一模拟器一次运行取得吗？箭头方向代表实际执行顺序吗？

<details><summary>核对答案与画法</summary>

§3.3/F2：对同一C函数、同一随机输入，将执行C语句数Nst（如用Gcov）作为目标处理器无关的分母；目标处理器编译/综合后经HW HDL仿真或SW ISS取得时钟周期数作为分子。CC4CS是cycles per executed C statement，不是IPC或秒；乘目标时钟周期τ及语句数才得时间（Eq.9）。箭头从指标项指向采集方法，非严格流水顺序，正文两项并行收集。实验-O0；之后LASSO训练和F3分布不在该图内。

**选图建议：** 指标采集框图优先展示分式、数据生产者和工具；对比不同目标时声明相同输入、统计对象及单位。

</details>

<a id="case-openvadl-qemu"></a>
## 223. OpenVADL：由ISA描述生成QEMU前端，区分生成、翻译、执行

F1先区分同一处理器描述生成的不同工具；F2表示一个客体指令的语义依赖，F3展示已生成QEMU如何在运行中动态翻译客体指令，F4才是前端生成流程，F5进一步展示TCG lowering的IR形态。F2的MULH与F5的ADDI不是同一条指令的前后图。F6–F8测功能性模拟器宿主速度而非目标处理器周期。

### F1：共享处理器描述与多类生成产物总览

[![VADL Specification经Frontend到VIAM，分支生成汇编链接器、编译器、QEMU、Architecture Synthesis及硬件和近似周期模拟器](../gallery/assets/samos-2025-openvadl-qemu-F1-011e9770d63ac179.png)](../gallery/papers/samos-2025-openvadl-qemu.md#f1)

*样本外原图 · OpenVADL-QEMU · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/samos-2025-openvadl-qemu.md#f1) · [原文](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=4)*

**先看图：** QEMU框与近似周期模拟器框为何分开？黄色是否是一组硬件执行单元？

<details><summary>核对答案与画法</summary>

§3/F1：前端把统一VADL规格转为VIAM。黄色是工具链生成的产物，不是硬件模块；Architecture Synthesis映射指令行为到微架构构件，生成hardware及cycle-approximate simulator、面向microarchitecture的编译器信息；QEMU Simulator直接由VIAM生成独立功能ISS路径。本文聚焦QEMU frontend，不能因为同一IR连接近似周期模拟器就宣称本工作QEMU模型具有周期准确性。

**选图建议：** 总览图保留从共用输入到不同产物的分支，区分工具软件、硬件产物与时序模型，不把生成关系画成运行时依赖。

</details>

### F2：指令语义的控制流与数据依赖双语义图

[![RISC-V MULH的两个字段、两次寄存器读取、128位乘法、高64位切片及目标寄存器写；红色start→instr end，黑色依赖](../gallery/assets/samos-2025-openvadl-qemu-F2-dcca176f420cdcc9.png)](../gallery/papers/samos-2025-openvadl-qemu.md#f2)

*样本外原图 · OpenVADL-QEMU · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/samos-2025-openvadl-qemu.md#f2) · [原文](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=4)*

**先看图：** 从start直接到instr end的红箭头是否说明MULH不需要乘法？黑色箭头含义与红色相同吗？

<details><summary>核对答案与画法</summary>

§3.1/F2：VIAM把控制流CFG与依赖图合为多重图；红色是显式CFG边，黑色为表达式及副作用依赖。MULH的两个源寄存器产生128位有符号乘积并取高64位后写目标寄存器；写是结束节点的依赖而非单独控制步骤，VADL语义定义同条指令的所有读在写之前。红边最简不等于操作无需发生，也不标出CPU乘法器时钟延迟。

**选图建议：** 同一图内双重边语义应由颜色和图注明确区分，并保留位宽与语义边界；不把数据依赖拓扑解释为流水线时间。

</details>

### F3：动态翻译的客体指令、中间表示与宿主指令

[![RISC-V ld→TCG add与q_ld→x86_64 leaq与movq三列示例](../gallery/assets/samos-2025-openvadl-qemu-F3-545b747d1b8b2383.png)](../gallery/papers/samos-2025-openvadl-qemu.md#f3)

*样本外原图 · OpenVADL-QEMU · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/samos-2025-openvadl-qemu.md#f3) · [原文](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=5)*

**先看图：** 图中x86_64指令是客体硬件真实执行的微操作吗？哪一步在每个Translation Block的翻译阶段发生？

<details><summary>核对答案与画法</summary>

§4/F3：客体RISC-V指令由guest frontend翻为QEMU通用TCG IR，再经host backend编译为宿主x86_64 native指令。TB翻译后可缓存和直接执行，命中时可复用；例子说明语义映射，不是实际x86物理微操作、客体周期计数或所有访存路径模型。作者举的是简化指令序列。

**选图建议：** 用三列等宽表示串起客体、IR与宿主，并写清这是翻译而非目标硬件数据流；同一例子贯穿列以减少概念跳跃。

</details>

### F4：QEMU生成器的解码与lowering双路径

[![VIAM经Decoder Generation得到VDT，经TCG Transformation得到Lowered VIAM，两路供C-Code Generation；Guest Program在QEMU System执行](../gallery/assets/samos-2025-openvadl-qemu-F4-001762dd56bd2a3f.png)](../gallery/papers/samos-2025-openvadl-qemu.md#f4)

*样本外原图 · OpenVADL-QEMU · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/samos-2025-openvadl-qemu.md#f4) · [原文](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=6)*

**先看图：** 下方Guest Program是否被OpenVADL编译器转换成Lowered VIAM？哪部分只在生成期完成？

<details><summary>核对答案与画法</summary>

§5–5.1/F4：由处理器描述产生VIAM，生成解码树VDT和降低后行为图，两路供生成C代码，生成的guest frontend成为QEMU System一部分。下方客体程序是在已生成的QEMU上执行的另一阶段，不是生成器IR输入。正文区分generation time（OpenVADL产出前端）、translation time（QEMU产TCG）、runtime（宿主执行原生代码）。目前machine模型生成RAM并省略外围设备，不能视为完整任意平台的SoC模型。

**选图建议：** 生成流程图与运行入口用不同箭头标签与边界，显示双支路何时汇合，区分被生成代码和被模拟程序。

</details>

### F5：LOWERED VIAM操作顺序与TCG变量依赖

[![RISC-V ADDI的字段与regfile/constant/tmp变量依赖，红色start→tcg_add→tcg_mov→instr end](../gallery/assets/samos-2025-openvadl-qemu-F5-17cd4afedf3b2cd2.png)](../gallery/papers/samos-2025-openvadl-qemu.md#f5)

*样本外原图 · OpenVADL-QEMU · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/samos-2025-openvadl-qemu.md#f5) · [原文](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=9)*

**先看图：** 这幅图和F2是同一条指令lowering前后的变化吗？红色顺序表示两个真实目标周期吗？

<details><summary>核对答案与画法</summary>

§5.1/F5：这里客体是ADDI，而F2是MULH，不能按节点数量直接比较前后优化。lowering后计划中的依赖节点转换成TCG操作的控制节点（一个前驱和一个后继），TCG变量以依赖节点表示。中间值tmp以SSA形式生成，红箭头是TCG操作顺序，不是硬件周期或真实host机器码条数。后端可能消去额外move，需用宿主实测验证速度。

**选图建议：** 前后IR图最好用同一指令；若案例不同就明确标明，显示数据依赖及操作顺序的变化，不推断硬件时间。

</details>

<a id="case-parendi-bsp"></a>
## 224. Parendi：RTL依赖划分、宿主并行的周期屏障与弱扩展解释

F3把目标RTL的计算依赖映射到宿主进程的计算与通信阶段，F12解释为何宿主执行的长尾任务可能在弱扩展下隐藏新增设计工作量。两图需与实证F4–F11、F13–F17分开阅读。先读[原文F2（p2）](https://arxiv.org/pdf/2403.04714v2#page=2)定位实际IPU宿主，不能把IPU tile误认成目标 RTL core；F2图像来源未核验，不重复发布。

### F3：目标RTL依赖图的划分与宿主BSP执行示意

[![read与write寄存器间的灰白组合逻辑节点、三fiber与两个进程的分组；宿主两线程交替计算和通信及RTL cycle](../gallery/assets/asplos-2025-parendi-F3-8ef737bfc6ed64e9.png)](../gallery/papers/asplos-2025-parendi.md#f3)

*样本外原图 · Parendi · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/asplos-2025-parendi.md#f3) · [原文](https://arxiv.org/pdf/2403.04714v2#page=3)*

**先看图：** 右侧两个thread是不是目标SoC的两个核心？一个RTL cycle需要多少个宿主机器周期？

<details><summary>核对答案与画法</summary>

§3.2/F3：左图将每个时钟寄存器分开为周期开始current读与结束next写，中间圆节点为无状态组合逻辑。一个fiber仅产生一个寄存器的next；三个fiber f1/f2/f3分入p1={f1}和p2={f2,f3}，跨进程共享中间运算a3复制，避免在计算时跨进程传输部分结果。右图两个宿主线程先计算、经屏障再传送next值更新current、再屏障完成一个目标RTL cycle。两次屏障是该BSP模型边界，横轴是概念时序，不等于宿主机器周期数或固定耗时。F4–F6另测开销。

**选图建议：** 双视图并列逻辑依赖与宿主调度，明确寄存器边界、重复工作、线程身份及两个同步点；时间跨度仅在有刻度与实证时当作测量值。

</details>

### F12：长尾fiber与设计规模增长的弱扩展示意

[![N/2N/3N-core目标SoC对应不同彩色fiber计算负载，横轴宿主tile，纵轴t_comp](../gallery/assets/asplos-2025-parendi-F12-eac43a209c25e8de.png)](../gallery/papers/asplos-2025-parendi.md#f12)

*样本外原图 · Parendi · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/asplos-2025-parendi.md#f12) · [原文](https://arxiv.org/pdf/2403.04714v2#page=9)*

**先看图：** 三张图增加的是目标core数量还是宿主tile资源？更多颜色是否等于测得三种任务的执行时间？

<details><summary>核对答案与画法</summary>

§6.3/F12：N、2N、3N表示被模拟SoC核数/设计大小；横轴Tile是IPU宿主资源，纵轴t_comp是计算阶段时间的概念示意。假定扩大设计使fiber数量增加，少部分长fiber决定每轮计算的最慢任务，其他较短fiber可以填入原来未充分利用的宿主处理资源，故弱扩展在一段区间内可保持模拟速率；当逐渐饱和时，增大设计使模拟速率下降。图形颜色与堆叠表示工作分配概念而非实测时间、并不保证任意更大规模恒定速率；F11才是实证。不要把目标核心数与宿主tile数相除当作本图给出的效率。

**选图建议：** 解释弱扩展用同一宿主资源轴并改变目标设计规模，示意图与测量图分开；结合F11实测kHz与跨系统速度比，避免把示意高度当数据。

</details>

<a id="case-retention-axi"></a>
## 225. Retention-AXI：从系统接口到控制状态、缓存行与位级数据映射

F3示意处理器AXI与NVM设备之间的转换边界；F5细化状态机；F7把指令携带的fast-store状态扩展到缓存行回写路径；F8展示按位重要性转换的数据布局。先看[原文F1物理p2](https://arxiv.org/pdf/2608.06725v1#page=2)系统原型范围；设备图标来源未单独核验，不重复发布。

### F3：AXI到NVM控制器的模块职责与边界

[![nvRAM IP包围AXI converter和memory driver，五个AXI通道及FSM/Next State](../gallery/assets/arxiv-2026-retention-axi-F3-75e110e6542aefd3.png)](../gallery/papers/arxiv-2026-retention-axi.md#f3)

*样本外原图 · Retention-AXI · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-retention-axi.md#f3) · [原文](https://arxiv.org/pdf/2608.06725v1#page=5)*

**先看图：** 左侧Read Address/Write Address这些是不同存储芯片吗？右侧Memory Driver与FSM有什么区别？

<details><summary>核对答案与画法</summary>

§4.1/F3：AXI converter承接处理器侧地址、数据、响应等通道，FSM控制协议/设备时序，Memory Driver与原型PCB上的NVM芯片交互。灰色外框标nvRAM IP，而不是整块SoC或所有存储介质。箭头显示接口与控制关系，不表示测量延迟，也没有画出所有信号位宽。正文说明AXI数据32bit、此NVM接口16bit，两半字分步处理，F5展示状态路径。

**选图建议：** 先画控制器的两侧接口与内部职责，再单独画状态机说明协议转换；模块框大小不能解释面积、箭头不能解释吞吐。

</details>

### F5：AXI控制状态机的上下半字与burst路径

[![idle、write low/up/wait/burst、read low/up/wait/burst与有向状态连接](../gallery/assets/arxiv-2026-retention-axi-F5-527e1e4333da3477.png)](../gallery/papers/arxiv-2026-retention-axi.md#f5)

*样本外原图 · Retention-AXI · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-retention-axi.md#f5) · [原文](https://arxiv.org/pdf/2608.06725v1#page=6)*

**先看图：** 图中绿色/黑色箭头是否提供了精确状态转移时序？每个32bit访问必定经过所有状态吗？

<details><summary>核对答案与画法</summary>

§4.1/F5：32bit AXI字拆到16bit设备接口，low/up处理低高半字，读写有独立分支，wait/burst分别反映等待与连续传输路径。正文指出可跳过不需要的半字处理，并支持burst；图仅画状态连接而非所有转移的精确守卫，颜色语义未在图注明示。100MHz时钟使一个FSM时钟周期10ns，但访问总耗时依赖路径和等待，不等于数方框。

**选图建议：** 用状态机呈现互斥状态和路径；标出协议位宽转换及条件分支，实际周期数应由时序图或测量验证。

</details>

### F7：fast-store缓存行标志驱动地址路由

[![四段Fast/Slow、地址MSB改写与AXI慢/快外围、SRAM可配置延迟示意](../gallery/assets/arxiv-2026-retention-axi-F7-99a40d97a928531b.png)](../gallery/papers/arxiv-2026-retention-axi.md#f7)

*样本外原图 · Retention-AXI · 物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-retention-axi.md#f7) · [原文](https://arxiv.org/pdf/2608.06725v1#page=8)*

**先看图：** 一个cache line只有三个double word允许fast，第四个要求slow，整行回写走哪条路？

<details><summary>核对答案与画法</summary>

§4.2.1/F7：write-back cache每行四个double words，分别附fast-store flag，四个全部为fast才把地址MSB置1并转发整行至fast peripheral；任一slow则维持地址不变走slow peripheral。图中带可配置delay的SRAM表示原型中的时序实现安排，不表示实测NVM保留时间。示例行256bit与地址窗口是本文设计的选择，不是通用RISC-V规则。

**选图建议：** 用相同数据宽度的两个具体例子显示判定前状态与判定后数据路径；标注策略条件、地址空间区别，不把策略图当性能图。

</details>

### F8：按位重要性写入的矩阵转置视图

[![Normal和Transposed view、同索引位列与slow/fast写入策略示意](../gallery/assets/arxiv-2026-retention-axi-F8-037dffd7dd8edf42.png)](../gallery/papers/arxiv-2026-retention-axi.md#f8)

*样本外原图 · Retention-AXI · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-retention-axi.md#f8) · [原文](https://arxiv.org/pdf/2608.06725v1#page=9)*

**先看图：** 四行四列是实际硬件容量吗？转置视图是否意味着CPU的每个数值被永久重新编码？

<details><summary>核对答案与画法</summary>

§4.3/F8：原型外围缓冲的实际描述为64×64矩阵，图用省略后的少量行列举例；普通视图按行，转置视图按列聚集多个字中同索引bit，同列可选统一write mode。读时可逆转置，读写模式的两个独立单bit寄存器控制；外围标为non-cacheable避免不同视图访问产生陈旧缓存。图中具体列分配是选择策略示例，不表示测得retention时长或所有数据的MSB总必须slow。

**选图建议：** 用小矩阵解释逻辑转置并标实际规模、两种访问方向及可逆关系，保留数据索引帮助读者跟踪同一bit；硬件资源随容量增长另作量化。

</details>

<a id="case-juqcs50"></a>
## 226. JUQCS-50：宿主异构内存结构与待模拟量子电路是两种不同的图

先看 F1 的实际宿主节点，再看 F2 如何用门序列描述仿真的输入，最后对读 F7/F8 同一类加法算法的抽象与具体门级实现。这个案例与周期级处理器模拟器不同：重点是计算量、内存容量和跨节点通信如何约束状态向量模拟，不是量子芯片的物理布局。

### F1：四GH200宿主节点与异构内存互连

[![四个GH200超级芯片的CPU核、LPDDR5、GPU、HBM3、节点内互连与网络接口](../gallery/assets/arxiv-2026-juqcs50-F1-f53a08b5befcd9f2.png)](../gallery/papers/arxiv-2026-juqcs50.md#f1)

*样本外原图 · JUQCS-50 · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-juqcs50.md#f1) · [原文](https://arxiv.org/pdf/2511.03359v3#page=3)*

**先看图：** 蓝色CPU和绿色GPU是待模拟量子处理器的模块吗？为什么同一节点画出两类内存及多种连接带宽？

<details><summary>核对答案与画法</summary>

§2/§4：F1是运行JUQCS-50的JUPITER Booster物理节点，不是被模拟的量子处理器。每节点四个GH200，蓝色CPU/LPDDR5与绿色GPU/HBM3配对，紫色为网口。正文给每片96 GiB HBM3和120 GiB LPDDR5；由于状态向量规模必须为2的幂，每片可用128 GiB作为状态向量（两种内存各64 GiB），另有缓冲。标注带宽为连接规格，不是F5实测MPI有效带宽；计算、内存容量和通信分别限制软件扩展。

**选图建议：** 描绘实际宿主时用颜色和边框区分计算器、存储器、片内/片间/节点外路径；标出可用容量约束，勿将额定带宽直接当通信结果。

</details>

### F2：量子仿真基准的门序列与测量边界

[![32量子比特的Hadamard门序列及右侧测量符号](../gallery/assets/arxiv-2026-juqcs50-F2-8b786589f09ab093.png)](../gallery/papers/arxiv-2026-juqcs50.md#f2)

*样本外原图 · JUQCS-50 · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-juqcs50.md#f2) · [原文](https://arxiv.org/pdf/2511.03359v3#page=9)*

**先看图：** 图中每根横线是一核GPU吗？门序列向右是否意味着宿主计算耗时等比例增长？

<details><summary>核对答案与画法</summary>

§6.1/F2：横线表示逻辑量子比特，H为Hadamard门，输入为全零态，右端表示仿真中同时求三种Pauli自旋分量的测量；横向只给操作顺序，并非宿主时间刻度。每个H门都改变状态向量，按比特索引及分片边界可能需要跨超级芯片交换数据。此门序列用于测试byte encoding在特定电路的无精度损失情形，不保证任意电路FP64精度；F3/F4另报告每门宿主时间。

**选图建议：** 用工作负载逻辑序列配合整体系统拓扑，说明哪部分算子需要全局通信；不要把逻辑电路线数等同于主机硬件并行度。

</details>

### F7：量子加法电路的寄存器级抽象

[![R1/R2到R3的FT、两个CR、逆FT与测量](../gallery/assets/arxiv-2026-juqcs50-F7-c215e72d588d9058.png)](../gallery/papers/arxiv-2026-juqcs50.md#f7)

*样本外原图 · JUQCS-50 · 物理 p13 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-juqcs50.md#f7) · [原文](https://arxiv.org/pdf/2511.03359v3#page=13)*

**先看图：** FT和CR方框是不是CPU/GPU流水线级？斜杠为何不能解释为网络分支？

<details><summary>核对答案与画法</summary>

§7/F7：R1、R2、R3为量子寄存器，每个包含M个量子比特的抽象；FT、CR、逆FT依次累积信息到R3的相位并还原整数表示。斜杠表示多线寄存器抽象，不是物理互连，CR的控制关系也是逻辑门关系。正文引用Draper算法；图注未见单独转载署名，本文未声称发明量子傅里叶变换。图注写modulo M，与正文M比特/0至2^M−1的范围有文字不一致，保留原文而不代替作者修正。

**选图建议：** 用寄存器级框图交代整体算法与输入输出，再给具体小规模门级实例，使跨层映射可追踪；不以框图推断硬件执行时间。

</details>

### F8：加法算法的具体门级实例

[![四根逻辑量子比特线、输入X门、FT/CR/逆FT虚线区域](../gallery/assets/arxiv-2026-juqcs50-F8-2b31e1325c0b229f.png)](../gallery/papers/arxiv-2026-juqcs50.md#f8)

*样本外原图 · JUQCS-50 · 物理 p14 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-juqcs50.md#f8) · [原文](https://arxiv.org/pdf/2511.03359v3#page=14)*

**先看图：** F7中的一个CR方框到了F8还只是一个门吗？初始X门是算法主体的一部分吗？

<details><summary>核对答案与画法</summary>

§7/F8：四根线表示两个2比特整数的实例；虚线框把FT、CR和逆FT具体展开为H及受控相移等门，前面的两个X用于编码输入1和2，非加法电路自身。正文后以25比特整数、50量子比特实例量测宿主运行时间；此门级图不是该规模完整电路，也不能直接由横向门数推断MPI开销。

**选图建议：** 小例子应保留同一抽象模块的边界、输入准备与输出测量；用虚线框建立抽象对应，避免将算法依赖误画成物理路径或性能证据。

</details>

<a id="case-punxa"></a>
## 227. Punxa：同一RISC-V教学系统的单周期算法模型与多周期结构模型

用两张并排逻辑图学习如何画出仿真器对应的硬件抽象：保留总线和PLIC、UART、CLINT、存储器等系统模块，对处理器内部采用不同的抽象层级，并高亮影响系统状态的数据。F1/F2两张结构图不等价于Verilog门级实现或绝对性能。

### F1：单周期RISC-V算法级功能模型与系统总线

[![RISC-V Algorithmic Model、整数及浮点寄存器、CSR/TLB、符号追踪与栈、行为总线、PLIC/UART/CLINT/SparseMemory](../gallery/assets/ell-2025-punxa-F1-b223aec43465f590.png)](../gallery/papers/ell-2025-punxa.md#f1)

*样本外原图 · Punxa · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/ell-2025-punxa.md#f1) · [原文](https://ddd.uab.cat/pub/artpub/2025/313505/Electronics_Letters_-_2025_-_Castells_Rufas_-_Punxa_A_Python_Based_RISC_V_System_Simulator_for_Education.pdf#page=3)*

**先看图：** 黄色框全是物理寄存器吗？虚线sys-call箭头表示真实Linux进入内核、并执行所有操作系统指令吗？

<details><summary>核对答案与画法</summary>

§2–3/F1：处理器用Python算法式协程描述，相邻yield之间定义为同一模拟周期；寄存器和CSR属于模型状态，symbols/traces/stack等用于符号、跟踪和调试的辅助数据不能等同物理存储。总线及PLIC、UART、CLINT采用行为建模，SparseMemory在宿主仅按需分配区域以覆盖大目标地址空间。系统调用可由代理内核截获，以免完整启动Linux；页表遍历在软件实现为零目标时间，不能借此宣称真实TLB miss没有代价。

**选图建议：** 在一张系统图里保持目标接口与模型类型可见，颜色只说明状态，不绑定面积或延迟；对仅仿真时存在的符号表、trace、代理系统调用加注。

</details>

### F2：多周期Von Neumann结构化数据通路与硬连线控制

[![RISC-V Structural Model、控制单元算法模型、数据通路结构模型及A/B/R/PC/IR/MAR、行为总线和外部存储](../gallery/assets/ell-2025-punxa-F2-b1fb9b001acd81bf.png)](../gallery/papers/ell-2025-punxa.md#f2)

*样本外原图 · Punxa · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/ell-2025-punxa.md#f2) · [原文](https://ddd.uab.cat/pub/artpub/2025/313505/Electronics_Letters_-_2025_-_Castells_Rufas_-_Punxa_A_Python_Based_RISC_V_System_Simulator_for_Education.pdf#page=3)*

**先看图：** 和F1相比哪些模块还在，哪些内部状态移出了处理器边框？是不是每条指令都只有一个模拟周期？

<details><summary>核对答案与画法</summary>

§3/F2：保留PLIC、UART、CLINT、行为总线和存储器，处理器细化为结构数据通路DP与算法描述的控制单元CU；A/B/R、PC、IR、MAR和ALU等明确标出。图注特意注明寄存器文件及CSR在外部存储内，这是该教学多周期Von Neumann模型选择，非所有RISC-V核心通用设计。指令跨多个周期完成，但图未给每条指令的周期路径和守卫条件，需进一步查看时序信号或轨迹；不能数模块框推导IPC。

**选图建议：** 并排对比不同保真度时保持外部接口一致、内部抽象改变处显式画出；解释同一功能可用不同模型完成，另配时序或实验来证实性能。

</details>

<a id="case-lamina"></a>
## 228. LAMINA：在现有编译与调度系统中标出新后端的接入边界

基线MQSS的前端、中端、后端分层见[原文F1](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.5/OASIcs.PARMA-DITAM.2026.5.pdf#page=5)。F2直接复用其中的QRM & CI和QDMI接口，用绿框及绿色线条突出LAMINA相关模块和经典计算节点调度路径。与[JUQCS-50 F1/F2](../gallery/papers/arxiv-2026-juqcs50.md#f1)对读：前者是编译/编排架构设计，后者展示实际宿主节点及逻辑工作负载。

### F2：多后端编译与资源选择接口的增量架构图

[![QRM CI Scheduler、Pass Runner与Pass DB、FoMaC、QDMI、LAMINA QDMI Device到HPC Resource Scheduler及不同GPU厂商](../gallery/assets/parma-ditam-2026-lamina-F2-d352e6b0f3a1de61.png)](../gallery/papers/parma-ditam-2026-lamina.md#f2)

*样本外原图 · LAMINA · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2026-lamina.md#f2) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.5/OASIcs.PARMA-DITAM.2026.5.pdf#page=9)*

**先看图：** 绿色LAMINA路径表示新物理加速器，还是新增软件组件和宿主执行路径？图已证明IREE/OpenXLA端到端在所有GPU上运行吗？

<details><summary>核对答案与画法</summary>

§3.2–3.4/F2：QRM & CI中的Pass Runner做quake方言到IREE/OpenXLA可接受表示的转换；FoMaC查询目标GPU可用容量及调度入口/预计访问时间；LAMINA QDMI设备收取转换后的IR和目标资源信息，设计中负责后端代码生成、提交HPC scheduler并返回结果。其余QDMI Device代表既有量子设备接口。图中双向箭头是接口关系，不是实物NoC、运行周期或实测时间。§4说明当前已实现的是独立Quake2IREE跨方言映射原型，与MQSS完整整合、语义对比等仍是后续目标；没有逐平台的实证图证明所有绿线路径已部署。

**选图建议：** 扩展式pipeline设计图应复用旧系统边界，对新增层、资源查询和代码交付分别着色，明确控制/数据/结果方向；在文字或实验图上另列已实现、待集成及真实测试范围。

</details>

<a id="case-bwma"></a>
## 229. BWMA：用同一矩阵贯穿Transformer算子、硬件kernel与分块内存布局

F1先定位Transformer encoder内GEMM和非GEMM操作；F2区分SA阵列与SIMD计算lane；F3把大矩阵计算切成匹配kernel的局部GEMM；F4将逻辑矩阵映射成两种线性地址布局；F5专门展示非GEMM访问的反例与取舍。图示的局部性机制需对读实证缓存访问、miss和时间结果，不能只凭彩色矩阵判定系统收益。

### F1：Transformer编码器与单注意力头算子展开

[![左侧encoder层、右侧单head的Q/K/V投影和GEMM、转置、Softmax；灰填充与虚线框区分计算类型](../gallery/assets/parma-ditam-2024-bwma-F1-959dc9069c7325aa.png)](../gallery/papers/parma-ditam-2024-bwma.md#f1)

*样本外原图 · BWMA · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2024-bwma.md#f1) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=3)*

**先看图：** 灰色GEMM方框的面积是否表示运行时间？右图是不是整个multi-head attention的物理模块？

<details><summary>核对答案与画法</summary>

§2.1/F1：左为单个encoder layer的逻辑操作，右放大单个attention head；三路GEMM对应Q/K/V投影，之后K转置、QK乘积、Softmax及与V相乘。灰底标GEMM，虚线框标非GEMM；大小不表示时间、面积或算力。多头结果还需拼接并经Projection，随后Add/Norm和Feed Forward。F2才抽象GEMM硬件，F6–F9报告实证。

**选图建议：** 用算子着色说明研究关注点，放大热点内部运算依赖，图例应是类别而非成本比例；若要证明热点耗时占比，用实测或仿真分解图。

</details>

### F2：Systolic Array与SIMD的局部GEMM硬件组织

[![左4×4 SA及单个PE输入/权重/累加寄存器，右SIMD并行lane与乘加归约](../gallery/assets/parma-ditam-2024-bwma-F2-27ed190a34b87d5f.png)](../gallery/papers/parma-ditam-2024-bwma.md#f2)

*样本外原图 · BWMA · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2024-bwma.md#f2) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=4)*

**先看图：** 两幅图的蓝色计算阵列共享相同的数据通路吗？kernel size是整个阵列PE总数吗？

<details><summary>核对答案与画法</summary>

§2.2.1/F2：SA在阵列中通过正交方向传播输入和部分输出；权重预载PE，计算每个时钟输入移动、结果累加。右图SIMD用lane并行点积、lane内权重/输入寄存和乘加归约；不是相同的跨PE传播模式。作者将kernel size定义为一行PE数量（SA）或lane相关计算宽度，不是整阵列PE总数。4×4仅结构示例，不能从布局推断频率、面积或吞吐。

**选图建议：** 对两种加速器用同一矩阵语义和颜色，放大PE/lane示意控制与数据流；标出决定tile尺寸的实际计算宽度，性能另图。

</details>

### F3：4×4 tile乘法与对应部分结果

[![A、B、C三矩阵虚线tile划分，红色对应块与黑色行/列元素](../gallery/assets/parma-ditam-2024-bwma-F3-08041c2cd6c4c514.png)](../gallery/papers/parma-ditam-2024-bwma.md#f3)

*样本外原图 · BWMA · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2024-bwma.md#f3) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=5)*

**先看图：** 红色C tile是完整结果还是仅一项部分结果？为什么A选一行、B选一列？

<details><summary>核对答案与画法</summary>

§2.2.2/F3：A、B分别取对应4×4 tile进行局部GEMM，红色C区域只示意该对输入tile贡献；黑色C元素由A黑行与B黑列点积得到部分结果。沿共享归约维度移动tile后，逐元素累加各部分值形成完整C tile；颜色是映射识别而非数值大小、活跃时间或硬件位置。

**选图建议：** 用虚线tile网格和跨矩阵一致的高亮追踪输入/输出，标出部分和及归约方向；累加和时间重叠不能只靠位置推断。

</details>

### F4：RWMA与BWMA的2D矩阵到1D地址布局

[![8×8同一纹理矩阵，4×4 kernel分块；行优先和块优先的连续线性存储](../gallery/assets/parma-ditam-2024-bwma-F4-ce0206994c33fcb9.png)](../gallery/papers/parma-ditam-2024-bwma.md#f4)

*样本外原图 · BWMA · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2024-bwma.md#f4) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=7)*

**先看图：** (c)(d)两条折行示意是两级cache还是同一线性内存序列？分块以后每个tile一定只需一次DRAM请求吗？

<details><summary>核对答案与画法</summary>

§3.1/F4：(a)(b)同一8×8逻辑矩阵，(b)按硬件kernel尺寸分块；(c)(d)把二维矩阵映射至一维数组，长条折行只是展示地址顺序，不是cache层级或物理bank。RWMA的tile跨行离散，BWMA使tile元素连续存储；是否一次请求仍取决于缓存行、总线粒度、对齐、预取与内存系统，图不量化。F5接着显示其他算子并不都受益。

**选图建议：** 用相同纹理/颜色保持元素身份，只改变地址排列，标出实际分块尺寸、线性序列和访问粒度，避免把逻辑连续性画成物理互连接线。

</details>

### F5：Softmax/归一化和转置的非GEMM访问反例

[![两种布局的相同地址条，红圈数字标前8个逻辑访问元素](../gallery/assets/parma-ditam-2024-bwma-F5-63697e99890b1440.png)](../gallery/papers/parma-ditam-2024-bwma.md#f5)

*样本外原图 · BWMA · 物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2024-bwma.md#f5) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=8)*

**先看图：** 为什么BWMA对GEMM有利，但(a)Softmax访问反而离散？红圈1–8是测量周期还是访问顺序？

<details><summary>核对答案与画法</summary>

§3.2/F5：数字为逻辑访问次序；逐行Softmax/Normalization在RWMA连续，BWMA分到两个块位置，增加索引和读写负担；转置读在两布局均非连续，但BWMA邻近元素更集中，图只画读取，正文说明两种布局转置写回均连续。Activation逐元素、不单列读写。相同8个元素的访问序列不是时间度量，非GEMM取舍需比较F7实际仿真时间构成。

**选图建议：** 对优化策略给出有利与不利访问模式，复用原矩阵与线性地址语法，用编号展示顺序而非周期；性能试验验证非热点损失是否抵消热点收益。

</details>

<a id="case-grrof"></a>
## 230. GRROF：从多核目标存储拓扑、请求路径到协调仲裁与延迟组成

F1复用同一目标硬件拓扑表达七类请求，F2指出全局共享状态如何连接每个局部仲裁器，F3以固定请求序列比较独立与协同仲裁，F4将DRAM请求时间组成进一步细化。F3是计算例，F4是符号推导；二者都不能替代F5–F8的分析界与仿真实证。

### F1：多级共享内存拓扑与七种请求路径

[![(a)多核私有L1、分立请求/响应总线、banked LLC、MC、DRAM，(b)–(h)七种读与回写路径](../gallery/assets/ecrts-2023-grrof-F1-da1f2dfb1a9115e6.png)](../gallery/papers/ecrts-2023-grrof.md#f1)

*样本外原图 · GRROF · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2023-grrof.md#f1) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf#page=6)*

**先看图：** 七个场景是否是每个缓存未命中都必经的七阶段？BANK与RESP总是串行吗？

<details><summary>核对答案与画法</summary>

§3：F1(a)为目标系统，私有L1、共享且按集合分区的LLC、不同仲裁资源；(b–e)是L1 miss需求请求，分别LLC hit、LLC写回buffer hit、MC buffer hit及DRAM访问；(f–h)是脏行回写，区分L1驱逐、LLC驱逐且L1 clean、LLC驱逐且L1 dirty。T2–T4利用miss forwarding，在BANK与RESP可并行；(g)失效通知专用总线不参与仲裁，无独立阶段。图中A编号标仲裁位置，并非所有请求统一相同阶段或精确延迟。DRAM延迟界按关闭行等最坏条件分析。

**选图建议：** 用一幅全局拓扑作基准，再在小面板中保留相同模块和颜色只突出对应请求走过的资源；区分串行、并行和免仲裁动作。

</details>

### F2：共享全局状态协调局部仲裁器

[![多核系统中GRROF Engine队列、各仲裁位置及LLC/DRAM总线](../gallery/assets/ecrts-2023-grrof-F2-dec798f30e681a08.png)](../gallery/papers/ecrts-2023-grrof.md#f2)

*样本外原图 · GRROF · 物理 p10 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2023-grrof.md#f2) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf#page=10)*

**先看图：** 引入全局GRROF Engine就等于整套内存只剩一个串行仲裁器吗？

<details><summary>核对答案与画法</summary>

§4.1/F2：每个共享资源保留独立仲裁器（REQ、RESP、LLC各bank、SBUS及MC/DRAM相关仲裁），以保留不同资源之间并行性；GRROF Engine共享跨核RR顺序及每核请求FIFO相对顺序，所有仲裁器依照它们协调选择。调度规则优先各核最旧ready请求；若无可服务的最旧请求，则可选年轻ready请求。核心保留RR首位直至其最旧请求退休。图未量化共享状态传递费用及频率；目的是维持相对顺序，不等于全局串行化。

**选图建议：** 画出中央控制状态和局部资源的关系，用重复仲裁标志保留并行性，明确发布共享状态与真正数据服务的区别。

</details>

### F3：独立RR与全局协调的同请求序列时序举例

[![两幅REQ、七个BANK、RESP的例示时间线，按核颜色及每核FIFO和跨核RR状态](../gallery/assets/ecrts-2023-grrof-F3-a89a83873af391d5.png)](../gallery/papers/ecrts-2023-grrof.md#f3)

*样本外原图 · GRROF · 物理 p12 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2023-grrof.md#f3) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf#page=12)*

**先看图：** 下图为何即使年轻请求提前完成，核的RR首位仍可能没有变化？58到39是不是整体真实应用加速比？

<details><summary>核对答案与画法</summary>

§4.1/F3：固定3核、每核3个请求，REQ/BANK/RESP服务2/10/5周期是假定例子。上图每资源独立RR，r1,1经过BANK后再被其他请求甚至更晚的r1,3阻塞，到58退休；下图维持全局跨核/每核年龄优先，r1,1到39退休。P3虽年轻r3,2在24退休，但其最旧r3,1仍未完成，故保留优先位置。此为说明可能阻塞路径的构造时序，不是实际SPEC负载统计或保证每请求都从58缩至39。

**选图建议：** 在前后对照中保持同一请求顺序、服务时间、资源行及颜色编码，额外绘出调度状态的变化帮助定位反例；不要把理论时间例当实测分布。

</details>

### F4：DRAM请求的命令就绪与延迟组成符号图

[![目标请求到达A、PRE(P)、ACT(A)、CAS(C)、DATA传输及D_PRE/D_ACT/D_CAS与t约束](../gallery/assets/ecrts-2023-grrof-F4-4c86b8e0adcfc19c.png)](../gallery/papers/ecrts-2023-grrof.md#f4)

*样本外原图 · GRROF · 物理 p14 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2023-grrof.md#f4) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf#page=14)*

**先看图：** 图中三个D与固定t项分别由什么造成？能否按箭头长度计算实际纳秒？

<details><summary>核对答案与画法</summary>

§5.1/F4：最坏情况假定目标请求与干扰请求均需PRE/ACT/CAS；同一bank及命令/数据之间的intra-bank固定约束用t项标记，其他bank同类型命令产生的仲裁等待用D_PRE、D_ACT、D_CAS表示。私有bank假设下，同bank约束来自本核命令，其他核造成跨bank约束。图只表达分析分解，箭头长度未量化，推导全局界须用§5的delay composition条件、干扰请求数量与资源竞争，不可简单把各阶段最坏值相加后当紧界。

**选图建议：** 用命令标签、就绪事件、固定时序限制和可变竞争等待符号区分时延来源；明确是假设下的推导图，实际观测/界对照独立成图。

</details>

<a id="case-duepco"></a>
## 231. DUEPCO：由共享缓存硬件拓扑、请求类型到缓存行依赖与分析临界路径

F1先界定目标硬件，F2按一致性状态和拥有者细化总线及bank服务顺序；F3引入同缓存行依赖造成的等待，F5–F6把它抽象为分析用DAG。与[GRROF](#case-grrof)同为全局顺序协调局部资源，但DUEPCO范围止于L1–LLC且需要处理一致性依赖；不能把两篇的分析界当作相同端点的测量值。

### F1：分离总线与banked LLC硬件拓扑

[![私有L1、多核、分离REQ/RESP总线、独立LLC bank及Global Request Queue](../gallery/assets/ecrts-2022-duepco-F1-e3e83ffa0f58958d.png)](../gallery/papers/ecrts-2022-duepco.md#f1)

*样本外原图 · DUEPCO · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2022-duepco.md#f1) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=4)*

**先看图：** 全局请求队列是否意味着所有bank和两条总线都要串行？图中是否包含DRAM？

<details><summary>核对答案与画法</summary>

§3.1/§4：请求总线广播一致性消息、响应总线传数据；共享LLC各bank均有独立仲裁器，与两条总线并行。全局请求队列记录未完成请求及下一资源，各局部仲裁器遵从全局RR及每核最旧优先；同一缓存行依赖还影响动态优先级。图不含片外DRAM，本文明确不建模LLC miss引起的片外干扰。采用MSI为示例，不代表此图已实现所有协议。

**选图建议：** 画清控制状态（红色连线）与数据/请求通路，局部仲裁不可省略，以显示共享顺序不等同于串行资源；标出研究不覆盖的硬件。

</details>

### F2：四种一致性场景与资源服务顺序

[![四面板展示缓存行A分别由P0或LLC持有，load/store/replace的REQ、BANK、RESP时序](../gallery/assets/ecrts-2022-duepco-F2-fe7b1b1a56aaeb9e.png)](../gallery/papers/ecrts-2022-duepco.md#f2)

*样本外原图 · DUEPCO · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2022-duepco.md#f2) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=6)*

**先看图：** 四个面板是否代表一条请求依次经历四阶段？同样是store，为什么(b)和(d)经过的资源不同？

<details><summary>核对答案与画法</summary>

§3.2：四面板是备选场景而非连续阶段。(a) P1读P0持有的M态A，P0向P1和LLC发送数据，LLC随后处理，REQ:RESP:BANK；(b) LLC持有A，先bank再响应，REQ:BANK:RESP；(c) P1替换A，先回写数据再bank处理，REQ:RESP:BANK；(d) P1写P0持有A，cache-to-cache传给P1，按MSI无需LLC确认，REQ:RESP。横轴是示意时间，没有数值刻度；服务顺序由模型及状态决定。

**选图建议：** 复用资源颜色和缓存行名，用并列小面板显示条件变化；不要把缓存一致性所有请求画成固定、同长的三段流水线。

</details>

### F3：同缓存行请求的时序依赖

[![P0 store A与P1 load A的两行时间线，P1在响应前有网纹等待](../gallery/assets/ecrts-2022-duepco-F3-16a032d81ea6b94b.png)](../gallery/papers/ecrts-2022-duepco.md#f3)

*样本外原图 · DUEPCO · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2022-duepco.md#f3) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=7)*

**先看图：** P1的REQ完成以后，能否立即竞争响应总线？网纹是否代表某个固定延迟周期数？

<details><summary>核对答案与画法</summary>

§3.2/F3：P0请求为REQ:BANK:RESP，P1为REQ:RESP:BANK，二者针对同一A且P0先在请求总线上发出。P1完成REQ仍须等P0响应完成，才能使后续RESP ready，以保持缓存一致性顺序。网纹表达依赖等待，不是测量值、也没有固定周期标尺；同资源/同缓存行依赖与单请求内的资源顺序是两类条件。

**选图建议：** 用上下泳道和单独网纹显示被依赖阻塞而非资源执行；把缓存行身份写在两行，避免将已发出的请求误判为立即ready。

</details>

### F5：从缓存行依赖到请求-资源DAG

[![三请求的剩余资源节点及有向边，REQ、BANK和RESP标签](../gallery/assets/ecrts-2022-duepco-F5-9c75a2a71d48663c.png)](../gallery/papers/ecrts-2022-duepco.md#f5)

*样本外原图 · DUEPCO · 物理 p12 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2022-duepco.md#f5) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=12)*

**先看图：** 圆点是缓存bank、请求还是某个请求在某资源上的阶段？箭头是物理总线吗？

<details><summary>核对答案与画法</summary>

§5.1/F5：节点是请求与资源的组合，代表尚未完成的服务阶段。示例rp,q已经完成BANK而尚余RESP；ri,j完成REQ还需BANK和RESP；rua尚未pending，类型REQ:RESP:BANK。边既表示同一请求内先后，也表示依赖链上相邻请求的同类资源顺序；全部前驱完成才ready。三条入口可形成不同临界路径，实际等待依赖资源仲裁，不能把节点数当周期。正文后续例的第三路径末节点下标与图及定义不一致，以图示结构和定义为准。

**选图建议：** 分析DAG应定义节点与边语义，省略已完成阶段并保留所有必要前驱；引用硬件图时说明这不是物理连线或执行轨迹。

</details>

### F6：跨RESP与BANK边的极值路径示意

[![r4、r3、r2、rua路径，红绿箭头区分候选路径](../gallery/assets/ecrts-2022-duepco-F6-d1960cde08e08131.png)](../gallery/papers/ecrts-2022-duepco.md#f6)

*样本外原图 · DUEPCO · 物理 p14 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2022-duepco.md#f6) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=14)*

**先看图：** 红绿路径是否表示不同真实硬件信号或两次实测轨迹？

<details><summary>核对答案与画法</summary>

§5.1/F6：这是构造依赖DAG路径的例子，红绿标注两种候选路径，用于界定从RESP切换到BANK以及反向切换的最多次数。图中的阶段数量和依赖链受请求类型、已完成资源及同一缓存行条件限制。路径的跨资源边数进入保守界的推导，不等于缓存系统持续时间、测量轨迹或额外硬件。

**选图建议：** 当证明依赖图中的结构性极值时，可颜色区分候选路径同时保留完整DAG，声明这些是组合结构而非实测。

</details>

<a id="case-pcc"></a>
## 232. PCC：如何用同一缓存行场景比较不同一致性机制

F1先定义基础仲裁时间，F2用三核同样的A/B请求场景暴露既有方案的不同延迟与命中行为；F3界定目标逻辑统一总线，F4沿用F2的初始条件和编号说明新方案。与[DUEPCO](#case-duepco)对读：两者追求可预测的一致性，但PCC在逻辑统一仲裁下非抢占式完成请求，而DUEPCO用分离REQ/RESP与多个bank并行；不能将不同架构假设下的界直接排名。

### F1：四种总线仲裁策略的理论等待示意

[![TDM、RR、WRR、HRR四面板，对同一分析核C2显示总线与分配顺序](../gallery/assets/ecrts-2022-pcc-F1-ae7a095dbcc3df25.png)](../gallery/papers/ecrts-2022-pcc.md#f1)

*样本外原图 · PCC · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2022-pcc.md#f1) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=4)*

**先看图：** 同样是RR，为什么(c)与(d)中前面的访问序列不同？图上横向长度是实测周期数吗？

<details><summary>核对答案与画法</summary>

§2.2/F1：TDM为每核固定时隙，RR在有ready请求的核间轮转，WRR/HRR允许不同权重；图示WRR连续分配同核权重，HRR将权重按周期分散，故序列不同。(a/b)写A，(c/d)例示A/B/C，不能把四个面板视为同一实验。Larb与Lacc区分分析核等待至获服务的阶段以及访问服务；时隙宽度需覆盖足够的服务时间。横轴无量化刻度，是界推导的示意。

**选图建议：** 绘制仲裁场景时保持颜色表示核、并排显示总线请求和获得服务者，注明权重、就绪条件、等待端点和理论示意性质。

</details>

### F2：三种既有缓存一致性方案的同场景时序

[![PMSI/PMESI、DISCO、PMSI*三面板，三核状态、数据方向、TDM slot及分解延迟](../gallery/assets/ecrts-2022-pcc-F2-ac8aef3fbe31d3d0.png)](../gallery/papers/ecrts-2022-pcc.md#f2)

*样本外原图 · PCC · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2022-pcc.md#f2) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=6)*

**先看图：** 三个面板为何有完全不同的A/B后续命中？时隙宽度能否直接用像素衡量？

<details><summary>核对答案与画法</summary>

§3：本文构造初始A在共享内存、B为C2修改的缓存行的同一请求序列；关注C2写A。PMSI/PMESI(a)缺少C2C，等待C0回写A及C2自身B回写，形成Linter-coh与Lintra-coh；DISCO(b)限制私有缓存保留修改行、直接共享内存服务写请求，缩短写等待但后续访问可能miss；PMSI* (c)直接C2C却限制共享保留，部分后续B读变miss。图注明确TDM时隙在模型中固定宽度，图为排版显示不同宽度，不能按像素估计周期或用命中数推导总程序性能。

**选图建议：** 跨方案用相同事件编号、缓存行身份、初始状态和观察目标；另设数据方向行和仲裁行，标注被比较时延的起止及非比例时隙。

</details>

### F3：逻辑统一snooping总线的目标系统

[![N核各私有L1、共享snooping bus、LLC/off-chip memory逻辑拓扑](../gallery/assets/ecrts-2022-pcc-F3-2b5320789cd8715e.png)](../gallery/papers/ecrts-2022-pcc.md#f3)

*样本外原图 · PCC · 物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2022-pcc.md#f3) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=8)*

**先看图：** 图只画一条粗总线，PCC是否强制所有物理连接都必须由同一根总线实现？

<details><summary>核对答案与画法</summary>

§4/F3：逻辑统一要求一致性消息与数据传输不重叠，已获得总线的请求非抢占服务；物理上可为不同总线或点到点网络，只要仲裁符合约束。允许L1之间直传，同一次核心发出的数据可同时送其他核和共享内存。私有L1为write-allocate write-back，层次inclusive；支持in-order/OoO混合，假设请求在图示层次完成，不含其他片外竞争。该图不说明物理线数、带宽、缓存容量或具体商品处理器。

**选图建议：** 系统模型图注明逻辑拓扑而非物理互连，并附服务、并发与缓存包含性假设；将数据传输能否重叠表述为条件而非线条数量。

</details>

### F4：PCC新方案与旧方案的相同请求对照

[![三核请求、状态变化、共享存储和核间方向与TDM时隙，沿用F2编号](../gallery/assets/ecrts-2022-pcc-F4-e07685d91d666ed8.png)](../gallery/papers/ecrts-2022-pcc.md#f4)

*样本外原图 · PCC · 物理 p11 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2022-pcc.md#f4) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=11)*

**先看图：** F4为何没有单独的核间／核内一致性延迟线？原图是否证明所有内存请求均零竞争？

<details><summary>核对答案与画法</summary>

§5.1/F4：同F2初始条件与事件编号，TDM结合MSI。C1读B时C2可同时将B传给C1及共享内存，二者保留S态；C2写A获准后C0当次时隙直接给数据，C2保留M态；后续读A/B命中。模型允许请求获服务后不被另一请求打断，从而例中只剩Larb/Lacc两种延迟；获准前仍有仲裁等待，其他内存层竞争未建模。不是普遍硬件测量或无干扰证明。

**选图建议：** 方案图复用基线场景、颜色、事件号及泳道，直接显示哪些等待项被消除；仍需独立实验展示实际界与性能条件。

</details>

<a id="case-adjacent-lstm"></a>
## 233. Adjacent LSTM：历史访问到异构内存放置的分支与汇合

F1将页面历史、按页选择预测器、预测值归并排序与冷热放置逐步可视化；它是调度算法图，而非目标DRAM/NVM控制器的物理拓扑。F2–F5将预测误差、DRAM命中率、能耗估算与替换策略分开验证。

### F1：访问历史与分支预测的页面放置流程

[![历史epoch矩阵，Critical Page Selector分到LSTM/history两预测器，预测值汇聚、冷热分组与DRAM/NVM放置](../gallery/assets/parma-ditam-2023-adjacent-lstm-F1-5ad3070bed0e94e5.png)](../gallery/papers/parma-ditam-2023-adjacent-lstm.md#f1)

*样本外原图 · Adjacent LSTM · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2023-adjacent-lstm.md#f1) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.7/OASIcs.PARMA-DITAM.2023.7.pdf#page=4)*

**先看图：** 为什么一个页先被分类critical/non-critical，最后仍需再分hot/cold？红色页是否一定进DRAM，图中NVM/DRAM方块大小是否代表容量？

<details><summary>核对答案与画法</summary>

§3/F1：横向历史N个调度epoch（两次放置决策之间），纵向M页；颜色代表访问冷热，选择器用过去误放置损失（写0.75、读0.25加权）及阈值区分预测成本值得投入的critical页与non-critical。前者使用按页LSTM（k=8相似页、历史长度20），后者轻量history；两支输出均为下一epoch访问预测，合并排序后按目标比例t分为hot/cold，决定保留或迁移至DRAM/NVM。关键性和冷热是两种不同判断；“adjacent”表示行为相似的邻居，不保证物理地址相邻。矩形大小与箭头不表示容量、带宽或实测迁移耗时；§3.4假设迁移与计算重叠、开销可忽略，需警惕迁移成本变化。

**选图建议：** 统一页ID及冷热颜色连接历史矩阵和预测结果，强调筛选预测器与选择存储层的不同条件；额外标明控制路径不等于数据搬移路径，区分算法机制图和硬件抽象。

</details>

<a id="case-mlddr"></a>
## 234. MLDD-Regulator：概率目标、读请求分布与系统反馈路径

F1定义允许的退化，F2、F3依次将延迟直方图变成CDF及调控判据，F4才显示测量和控制路径。与PCC请求最坏延迟上界不同，本论文采用概率运行时间目标和可观测分布。

### F1：程序运行时间的允许分布偏移示意

[![蓝色隔离运行、红色争用、绿色允许退化目标的定性概率图](../gallery/assets/ecrts-2023-mlddr-F1-fc093575a839aa7d.png)](../gallery/papers/ecrts-2023-mlddr.md#f1)

*样本外原图 · MLDD-Regulator · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2023-mlddr.md#f1) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=2)*

**先看图：** 绿色分布为何不一定与蓝色重合？横轴是访存延迟还是整程序运行时间？

<details><summary>核对答案与画法</summary>

§1明确称F1是定性情境：蓝隔离、红争用、绿允许退化目标；横轴Runtime(ms)为整应用，不是逐请求延迟或实际测量证据。允许在隔离与争用之间设置目标执行时间Ē及越过目标的可接受概率α，从而给非实时任务保留资源。不能把示意柱高当实测概率或将目标分布当已实现的结果。

**选图建议：** 动机图可以展示目标与两端条件，但必须标记示意；把理论目标与后文实测直方图分开。

</details>

### F2：离散读延迟PMF的分箱示意

[![读请求延迟b宽度分箱及各箱概率，示意横轴时钟周期](../gallery/assets/ecrts-2023-mlddr-F2-0ba1b0e7c3db051f.png)](../gallery/papers/ecrts-2023-mlddr.md#f2)

*样本外原图 · MLDD-Regulator · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2023-mlddr.md#f2) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=9)*

**先看图：** 一根柱表示一次访存耗时还是落入延迟区间的请求比例？

<details><summary>核对答案与画法</summary>

§4.1、F2：PMU累计各延迟bin内的读事务数，除以快照全部读事务数得到PMF，各柱是区间内概率，不表示时钟周期长短或请求速率。Eq.9将前k箱概率相加得到CDF；图中边界符号与正文不等号端点写法不一致，实际§6.1设置的是0–40、41–80等离散整周期箱，末箱281–2000更宽。F2不是实际观测直方图。

**选图建议：** 直方条标示概率质量与区间边界，若末箱宽度不同则注明，不能把每单位周期概率密度与每箱概率混用。

</details>

### F3：参考CDF和合规条件阈值示意

[![黑色参考CDF、红色离线阈值点、蓝合规与橙不合规阶梯曲线](../gallery/assets/ecrts-2023-mlddr-F3-f3b62391a38832fa.png)](../gallery/papers/ecrts-2023-mlddr.md#f3)

*样本外原图 · MLDD-Regulator · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2023-mlddr.md#f3) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=9)*

**先看图：** 为什么蓝线比参考线高不是更慢？只要平均延迟低就符合判据吗？

<details><summary>核对答案与画法</summary>

§4.1/Eq.10：对每个bin k，观测CDF F(k)必须至少达到参考CDF在该箱上界的值；蓝线达标意味着更高比例读请求在阈值前完成，橙线任一k不足则暂停NRT核。红点可离线计算存成查表。不是平均延迟比较，逐请求随机变量到总运行时间的推导依赖§3独立同分布等假设；并非逐请求绝对最大延迟保证。

**选图建议：** 将合规和不合规曲线画在同一参考CDF上，标出真正检查的离散点，好过只画平滑趋势或平均值箭头。

</details>

### F4：监测总线和软件控制的MPSoC架构

[![OS/Hypervisor中的Regulator、1 RT与3 NRT核心、Interconnect、PMU、Memory Controller与DRAM之间的测量和控制](../gallery/assets/ecrts-2023-mlddr-F4-1d6c9edf60e26a9d.png)](../gallery/papers/ecrts-2023-mlddr.md#f4)

*样本外原图 · MLDD-Regulator · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2023-mlddr.md#f4) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=9)*

**先看图：** 哪条路径测RT核心请求，哪条路径暂停NRT核？PMU方框是否说明所有请求串行经过PMU？

<details><summary>核对答案与画法</summary>

§5/F4：黑色连接表示核心、互连、控制器和DRAM的访存关系；蓝色PMU读RT核发出的事务延迟分布，软件Regulator周期读取计数，红色控制路径暂停/恢复三个NRT核。§6 APM配置为监测核心与控制器间AXI通信并以AXI ID筛选，并不意味着PMU是每请求必经的数据处理级。实际Jailhouse-RT实现在ZCU102；缓存层在图中略去，§3假定私有或分区共享，不能由总览推出无缓存。

**选图建议：** 在硬件抽象总览中用不同颜色与图例区分访存、测量和控制；将略去的缓存、采样时钟及真实实现条件写入图注。

</details>

<a id="case-montm"></a>
## 235. MonTM：从热预警状态到双层互连与Slack硬件

F2描述热预警状态，F3a把预警的传播与普通NoC分开，F3b把程序进度和剩余时间变成最小V/f等级。与MLDD-Regulator的概率延迟调控相比，MonTM监测的是另一种共享资源边界：芯片热耦合。

### F2：温度阈值驱动的预警FSM

[![e0到e3四个热预警状态，升温与降温各自阈值](../gallery/assets/parma-ditam-2023-montm-F2-db2edfa3641c6df6.png)](../gallery/papers/parma-ditam-2023-montm.md#f2)

*样本外原图 · MonTM · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2023-montm.md#f2) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.5/OASIcs.PARMA-DITAM.2023.5.pdf#page=5)*

**先看图：** 左右箭头为什么不是同一个T阈值？e3是否是固定的实际温度或电压？

<details><summary>核对答案与画法</summary>

§3.2/F2：状态e0–e3表示热预警紧迫性，温度超过各上阈值上调，低于各下阈值再降级，是有方向的阈值规则，不是温度值或V/f级本身。e0为不必限制邻居，e1一跳、e2扩大范围、e3紧急暂停best-effort，见§3.2–3.3。实际阈值数值/间距、每次采样耗时并未由状态图给出；FSM不等于时间序列。

**选图建议：** 状态图在每条转换箭头标注条件，不把节点平铺成固定流水级；实际执行动作和采样周期另说明。

</details>

### F3：NoC管理通路与Slack监测硬件双面板

[![a面板PE/普通Router和DTM Router网格及R&M放大，b面板PC detector、剩余WCET/时间与V/f LUT](../gallery/assets/parma-ditam-2023-montm-F3-899f464f3d1e23e1.png)](../gallery/papers/parma-ditam-2023-montm.md#f3)

*样本外原图 · MonTM · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2023-montm.md#f3) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.5/OASIcs.PARMA-DITAM.2023.5.pdf#page=6)*

**先看图：** a中D节点是普通数据NoC路由器吗？b的divider算的是实测频率还是策略所需的最低等级？

<details><summary>核对答案与画法</summary>

§3.2/F3a：灰色实线连接普通NoC，点划线表示DTM预警通路，D节点为附加控制路由器。R&M输出对非本地且非e0/e3的预警减一级再选最大；XY传播避免循环；不把颜色线视为业务数据包或实际传输周期。§3.4/F3b：PC trace匹配预设关注点ID，读取测量WCET+安全裕量LUT，timer给剩余截止时间，divider计算频率要求，V/f LUT选最小等级；不是动态功耗传感器。文中还描述另一物理层传播best-effort活跃状态（两跳），图a只抽象一个层。无邻居需求时可race-to-idle。

**选图建议：** 系统图可以用放大框展示局部路由控制，再用另一面板画监测数据通路；图例区分普通互连、控制互连和配置总线。

</details>

<a id="case-fpga-graph"></a>
## 236. FPGA-Graph：图分块如何落到单卡内存和分布式工作流

F1说明按顶点范围划分边块，F2展示单FPGA片上/片外和Host路径，F3提升到Hadoop Map/Reduce逻辑工作流。分布式模型不代表实机Hadoop部署。

### F1：有向图的二维分块示例

[![六顶点有向样例图及P=2时四组有向边块](../gallery/assets/parma-ditam-2024-fpga-graph-F1-3a9e2b76ab62a2c7.png)](../gallery/papers/parma-ditam-2024-fpga-graph.md#f1)

*样本外原图 · FPGA-Graph · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2024-fpga-graph.md#f1) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf#page=4)*

**先看图：** b中同一顶点多次出现意味着新增顶点吗？为什么P=2却有四个块？

<details><summary>核对答案与画法</summary>

§2.1/F1：顶点分成两个范围，边同时按源和目的顶点范围分组，因此P²=4个边块；同一顶点ID可以在不同边块/边中重复出现，表示边的端点，不意味着四份独立物理顶点。右侧末块边更多，是分区失衡的样例；F6在真实LiveJournal的P=4展示16块边数差异。边图不包含物理存储地址或执行顺序的时间标度。

**选图建议：** 用同一顶点ID和边方向串起输入与分块结果，再在后图验证实际边数；不要把逻辑分区数量当执行硬件数量。

</details>

### F2：单卡FPGA的Host、存储层与计算单元

[![Host CPU/DDR、XRT/PCIe、FPGA全局存储、B/URAM与HLS kernels，左上双端口存储构造放大](../gallery/assets/parma-ditam-2024-fpga-graph-F2-1f2624536c2ff4c0.png)](../gallery/papers/parma-ditam-2024-fpga-graph.md#f2)

*样本外原图 · FPGA-Graph · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2024-fpga-graph.md#f2) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf#page=4)*

**先看图：** 上方存储块放大图与右侧On-chip Memory是什么关系？Host DDR是否等于FPGA off-chip memory？

<details><summary>核对答案与画法</summary>

§2.1/F2：主机文件系统的预处理边块进入Host DDR，再由XRT及PCIe交换到设备全局/片上存储，HLS kernels读取Src/Dst/Edge缓冲送Compute/Update Output，聚合写回。左上虚线放大片上存储的双端口组织（图示51块/1024宽，18 Kb单元18 bits×1024），未解释51与总宽度的完整算术，不能擅自推导具体bank数与带宽。Host DDR和FPGA off-chip device memory是不同边界。§3可链接多CU，但图中堆叠框不表示已测量具体单元数量或流水级时间。

**选图建议：** 在系统图并列Host/FPGA及片内/片外内存，使用局部放大而非再加虚构层；标明硬件数据接口与运行时控制角色。

</details>

### F3：Hadoop逻辑工作流与迭代图

[![Graph输入、Split Input、Map workers、Reduce workers及迭代反馈](../gallery/assets/parma-ditam-2024-fpga-graph-F3-c19dcf469b77d4cb.png)](../gallery/papers/parma-ditam-2024-fpga-graph.md#f3)

*样本外原图 · FPGA-Graph · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2024-fpga-graph.md#f3) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf#page=6)*

**先看图：** 每个CPU/FPGA worker是否对应一块实机FPGA？Map和Reduce是否每次都在FPGA执行？

<details><summary>核对答案与画法</summary>

§2.1/F3：预处理边块分组→Map执行图算法局部结果→Reduce聚合，可选，PageRank重复Map与Reduce直到收敛。设想每张FPGA映射为一个Hadoop实例（同一物理节点可有多个）；但§3明确在分布式模型中accelerator仅服务mapper，Reduce聚合，并且未访问实际Hadoop集群，性能用Eq.1预测。图上CPU/FPGA文字和交叉箭头不证明Reducer已在FPGA运行，也不表示具体物理网络拓扑或每条边有固定延迟。

**选图建议：** 从单卡硬件图切换到集群逻辑工作流时标出每个worker的资源映射规则、迭代和可选步骤；预测性设计与已部署实机分图。

</details>

<a id="case-zero-copy-vm"></a>
## 237. ZeroCopy-VM：从迁移阶段到共享远端内存与逐页切换

F1建立传统混合迁移的服务状态，F2落到物理借用/出借节点及软件接口，F4展开后台迁移中的页表状态与读写路径。F3因源PDF渲染错误仅链接。

### F1：传统混合迁移的跨主机阶段与服务状态

[![源与目标VMM的pre-copy、VM状态转移、post-copy及VM和服务状态](../gallery/assets/parma-ditam-2024-zero-copy-vm-F1-00f266bbc1d2bd15.png)](../gallery/papers/parma-ditam-2024-zero-copy-vm.md#f1)

*样本外原图 · ZeroCopy-VM · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2024-zero-copy-vm.md#f1) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf#page=3)*

**先看图：** VM处于Running是否意味着服务无降级？图中的段宽能读秒数吗？

<details><summary>核对答案与画法</summary>

§2.1/F1：pre-copy源端继续跑但复制争用，服务brownout；VM state transfer先暂停再恢复，构成blackout；post-copy客户机在目标运行，但未迁移页缺失可能再造成brownout。不同阶段画为相对顺序，宽度没有实际时标。总迁移时长、源端释放延迟与客户机暂停不是同一指标。

**选图建议：** 把服务状态和VM状态分为独立两行，并用跨主机箭头区分主动发送和按需请求；性能时长留给带单位的实测图。

</details>

### F2：ThymesisFlow物理节点与软件/硬件接口

[![Borrower及Lender IBM IC922、OpenCAPI和AlphaData 9V3互连、NUMA与用户态映射接口](../gallery/assets/parma-ditam-2024-zero-copy-vm-F2-70973b1cf93a0a81.png)](../gallery/papers/parma-ditam-2024-zero-copy-vm.md#f2)

*样本外原图 · ZeroCopy-VM · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2024-zero-copy-vm.md#f2) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf#page=5)*

**先看图：** 100Gb/sec是否是测得的VM迁移速率？NUMA16是不是目标CPU本地内存？

<details><summary>核对答案与画法</summary>

§3/F2：两台POWER9服务器分别连接OpenCAPI FPGA，图示100Gb/s铜缆为互连标称，非实际迁移吞吐。借用方可将远端内存暴露为额外无CPU NUMA节点或mmap字符设备；论文共享模式实际用memory-mapped file，不代表图上所有接口同时使用。紫红内存表示可共享资源，逻辑peer-to-peer不同于独立内存池。未部署CXL。

**选图建议：** 并列两个节点画硬件边界和软件可见接口，明确借用方向、介质与标称带宽；实机可选接口和当前启用项用文字区分。

</details>

### F4：迁移中的页表状态与三步后台复制

[![远端与本地内存、host page table中三类页面、guest应用访问及复制/映射箭头](../gallery/assets/parma-ditam-2024-zero-copy-vm-F4-afcf0ef6e814d9ee.png)](../gallery/papers/parma-ditam-2024-zero-copy-vm.md#f4)

*样本外原图 · ZeroCopy-VM · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2024-zero-copy-vm.md#f4) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf#page=7)*

**先看图：** 未迁移页都必须由网络页错误取回吗？zero-copy完成后还可能有远端页吗？

<details><summary>核对答案与画法</summary>

§4.1–4.3/F4：待迁移页可经ThymesisFlow直接字节寻址，迁移中的页先write-protect，写访问出现EAGAIN等待重试；后台线程复制到本地后重映射并恢复写权限。绿色为已迁移本地访问、橙为远端、黄色为迁移中失败/重试、紫为页复制、虚线页表操作。CPU寄存器与设备状态仍由QEMU网络传输；启用后台post-copy最终全本地，cpu-only模式则全部留远端。零拷贝是免pre-copy、立即可访问的迁移范式，不等于所有数据从不移动。

**选图建议：** 机制图把页面状态、应用访问与后台数据移动用不同颜色和箭头区分，并保留实际写保护重试这一异常路径。

</details>

<a id="case-gpu-memalloc"></a>
## 238. GPU-MemAlloc：同一分析报告如何支撑不同分配路径与实验设计

F1画工具一次性分析→后续运行内存池优化，F2画对照实验输入和三类指标，不是GPU微架构。

### F1：XeroZerox分析与内存池优化流程

[![分析报告、UM/ZC单池、传统分配双池、API拦截与条件分支](../gallery/assets/parma-ditam-2025-gpu-memalloc-F1-0c8b53bba709df0f.png)](../gallery/papers/parma-ditam-2025-gpu-memalloc.md#f1)

*样本外原图 · GPU-MemAlloc · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2025-gpu-memalloc.md#f1) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.1/OASIcs.PARMA-DITAM.2025.1.pdf#page=6)*

**先看图：** 黄色框是不同物理硬件吗？为什么UM/ZC的CUDA复制请求直接返回成功？

<details><summary>核对答案与画法</summary>

§4/F1：初次执行分析库通过函数interposition关联Host/Device变量、计算最大内存等，报告供后续优化运行在初始化期预分配。UM/ZC一池，首个配对变量分配并记录匹配，后续返回池指针，原显式copy调用被忽略；传统路径新增Host/Device分别预分配，保留copy语义。深蓝为原工具，黄色为公平比较新增支持，不是地址空间的物理颜色。没有显式copy不等于硬件零流量，也不证明任意输入都满足此前分析出的空间上界。

**选图建议：** 软件流程图用阶段、报告和分支标明离线预处理与部署时行为；区分逻辑池和实际物理存储。

</details>

### F2：分配方法与三类实验评估指标

[![traditional、XeroZerox三种路径、ScatterAlloc进入kernel/code/temporal指标，时间重复500次](../gallery/assets/parma-ditam-2025-gpu-memalloc-F2-b480d7dc11a1a4d9.png)](../gallery/papers/parma-ditam-2025-gpu-memalloc.md#f2)

*样本外原图 · GPU-MemAlloc · 物理 p10 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2025-gpu-memalloc.md#f2) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.1/OASIcs.PARMA-DITAM.2025.1.pdf#page=10)*

**先看图：** 500 times对应500个不同benchmark还是同一输入重复？三个指标框是否表示GPU执行顺序？

<details><summary>核对答案与画法</summary>

§5/6.1–6.2/F2：传统未优化为基线，与XeroZerox传统/UM/ZC和ScatterAlloc对照；kernel静态特征（cache hit/shared memory/coalescence）、代码特征（分配/复制/数据量）和动态时间（overall、kernel、memory、API）是并列统计类别，非硬件流水。每种benchmark同输入重复500次计算均值和标准差，不能当500种输入或WCET覆盖。Rodinia中13/23运行错误或崩溃；NSight Compute对部分benchmark无kernel数据且leukocyte存在异常L2 hit rate，选择结论须限于可测样本。

**选图建议：** 实验方法图把控制变量、指标类别、重复次数与缺失情况写清楚，再用数据图呈现比较，不把评估指标误画为硬件组件。

</details>
