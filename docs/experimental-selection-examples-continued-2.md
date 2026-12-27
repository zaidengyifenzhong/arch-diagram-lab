# 实验选图矩阵：更多原图范例（第三册）

[返回选图矩阵](experimental-selection.md#choose-by-data) · [上一册](experimental-selection-examples-continued.md)

按数据与问题查找已收录原图及标注的原文链接，保留原有读法。

| 我有什么数据 | 我要回答什么／先尝试什么表达 | 可直接看原图 |
|---|---|---|
| CoordFlow F3：A2A并发与三round P2P的端口实测带宽 | 按拓扑分面、相同流量配对方式并用真实测得链路率作参照；明确每port、方向与聚合口径。 | [CoordFlow F3](experimental-network-interconnect.md#coordflow-f3) |
| CoordFlow F4：单流及并发下每端口带宽与饥饿 | 按端口方向分组、叠色显示不同流但同时说明观测窗口，尤其延后执行的流不可混入同期吞吐。 | [CoordFlow F4](experimental-network-interconnect.md#coordflow-f4) |
| CoordFlow F5：单GPU流对与D2D速率扫描 | 先用最小流对隔离竞争，再扫并发强度，绘制无损参考和实测偏离；把测量事实与猜测的微结构原因分开。 | [CoordFlow F5](experimental-network-interconnect.md#coordflow-f5) |
| CoordFlow F6：传输可提前完成的余量与重载时长 | 同文用分布表达不同任务紧迫性、用对数绝对值表达时间尺度差；明确两个时间的起止，勿把余量等同拷贝持续时间。 | [CoordFlow F6](experimental-network-interconnect.md#coordflow-f6) |
| CoordFlow F7：逐MoE层计算与通信重叠组成 | 画互斥时间状态比直接相加compute time和transfer time更能解释整体延迟；要比较整个系统还需端到端图与完整配置。 | [CoordFlow F7](experimental-network-interconnect.md#coordflow-f7) |
| CoordFlow F14：专家卸载随负载的TTFT/TBT加速比 | 同一指标分面按硬件与负载，保持基准线并标分母和各图轴范围；若跨机器绝对比较，应另外报告绝对latency。 | [CoordFlow F14](experimental-network-interconnect.md#coordflow-f14) |
| CoordFlow F15：KV卸载随返回会话到达率的加速比 | 保持组图视觉一致但明确归一基准及输入量定义改变；不要把不同workload和服务指标的speedup直接拼接比较。 | [CoordFlow F15](experimental-network-interconnect.md#coordflow-f15) |
| CoordFlow F16：EPLB负载变化与阶段时延加速比 | 对设备间争用使用与跨流实验相同的分面结构，独立描述触发周期和归一口径，保留非单调结果。 | [CoordFlow F16](experimental-network-interconnect.md#coordflow-f16) |
| CoordFlow F17：上下文长度扫描的prefill速度 | 固定批量后按输入tokens扫描，对每种拓扑展示基准及不同传输方法；不把prefill指标泛化为端到端生成。 | [CoordFlow F17](experimental-network-interconnect.md#coordflow-f17) |
| CoordFlow F18：D2D与Host链路效率独立对照 | 单独画链路效率，与应用延迟对读能识别带宽和重叠贡献；明确分母变化及不适用类别。 | [CoordFlow F18](experimental-network-interconnect.md#coordflow-f18) |
| CoordFlow F19：时间共享、优先抢占、zero-idle累加消融 | 累加消融以一致基准显示时延、注明不适用项；别将缺柱当0或累加百分比当相加独立贡献。 | [CoordFlow F19](experimental-network-interconnect.md#coordflow-f19) |
| CoordFlow F20：卸载比例与专家再平衡周期的绝对TTFT | 敏感性分面按各自参数含义和单位，绝对秒用于评估操作区间；注记不适用方法与固定的拓扑。 | [CoordFlow F20](experimental-network-interconnect.md#coordflow-f20) |
| KANtables F2：等模型内存预算的测试RMSE曲线 | 双对数展示多个数量级内存和误差，标各自归一参考及模型数据内存范围；图旁说明对照族的遗漏与后续反例。 | [KANtables F2](experimental-specialized-performance-continued.md#kantables-f2) |
| KANtables F3：误差—单次调用延迟Pareto前沿 | 用Pareto前沿呈现可选方案的两指标取舍；注明候选如何筛选、实测延迟统计、数据划分，勿当时序曲线。 | [KANtables F3](experimental-specialized-performance-continued.md#kantables-f3) |
| KANtables F4：固定模型变输入维数的对照与阈值 | 固定模型只改变自由度，画独立划分及均值、注明胜利阈值的分母换算；用后续反例说明适用边界。 | [KANtables F4](experimental-specialized-performance-continued.md#kantables-f4) |
| KANtables F5：三个嵌入平台的误差—时延Pareto前沿 | 跨平台Pareto分面标题明确频率、向量化及模型位置；若比较硬件差异需另匹配软件、存储和运行条件。 | [KANtables F5](experimental-specialized-performance-continued.md#kantables-f5) |
| KANtables F6：匹配目标误差后节省的模型内存 | 在固定目标质量后画横向dot-range及对数内存比；缺失值不画0，并说明均值范围和未达到目标的方案。 | [KANtables F6](experimental-specialized-performance-continued.md#kantables-f6) |
