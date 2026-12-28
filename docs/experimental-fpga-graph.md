# 图计算加速：单卡实测、集群预测与分区失衡

[实验图鉴总览](experimental-figures.md) · [热管理实验](experimental-thermal-management.md)

从图分块的负载代理转到单卡的实测性能，再从各阶段开销推导分布式模型；明示失败、未测与预测。

<a id="fpga-graph-f4"></a>
## 原图卡：FPGA-Graph F4：分数据集加速比、空柱与原始表格的分母核对

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四个图数据集上的OpenMP/GridGraph/cuGraph/Vitis/FPGA加速比分组柱](../experimental/assets/parma-ditam-2024-fpga-graph-F4.png)](../experimental/assets/parma-ditam-2024-fpga-graph-F4.png)

**F4，物理 p10，PARMA-DITAM 2024, OASIcs 116, article 6, exact 12-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2024-fpga-graph.md#fpga-graph-f4) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf#page=10)。

**先看图：** Twitter没有GPU柱是零加速吗？四个面板纵轴上限一样吗？用Table 3能复算所有柱吗？

<details><summary>核对答案与选图建议</summary>

§4/F4与Table 3：按各数据集序列CPU耗时作参照，最右单FPGA柱基本可复算（Twitter 1443/55.6≈25.95）。图中缺cuGraph柱因GPU显存失败，Vitis缺项是未报告，不是零。不同面板各自纵轴上限12/16/30/25；例如LiveJournal图OpenMP=1.8而Table3 27.01/5.49≈4.92，Web-UK GridGraph图8.53而275.44/34.9≈7.89，Twitter GridGraph图11.78而1443/88.5≈16.31；不擅自修图或混用两个版本，必须核对具体分母/实验口径。§3提及提取FPGA kernel执行时间，端到端完整文件预处理/传输是否都计入图的跨平台比较并不明确。

**数据 → 画法：** 加速比柱图注明每组自己的串行基线、时间范围、硬件及失败/未测，附原始秒数表；图表不一致须追溯。

</details>

<a id="fpga-graph-f5"></a>
## 原图卡：FPGA-Graph F5：Hadoop Map占比与预测时长降低

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三个Map时间占比下预计总耗时减少百分比，折线为预测](../experimental/assets/parma-ditam-2024-fpga-graph-F5.png)](../experimental/assets/parma-ditam-2024-fpga-graph-F5.png)

**F5，物理 p10，PARMA-DITAM 2024, OASIcs 116, article 6, exact 12-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2024-fpga-graph.md#fpga-graph-f5) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf#page=10)。

**先看图：** 为什么横轴51、80、90却等距？54%低于还是高于只加速Map 20倍能得到的收益？

<details><summary>核对答案与选图建议</summary>

§3明确无Hadoop集群，F5来自Eq.1计算模型而非多FPGA部署。正文设Map占总时间51%、80%、90%情形，称51%时加速20×可减少54%，80%时84%，90%时超过90%。若仅Map加速20倍且其余耗时不变，简单Amdahl时间减幅分别是0.51×0.95=48.45%，0.80×0.95=76%、0.90×0.95=85.5%，不等于论文预测；Eq.1还含分块/开销/scatter/shuffle/reduce/最慢mapper，图中没有完整参数表，不能确认差值来源或把曲线斜率当连续灵敏度，51/80/90显示为等距类别。

**数据 → 画法：** 把预测与实测分轨标注，注明各项时间模型及假设，数值扫描用真实数值坐标，不能把模型曲线误作实机加速比。

</details>

<a id="fpga-graph-f6"></a>
## 原图卡：FPGA-Graph F6：16个逻辑分块的边数失衡

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![LiveJournal在P=4时Block0–15各自边数柱状图](../experimental/assets/parma-ditam-2024-fpga-graph-F6.png)](../experimental/assets/parma-ditam-2024-fpga-graph-F6.png)

**F6，物理 p11，PARMA-DITAM 2024, OASIcs 116, article 6, exact 12-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2024-fpga-graph.md#fpga-graph-f6) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf#page=11)。

**先看图：** 一个很高的Block0能说明该块耗时也是其他块数十倍吗？是否等于16块FPGA？

<details><summary>核对答案与选图建议</summary>

§2.1/F6：LiveJournal P=4得到P²=16个逻辑边块，Block0边数远大于其它块，作者据此指出负载失衡。边数是工作量代理，不能直接推导各mapper时延或通信量；真实运行还取决于顶点度、访存、传输及调度。纵轴采用科学计数，显示精度使若干tick重复（4E+7、3E+7等），勿从像素读精确值。F1样例失衡→F6真实规模边数验证→Eq.1最慢mapper决定一轮Map阶段；无集群实测。

**数据 → 画法：** 负载均衡诊断优先画逐分区边数，配实际分区耗时及数据转移，明确逻辑分区不代表硬件实例。

</details>
