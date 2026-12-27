# 实验缩略图：时间和验证（续）

[返回图册分组](experimental-browse.md#browse-experiments) · [按已有数据选图](experimental-selection.md#choose-by-data)

<a id="browse-time-continued"></a>
## 运行期间何时出现变化？（续）

[时间图第一册](experimental-browse.md#browse-time)

| 原图与读法 | 比较边界 |
|---|---|
| **RampMeter F9：暂时burst结束后的goodput恢复对比**<br>[<img src="../experimental/assets/arxiv-2026-rampmeter-F9.png" alt="会话/单次请求两trace，no burst与burst限/不限KV，阴影burst" width="260">](../experimental/assets/arxiv-2026-rampmeter-F9.png)<br>[读法](experimental-inference-serving.md#rampmeter-f9) · [署名](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f9) | 对齐突发背景与恢复轨迹，标goodput合格条件、窗口和无限资源反事实；不能把达标吞吐为零等同服务完全停止。 |
| **RampMeter F5：短burst恢复常数和KV满载后的线性排队**<br>[<img src="../experimental/assets/arxiv-2026-rampmeter-F5.png" alt="左模型/测点秒对ρ，右backlog归一百分比随时间" width="260">](../experimental/assets/arxiv-2026-rampmeter-F5.png)<br>[读法](experimental-inference-serving.md#rampmeter-f5) · [署名](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f5) | 恢复图用模型常数与真实时间轨迹配对，标clear定义、起始backlog和是否命中容量限制。 |
| **MIA F10：三条实际业务请求事件轨迹**<br>[<img src="../experimental/assets/arxiv-2026-mia-advisor-F10.png" alt="enqueue、lookup、GET API区段、first engine token，0.463/0.481/2.057s" width="260">](../experimental/assets/arxiv-2026-mia-advisor-F10.png)<br>[读法](experimental-inference-serving.md#mia-f10) · [署名](../experimental/credits-arxiv-2026-mia-advisor.md#mia-f10) | 事件条带放同一时间原点，区分区间与瞬时marker，明确末事件含义；示例不代替汇总样本统计。 |
| **PerfGuard F16：局部修复与重新调优的触发**<br>[<img src="../experimental/assets/arxiv-2026-perfguard-F16.png" alt="10→75%负载切换，p95与witness时间序列及retune区间" width="260">](../experimental/assets/arxiv-2026-perfguard-F16.png)<br>[读法](experimental-distributed-verification.md#perfguard-f16) · [署名](../experimental/credits-arxiv-2026-perfguard.md#perfguard-f16) | 用持续越阈值与重新调优区段表达二级控制环，缺失与真实零值视觉区分。 |
| **PerfGuard F15：qdisc动态切换前后与单次事件轨迹**<br>[<img src="../experimental/assets/arxiv-2026-perfguard-F15.png" alt="左平均/p99 FCT分面，右工作负载变化后的mean FCT和witness" width="260">](../experimental/assets/arxiv-2026-perfguard-F15.png)<br>[读法](experimental-distributed-verification.md#perfguard-f15) · [署名](../experimental/credits-arxiv-2026-perfguard.md#perfguard-f15) | 配汇总和单次轨迹，标事件、对象和统计单位ms/s、触发条件与断轴。 |
| **PerfGuard F11：单次PELT修复状态和witness动态**<br>[<img src="../experimental/assets/arxiv-2026-perfguard-F11.png" alt="左half-life(ms)时间轨迹，右witness阈值，结束标签27.8/34.9/48.3s" width="260">](../experimental/assets/arxiv-2026-perfguard-F11.png)<br>[读法](experimental-distributed-verification.md#perfguard-f11) · [署名](../experimental/credits-arxiv-2026-perfguard.md#perfguard-f11) | 将调参实际动作和反馈分面，标完成时刻及默认参照，不把参数单位和任务时长混同。 |

[返回图册分组](experimental-browse.md#browse-experiments) · [按已有数据选图](experimental-selection.md#choose-by-data)

<a id="browse-validation-continued"></a>
## 预测是否准确，参照是谁？（续）

[验证图第一册](experimental-browse.md#browse-validation)

| 原图与读法 | 比较边界 |
|---|---|
| **RampMeter F7：生产trace会话calls分布与单session时序**<br>[<img src="../experimental/assets/arxiv-2026-rampmeter-F7.png" alt="左两trace calls/session CDF，右各一session prefix/new input/output条" width="260">](../experimental/assets/arxiv-2026-rampmeter-F7.png)<br>[读法](experimental-inference-serving.md#rampmeter-f7) · [署名](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f7) | 将工作负载输入分布与一条可解释轨迹同页呈现，注明样本数和逻辑数据量/实际计算差异。 |
| **RampMeter F3：decode step model与op-level kernel实测**<br>[<img src="../experimental/assets/arxiv-2026-rampmeter-F3.png" alt="三模型32K context，α+βB+f(B)堆叠拟合与实测点、HBM容量红线" width="260">](../experimental/assets/arxiv-2026-rampmeter-F3.png)<br>[读法](experimental-inference-serving.md#rampmeter-f3) · [署名](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f3) | 组件拟合堆叠与实测散点叠加，标拟合/测量来源、容量限制和误差评估集合。 |
| **MIA F8：五次独立服务运行重复性**<br>[<img src="../experimental/assets/arxiv-2026-mia-advisor-F8.png" alt="固定A1009B Terminal40 JPS .030，两指标五run序号" width="260">](../experimental/assets/arxiv-2026-mia-advisor-F8.png)<br>[读法](experimental-inference-serving.md#mia-f8) · [署名](../experimental/credits-arxiv-2026-mia-advisor.md#mia-f8) | 重复性用run散点或配对标记，若连线要注明序号非时间，保留异常/反例并避免自称CI。 |
| **SelfSamplingGVR F10：跨GPU实测速比和两种模型MAPE**<br>[<img src="../experimental/assets/arxiv-2026-self-sampling-gvr-F10.png" alt="左相对B200四种B/N分组，右四GPU clock与active SM×clock MAPE" width="260">](../experimental/assets/arxiv-2026-self-sampling-gvr-F10.png)<br>[读法](experimental-specialized-performance.md#selfsamplinggvr-f10) · [署名](../experimental/credits-arxiv-2026-self-sampling-gvr.md#selfsamplinggvr-f10) | 实测速比和预测误差分面，注明相对基线、聚合口径、独立硬件参考和配对连接线语义。 |
| **SelfSamplingGVR F8：边界bin占用CDF和首轮admission CDF**<br>[<img src="../experimental/assets/arxiv-2026-self-sampling-gvr-F8.png" alt="左log候选bin size的4CDF，右3K条件admitted/K分布" width="260">](../experimental/assets/arxiv-2026-self-sampling-gvr-F8.png)<br>[读法](experimental-specialized-performance.md#selfsamplinggvr-f8) · [署名](../experimental/credits-arxiv-2026-self-sampling-gvr.md#selfsamplinggvr-f8) | 并列CDF时明确样本筛选、分母、单位/对数轴、关键资格阈值，并用实际耗时核对局部规模改进。 |
| **PerfGuard F12：不满足归因及相关性的witness反例**<br>[<img src="../experimental/assets/arxiv-2026-perfguard-F12.png" alt="90% Redis负载，tuning/post-tuning p95柱，右witness-p95散点分面" width="260">](../experimental/assets/arxiv-2026-perfguard-F12.png)<br>[读法](experimental-distributed-verification.md#perfguard-f12) · [署名](../experimental/credits-arxiv-2026-perfguard.md#perfguard-f12) | 反例验证用witness与实际指标的联合散点，明确错误信号/错误动作两种独立干预及断轴。 |

[返回图册分组](experimental-browse.md#browse-experiments) · [按已有数据选图](experimental-selection.md#choose-by-data)
