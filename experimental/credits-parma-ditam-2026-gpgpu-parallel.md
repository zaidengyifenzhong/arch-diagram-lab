# 实验原图来源与署名 · Accelerating GPGPU Simulation by Strategically Parallelizing the Compute Bottleneck

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

正式出版 PDF 物理 p1 明确 CC BY 4.0；F1 是简化的目标 GPU 抽象模型，不是 GPU 实物布局或宿主仿真线程图。F2、F3 属实验轨。 [许可声明：PDF物理第1页](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.6/OASIcs.PARMA-DITAM.2026.6.pdf#page=1)。 [目标GPU硬件抽象 F1](../gallery/papers/parma-ditam-2026-gpgpu-parallel.md#f1)。

<a id="gpgpu-parallel-f2"></a>
## GPGPU-Parallel F2：GPGPU-Parallel F2：同一负载的宿主运行秒数与周期误差

[原文物理 p9](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.6/OASIcs.PARMA-DITAM.2026.6.pdf#page=9) · [读图与统计边界](../docs/experimental-simulator-validation.md#gpgpu-parallel-f2)

![四个长运行benchmark，左侧顺序与8worker墙钟时间分组柱，右侧目标GPU模拟周期绝对相对误差](assets/parma-ditam-2026-gpgpu-parallel-F2.png)

署名：Jakob Sachs、Tim Lühnen、Sohan Lal。*Accelerating GPGPU Simulation by Strategically Parallelizing the Compute Bottleneck*。[DOI 10.4230/OASIcs.PARMA-DITAM.2026.6](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2026.6)。样本外；13页 [PARMA-DITAM 2026, OASIcs 141, article 6, pp. 6:1–6:13, publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.6/OASIcs.PARMA-DITAM.2026.6.pdf) PDF，不混用其他版本图号及许可。源文件 1,276,117 字节，SHA-256 `c9a09f0d70489482de87e93c69fbd15eb6e735e308ceda543c916d83cd10cb84`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F2图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F2以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="gpgpu-parallel-f3"></a>
## GPGPU-Parallel F3：GPGPU-Parallel F3：宿主线程扩展的峰值与拐点

[原文物理 p10](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.6/OASIcs.PARMA-DITAM.2026.6.pdf#page=10) · [读图与统计边界](../docs/experimental-simulator-validation.md#gpgpu-parallel-f3)

![四条速度比折线，横轴1–32 worker，纵轴相对原顺序版本](assets/parma-ditam-2026-gpgpu-parallel-F3.png)

署名：Jakob Sachs、Tim Lühnen、Sohan Lal。*Accelerating GPGPU Simulation by Strategically Parallelizing the Compute Bottleneck*。[DOI 10.4230/OASIcs.PARMA-DITAM.2026.6](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2026.6)。样本外；13页 [PARMA-DITAM 2026, OASIcs 141, article 6, pp. 6:1–6:13, publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.6/OASIcs.PARMA-DITAM.2026.6.pdf) PDF，不混用其他版本图号及许可。源文件 1,276,117 字节，SHA-256 `c9a09f0d70489482de87e93c69fbd15eb6e735e308ceda543c916d83cd10cb84`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F3图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F3以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
