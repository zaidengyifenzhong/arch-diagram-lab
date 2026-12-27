# 分解、消融与内部指标图册（续）

[返回图册分组](experimental-browse.md#browse-experiments) · [上一册](experimental-browse-analysis.md#browse-components-cards)

<a id="browse-components-cards-continued"></a>
## 分解、消融与内部指标（续）

| 原图与读法 | 数据 → 画法 |
|---|---|
| **Sisyphus F5：六种分支和取指诊断指标分布**<br>[<img src="../experimental/assets/arxiv-2026-sisyphus-F5.png" alt="2列×3行 violin branch direction/BTB/L1I/micro-op cache MPKI及覆盖率，顶端median标签" width="260">](../experimental/assets/arxiv-2026-sisyphus-F5.png)<br>[读法](experimental-specialized-performance.md#sisyphus-f5) · [署名](../experimental/credits-arxiv-2026-sisyphus.md#sisyphus-f5) | 微架构诊断并列分布并直接标中位与计数单位，避免不同结构的事件数、覆盖百分比互相扣减；比较同harness/同模型组合。 |
| **Sisyphus F4：IPC分布与Top-Down槽位分解**<br>[<img src="../experimental/assets/arxiv-2026-sisyphus-F4.png" alt="五工作负载组violin IPC中位、100%堆叠四类slots均值" width="260">](../experimental/assets/arxiv-2026-sisyphus-F4.png)<br>[读法](experimental-specialized-performance.md#sisyphus-f4) · [署名](../experimental/credits-arxiv-2026-sisyphus.md#sisyphus-f4) | 绝对指标分布与组成统计分开，标median/mean及微架构计数分母，不能把slots份额当elapsed time。 |
| **SpikesNeeded F4：实波场到连续激活再到稀疏脉冲**<br>[<img src="../experimental/assets/arxiv-2026-spikes-needed-F4.png" alt="FlatVel-A样本输入70receiver×125steps，conv stem 256通道、encoding LIF脉冲" width="260">](../experimental/assets/arxiv-2026-spikes-needed-F4.png)<br>[读法](experimental-specialized-performance.md#spikesneeded-f4) · [署名](../experimental/credits-arxiv-2026-spikes-needed.md#spikesneeded-f4) | 同样本的输入、中间状态和输出脉冲对齐时间原点，注明纵轴对象变化和阈值编码，示例与跨样本统计区分。 |
| **SpikesNeeded F1：同合成burst输入下的激活稀疏率**<br>[<img src="../experimental/assets/arxiv-2026-spikes-needed-F1.png" alt="同输入、每范式256units，CNN/LSTM/Transformer/SNN连续时空输出，非零比例" width="260">](../experimental/assets/arxiv-2026-spikes-needed-F1.png)<br>[读法](experimental-specialized-performance.md#spikesneeded-f1) · [署名](../experimental/credits-arxiv-2026-spikes-needed.md#spikesneeded-f1) | 多机制热图统一输入时轴及单元数，写非零判据和分母；连接到操作量与独立能耗验证，不从稀疏度直接推功率。 |
| **SFFS F2：量化阶梯与阈值省略分量**<br>[<img src="../experimental/assets/arxiv-2026-sffs-F2.png" alt="左数值扫shifted score与decoded P，右8K/32K 100%堆叠分解valid scores" width="260">](../experimental/assets/arxiv-2026-sffs-F2.png)<br>[读法](experimental-specialized-performance.md#sffs-f2) · [署名](../experimental/credits-arxiv-2026-sffs.md#sffs-f2) | 数值传递曲线与相同输入的组成比联合画，标固定scale、阈值、舍入顺序和百分比分母；分别解释已经零和人为丢弃。 |
| **ROOTRTL F4：学习轨迹中的规则选择频数**<br>[<img src="../experimental/assets/arxiv-2026-root-rtl-F4.png" alt="各表达式重写rule横向频数柱，部分带占比标签" width="260">](../experimental/assets/arxiv-2026-root-rtl-F4.png)<br>[读法](experimental-specialized-performance.md#rootrtl-f4) · [署名](../experimental/credits-arxiv-2026-root-rtl.md#rootrtl-f4) | 规则频数用水平条容纳长标签并明确计数对象，将操作分布与单独因果收益/综合QoR区别展示。 |

[返回图册分组](experimental-browse.md#browse-experiments)
