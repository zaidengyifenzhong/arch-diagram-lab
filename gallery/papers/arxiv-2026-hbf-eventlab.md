# HBF-EventLab: A Discrete-Event Simulator for Studying Host-Device Coordination in High Bandwidth Flash

[返回图集](../README.md) · HBF-EventLab · arXiv v1 · 样本外补充

研究对象：HBF 目标硬件层级、host–device 协同与事务级离散事件模拟（样本外）。精确来源：arXiv:2611.19861v1, 15 November 2026, 15-page preprint。

[固定 PDF](https://arxiv.org/pdf/2611.19861v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2611.19861v1) · [DOI](https://doi.org/10.48550/arXiv.2611.19861)。PDF 1,553,714 字节，SHA-256 `c4633bbfcca2a5fdf80d8d8e5bd929540e68fcf75c64e87fa3598c4981760a21`；PDF 不随库发布。

[图号导航：F1 目标物理组织](#f1) · [F2 模拟功能](#f2) · [F3 地址映射](#f3) · [F4 资源寿命](#f4) · [F5 Host 策略](#f5) · [F6 读窗口与 NAND 策略](#f6) · [F8 地址交织](#f8)

## F1

**非实验图 · 通道内逻辑单元与 HBF 目标物理层次**

![HBF-EventLab F1：4 KiB channel-local DLU、Core Die、TSV、NAND Die/Bank/Block/Page 与 Base Die。](../assets/arxiv-2026-hbf-eventlab-F1-9c342e18e57ed9f2.png)

[原文物理 p2](https://arxiv.org/pdf/2611.19861v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#hbf-eventlab-target-model)

§2.1（a）DLU(c,n)是 channel-local 4 KiB，64 个64 B fragment；（b）画的是 OCP v0.7.0 的物理组织示意，Base Die、Core Die 堆栈与 TSV、NAND Die/Bank/Block/Page，两个图的框不能当作逻辑到物理的一一映射。Host UCIe Channel 与 Core Die Channel 不同，Base Die 内部还维护 Bank Cache。图没给具体请求映射、Bank 排队时间或已实测带宽；§3.2 才规定参考布局。

署名：Ziqing Mei, Yiwei Huang, Zhiyi Zeng, Yuhao Xiao, Pu Pang, Quan Chen, Deze Zeng, Minyi Guo. HBF-EventLab: A Discrete-Event Simulator for Studying Host-Device Coordination in High Bandwidth Flash. Version: arXiv:2611.19861v1, 15 November 2026, 15-page preprint. DOI: https://doi.org/10.48550/arXiv.2611.19861. Source: https://arxiv.org/pdf/2611.19861v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from exact arXiv v1 PDF at 432 dpi; diagram, labels and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[366, 82, 511, 280]` PDF点；432 dpi；870×1188；PNG SHA-256 `9c342e18e57ed9f2d49a6c8d60d3cf97d379f76b6ce2140fb1d0ff4f8f0b57c5`。

## F2

**非实验图 · 单 Host Channel 的模拟功能、策略注入及反馈闭环**

![HBF-EventLab F2：Host splitter/send queue、接收缓存、写组装、读控制与窗口、NAND 调度及 P1–P4 反馈。](../assets/arxiv-2026-hbf-eventlab-F2-ffcdf8421ff3c7c8.png)

[原文物理 p4](https://arxiv.org/pdf/2611.19861v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#hbf-eventlab-target-model)

§3.1 明确 F2 的框是事务级模拟功能组件，不是硬件划分。P1 发送、P2 释放读窗口、P3 选择 NAND 操作、P4 选择响应是策略接口，不能读成固定四级物理流水。命令被设备正式接收即占 credit，甚至后续组装检查失败也占到响应交付；未接收的 handoff 不占。可恢复错误从响应处理返回发送队列，代表需要 retry/replay 的条件反馈，不能从虚线长度推出时延。通道请求/响应各有序列化、传播和有限缓冲；Core Die Channel 被理想化无额外争用延迟；模型排除 AXI 握手、UCIe flit、单元物理和 ECC，未按物理 HBF 校准。

署名：Ziqing Mei, Yiwei Huang, Zhiyi Zeng, Yuhao Xiao, Pu Pang, Quan Chen, Deze Zeng, Minyi Guo. HBF-EventLab: A Discrete-Event Simulator for Studying Host-Device Coordination in High Bandwidth Flash. Version: arXiv:2611.19861v1, 15 November 2026, 15-page preprint. DOI: https://doi.org/10.48550/arXiv.2611.19861. Source: https://arxiv.org/pdf/2611.19861v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from exact arXiv v1 PDF at 432 dpi; diagram, labels and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[104, 82, 508, 252]` PDF点；432 dpi；2424×1020；PNG SHA-256 `ffcdf8421ff3c7c8a32ec49fb1b894d5e0e95336a2d74a586fc8167e50eee065`。


## F3

**非实验图 · 全局地址、通道内 DLU 和物理块解析**

![HBF-EventLab F3：全局请求、通道交织、DLU、名义位置、映射记录和物理块。](../assets/arxiv-2026-hbf-eventlab-F3-061a63e19d8f1a86.png)

[原文物理 p6](https://arxiv.org/pdf/2611.19861v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#hbf-eventlab-address-lifetimes)

§3.2 四个框依次变换地址身份，而不是四级媒体执行流水。4 KiB Global request 可能因交织分散到多个 Channel 和 DLU；不同 Global request 的片段也可拼成同一 channel-local DLU。参考布局先遍历 Bank 和 die，再前进 Page 与 Block；Logical Block 保留 Host 地址及顺序状态，Nominal Slot 是默认位置，Physical Block 是经映射记录解析后的实际资源。更换同 Bank 的 spare 可改变实际目标而不改变逻辑地址。箭头不表达每步延迟、传输量或实际物理布线。

署名：Ziqing Mei, Yiwei Huang, Zhiyi Zeng, Yuhao Xiao, Pu Pang, Quan Chen, Deze Zeng, Minyi Guo. HBF-EventLab: A Discrete-Event Simulator for Studying Host-Device Coordination in High Bandwidth Flash. Version: arXiv:2611.19861v1, 15 November 2026, 15-page preprint. DOI: https://doi.org/10.48550/arXiv.2611.19861. Source: https://arxiv.org/pdf/2611.19861v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 3 cropped from exact arXiv v1 PDF at 432 dpi; diagram, labels and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[108, 88, 503, 174]` PDF点；432 dpi；2370×516；PNG SHA-256 `061a63e19d8f1a86af31270e31013dcd600f04445904b5d483d782449a58dbc7`。


## F4

**非实验图 · 一次成功的分片 DLU 写：三类槽位的不同寿命**

![HBF-EventLab F4：Collecting/Ready/Programming 和 Pending、Host-open、Command credit 寿命。](../assets/arxiv-2026-hbf-eventlab-F4-973e5ab9016de47a.png)

[原文物理 p6](https://arxiv.org/pdf/2611.19861v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#hbf-eventlab-address-lifetimes)

§3.3 与表1：Host-open slot 从首个成功 handoff 到该 DLU 所有已 handoff 写的响应交付；Pending slot 从 context 创建到退役（Ready 等待 Bank 与 Programming 都占用）；每个 command credit 从设备接受到它自己的响应交付。三条线的分母不是相同数量：一个 DLU 内可有多个已接受命令，共享一个 Pending 和 Host-open slot。接受命令也可能后续组装拒绝；组装超时只适用片段缺失阶段，不适用 Ready/Programming。图只画成功示例，横轴无刻度，不足以推导占用时长、最大并发或实际吞吐。

署名：Ziqing Mei, Yiwei Huang, Zhiyi Zeng, Yuhao Xiao, Pu Pang, Quan Chen, Deze Zeng, Minyi Guo. HBF-EventLab: A Discrete-Event Simulator for Studying Host-Device Coordination in High Bandwidth Flash. Version: arXiv:2611.19861v1, 15 November 2026, 15-page preprint. DOI: https://doi.org/10.48550/arXiv.2611.19861. Source: https://arxiv.org/pdf/2611.19861v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from exact arXiv v1 PDF at 432 dpi; diagram, labels and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[337, 240, 540, 390]` PDF点；432 dpi；1218×900；PNG SHA-256 `973e5ab9016de47a22cea954c0950f8633ed61b2131cd15cd2d96e85656d8e72`。


## F5

**非实验图 · Host 发送策略：资格过滤、可替换排序与 handoff 反馈**

![HBF-EventLab F5：P1 eligibility、FCFS/Fill-open、handoff 是否被接受。](../assets/arxiv-2026-hbf-eventlab-F5-b032139bb5248a09.png)

[原文物理 p7](https://arxiv.org/pdf/2611.19861v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#hbf-eventlab-eligibility-policies)

§3.5 两种策略共享同一 eligible set，筛选取决于 release time、依赖、写顺序、恢复状态和 Host-open DLU 容量。FCFS 选最早入队的合格候选，允许绕过不合格项；Fill-open 按已有 open DLU 补片段、replay、enqueue 顺序择优，仅观察 Host handoff/response 记录。handoff 未接收保留旧 enqueue 序号，错误响应后的 retry 才得到新序号。P1 改变到达顺序可能让 Program/Auto Erase 更早合格，但不直接调度或抢占 NAND。二选一策略框不是两个串行硬件模块，图没有周期时刻。

署名：Ziqing Mei, Yiwei Huang, Zhiyi Zeng, Yuhao Xiao, Pu Pang, Quan Chen, Deze Zeng, Minyi Guo. HBF-EventLab: A Discrete-Event Simulator for Studying Host-Device Coordination in High Bandwidth Flash. Version: arXiv:2611.19861v1, 15 November 2026, 15-page preprint. DOI: https://doi.org/10.48550/arXiv.2611.19861. Source: https://arxiv.org/pdf/2611.19861v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 5 cropped from exact arXiv v1 PDF at 432 dpi; diagram, labels and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[355, 234, 521, 476]` PDF点；432 dpi；996×1452；PNG SHA-256 `b032139bb5248a0980675fe6b44177dc7d9bae515d41126dc3e87fe75b7bd1fc`。


## F6

**非实验图 · 读窗口的 OR 触发与非抢占 NAND 调度**

![HBF-EventLab F6：P2 timer/count/Batch OR 释放，P3 独立的 Program/Erase 候选和 Bank 反馈。](../assets/arxiv-2026-hbf-eventlab-F6-4d2d4034288e6bb5.png)

[原文物理 p8](https://arxiv.org/pdf/2611.19861v1#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#hbf-eventlab-eligibility-policies)

§3.4–3.5 第一成员进入空窗口启动 timer，后续 arrivals 不重置；N=0 禁用数量触发，valid Batch 被接受立即关闭窗口（即便转发或缺片错误未形成 NAND 候选）；未接受命令不改变窗口。释放授予调度资格，不要求全部读一起完成，合法缓存命中还可提前离窗。Program/Erase 独立进入 P3，不经过 P2；Sense 要检查 Bank、Cache slot 与依赖，FCFS 与 read-priority 选择合格操作，均非抢占，且同 Bank 的 Sense 保序。完成释放 Bank 后才重检，图的回边是事件反馈而非固定循环时钟。P4 返回仲裁另管 response，不在图内；本图亦不证明优先读总会改善延迟，F11 展示非抢占反例。

署名：Ziqing Mei, Yiwei Huang, Zhiyi Zeng, Yuhao Xiao, Pu Pang, Quan Chen, Deze Zeng, Minyi Guo. HBF-EventLab: A Discrete-Event Simulator for Studying Host-Device Coordination in High Bandwidth Flash. Version: arXiv:2611.19861v1, 15 November 2026, 15-page preprint. DOI: https://doi.org/10.48550/arXiv.2611.19861. Source: https://arxiv.org/pdf/2611.19861v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 6 cropped from exact arXiv v1 PDF at 432 dpi; diagram, labels and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[90, 85, 258, 397]` PDF点；432 dpi；1008×1872；PNG SHA-256 `4d2d4034288e6bb581c467d26dc37d8e31adbb85827d454fb8bd5de9361db7fd`。


## F8

**非实验图 · 连续片段在不同交织粒度下的计划通道映射**

![HBF-EventLab F8：前256个64 B 输入片段，4级交织粒度与 CH0–CH3 的类别色带。](../assets/arxiv-2026-hbf-eventlab-F8-f6ae8f44705678bd.png)

[原文物理 p10](https://arxiv.org/pdf/2611.19861v1#page=10) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#hbf-eventlab-interleave)

§4.2：横轴是连续输入片段编号 i（每片64 B），不是设备内时间轴；Global address=64i，宿主预定可用时刻为 iΔ。四行分别是64、256、1024、4096 B交织，颜色只标目标通道 CH0–CH3，不是温度、延迟或带宽热图。固定输入大小与 Δ 时，每行前256片共16KiB，每通道分得64片=4KiB一个本地 DLU，覆盖与数据量不变，仅映射及先后位置改变。按式(3)，C=4、k=I/64B，本地 DLU 从首片到末片的计划释放跨度为(255−3k)Δ，先后通道首片相差 kΔ。例如64 B交织 k=1 时跨度252Δ，4096 B交织 k=64 时跨度63Δ；后者让单通道片段集中却增大通道间启动间隔。这是由图与输入模型得到的计划时序，不代表实际抵达或测量值；即使 Δ=0，实际模拟还存在宿主调度、链路和接收等待，设备 assembly timer 从 Pending DLU 创建到集齐64片，且编程另需 erase 完成与 page-order 条件。不能凭条带集中断言总时延更小或证明实际硬件性能；F9 的独立模型结果明确展示成功率与完成时间的不同权衡。

署名：Ziqing Mei, Yiwei Huang, Zhiyi Zeng, Yuhao Xiao, Pu Pang, Quan Chen, Deze Zeng, Minyi Guo. HBF-EventLab: A Discrete-Event Simulator for Studying Host-Device Coordination in High Bandwidth Flash. Version: arXiv:2611.19861v1, 15 November 2026, 15-page preprint. DOI: https://doi.org/10.48550/arXiv.2611.19861. Source: https://arxiv.org/pdf/2611.19861v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 8 cropped from exact arXiv v1 PDF at 432 dpi; every row, categorical color, axis tick and legend retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[320, 84, 557, 156]` PDF点；432 dpi；1422×432；PNG SHA-256 `f6ae8f44705678bd7a75ea5e4bf8e337e7382cc5f5e4ccf8d154bcee78b20c13`。
