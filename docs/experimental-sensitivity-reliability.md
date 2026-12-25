# 可靠性与噪声扫描

[实验图鉴总览](experimental-figures.md) · [参数扫描第一册](experimental-sensitivity.md) · [第二册](experimental-sensitivity-continued.md) · [缩略图](experimental-browse-sensitivity.md#browse-sensitivity-cards)

同样的双对数折线也可能使用不同的噪声模型、误差分母、采样范围和线型含义。这里集中展示同一篇论文的系列原图，练习跨面板核对，而非仅临摹绘图风格。

<a id="bpsf-f5"></a>
## 原图卡：双对数误差曲线：低噪声下性能是否出现平台？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F5：Coprime-BB码的物理误差率与逻辑误差率双对数扫描、虚线LER=p。](../experimental/assets/hpca-2026-bpsf-F5.png)](../experimental/assets/hpca-2026-bpsf-F5.png)

**F5，物理 p6，arXiv:2507.00254v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/README.md#bpsf-f5) · [原文](https://arxiv.org/pdf/2507.00254v3#page=6)。

**先看图：** 左侧误差下降是否仍沿同一斜率？蓝线少了最左边的点，能当作零吗？

<details><summary>核对答案与选图建议</summary>

§V-A 是码容量噪声模型：仅数据比特独立出错，其他操作理想。纵轴为 LER，不是每轮 LER，也不是解码器运行时间。BP 与 BP-OSD 在较低 p 处出现趋平段；蓝线未画在最左采样位置不能补作零或任意外推。§V 默认每点累计至少100个逻辑错误、另有说明除外，误差线省略；图本身未给出各点置信区间。

**数据 → 画法：** 多数量级的概率用双对数折线，采样点用标记；参考线写明等式，未测点留空，不把对数坐标省略值当成零。 对读 [BP-SF F4：条件并行](../gallery/papers/hpca-2026-bpsf.md#f4) 与 [F12：串行迭代代价](experimental-sensitivity-continued.md#bpsf-f12)。

</details>

<a id="bpsf-f6"></a>
## 原图卡：同样的绘图模板，换编码对象后结果还能复制吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F6：BB码容量噪声下四个解码器的双对数误差率曲线。](../experimental/assets/hpca-2026-bpsf-F6.png)](../experimental/assets/hpca-2026-bpsf-F6.png)

**F6，物理 p7，arXiv:2507.00254v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/README.md#bpsf-f6) · [原文](https://arxiv.org/pdf/2507.00254v3#page=7)。

**先看图：** 与 F5 使用同类轴与图例，为什么这里不能继续声称蓝线始终明显优于橙线？

<details><summary>核对答案与选图建议</summary>

§V-A 换用 [[288,12,18]] BB 码，候选集大小从 F5 的8变到20；蓝、橙线接近，正文亦称性能相似。F5、F6 横轴采样范围不同，相似的图形尺寸不代表同一噪声扫描区间。每次解码迭代预算和可完全并行的理论关键路径也不等于实测毫秒。

**数据 → 画法：** 多个研究对象可共用标记与图例；若噪声扫描范围不同，必须保留刻度，并用对照文字指出哪些参数同时变化。 对读 [BP-SF F4：条件并行](../gallery/papers/hpca-2026-bpsf.md#f4) 与 [F12：串行迭代代价](experimental-sensitivity-continued.md#bpsf-f12)。

</details>

<a id="bpsf-f7"></a>
## 原图卡：同名错误率换了分母：每轮还是整个试验？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F7：电路级噪声下BB码每轮逻辑错误率曲线。](../experimental/assets/hpca-2026-bpsf-F7.png)](../experimental/assets/hpca-2026-bpsf-F7.png)

**F7，物理 p7，arXiv:2507.00254v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/README.md#bpsf-f7) · [原文](https://arxiv.org/pdf/2507.00254v3#page=7)。

**先看图：** F6 和 F7 的纵轴为什么不能直接合并成一条曲线？

<details><summary>核对答案与选图建议</summary>

§V-B 噪声加在门和测量操作，误差可在电路传播；经过 d 轮综合提取后，将整个 LER 用式(11) 换算成每轮指标 1−(1−LER)^(1/d)。这不是简单把总 LER 除以 d，也不是单轮独立实测。图例第一个方案写作 BF-SF，而正文描述 BP-SF；保留原图文字，不自行更换。

**数据 → 画法：** 模型或统计口径切换时分面，纵轴直接写每轮、每样本等分母，图注明确换算公式，图例和正文对名。 对读 [BP-SF F4：条件并行](../gallery/papers/hpca-2026-bpsf.md#f4) 与 [F12：串行迭代代价](experimental-sensitivity-continued.md#bpsf-f12)。

</details>

<a id="bpsf-f8"></a>
## 原图卡：颜色、形状相同但线型不同：消融的是调度方式吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F8：同一解码器的实线与蓝虚线采用不同BP更新方案。](../experimental/assets/hpca-2026-bpsf-F8.png)](../experimental/assets/hpca-2026-bpsf-F8.png)

**F8，物理 p7，arXiv:2507.00254v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/README.md#bpsf-f8) · [原文](https://arxiv.org/pdf/2507.00254v3#page=7)。

**先看图：** 两条蓝线是不是同一结果的置信区间？黑虚线又代表什么？

<details><summary>核对答案与选图建议</summary>

图注明确蓝虚线是 flooding BP，其他解码器（包括蓝实线）使用 layered BP；黑虚线是 LER/Round=p 的参照，非置信区间。图例共享蓝色与圆点表示算法身份，而线型另编码更新方案。蓝实线和橙线在低p处接近，蓝虚线明显偏离；不能仅从颜色推断一条蓝线。

**数据 → 画法：** 颜色与标记标方法，线型标独立实现条件；若参照也用虚线，给它独立中性色并在图例注明，不用虚线泛指不确定性。 对读 [BP-SF F4：条件并行](../gallery/papers/hpca-2026-bpsf.md#f4) 与 [F12：串行迭代代价](experimental-sensitivity-continued.md#bpsf-f12)。

</details>

<a id="bpsf-f9"></a>
## 原图卡：噪声扫描与资源预算：低噪声附近接近不等于处处接近

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F9：Coprime-BB码在电路级噪声下的每轮逻辑错误率。](../experimental/assets/hpca-2026-bpsf-F9.png)](../experimental/assets/hpca-2026-bpsf-F9.png)

**F9，物理 p8，arXiv:2507.00254v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/README.md#bpsf-f9) · [原文](https://arxiv.org/pdf/2507.00254v3#page=8)。

**先看图：** 蓝、橙两条曲线是否在整个横轴都与绿色基准相近？

<details><summary>核对答案与选图建议</summary>

§V-B 延续电路级指标但换为 [[154,6,16]] coprime-BB 码。正文指出低 p 时 BP-SF 误差率略高但可比，高 p 区与 BP-OSD 间差距增大。并行执行时约200迭代的关键路径是假设，不是该图测量结果。F5 同码但噪声模型和纵轴不同。

**数据 → 画法：** 显示完整相关参数范围，少用单点结论替代扫描；同码跨不同噪声模型需分面而非直接拼接。 对读 [BP-SF F4：条件并行](../gallery/papers/hpca-2026-bpsf.md#f4) 与 [F12：串行迭代代价](experimental-sensitivity-continued.md#bpsf-f12)。

</details>

<a id="bpsf-f10"></a>
## 原图卡：两条同算法曲线：精度收益有没有成本条件？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F10：Coprime-BB码的不同搜索预算与逻辑错误率。](../experimental/assets/hpca-2026-bpsf-F10.png)](../experimental/assets/hpca-2026-bpsf-F10.png)

**F10，物理 p8，arXiv:2507.00254v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/README.md#bpsf-f10) · [原文](https://arxiv.org/pdf/2507.00254v3#page=8)。

**先看图：** 橙色曲线较低能否独立证明该配置更划算？

<details><summary>核对答案与选图建议</summary>

§V-B 对 [[126,12,10]] 码同时增加两项采样预算。正文给出约3000迭代与最高10000迭代的代价差别；因此橙线表现较好也带有资源成本。横轴是物理误差率，不是迭代数；F12 才将复杂度作为另一轴。

**数据 → 画法：** 同时改变多个超参的系列不要称为单变量消融；在图例列组合参数，另图给成本—质量前沿。 对读 [BP-SF F4：条件并行](../gallery/papers/hpca-2026-bpsf.md#f4) 与 [F12：串行迭代代价](experimental-sensitivity-continued.md#bpsf-f12)。

</details>

<a id="bpsf-f11"></a>
## 原图卡：跨算法推广：新编码类别是否仍有相近的误差曲线？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F11：SHYPS码电路噪声下三种解码器的误差率。](../experimental/assets/hpca-2026-bpsf-F11.png)](../experimental/assets/hpca-2026-bpsf-F11.png)

**F11，物理 p8，arXiv:2507.00254v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/README.md#bpsf-f11) · [原文](https://arxiv.org/pdf/2507.00254v3#page=8)。

**先看图：** 橙、绿两线近乎重合，能说明两个解码器计算代价也相同吗？

<details><summary>核对答案与选图建议</summary>

§V-B 测试另一类 qLDPC 码 SHYPS [[225,16,8]]，图例是 BP-SF、BP1000-OSD10 与 BP1000。这里呈现的是误差率接近，不是相同运行时或硬件占用；正文指出所需并行试验较少，但没有用这幅图量出速度。

**数据 → 画法：** 推广到新对象的图复用方法颜色和轴名称，标题注明对象类别；对近重合系列加差异局部图或表（若有必要）。 对读 [BP-SF F4：条件并行](../gallery/papers/hpca-2026-bpsf.md#f4) 与 [F12：串行迭代代价](experimental-sensitivity-continued.md#bpsf-f12)。

</details>

<a id="bpsf-f17"></a>
## 原图卡：三联图的正交编码：比较方法、编码对象与噪声模型

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F17：(a,b)码容量LER对照、(c)电路级每轮LER。](../experimental/assets/hpca-2026-bpsf-F17.png)](../experimental/assets/hpca-2026-bpsf-F17.png)

**F17，物理 p13，arXiv:2507.00254v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/README.md#bpsf-f17) · [原文](https://arxiv.org/pdf/2507.00254v3#page=13)。

**先看图：** 为什么(a,b)的实线和点线不是 F8 的两种更新方案，(c)的纵轴也不能和(a,b)共享？

<details><summary>核对答案与选图建议</summary>

图注：(a,b) 各自比较两种编码对象，线型区分对象而颜色/标记区分方法；[[72,12,6]] 码在同随机种子下 BP 与 BP-OSD 有相同错误率，两线重合不表示缺测。面板(c) 切换为电路级噪声与每轮 LER，横轴范围也变。黑虚线是各面板对应参照，并非共同的数值数据系列。

**数据 → 画法：** 多因素折线可让色/形编码方法、线型编码对象，用分面区分不可混同的模型和指标；跨图重用颜色时核对每个图例。 对读 [BP-SF F4：条件并行](../gallery/papers/hpca-2026-bpsf.md#f4) 与 [F12：串行迭代代价](experimental-sensitivity-continued.md#bpsf-f12)。

</details>
