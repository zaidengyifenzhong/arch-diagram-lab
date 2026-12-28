# Concorde: Fast and Accurate CPU Performance Modeling with Compositional Analytical-ML Fusion

[返回图集](../README.md) · Concorde

研究对象：CPU微架构性能预测的资源级解析特征、离线预计算和轻量ML（样本外）。

[精确PDF](https://arxiv.org/pdf/2503.23076v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2503.23076v1) · [DOI](https://doi.org/10.48550/arXiv.2503.23076)。15页，2,829,870 字节，SHA-256 `4a94d9e2a209d036c9278352524c901c712afbec372349e45e72f450e9bd4f0a`；PDF不随库发布。

[F2](#f2) · [F3](#f3)。

精确 arXiv v1 页面声明 CC BY 4.0。正式会议 ISCA 2025 DOI 10.1145/3695053.3731037 独立定位，不混用会议 PDF 或其他版本。F2–F3 是性能预测器数学结构与离线/在线流程，不是 CPU 流水线硬件结构；F1 和 F4–F17 为含模型结果或实证证据的图，应作为独立实验轨道分析，不混入本页非实验图原图。

## F2

**非实验图 · 解析资源模型与机器学习组合预测结构**

![程序x、架构参数p、各资源分析模型A、性能分布特征z′ 与轻量ML输出CPI](../assets/arxiv-2025-concorde-F2-782fa4a015b1b50a.png)

[原文物理 p3](https://arxiv.org/pdf/2503.23076v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-concorde)。

§2/F2：每个解析模型 A_i 针对一个资源生成吞吐上界并转换为分布特征，架构参数 p 与这些性能特征共同输入 ML 模型，输出 CPI。§2明确分布特征丢失跨时间序列联合行为；独立上界也忽略资源相互作用。图内曲线是特征的概念表示，无定量轴，不是实机时间线或精度证据。F1 才展示有数据的两个示例，参考值来自作者模拟器而非硬件测量。

署名：Arash Nasr-Esfahany、Mohammad Alizadeh、Victor Lee、Hanna Alam、Brett W. Coon、David Culler、Vidushi Dadu、Martin Dixon、Henry M. Levy、Santosh Pandey、Parthasarathy Ranganathan、Amir Yazdanbakhsh. Concorde: Fast and Accurate CPU Performance Modeling with Compositional Analytical-ML Fusion. arXiv 2503.23076v1. DOI: https://doi.org/10.48550/arXiv.2503.23076. Source: https://arxiv.org/pdf/2503.23076v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2503.23076v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 模拟器近似预测流程的离线预计算与在线选择**

![DynamoRIO轨迹、Concorde trace、离线解析模型和性能分布、在线选择与ML CPI](../assets/arxiv-2025-concorde-F3-de5658fe96495041.png)

[原文物理 p4](https://arxiv.org/pdf/2503.23076v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-concorde)。

§3/F3：虚线框标记一次性离线处理，DynamoRIO trace先补齐分析信息，逐资源模型预计算分布；在线根据目标架构参数选择对应分布，再与参数一起输入ML模型预测CPI。向左箭头是从已计算特征库取出相应条目而非 CPU 的物理回馈网络。文中具体参考为 proprietary gem5-based cycle-level trace-driven simulator，Table 1 的20项设计参数界定适用空间；查询成本并不包括捕获轨迹和预计算成本，后续 F10 必须分开解读不同阶段。

署名：Arash Nasr-Esfahany、Mohammad Alizadeh、Victor Lee、Hanna Alam、Brett W. Coon、David Culler、Vidushi Dadu、Martin Dixon、Henry M. Levy、Santosh Pandey、Parthasarathy Ranganathan、Amir Yazdanbakhsh. Concorde: Fast and Accurate CPU Performance Modeling with Compositional Analytical-ML Fusion. arXiv 2503.23076v1. DOI: https://doi.org/10.48550/arXiv.2503.23076. Source: https://arxiv.org/pdf/2503.23076v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2503.23076v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## 同版证据图定位（F1、F4–F17 已收录）

- [F1 读图卡](../../docs/experimental-specialized-performance-continued.md#concorde-f1) · [F1 · p3](https://arxiv.org/pdf/2503.23076v1#page=3)：两程序的 400 指令窗口 IPC 上界与参考模拟器 IPC、各资源上界分布。
- [F4 读图卡](../../docs/experimental-specialized-performance-continued.md#concorde-f4) · [F4 · p7](https://arxiv.org/pdf/2503.23076v1#page=7)：训练与测试样本重叠。
- [F5 读图卡](../../docs/experimental-specialized-performance-continued.md#concorde-f5) · [F6 读图卡](../../docs/experimental-specialized-performance-continued.md#concorde-f6) · [F7 读图卡](../../docs/experimental-specialized-performance-continued.md#concorde-f7) · [F8 读图卡](../../docs/experimental-specialized-performance-continued.md#concorde-f8) · [F5–F8 · p8](https://arxiv.org/pdf/2503.23076v1#page=8)：误差散点及分布、分工作负载、程序区域长度和模型对照。
- [F9 读图卡](../../docs/experimental-specialized-performance-continued.md#concorde-f9) · [F10 读图卡](../../docs/experimental-specialized-performance-continued.md#concorde-f10) · [F11 读图卡](../../docs/experimental-specialized-performance-continued.md#concorde-f11) · [F9–F11 · p9](https://arxiv.org/pdf/2503.23076v1#page=9)：长程序采样、预测速度及学习校正。
- [F12 读图卡](../../docs/experimental-specialized-performance-continued.md#concorde-f12) · [F13 读图卡](../../docs/experimental-specialized-performance-continued.md#concorde-f13) · [F14 读图卡](../../docs/experimental-specialized-performance-continued.md#concorde-f14) · [F15 读图卡](../../docs/experimental-specialized-performance-continued.md#concorde-f15) · [F16 读图卡](../../docs/experimental-specialized-performance-continued.md#concorde-f16) · [F17 读图卡](../../docs/experimental-specialized-performance-continued.md#concorde-f17) · [F12–F14 · p10](https://arxiv.org/pdf/2503.23076v1#page=10)、[F15 · p11](https://arxiv.org/pdf/2503.23076v1#page=11)、[F16–F17 · p12](https://arxiv.org/pdf/2503.23076v1#page=12)：组件和训练数据消融、未见程序、架构参数消融及 CPI 归因。

F2/F3 解决预测器结构和执行流程问题，不能代替上述独立数据。请先区分单次在线预测与轨迹分析／模型预计算的时间，再了解论文如何使用参考模拟器定义预测误差。

延伸阅读：[跨论文练习：Concorde 与 OmniSim 如何分别呈现查询速度和端到端时间](../../docs/exercises.md#omnisim-concorde-speed-boundary)。
