# 实验缩略图：参数、规模与负载扫描（第三册）

[返回第二册](experimental-browse-sensitivity-continued.md#browse-sensitivity-cards-continued) · [返回图册分组](experimental-browse.md#browse-experiments) · [按已有数据选图](experimental-selection.md#choose-by-data)

<a id="browse-sensitivity-cards-continued-2"></a>
## 输入、资源与机制参数扫描（第三册）

| 原图与读法 | 原图与读法 |
|---|---|
| **DAAT-MCS F4：checkpoint采集率与测量开销的局部放大**<br>[<img src="../experimental/assets/ecrts-2026-daat-mcs-F4.png" alt="100–100k events/s横轴对数，测量点/趋势线与低频区域放大" width="260">](../experimental/assets/ecrts-2026-daat-mcs-F4.png)<br>[读法](experimental-memory-arbitration.md#daat-mcs-f4) · [署名](../experimental/credits-ecrts-2026-daat-mcs.md#daat-mcs-f4) | 开销曲线用对数采样率覆盖量级，用连接线说明同一数据的局部放大，保留样本点与趋势线；注明单操作与整个测量流程的边界。 |
| **DAAT-MCS F2：读写干扰下响应分布与PMU归一化证据**<br>[<img src="../experimental/assets/ecrts-2026-daat-mcs-F2.png" alt="两行写密集/读密集共运行负载，左1000次响应时间分布，右六指标归一化条形及断轴" width="260">](../experimental/assets/ecrts-2026-daat-mcs-F2.png)<br>[读法](experimental-memory-arbitration.md#daat-mcs-f2) · [署名](../experimental/credits-ecrts-2026-daat-mcs.md#daat-mcs-f2) | 将绝对分布与同一基线的多指标分解并列，清晰保留单位、断轴和不同负载；当多个观测指标共变或反向变化时，画图能支持排除单一解释，而不是证明唯一物理因果。 |
| **DAMA F11：八核混合负载下Duetto的∆扫描**<br>[<img src="../experimental/assets/ecrts-2025-dama-F11.png" alt="setup2下Duetto PF开/关与FCFS和RR归一化IPC" width="260">](../experimental/assets/ecrts-2025-dama-F11.png)<br>[读法](experimental-memory-arbitration.md#dama-f11) · [署名](../experimental/credits-ecrts-2025-dama.md#dama-f11) | 当两套机制扫的是不同控制参数，就分开作图并说明未运行的组合，给出相同目标下的实际资源/延迟代价与系统模型限制。 |
| **DAMA F10：目标平均延迟∆的增量扫描与仲裁器对比**<br>[<img src="../experimental/assets/ecrts-2025-dama-F10.png" alt="atax + high contention下∆增长百分比、DAMA与Duetto，以及FCFS/RR参考线" width="260">](../experimental/assets/ecrts-2025-dama-F10.png)<br>[读法](experimental-memory-arbitration.md#dama-f10) · [署名](../experimental/credits-ecrts-2025-dama.md#dama-f10) | 把优化目标的代价和效果分别表达；明确横轴参数增长比例与性能增长比例，标出基线，另给延迟界如何随参数改变的公式。 |
| **DAMA F9：八核异构任务混合下所需slack扫描**<br>[<img src="../experimental/assets/ecrts-2025-dama-F9.png" alt="八个独立PolyBench任务共存，DAMA PF on/off 与RR、FCFS基线" width="260">](../experimental/assets/ecrts-2025-dama-F9.png)<br>[读法](experimental-memory-arbitration.md#dama-f9) · [署名](../experimental/credits-ecrts-2025-dama.md#dama-f9) | 重画同一参数扫描用于不同负载组合时，保留配置与背景负载差异、分母及范围；以各自达到目标的参数作解释，不把不同S的缩放系数当相同绝对裕量。 |
| **DAMA F8：参数扫描下FCFS模式的时间比例**<br>[<img src="../experimental/assets/ecrts-2025-dama-F8.png" alt="atax案例的PF开/关两条时间比例曲线，横轴同F7的slack系数" width="260">](../experimental/assets/ecrts-2025-dama-F8.png)<br>[读法](experimental-memory-arbitration.md#dama-f8) · [署名](../experimental/credits-ecrts-2025-dama.md#dama-f8) | 对动态模式选择机制同时测量结果指标和内部驻留比例，以一致的参数轴对读；明确驻留分母为时间，不以请求数替代。 |
| **DAMA F7：在高争用背景下扫描slack与系统平均IPC**<br>[<img src="../experimental/assets/ecrts-2025-dama-F7.png" alt="六种前台PolyBench分面，DAMA PF on/off曲线，FCFS/RR水平参照" width="260">](../experimental/assets/ecrts-2025-dama-F7.png)<br>[读法](experimental-memory-arbitration.md#dama-f7) · [署名](../experimental/credits-ecrts-2025-dama.md#dama-f7) | 宽范围参数扫描用共同baseline水平线和明示缩放因子，按workload分面，标记达到目标的参数范围而非只报告最优点。 |
| **DAMA F6：缓存容量×预取缓冲容量的双层对比**<br>[<img src="../experimental/assets/ecrts-2025-dama-F6.png" alt="四种cache大小分面，每面三种benchmark、传统预取及五种side buffer容量" width="260">](../experimental/assets/ecrts-2025-dama-F6.png)<br>[读法](experimental-memory-arbitration.md#dama-f6) · [署名](../experimental/credits-ecrts-2025-dama.md#dama-f6) | 当两个资源维度同时变化时用分面和并列柱，保留各组共同基线定义，必要时附每个分面原始无预取IPC；把配置选点和成本写清。 |

[返回图册分组](experimental-browse.md#browse-experiments) · [返回第二册](experimental-browse-sensitivity-continued.md#browse-sensitivity-cards-continued)
