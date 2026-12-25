# 参数、规模与负载扫描（续）

[实验图鉴总览](experimental-figures.md) · [第一册](experimental-sensitivity.md) · [参数扫描缩略图](experimental-browse.md#browse-sensitivity)

<a id="dcra-f5"></a>
## 原图卡：固定Tile总数时，SRAM容量与带宽配置如何共同变化？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DCRA F5：128与32 tiles/HBM通道，七种SRAM配置的三排相对指标分组柱。](../experimental/assets/arxiv-2023-dcra-F5.png)](../experimental/assets/arxiv-2023-dcra-F5.png)

**F5，物理 p9，arXiv:2311.15443v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#dcra-f5) · [原文](https://arxiv.org/pdf/2311.15443v1#page=9)。

**先看图：** 同样512KB的绿色与橙色柱，是否只改变了SRAM容量？

<details><summary>核对答案与选图建议</summary>

图注与§V-B：全系统固定1024 tiles（32×32），每DCRA chiplet连一个8通道HBM。128 T/C即每通道128 tiles，与32 T/C（每通道32 tiles）相比改变了chiplet数和每tile DRAM带宽；64KB/128 T/C为基线1。三排分别相对TEPS、TEPS/W、TEPS/$。图中各应用仅标R25，正文另有跨R22/R25几何均值描述，不能把后者数值直接当图中Geo。较大SRAM可能提高缓存命中并减少DRAM流量，但图未给出独立命中率或实测带宽。F1的256KB剖面非图中所有配置。

**数据 → 画法：** 离散双变量用一致颜色/纹理的分组柱，分面表示三种指标；固定总规模不等于固定带宽或成本，不可用单因素因果解释。 对读 [DCRA F1/F2/F3/F12](design-organization.md#dcra-hierarchical-torus-package)。

</details>

<a id="dcra-f7"></a>
## 原图卡：频率翻倍后吞吐是否仍线性增长？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DCRA F7：四档PU频率，WK/R22分组的吞吐和能效柱状图。](../experimental/assets/arxiv-2023-dcra-F7.png)](../experimental/assets/arxiv-2023-dcra-F7.png)

**F7，物理 p9，arXiv:2311.15443v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#dcra-f7) · [原文](https://arxiv.org/pdf/2311.15443v1#page=9)。

**先看图：** 2GHz比1GHz高一倍，Geo两柱是否也相差一倍？

<details><summary>核对答案与选图建议</summary>

图注与§V-B/C：64×64 tiles，每tile 1 PU、512KB SRAM；250MHz基准1，四档PU频率。正文指出性能到1GHz近线性，多数应用之后趋于饱和；2GHz相对1GHz的Geo提升38%，并非相对250MHz仅38%；WCC的R22仍近线性，不能说所有应用均饱和。能效下排纵轴截断约0.75而非0，柱高不可直接当比例；性能、能效均为模型结果，并非芯片DVFS测量。预硅最高频率需要硬件设计支持。

**数据 → 画法：** 多档离散配置用分组柱，标注归一化基准和固定资源，保留不同负载的反例；同类性能增长可用参照线辅助，但不把相对频率等同于实测时间。 对读 [DCRA F1/F2/F3/F12](design-organization.md#dcra-hierarchical-torus-package)。

</details>
