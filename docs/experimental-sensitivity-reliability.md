# 可靠性与噪声扫描

[实验图鉴总览](experimental-figures.md) · [参数扫描第一册](experimental-sensitivity.md) · [第二册](experimental-sensitivity-continued.md) · [缩略图](experimental-browse-sensitivity.md#browse-sensitivity-cards) · [新增参数、性能与资源取舍](experimental-tradeoffs.md)

同样的双对数折线也可能使用不同的噪声模型、误差分母、采样范围和线型含义。这里集中展示同一篇论文的系列原图，练习跨面板核对，而非仅临摹绘图风格。

<a id="bpsf-f5"></a>
## 原图卡：双对数误差曲线：低噪声下性能是否出现平台？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F5：Coprime-BB码的物理误差率与逻辑误差率双对数扫描、虚线LER=p。](../experimental/assets/hpca-2026-bpsf-F5.png)](../experimental/assets/hpca-2026-bpsf-F5.png)

**F5，物理 p6，arXiv:2507.00254v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-bpsf.md#bpsf-f5) · [原文](https://arxiv.org/pdf/2507.00254v3#page=6)。

**先看图：** 左侧误差下降是否仍沿同一斜率？蓝线少了最左边的点，能当作零吗？

<details><summary>核对答案与选图建议</summary>

§V-A 是码容量噪声模型：仅数据比特独立出错，其他操作理想。纵轴为 LER，不是每轮 LER，也不是解码器运行时间。BP 与 BP-OSD 在较低 p 处出现趋平段；蓝线未画在最左采样位置不能补作零或任意外推。§V 默认每点累计至少100个逻辑错误、另有说明除外，误差线省略；图本身未给出各点置信区间。

**数据 → 画法：** 多数量级的概率用双对数折线，采样点用标记；参考线写明等式，未测点留空，不把对数坐标省略值当成零。 对读 [BP-SF F4：条件并行](../gallery/papers/hpca-2026-bpsf.md#f4) 与 [F12：串行迭代代价](experimental-sensitivity-continued.md#bpsf-f12)。

</details>

<a id="bpsf-f6"></a>
## 原图卡：同样的绘图模板，换编码对象后结果还能复制吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F6：BB码容量噪声下四个解码器的双对数误差率曲线。](../experimental/assets/hpca-2026-bpsf-F6.png)](../experimental/assets/hpca-2026-bpsf-F6.png)

**F6，物理 p7，arXiv:2507.00254v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-bpsf.md#bpsf-f6) · [原文](https://arxiv.org/pdf/2507.00254v3#page=7)。

**先看图：** 与 F5 使用同类轴与图例，为什么这里不能继续声称蓝线始终明显优于橙线？

<details><summary>核对答案与选图建议</summary>

§V-A 换用 [[288,12,18]] BB 码，候选集大小从 F5 的8变到20；蓝、橙线接近，正文亦称性能相似。F5、F6 横轴采样范围不同，相似的图形尺寸不代表同一噪声扫描区间。每次解码迭代预算和可完全并行的理论关键路径也不等于实测毫秒。

**数据 → 画法：** 多个研究对象可共用标记与图例；若噪声扫描范围不同，必须保留刻度，并用对照文字指出哪些参数同时变化。 对读 [BP-SF F4：条件并行](../gallery/papers/hpca-2026-bpsf.md#f4) 与 [F12：串行迭代代价](experimental-sensitivity-continued.md#bpsf-f12)。

</details>

<a id="bpsf-f7"></a>
## 原图卡：同名错误率换了分母：每轮还是整个试验？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F7：电路级噪声下BB码每轮逻辑错误率曲线。](../experimental/assets/hpca-2026-bpsf-F7.png)](../experimental/assets/hpca-2026-bpsf-F7.png)

**F7，物理 p7，arXiv:2507.00254v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-bpsf.md#bpsf-f7) · [原文](https://arxiv.org/pdf/2507.00254v3#page=7)。

**先看图：** F6 和 F7 的纵轴为什么不能直接合并成一条曲线？

<details><summary>核对答案与选图建议</summary>

§V-B 噪声加在门和测量操作，误差可在电路传播；经过 d 轮综合提取后，将整个 LER 用式(11) 换算成每轮指标 1−(1−LER)^(1/d)。这不是简单把总 LER 除以 d，也不是单轮独立实测。图例第一个方案写作 BF-SF，而正文描述 BP-SF；保留原图文字，不自行更换。

**数据 → 画法：** 模型或统计口径切换时分面，纵轴直接写每轮、每样本等分母，图注明确换算公式，图例和正文对名。 对读 [BP-SF F4：条件并行](../gallery/papers/hpca-2026-bpsf.md#f4) 与 [F12：串行迭代代价](experimental-sensitivity-continued.md#bpsf-f12)。

</details>

<a id="bpsf-f8"></a>
## 原图卡：颜色、形状相同但线型不同：消融的是调度方式吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F8：同一解码器的实线与蓝虚线采用不同BP更新方案。](../experimental/assets/hpca-2026-bpsf-F8.png)](../experimental/assets/hpca-2026-bpsf-F8.png)

**F8，物理 p7，arXiv:2507.00254v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-bpsf.md#bpsf-f8) · [原文](https://arxiv.org/pdf/2507.00254v3#page=7)。

**先看图：** 两条蓝线是不是同一结果的置信区间？黑虚线又代表什么？

<details><summary>核对答案与选图建议</summary>

图注明确蓝虚线是 flooding BP，其他解码器（包括蓝实线）使用 layered BP；黑虚线是 LER/Round=p 的参照，非置信区间。图例共享蓝色与圆点表示算法身份，而线型另编码更新方案。蓝实线和橙线在低p处接近，蓝虚线明显偏离；不能仅从颜色推断一条蓝线。

**数据 → 画法：** 颜色与标记标方法，线型标独立实现条件；若参照也用虚线，给它独立中性色并在图例注明，不用虚线泛指不确定性。 对读 [BP-SF F4：条件并行](../gallery/papers/hpca-2026-bpsf.md#f4) 与 [F12：串行迭代代价](experimental-sensitivity-continued.md#bpsf-f12)。

</details>

<a id="bpsf-f9"></a>
## 原图卡：噪声扫描与资源预算：低噪声附近接近不等于处处接近

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F9：Coprime-BB码在电路级噪声下的每轮逻辑错误率。](../experimental/assets/hpca-2026-bpsf-F9.png)](../experimental/assets/hpca-2026-bpsf-F9.png)

**F9，物理 p8，arXiv:2507.00254v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-bpsf.md#bpsf-f9) · [原文](https://arxiv.org/pdf/2507.00254v3#page=8)。

**先看图：** 蓝、橙两条曲线是否在整个横轴都与绿色基准相近？

<details><summary>核对答案与选图建议</summary>

§V-B 延续电路级指标但换为 [[154,6,16]] coprime-BB 码。正文指出低 p 时 BP-SF 误差率略高但可比，高 p 区与 BP-OSD 间差距增大。并行执行时约200迭代的关键路径是假设，不是该图测量结果。F5 同码但噪声模型和纵轴不同。

**数据 → 画法：** 显示完整相关参数范围，少用单点结论替代扫描；同码跨不同噪声模型需分面而非直接拼接。 对读 [BP-SF F4：条件并行](../gallery/papers/hpca-2026-bpsf.md#f4) 与 [F12：串行迭代代价](experimental-sensitivity-continued.md#bpsf-f12)。

</details>

<a id="bpsf-f10"></a>
## 原图卡：两条同算法曲线：精度收益有没有成本条件？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F10：Coprime-BB码的不同搜索预算与逻辑错误率。](../experimental/assets/hpca-2026-bpsf-F10.png)](../experimental/assets/hpca-2026-bpsf-F10.png)

**F10，物理 p8，arXiv:2507.00254v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-bpsf.md#bpsf-f10) · [原文](https://arxiv.org/pdf/2507.00254v3#page=8)。

**先看图：** 橙色曲线较低能否独立证明该配置更划算？

<details><summary>核对答案与选图建议</summary>

§V-B 对 [[126,12,10]] 码同时增加两项采样预算。正文给出约3000迭代与最高10000迭代的代价差别；因此橙线表现较好也带有资源成本。横轴是物理误差率，不是迭代数；F12 才将复杂度作为另一轴。

**数据 → 画法：** 同时改变多个超参的系列不要称为单变量消融；在图例列组合参数，另图给成本—质量前沿。 对读 [BP-SF F4：条件并行](../gallery/papers/hpca-2026-bpsf.md#f4) 与 [F12：串行迭代代价](experimental-sensitivity-continued.md#bpsf-f12)。

</details>

<a id="bpsf-f11"></a>
## 原图卡：跨算法推广：新编码类别是否仍有相近的误差曲线？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F11：SHYPS码电路噪声下三种解码器的误差率。](../experimental/assets/hpca-2026-bpsf-F11.png)](../experimental/assets/hpca-2026-bpsf-F11.png)

**F11，物理 p8，arXiv:2507.00254v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-bpsf.md#bpsf-f11) · [原文](https://arxiv.org/pdf/2507.00254v3#page=8)。

**先看图：** 橙、绿两线近乎重合，能说明两个解码器计算代价也相同吗？

<details><summary>核对答案与选图建议</summary>

§V-B 测试另一类 qLDPC 码 SHYPS [[225,16,8]]，图例是 BP-SF、BP1000-OSD10 与 BP1000。这里呈现的是误差率接近，不是相同运行时或硬件占用；正文指出所需并行试验较少，但没有用这幅图量出速度。

**数据 → 画法：** 推广到新对象的图复用方法颜色和轴名称，标题注明对象类别；对近重合系列加差异局部图或表（若有必要）。 对读 [BP-SF F4：条件并行](../gallery/papers/hpca-2026-bpsf.md#f4) 与 [F12：串行迭代代价](experimental-sensitivity-continued.md#bpsf-f12)。

</details>

<a id="bpsf-f17"></a>
## 原图卡：三联图的正交编码：比较方法、编码对象与噪声模型

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F17：(a,b)码容量LER对照、(c)电路级每轮LER。](../experimental/assets/hpca-2026-bpsf-F17.png)](../experimental/assets/hpca-2026-bpsf-F17.png)

**F17，物理 p13，arXiv:2507.00254v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-bpsf.md#bpsf-f17) · [原文](https://arxiv.org/pdf/2507.00254v3#page=13)。

**先看图：** 为什么(a,b)的实线和点线不是 F8 的两种更新方案，(c)的纵轴也不能和(a,b)共享？

<details><summary>核对答案与选图建议</summary>

图注：(a,b) 各自比较两种编码对象，线型区分对象而颜色/标记区分方法；[[72,12,6]] 码在同随机种子下 BP 与 BP-OSD 有相同错误率，两线重合不表示缺测。面板(c) 切换为电路级噪声与每轮 LER，横轴范围也变。黑虚线是各面板对应参照，并非共同的数值数据系列。

**数据 → 画法：** 多因素折线可让色/形编码方法、线型编码对象，用分面区分不可混同的模型和指标；跨图重用颜色时核对每个图例。 对读 [BP-SF F4：条件并行](../gallery/papers/hpca-2026-bpsf.md#f4) 与 [F12：串行迭代代价](experimental-sensitivity-continued.md#bpsf-f12)。

</details>

<a id="sp2rint-f9"></a>
## 原图卡：双纵轴超参选取：图注说最好，曲线也这样说吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SP2RINT F9：(a)卷积核尺寸、(b)输出通道数，蓝色CE loss与绿色test accuracy。](../experimental/assets/dac-2026-sp2rint-F9.png)](../experimental/assets/dac-2026-sp2rint-F9.png)

**F9，物理 p14，arXiv:2505.18377v2，固定样本论文独立实验轨，精确长版。** [署名与 CC BY 4.0](../experimental/credits-dac-2026-sp2rint.md#sp2rint-f9) · [原文](https://arxiv.org/pdf/2505.18377v2#page=14)。

**先看图：** 图注选3与4；这两个横轴取值都同时使绿线最高、蓝线最低吗？

<details><summary>核对答案与选图建议</summary>

§VIII A 将核大小与光学输入端口数关联，将通道数量与输出探测区域数关联。两面板为独立扫描，纵轴左为CE loss、右为test accuracy，右轴范围还不同。原图(a)绿色最高点在尺寸2附近，(b)绿色峰值在通道数5附近而不是4；图注与正文仍明确选3和4，并称其最佳。保留这一可见不一致，不擅自更改实验数值或断言作者用了某种未述的联合评分。

**数据 → 画法：** 双纵轴使用相同颜色标轴和系列时仍应明确量纲与优化方向。若要选折中配置，写出判据和固定参数；把各自最优点和最终选择分开标。 对读 [SP2RINT F2局部探测、F4误差来源的原文导读](../catalog/README.md#reading-guide-dac-2026-sp2rint)；尚不收录其非实验图。

</details>

<a id="sp2rint-f10"></a>
## 原图卡：物理几何参数与准确率：两条指标能否用一个最优点总结？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SP2RINT F10：输入端口间距与宽度扫描，每面板双纵轴。](../experimental/assets/dac-2026-sp2rint-F10.png)](../experimental/assets/dac-2026-sp2rint-F10.png)

**F10，物理 p14，arXiv:2505.18377v2，固定样本论文独立实验轨，精确长版。** [署名与 CC BY 4.0](../experimental/credits-dac-2026-sp2rint.md#sp2rint-f10) · [原文](https://arxiv.org/pdf/2505.18377v2#page=14)。

**先看图：** F10(b)选择0.2 µm，但绿色最大值在哪？两条线同时向下是否都意味着变好？

<details><summary>核对答案与选图建议</summary>

§VIII A 扫描port spacing 0.4–0.8 µm和port width 0.1–0.5 µm。CE loss越小、test accuracy越高的方向不同；图注和正文称间距0.4、宽度0.2最佳，然而(b)绿线最高在0.1 µm，(a)蓝线最低点也并非0.4 µm。这里展示的是独立参数扫描，而非完整二维联合最优证明或实物测量。保留原文与图线差别。

**数据 → 画法：** 多参数分别扫描要注明另一参数固定值、被扫描范围与选择标准；双轴图难以读出冲突时改用两个共享横轴的小面板。 对读 [SP2RINT F2局部探测、F4误差来源的原文导读](../catalog/README.md#reading-guide-dac-2026-sp2rint)；尚不收录其非实验图。

</details>

<a id="sp2rint-f12"></a>
## 原图卡：多面板误差累积：同一层编号并不代表同一个输入规模

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SP2RINT F12：32/64/128/160 meta-atom规模的六层归一化L2误差与层位置。](../experimental/assets/dac-2026-sp2rint-F12.png)](../experimental/assets/dac-2026-sp2rint-F12.png)

**F12，物理 p15，arXiv:2505.18377v2，固定样本论文独立实验轨，精确长版。** [署名与 CC BY 4.0](../experimental/credits-dac-2026-sp2rint.md#sp2rint-f12) · [原文](https://arxiv.org/pdf/2505.18377v2#page=15)。

**先看图：** 四个面板共享什么？第一层的误差相近能否说明六层后各规模表现相同？

<details><summary>核对答案与选图建议</summary>

§VIII B 与图注：纵轴是相对参考场强的归一化 L2 误差，横轴是层号1–6，四个面板分别32、64、128、160 meta-atoms；不同规模的每个点分别比较对应参考场，而不是共用一个固定物理器件的重复试验。两条线为 SP2RINT 与 LPA，均有误差累积；相对参考由数值仿真而不是芯片实测（后续F13–F16明确FDFD ground truth）。第二面板小示意帮助定位层，不是额外样本。

**数据 → 画法：** 比较不同系统规模的逐层误差时，共享坐标和方法图例；给每面板规模标注，另写参考计算方法与归一化口径，不能把跨层误差直接相加。 对读 [SP2RINT F2局部探测、F4误差来源的原文导读](../catalog/README.md#reading-guide-dac-2026-sp2rint)；尚不收录其非实验图。

</details>

<a id="sp2rint-f5"></a>
## 原图卡：双轴扫描加矩阵热图：哪部分是成本，哪部分是近似误差？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SP2RINT F5：patch尺寸对应归一化L2误差、探测秒数和三种截断带宽示例。](../experimental/assets/dac-2026-sp2rint-F5.png)](../experimental/assets/dac-2026-sp2rint-F5.png)

**F5，物理 p9，arXiv:2505.18377v2，固定样本论文独立实验轨，精确长版。** [署名与 CC BY 4.0](../experimental/credits-dac-2026-sp2rint.md#sp2rint-f5) · [原文](https://arxiv.org/pdf/2505.18377v2#page=9)。

**先看图：** 右图PS=5/15/21的虚线带有何含义？能否从颜色推出右轴的秒数？

<details><summary>核对答案与选图建议</summary>

§IV C：探测patch更大时，相互作用范围扩大，近似传递矩阵误差下降而探测时间上升。左图蓝线N-L2norm Error与红线TM Probe Time量纲不同；右图彩色矩阵以三组虚线带标出patch选择，并列Err=0.57/0.26/0.18，没有单独定量色标。正文默认选17个meta-atoms，且最优值依赖波长、材料及距离。该误差不是测试准确率或真实器件时延；附录F11采用不同patch大小。

**数据 → 画法：** 双轴可配辅助空间图，用一致的参数标签把成本—精度曲线与矩阵形态联系起来；若要量化逐像素差别，应给色标与统一归一化。 回到[局部探测F2的原文读图指南](../catalog/README.md#reading-guide-dac-2026-sp2rint)，再看 [F11规模扫描](experimental-cost-continued.md#sp2rint-f11) 和 [F12逐层误差](experimental-sensitivity-reliability.md#sp2rint-f12)。

</details>

<a id="sp2rint-f7"></a>
## 原图卡：下采样与投影目标：连续响应和三个独立方案为何用不同图？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SP2RINT F7：响应下采样率—性能损失折线，三种逆设计目标的准确率漂移横条。](../experimental/assets/dac-2026-sp2rint-F7.png)](../experimental/assets/dac-2026-sp2rint-F7.png)

**F7，物理 p11，arXiv:2505.18377v2，固定样本论文独立实验轨，精确长版。** [署名与 CC BY 4.0](../experimental/credits-dac-2026-sp2rint.md#sp2rint-f7) · [原文](https://arxiv.org/pdf/2505.18377v2#page=11)。

**先看图：** 左图是否单调上升？右图三个横条能否相加成完整误差分解？

<details><summary>核对答案与选图建议</summary>

§IV E.3–E.4：训练用矩阵为480/S×32，参考为480×480；这里保持列数32、改变记录近场响应的行采样，正文选S=3。左图performance degradation不是每一步严格单调，不能拟成必然规律；右图是不同投影目标（end2end only、layerwise+end2end、layerwise only）的可比准确率漂移，不是三个可加误差项，也不是耗时。

**数据 → 画法：** 扫描单一离散参数用带采样位置的折线呈现趋势；不具自然顺序的互斥方案用横条对照，轴上标清百分点、百分比或归一化误差的来源，不当作堆叠。 回到[局部探测F2的原文读图指南](../catalog/README.md#reading-guide-dac-2026-sp2rint)，再看 [F11规模扫描](experimental-cost-continued.md#sp2rint-f11) 和 [F12逐层误差](experimental-sensitivity-reliability.md#sp2rint-f12)。

</details>

<a id="grains-f17"></a>
## 原图卡：增加SSD数量时相对收益降低，是否意味着系统不扩展？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![GRAINS F17：SSD-G4/G5下1×或2×SSD、三种查询规模和GM的相对加速对照。](../experimental/assets/isca-2026-grains-F17.png)](../experimental/assets/isca-2026-grains-F17.png)

**F17，物理 p12，arXiv:2606.26468v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-grains.md#grains-f17) · [原文](https://arxiv.org/pdf/2606.26468v1#page=12)。

**先看图：** 从1×SSD扩到2×SSD后QS的GRN相对倍率降低，可以断言两块SSD比一块更慢吗？

<details><summary>核对答案与选图建议</summary>

不能。§12.1说明图研究同一大图数据库跨SSD分区；基准的外部带宽与GRN的内部带宽均随SSD数量改变。QS中双SSD相对倍率虽下降，正文仍报14.2×/9.4×；作者解释内部带宽提高后主机查询准备在总时间中的相对权重上升。由于各组FG参考约为1，F17的1×/2×是配置内相对加速，不是同一绝对分母的扩展率；需要提供1、2 SSD各自绝对吞吐量及每SSD效率才能计算强扩展收益。§11仍为组件计时与模型组合，不是已制造的GRN SSD集群实测。

**数据 → 画法：** 对资源扩展同时给绝对吞吐或时间，以及归一化基准；两个面板和两种资源组用明确配置标签，不把相对基准收益曲线当扩展效率。 对读 [F6 主机与SSD内计算边界](design-execution.md#grains-host-device)。

</details>

<a id="bodega-f8"></a>
## 原图卡：Bodega：写比例、客户端地域与三种性能指标

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Bodega F8：六面板比较 GEO/WAN 在10%、1%、0%写入下的归一化吞吐与读写延迟，含截断坐标和P99帽。](../experimental/assets/osdi2026-bodega-F8.png)](../experimental/assets/osdi2026-bodega-F8.png)

**F8，物理 p9，arXiv:2509.07158v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-osdi2026-bodega.md#bodega-f8) · [原文](https://arxiv.org/pdf/2509.07158v1#page=9)。

**先看图：** 为什么三列上方的柱不能跨面板按相同像素高度比较，零写入面板为什么没有写延迟？

<details><summary>核对答案与选图建议</summary>

§6.1每配置50个闭环客户端、1k个均匀选取的8B键和128B值，写入比10%、1%、0%。每个地点的吞吐以同条件 Leader Leases 为1×（红线）；各面板纵轴范围不同，0%写还使用断轴。读写延迟柱为平均值，上方T帽表示P99，不是标准差或置信区间。0%写入没有写延迟面板，不能当作写延迟0。GEO为模拟RTT，WAN为真实CloudLab站点（F7）；角色标签在不同写比例下有合并组，不能把所有地点视为同一个数据点。

**数据 → 画法：** 先固定场景、写比例和客户端位置作小多图，再统一算法纹理、基准线和指标单位；有断轴须明确，避免将吞吐柱和P99延迟帽混成同一量纲。 对读 [Bodega 分类与租约承诺](design-organization.md#bodega-lease-classification)。

</details>

<a id="asterinas-f5"></a>
## 原图卡：Asterinas：同组系统在三个应用上的不同指标

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Asterinas F5：Nginx文件大小、Redis操作、SQLite测试编号，三组系统配置对照。](../experimental/assets/atc2025-asterinas-F5.png)](../experimental/assets/atc2025-asterinas-F5.png)

**F5，物理 p10，arXiv:2506.03876v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-atc2025-asterinas.md#asterinas-f5) · [原文](https://arxiv.org/pdf/2506.03876v1#page=10)。

**先看图：** 第三个面板柱越高是不是性能越好？

<details><summary>核对答案与选图建议</summary>

§6.1规定比较在 Intel i7-10700、32GB宿主的 QEMU/KVM 单核 VM 中进行，Linux 5.15基线关闭若干 Asterinas 未实现的功能以控制比较条件。F5(a/b)吞吐单位rps，坐标倍率分别10^4和10^5；F5(c)为延迟秒，越短越好。SQLite测试编号是不同实验而非连续工作量，§6.1.2列举VACUUM等操作。IOMMU启用与禁用是Asterinas的两种配置，不是两种Linux。Nginx小文件优势不能推广到所有工作负载；Redis代表性GET 218670对155994 rps，SQLite几何平均归一化性能Linux/Asterinas为0.85。

**数据 → 画法：** 多个应用的指标、单位与优劣方向不同就分面板；让同一组配置共享图例，但不要把原始吞吐和延迟直接平均。 另见 [正式版的架构图导读](../catalog/README.md#reading-guide-atc2025-asterinas)，其物理页与预印本不同。

</details>

<a id="scale-sim-v3-f9"></a>
## 原图卡：SCALE-Sim v3：逐层内存吞吐随DRAM通道变化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SCALE-Sim v3 F9：ResNet18各层模拟带宽，1/2/4/8个DRAM通道对照。](../experimental/assets/arxiv-2025-scalesim-v3-F9.png)](../experimental/assets/arxiv-2025-scalesim-v3-F9.png)

**F9，物理 p7，arXiv:2504.15377v2，样本外模拟器论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-scalesim-v3.md#scale-sim-v3-f9) · [原文](https://arxiv.org/pdf/2504.15377v2#page=7)。

**先看图：** 晚期层增加到8通道是否也能得到前几层那么高的带宽？

<details><summary>核对答案与选图建议</summary>

§V-B/C说明先生成访存trace，由Ramulator计算访存往返延迟，再运行带有限请求队列的阵列模型。设置包括Google TPU模型、读写队列各128 entries及DDR4模型；F9以ResNet18各层为横轴比较不同通道数。前几层吞吐随通道增加明显，后期层趋于饱和。单位MB/s是模拟有效内存吞吐，不等于总线峰值或模型运行速度，更不是实测DRAM器件带宽。

**数据 → 画法：** 工作负载层次明显时保留逐层柱而非只报全网平均；同配置配色，并指出哪些层不再从额外资源获益。 跨论文对读 [Ramulator 2.0 的接口与实现边界](design-organization.md#ramulator2-interface-implementation)，不声称两篇使用完全一致的版本或配置。

</details>

<a id="scale-sim-v3-f5"></a>
## 原图卡：SCALE-Sim v3：片上容量、稀疏度与目标模拟周期

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SCALE-Sim v3 F5：三种N:M和容量扫描，周期为对数轴，标注两处接近周期阈值的点。](../experimental/assets/arxiv-2025-scalesim-v3-F5.png)](../experimental/assets/arxiv-2025-scalesim-v3-F5.png)

**F5，物理 p5，arXiv:2504.15377v2，样本外模拟器论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-scalesim-v3.md#scale-sim-v3-f5) · [原文](https://arxiv.org/pdf/2504.15377v2#page=5)。

**先看图：** 降低N与增加SRAM分别改变什么？误差竖线可以直接当作95%置信区间吗？

<details><summary>核对答案与选图建议</summary>

§IV-C、IX-B：ResNet-18的1:4、2:4和4:4是每M个元素中保留N个非零值的比例（4:4是稠密参照），横轴片上内存kB，纵轴含内存等待的模拟目标周期（对数），不是宿主耗时。IX-B以250k周期为约束，文本比较稠密约3 MB与2:4约768 kB；图标注(3072.02,249836.17)及(768.00,203626.50)，不是两点周期完全相等，也不是面积测量。图注及相应段落未说明伸展竖线的统计定义，不把它读成置信区间。

**数据 → 画法：** 目标周期跨度大时用对数纵轴；标出可行阈值和候选点，定义误差线，避免把容量减少直接称为芯片面积节省。 对读 [同版本硬件抽象与存储表示](design-data-paths.md#scale-sim-v3-target-mapping)。

</details>

<a id="scale-sim-v3-f8"></a>
## 原图卡：SCALE-Sim v3：块大小与阵列尺寸分离的非等距参数扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SCALE-Sim v3 F8：不同ViT模型、两类PE阵列设置以及4至32的块大小和N:M比例点图。](../experimental/assets/arxiv-2025-scalesim-v3-F8.png)](../experimental/assets/arxiv-2025-scalesim-v3-F8.png)

**F8，物理 p6，arXiv:2504.15377v2，样本外模拟器论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-scalesim-v3.md#scale-sim-v3-f8) · [原文](https://arxiv.org/pdf/2504.15377v2#page=6)。

**先看图：** 第二组点的改进是否只由更大PE阵列造成？横轴每个类别是否代表相同密度增量？

<details><summary>核对答案与选图建议</summary>

§IV-C：第一组同时改变阵列4×4、8×8、16×16、32×32且块大小等于阵列维度；第二组固定32×32并改块大小M=4/8/16/32。横轴是各M下N:M的枚举点，间隔不能视为统一连续密度，纵轴计算周期对数，给定ViT前馈层情况。对两组需按相同密度、模型及其他配置做局部对比；图不是硬件运行实测也不证明独立控制其他因素后的因果。

**数据 → 画法：** 将两种控制变量方案成对标注，分面保留块大小和阵列维度；参数步长不等时用真实数值轴或明确类别间距。 对读 [同版本硬件抽象与存储表示](design-data-paths.md#scale-sim-v3-target-mapping)。

</details>

<a id="scale-sim-v3-f12"></a>
## 原图卡：SCALE-Sim v3：ResNet18布局模型相对带宽模型的有符号差异

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SCALE-Sim v3 F12：IS、WS、OS三面板，带宽档位下不同bank数的有符号柱。](../experimental/assets/arxiv-2025-scalesim-v3-F12.png)](../experimental/assets/arxiv-2025-scalesim-v3-F12.png)

**F12，物理 p8，arXiv:2504.15377v2，样本外模拟器论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-scalesim-v3.md#scale-sim-v3-f12) · [原文](https://arxiv.org/pdf/2504.15377v2#page=8)。

**先看图：** 为什么有负柱？三个面板的柱高可以直接跨图比较吗？

<details><summary>核对答案与选图建议</summary>

§VI-B：128×128阵列下ResNet18，三种数据流、带宽64/128/256/512/1024和bank数1/2/4/8/16。纵轴Slowdown vs BW model，以v2仅带宽建模为参照；图以0表示相对无差异，负柱不是负延迟，表示该有符号相对指标低于参照。正文没有明确写出作图归一化差值公式，不自行断言精确百分比。每个面板纵轴范围不同；在相同带宽、数据流中比较bank数量，而不是将其当成增加总带宽的实验。

**数据 → 画法：** 配对比较相对基准时显示零线和正负；分面轴范围不同需明确标注，写清差值定义及参照。 对读 [同版本硬件抽象与存储表示](design-data-paths.md#scale-sim-v3-target-mapping)。

</details>

<a id="scale-sim-v3-f13"></a>
## 原图卡：SCALE-Sim v3：ViT布局敏感性与ResNet18的条件对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SCALE-Sim v3 F13：ViT下IS、WS、OS三面板，bank数与带宽扫描，有正、负和近零柱。](../experimental/assets/arxiv-2025-scalesim-v3-F13.png)](../experimental/assets/arxiv-2025-scalesim-v3-F13.png)

**F13，物理 p8，arXiv:2504.15377v2，样本外模拟器论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-scalesim-v3.md#scale-sim-v3-f13) · [原文](https://arxiv.org/pdf/2504.15377v2#page=8)。

**先看图：** ViT和ResNet18都增加bank，为什么不宜把两图目测柱高作为绝对性能比较？

<details><summary>核对答案与选图建议</summary>

§VI-B同样128×128阵列和布局／理想带宽模型对比，但工作负载改为ViT。图中IS与OS在高带宽档位多处接近0，WS低档位出现负柱；不能理解为实际零请求或负周期。相较[F12](experimental-sensitivity-reliability.md#scale-sim-v3-f12)，各面板y轴量程独立；跨负载的相对差异不能推断两者绝对延迟。正文以给定带宽下更多bank改善访问灵活性解释差异，不证明所有负载绝对单调。

**数据 → 画法：** 同类负载比较用共同单位、基线与共享纵轴；若独立纵轴，提供精确数值或注明范围。 对读 [同版本硬件抽象与存储表示](design-data-paths.md#scale-sim-v3-target-mapping)。

</details>

<a id="photofourier-f2"></a>
## 原图卡：PhotoFourier：空间域输出将目标卷积与非卷积项分离

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PhotoFourier F2：模拟JTC输出幅度随空间位置变化，左右卷积区域用红箭头标出。](../experimental/assets/arxiv-2022-photofourier-F2.png)](../experimental/assets/arxiv-2022-photofourier-F2.png)

**F2，物理 p2，arXiv:2211.05276v1，样本外光子卷积加速器论文实验／分析轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2022-photofourier.md#photofourier-f2) · [原文](https://arxiv.org/pdf/2211.05276v1#page=2)。

**先看图：** 横轴是时间还是空间位置？中间高幅区域是不是第三个可用的卷积结果？

<details><summary>核对答案与选图建议</summary>

§II-A/B及式(1)：用来自CIFAR-10分割并平铺的256元素输入与平铺卷积核，模拟片上JTC输出。横轴X为微米空间坐标，不是时钟；纵轴幅度a.u.为任意单位并采用对数刻度。正文指出两个移开的卷积项与中间非卷积项在该例中没有重叠；探测器取得一个卷积项即可。F1(b)虽然展示制作出的PCB原型，但§II-B明确未做完整实测评估；F2是该输入的模拟结果，不能泛化为所有输入无重叠或等同实测波形。

**数据 → 画法：** 信号空间或时间的剖面优先用曲线及明确轴单位，标注目标区和不需要的信号区；示意器件布局和模拟输出分开。 对读 [同源架构及映射图](../gallery/papers/arxiv-2022-photofourier.md)。

</details>

<a id="beyond-binary-f6"></a>
## 原图卡：Beyond Binary Priorities：十种档数下的整体延迟百分位

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Beyond Binary Priorities F6：K=1至10分面，四个调度器各P50/P90/P99分组柱。](../experimental/assets/arxiv-2026-beyond-binary-F6.png)](../experimental/assets/arxiv-2026-beyond-binary-F6.png)

**F6，物理 p8，arXiv:2608.16336v1，样本外LLM服务调度模拟实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-beyond-binary.md#beyond-binary-f6) · [原文](https://arxiv.org/pdf/2608.16336v1#page=8)。

**先看图：** 这十组柱高近似，能否推出增加档位没有价值？

<details><summary>核对答案与选图建议</summary>

§4.4、§5.2：4 replica、1000请求、QPS=10，对比四个调度器的模拟全请求P50/P90/P99。K是档数，不是priority ID；每个柱是该次配置汇总的百分位，不是每个档的百分位。低负载下headroom少有机会生效，稳定的整体延迟只支持该条件下没有大幅聚合开销，不能解释高负载分档隔离效果。各子图纵轴截断在非零起点，柱高不能按比例解释绝对延迟。F5/F8/F9才在1250 QPS给出分档分布。

**数据 → 画法：** 总体百分位用一致单位的点线或分组柱；若用截断纵轴要明确标出起点，最好用点线更准确地表达微小差异。将分档百分位与整体百分位分开。 对读 [同源调度与迁移机制](design-systems.md#beyond-binary-scheduler-migration)。

</details>

<a id="beyond-binary-f7"></a>
## 原图卡：Beyond Binary Priorities：请求、prefill与decode的不同延迟统计

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Beyond Binary Priorities F7：六个分面，K=1至10，Llumlet与Round-Robin的请求/prefill/decode P99与mean。](../experimental/assets/arxiv-2026-beyond-binary-F7.png)](../experimental/assets/arxiv-2026-beyond-binary-F7.png)

**F7，物理 p8，arXiv:2608.16336v1，样本外LLM服务调度模拟实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-beyond-binary.md#beyond-binary-f7) · [原文](https://arxiv.org/pdf/2608.16336v1#page=8)。

**先看图：** 能把prefill P99与decode P99相加，得到请求P99吗？

<details><summary>核对答案与选图建议</summary>

§5.2同为4 replica、1000请求、QPS=10。图的六个面板是请求、prefill、decode各自P99与mean，纵轴秒、独立刻度，并非同一量纲范围内的六个堆叠分量。对同一请求的总时延若要分解，必须有正确的阶段定义与逐请求对齐；不同边际分布的P99通常不可相加。正文将轻微开销主要归于prefill，decode变化较小；非GPU真机实测。橙色是Round-Robin基线的模拟值，不是1的归一化比值。

**数据 → 画法：** 若总量与分量不能按统计定义直接相加，就用并排小图；明确每个指标是均值还是分位数，画跨K的固定基线并列曲线。 对读 [同源调度与迁移机制](design-systems.md#beyond-binary-scheduler-migration)。

</details>

<a id="beyond-binary-f8"></a>
## 原图卡：Beyond Binary Priorities：高斯优先级下的条件CDF与小提琴

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Beyond Binary Priorities F8：高斯采样优先级，K=1/3/5三行，TTFT/TBT CDF和分档E2E小提琴。](../experimental/assets/arxiv-2026-beyond-binary-F8.png)](../experimental/assets/arxiv-2026-beyond-binary-F8.png)

**F8，物理 p11，arXiv:2608.16336v1，样本外LLM服务调度模拟实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-beyond-binary.md#beyond-binary-f8) · [原文](https://arxiv.org/pdf/2608.16336v1#page=11)。

**先看图：** 高优先级更快，是分布中它有更多请求还是更少？小提琴宽度能告诉样本数吗？

<details><summary>核对答案与选图建议</summary>

§4.2/4.4、§5.1与Appendix A：高斯优先级权重集中中间档（中心floor(K/2)、标准差K/4），4 replica、1250 QPS Poisson到达、合成请求长度。作者指出K=5时tier 0较少，预留headroom很少被耗尽，TTFT中位小于0.5秒，而低档尾部恶化；这类条件CDF的快慢不能说明请求样本总量。TBT样本分母、violin宽度归一化或内部统计线定义未明示，不能读出档位占比。分面轴范围不同，模拟而非GPU实测。

**数据 → 画法：** 分布条件变化时复用同一面板结构但标注档位权重与n；若要跨分布比较分位数，固定坐标和量纲或公布原始数值。 对读 [同源调度与迁移机制](design-systems.md#beyond-binary-scheduler-migration)。

</details>

<a id="beyond-binary-f9"></a>
## 原图卡：Beyond Binary Priorities：企业型合成流量与均匀/高斯对读

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Beyond Binary Priorities F9：企业型优先级分布的K=1/3/5三行和TTFT/TBT/E2E分布三列。](../experimental/assets/arxiv-2026-beyond-binary-F9.png)](../experimental/assets/arxiv-2026-beyond-binary-F9.png)

**F9，物理 p11，arXiv:2608.16336v1，样本外LLM服务调度模拟实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-beyond-binary.md#beyond-binary-f9) · [原文](https://arxiv.org/pdf/2608.16336v1#page=11)。

**先看图：** Enterprise标签能否证明这些是生产请求的观测记录？

<details><summary>核对答案与选图建议</summary>

§4.2–4.4、Appendix A：企业型优先级分布的设定约10%关键流量、约70%中档、5–20%后台档；请求长度仍为合成分布，四replica、1250 QPS模拟。与均匀采样[F5](experimental-sensitivity.md#beyond-binary-f5)和高斯采样[F8](experimental-sensitivity-reliability.md#beyond-binary-f8)对读，K=5时档位分布曲线和尾部不同，不能把负载模型当真实生产回放，也不能将三图的不一致轴范围或小提琴宽度直接比较为人数。K=1时只有一档，即使图上形状一样也不是独立实测证明。

**数据 → 画法：** 多种输入分布沿用同一行列语法，在图题注明数据来源、采样比例、请求规模；绝对时延与条件分布分别解释。 对读 [同源调度与迁移机制](design-systems.md#beyond-binary-scheduler-migration)。

</details>

<a id="scale-tpu-f3"></a>
## 原图卡：同一元素数量的不同形状：以散点展示张量大小与实测延迟

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SCALE-Sim TPU F3：上1D、下2D张量元素数与bf16加法实测平均微秒、线性拟合。](../experimental/assets/arxiv-2026-scalesim-tpu-F3.png)](../experimental/assets/arxiv-2026-scalesim-tpu-F3.png)

**F3，物理 p5，arXiv:2603.22535v1，样本外加速器模拟器论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-scalesim-tpu.md#scale-tpu-f3) · [原文](https://arxiv.org/pdf/2603.22535v1#page=5)。

**先看图：** 2D 点更贴近拟合线，能否说明二维布局一定比一维更快？

<details><summary>核对答案与选图建议</summary>

§4.2 探索测量：bf16 elementwise add，1D 扫长度32–8192（步32），2D 两维各64–1024（步64）。两图各256个采样点，但最大元素数分别8192及1,048,576；横轴是元素总数不是字节或矩阵边长，纵轴标平均延迟µs。1D和2D坐标范围不同，R²约0.8463与0.9976不能直接比较固定元素数上的速度或泛化。作者指出同元素数的形状可导致延迟差异；后续学习数据对每个形状反复测量取中位数，这是另一个训练协议，不擅自将本图平均值改称中位数。

**数据 → 画法：** 分面散点用于展示规模与波动；若主张布局优劣，另在相同元素数、相同数据类型与后端条件下配对，并标采样统计量。 对照 [SCALE-Sim v3 目标资源与映射](design-data-paths.md#scale-sim-v3-target-mapping)；两篇源版本、被模拟对象与校准方法不同。

</details>

<a id="laser-onn-f22"></a>
## 原图卡：Laser ONN F22：不同训练预算下的参数敏感性

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![有限差分训练的四面板：学习率、扰动比例与输出权重数色图、输出权重数、每epoch探测权重数](../experimental/assets/arxiv-2025-laser-onn-training-F22.png)](../experimental/assets/arxiv-2025-laser-onn-training-F22.png)

**F22，物理 p38，arXiv:2503.16943v1，样本外光学神经网络训练论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-laser-onn-training.md#laser-onn-f22) · [原文](https://arxiv.org/pdf/2503.16943v1#page=38)。

**先看图：** (c)和(d)都是横轴增加权重相关数量，能否据此说更大模型或更多探测权重一定更好？

<details><summary>核对答案与选图建议</summary>

§6.1.1： (a)扫描学习率α_out，作者称0.5在扫描内合适；(b)是扰动幅度ϵ与输出参数数量N_out的二维MSE色图，低MSE区对应的ϵ约0.5，正文说所需ϵ并未随N_out增大而改变；注意原图(b)纵轴标为ϵ_in，图注与§6.1.1却称输出权重扫描，本项目保留这一命名差异，不自行改成ϵ_out；(c)作者在固定训练时间下观察N_out约400最合适；(d)比较的是固定epoch数时N_probe增加，训练／测试MSE下降。逐个探测权重有真实时间成本，故不能把(d)换成固定秒数结论。图中(c)只见一个蓝系列，不自行补测试曲线或误差条。所有结果限于此装置和有限差分设置，非一般软件模型超参数最优。

**数据 → 画法：** 二维参数组合用有色标的面板，一维解释用折线；在每个独立面板注明固定秒数或固定epoch数，不让同一MSE纵轴掩盖预算不同。 对读 [F17/F18 训练反馈与前向信息边界](../gallery/papers/arxiv-2025-laser-onn-training.md#f17)。

</details>

<a id="laser-onn-f25"></a>
## 原图卡：Laser ONN F25：SPSA 的输入与输出参数数量扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SPSA训练与测试准确率，两面板分别扫输入参数数Nin和输出参数数Nout](../experimental/assets/arxiv-2025-laser-onn-training-F25.png)](../experimental/assets/arxiv-2025-laser-onn-training-F25.png)

**F25，物理 p41，arXiv:2503.16943v1，样本外光学神经网络训练论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-laser-onn-training.md#laser-onn-f25) · [原文](https://arxiv.org/pdf/2503.16943v1#page=41)。

**先看图：** 增加输入参数的折线变化与增加输出参数的变化是否可以直接对比斜率？

<details><summary>核对答案与选图建议</summary>

F25(a)固定N_out=5625，横轴扫描N_in，准确率在约90–92.5%区间波动；(b)固定N_in=1，扫描N_out，约2500后趋稳。横轴均对数，但纵轴范围分别约89.5–92.5%和80–92%；绿色虚线为Digital Linear Test，不是两条蓝红曲线的归一化分母。§6.1.2说输入数量没有清楚趋势，输出数量更能受益；正文称lower MSE，然而F25明示Accuracy [%]，没有MSE轴，不把准确率曲线换算成损失。正文讨论固定epoch与每epoch测量数，不证明相同墙钟时间下的优势。

**数据 → 画法：** 控制变量写在面板内；即使都是准确率也标明不同纵轴范围，损失和准确率不能互换。 对读 [F22/F23：固定轮数与固定秒数](experimental-sensitivity-reliability.md#laser-onn-f22) 及 [F17 训练反馈](../gallery/papers/arxiv-2025-laser-onn-training.md#f17)。

</details>

<a id="laser-onn-f26"></a>
## 原图卡：Laser ONN F26：CMA-ES 标准差与种群大小独立扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CMA-ES 初始标准差对MSE，种群大小对分类准确率](../experimental/assets/arxiv-2025-laser-onn-training-F26.png)](../experimental/assets/arxiv-2025-laser-onn-training-F26.png)

**F26，物理 p42，arXiv:2503.16943v1，样本外光学神经网络训练论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-laser-onn-training.md#laser-onn-f26) · [原文](https://arxiv.org/pdf/2503.16943v1#page=42)。

**先看图：** 为什么左图的谷底和右图平台期不能直接用同一纵轴来画？

<details><summary>核对答案与选图建议</summary>

§6.1.3以N_out=2500、N_in=2500讨论两个超参数。左图横轴初始σ_init，纵轴MSE，作者称约0.2稳定；蓝色和红色训练/测试曲线低值在该区间附近。右图横轴种群大小p，纵轴Accuracy [%]，绿虚线为Digital linear test，正文说p约40–60后趋稳。较大种群耗费更多评估；作者没有明确做CMA-ES参数数量缩放研究，不能用此图推出每增加一个权重的计算代价，也不代表统计上的唯一最优。

**数据 → 画法：** 不同性质的敏感性参数应分面且明确指标方向；报告观察到的平坦区域而不是未经统计支持的精确最优点。 对读 [F22/F23：固定轮数与固定秒数](experimental-sensitivity-reliability.md#laser-onn-f22) 及 [F17 训练反馈](../gallery/papers/arxiv-2025-laser-onn-training.md#f17)。

</details>

<a id="laser-onn-f28"></a>
## 原图卡：Laser ONN F28：PEPG 种群大小的准确率平台

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PEPG 种群大小与训练、测试准确率及数字线性参考折线](../experimental/assets/arxiv-2025-laser-onn-training-F28.png)](../experimental/assets/arxiv-2025-laser-onn-training-F28.png)

**F28，物理 p43，arXiv:2503.16943v1，样本外光学神经网络训练论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-laser-onn-training.md#laser-onn-f28) · [原文](https://arxiv.org/pdf/2503.16943v1#page=43)。

**先看图：** p=60的训练曲线高于p=40，为什么作者后续选择40而不是60？

<details><summary>核对答案与选图建议</summary>

§6.1.4在N_in=N_out=2500时扫描种群大小p。F28训练准确率最高的采样点约60，但测试准确率40和60几乎相同；正文指出约40进入平台，并固定p=40以减少测量时间。绿色Digital Linear是参考，不是100%上界。作者称40约为5000维的1%，精确算式40/5000=0.8%；这是参数选择的近似量级，不是推导的通用规则。约88–94%的截短纵轴突出小差异，不能当作从0起算巨大提升。未见误差条，不可宣称40和60统计等效。

**数据 → 画法：** 针对饱和曲线，标出选择点与预算理由；小幅准确率差异可以截短纵轴但应可读，最好明确尺度与误差。 对读 [F22/F23：固定轮数与固定秒数](experimental-sensitivity-reliability.md#laser-onn-f22) 及 [F17 训练反馈](../gallery/papers/arxiv-2025-laser-onn-training.md#f17)。

</details>

<a id="laser-onn-f29"></a>
## 原图卡：Laser ONN F29：PEPG 两种参数维度与参考线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PEPG输入参数数及输出参数数独立扫描，训练测试准确率和数字线性参考](../experimental/assets/arxiv-2025-laser-onn-training-F29.png)](../experimental/assets/arxiv-2025-laser-onn-training-F29.png)

**F29，物理 p44，arXiv:2503.16943v1，样本外光学神经网络训练论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-laser-onn-training.md#laser-onn-f29) · [原文](https://arxiv.org/pdf/2503.16943v1#page=44)。

**先看图：** 与F25相同的轴语义能否证明PEPG对输入权重更敏感？

<details><summary>核对答案与选图建议</summary>

§6.1.4固定p=40，F29(a)固定N_out=5625，(b)固定N_in=1。正文称N_in约2500、N_out约5625开始饱和；(a)约90–93.5%，(b)约75–95%不同纵轴范围。对照[F25](experimental-sensitivity-reliability.md#laser-onn-f25)，相同的面板条件和数字线性参考便于看趋势，但不能只比较斜率或断言算法唯一差异：§7指出每轮计算与测量成本不同。这里是分类准确率，不能直接与F22(c)固定时间MSE混作同一曲线；也不能用这些扫描断言最终部署吞吐。

**数据 → 画法：** 需要跨算法比较参数数时保持同一固定另一维、指标和参考线；若纵轴范围不同先统一读数，计算预算不同则另给等秒数比较。 对读 [F22/F23：固定轮数与固定秒数](experimental-sensitivity-reliability.md#laser-onn-f22) 及 [F17 训练反馈](../gallery/papers/arxiv-2025-laser-onn-training.md#f17)。

</details>

<a id="laser-onn-f31"></a>
## 原图卡：Laser ONN F31：器件光谱与空间模式的配对证据

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两种LA-VCSEL的自由运行与注入锁定PSD光谱和模式分布插图](../experimental/assets/arxiv-2025-laser-onn-training-F31.png)](../experimental/assets/arxiv-2025-laser-onn-training-F31.png)

**F31，物理 p45，arXiv:2503.16943v1，样本外光学神经网络训练论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-laser-onn-training.md#laser-onn-f31) · [原文](https://arxiv.org/pdf/2503.16943v1#page=45)。

**先看图：** 红蓝曲线与旁边的模式图片各回答什么？能否将峰值提高直接等同于分类准确率提升？

<details><summary>核对答案与选图建议</summary>

§7说明性能评估采用最优注入锁定条件；F31为两种选定LA-VCSEL的自由运行（蓝）与锁定（红）光谱和模式分布。横轴波长nm、纵轴PSD[dBm]，保留原标签，dBm为对数表示，不能以差值直接当线性功率百分数。(a)约975–979nm，(b)约975–980nm，横轴范围不完全相同；插图补充空间模式对照，没有定量强度色标。两种状态的光谱差异是装置条件证据，不是模型训练误差或算法速度；正文未声明两种器件恰好对应F30特定两个面板。

**数据 → 画法：** 设备表征用物理量曲线配空间模式图，可视化相同对象不同条件；明确模式插图是否定量，并另用学习曲线验证训练表现。 对读 [F17 物理训练反馈](../gallery/papers/arxiv-2025-laser-onn-training.md#f17)。

</details>

<a id="ossim-f5"></a>
## 原图卡：Ossim F5：按机制拆分验证而非只给全局误差

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![十个实验子图按调度、内存、通信组织，包括吞吐归一化、尾延迟、访存时间、带宽、跳数和各自参考。](../experimental/assets/arxiv-2026-ossim-F5.png)](../experimental/assets/arxiv-2026-ossim-F5.png)

**F5，物理 p10，arXiv:2611.29173v1，样本外集群级全栈模拟器扩展版独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-ossim.md#ossim-f5) · [原文](https://arxiv.org/pdf/2611.29173v1#page=10)。

**先看图：** (a)–(e)的1×、(h)的13µs线和(i)的payload max分别是什么参考？

<details><summary>核对答案与选图建议</summary>

§8.1–8.3：前三种sysbench与timer/futex在宿主背景任务占0/10/20%时比较stock KVM与Ossim；(a)(b)是相对物理吞吐，(c)–(e)为相对物理时间，(d)为对数量级的最大定时器唤醒延迟，(e)为futex p99，不是同一准确率。内存隔离(f)与每区域缩放(g)以纳秒计量，分别改变邻居VM和CXL region scale；(h)纵轴是RTT减去两倍配置单程链路延迟，13µs是端主机实测贡献，不是整RTT；(h)纵轴40与700µs之间断轴，不能直接用柱长比较倍数；(i) goodput对比有效载荷上限，跨机Ossim可模型化超过实际10Gb/s物理链路的带宽；不是实物网卡测得15/20Gb/s。 (j) ns-3链每跳设置单程100µs，参考斜率是每跳增RTT 200µs；stock KVM无对应两宿主配置。十图参考与单位各异，不能做无条件平均或把(g)模拟缩放当成物理CXL配置实测。

**数据 → 画法：** 复杂模拟器先按机制划分子图组，再统一重复条件和颜色；各图单独标明物理参考、模型目标、误差定义、缺失配置。 对读 [Ossim F1–F4 原生执行、域约束、消息可见时间与多机协调](design-data-paths.md#ossim-live-modeled-time)。

</details>

<a id="virtuoso-f13"></a>
## 原图卡：Virtuoso：页表设计在碎片设置变化下的遍历改善

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Radix 参照下 ECH/HDC/HT 的 PTW latency 降幅分组柱](../experimental/assets/asplos-2025-virtuoso-F13.png)](../experimental/assets/asplos-2025-virtuoso-F13.png)

**F13，物理 p12，arXiv:2403.04635v2，固定样本 ASPLOS 2025 论文实验轨。** [署名与 CC0 1.0](../experimental/credits-asplos-2025-virtuoso.md#virtuoso-f13) · [原文](https://arxiv.org/pdf/2403.04635v2#page=12)。

**先看图：** 横轴100%→90%到底是什么比例？柱增高是否等于整个程序加速？

<details><summary>核对答案与选图建议</summary>

§7.4 对“memory fragmentation”使用的操作性定义是空闲2MB页数占全部2MB页数的比例；图横轴从100%降至90%，不要按通常“碎片越多百分数越高”的直觉替换作者定义。纵轴标为相对 Radix 的总 PTW latency 降幅（%），各分组随横轴数值下降柱高增加。尤其注意灰色 Radix 自身在98%–90%时也有非零柱，因此不能断言每组均以同一碎片设置的 Radix 自身归一化；正文未明确共同分母的具体设置，可能采用固定参考，但不能由图唯一确认。应仅比较同组柱高顺序及其标示降幅，不把两柱差写成相对该组 Radix 的精确百分比，更不是绝对遍历延迟或端到端速比。正文把这个趋势写作 decreasing fragmentation levels，解读时以作者给出的百分比口径及实际轴为准。F14 另考察 DRAM row-buffer conflicts，F15 另考察 minor fault latency；不能用 F13 一张图判断所有代价。

**数据 → 画法：** 多方法在多个离散设置比较相对基线时用分组柱图，明确轴上比例的操作性定义、固定或逐组基线及降幅方向；若参照线的自身柱高不为零，应注明归一化的具体参考设置。 对读[同版本机制图 F4–F7](../gallery/papers/asplos-2025-virtuoso.md)与[整篇导读](reading-virtuoso-figures.md)。

</details>

<a id="virtuoso-f16"></a>
## 原图卡：Virtuoso：三类 LLM 的单次缺页分布与总缺页延迟

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![七种分配策略在三种 LLM 中的缺页延迟箱形图与累计延迟菱形](../experimental/assets/asplos-2025-virtuoso-F16.png)](../experimental/assets/asplos-2025-virtuoso-F16.png)

**F16，物理 p13，arXiv:2403.04635v2，固定样本 ASPLOS 2025 论文实验轨。** [署名与 CC0 1.0](../experimental/credits-asplos-2025-virtuoso.md#virtuoso-f16) · [原文](https://arxiv.org/pdf/2403.04635v2#page=13)。

**先看图：** 箱形中位数与彩色菱形是否都是同一次缺页的统计？箭头一定指向正文统一推荐的配置吗？

<details><summary>核对答案与选图建议</summary>

F16 纵轴为 Page Fault Latency (ns) 的对数尺度。每种 LLM（Bagel-2.8B、Llama-2-7B、Mistral-7B）各比较 BD、ARTHP、CRTHP 与四种 UT 配置；箱形、散点和须给单次缺页延迟分布，彩色菱形及虚线给总缺页延迟，不是中位数、分位数或每次延迟。§7.5 对比 buddy、两种预留THP和 Utopia 段映射；正文称 THP 相比 BD 中位数相近而尾部可增逾1000×，并总结 UT-32MB/16-way 表现最好；然而图中 Best performing 箭头分别指向前两组 UT-32-8 和第三组 UT-512-8 的总延迟标记，不能不加区别把标注统一为正文的32MB/16-way。原图没有给箱须和异常点的具体统计定义，不能硬指定1.5IQR。

**数据 → 画法：** 单次延迟分布和跨请求累计总量可共图，但必须标明统计对象、对数轴和不同几何编码；标注最优点时明确依据总量还是尾延迟。 对读[同版本机制图 F4–F7](../gallery/papers/asplos-2025-virtuoso.md)与[整篇导读](reading-virtuoso-figures.md)。

</details>

<a id="virtuoso-f19"></a>
## 原图卡：Virtuoso：RestSeg 大小的地址转换成本

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![16/32/64GB RestSeg 对 8GB RestSeg 的转换延迟增幅柱图](../experimental/assets/asplos-2025-virtuoso-F19.png)](../experimental/assets/asplos-2025-virtuoso-F19.png)

**F19，物理 p14，arXiv:2403.04635v2，固定样本 ASPLOS 2025 论文实验轨。** [署名与 CC0 1.0](../experimental/credits-asplos-2025-virtuoso.md#virtuoso-f19) · [原文](https://arxiv.org/pdf/2403.04635v2#page=14)。

**先看图：** 三组柱的分母是各自的 Radix 还是固定 8GB RestSeg？

<details><summary>核对答案与选图建议</summary>

F19 的各组对照均为 Utopia 的 8GB RestSeg；16、32、64GB 是替代设置，纵轴是 address translation latency 增幅，不是总程序 slowdown。§7.6.2 讨论 RestSeg 扩大可降低区内数据的页表遍历频率，却使访问转换元数据（RSW）更贵。正文说最大RestSeg相比8GB增加最多10%，但图内一些工作负载64GB柱超过10%（例如 TC）；GMEAN 接近10%，正文未明确这里的“up to”是否只指汇总，不能将10%当逐负载上界。F20 切换了相对 Radix 的分母和横轴，不能将两图增幅直接合并。

**数据 → 画法：** 多容量设置对固定参照用分组柱图明确 GB 与基线，分开解释汇总与单负载极值；源文本不支持的归一化不要推断。 对读[同版本机制图 F4–F7](../gallery/papers/asplos-2025-virtuoso.md)和[整篇导读](reading-virtuoso-figures.md)。

</details>

<a id="virtuoso-f20"></a>
## 原图卡：Virtuoso：限制映射段覆盖比例与交换周期

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![主存限制映射段占比对归一化交换周期的折线](../experimental/assets/asplos-2025-virtuoso-F20.png)](../experimental/assets/asplos-2025-virtuoso-F20.png)

**F20，物理 p14，arXiv:2403.04635v2，固定样本 ASPLOS 2025 论文实验轨。** [署名与 CC0 1.0](../experimental/credits-asplos-2025-virtuoso.md#virtuoso-f20) · [原文](https://arxiv.org/pdf/2403.04635v2#page=14)。

**先看图：** 50%和90%分别是对主存的覆盖比例还是系统触发交换的内存占用比例？

<details><summary>核对答案与选图建议</summary>

F20 横轴为 restrictive segment 覆盖主存比例（50%–100%），纵轴为相对 Radix 的模拟目标交换周期；§7.6.2 另说明系统内存占用超过90%才开始向磁盘交换，这不是图中的覆盖比例定义。Virtuoso 接入 Sniper 和 MQSim，论文标出覆盖50%时1.001×、100%时203×，较大限制映射的哈希冲突可导致有空闲内存却无法存放特定数据。这是所报告目标交换周期而非宿主模拟耗时，也不是所有工作负载整体慢203倍。F19 对照8GB RestSeg、单位为延迟增幅；两图分母及指标不同。

**数据 → 画法：** 单参数扫描用带点折线，保留极值精确标注与共同参照；明确覆盖比例、触发阈值和运行时间口径，避免把它们混为同一指标。 对读[同版本机制图 F4–F7](../gallery/papers/asplos-2025-virtuoso.md)和[整篇导读](reading-virtuoso-figures.md)。

</details>

<a id="virtuoso-f21"></a>
## 原图卡：Virtuoso：RMM 连续性方案对转换元数据冲突的改善

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![八种碎片设置下 RMM 相对 Radix 的地址转换元数据行冲突降幅](../experimental/assets/asplos-2025-virtuoso-F21.png)](../experimental/assets/asplos-2025-virtuoso-F21.png)

**F21，物理 p15，arXiv:2403.04635v2，固定样本 ASPLOS 2025 论文实验轨。** [署名与 CC0 1.0](../experimental/credits-asplos-2025-virtuoso.md#virtuoso-f21) · [原文](https://arxiv.org/pdf/2403.04635v2#page=15)。

**先看图：** 这张图的90%降幅是所有 DRAM 冲突都减少90%吗？SP 缺少某些柱又意味着什么？

<details><summary>核对答案与选图建议</summary>

§7.6.3 F21 的指标仅为 address translation metadata（连续性信息及页表项）导致的 DRAM row buffer conflicts，比较 RMM 对 Radix 的降幅，不等同 F14 同时含数据行和页表项的总 DRAM 冲突数。§7.6 针对 RMM 将碎片定义为前50个最大未分配连续段大小之和占主存的比例；不是 F13 的可用2MB页比例。正文指出在94%设定仍有平均90%降幅。图轴从80%起、SP若干系列在可见轴域无柱；原图不能确定是低于显示范围还是缺失数值，不能把它们当作0%。其中没有 BC，亦不能把工作负载集合与 F17 直接等同。

**数据 → 画法：** 固定单位、多种配置的小范围降幅可用分组柱，但截断轴需保留基线或注明低于范围的值；正文明确只统计元数据冲突和碎片定义。 对读[同版本机制图 F4–F7](../gallery/papers/asplos-2025-virtuoso.md)和[整篇导读](reading-virtuoso-figures.md)。

</details>

<a id="virtuoso-f2"></a>
## 原图卡：Virtuoso F2：对数箱图同时显示典型值、尾部与异常值的累计代价

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![THP 启用或关闭时 minor fault latency 对数箱图](../experimental/assets/asplos-2025-virtuoso-F2.png)](../experimental/assets/asplos-2025-virtuoso-F2.png)

**F2，物理 p4，arXiv:2403.04635v2，固定样本，论文实验轨（动机实测）。** [署名与 CC0 1.0](../experimental/credits-asplos-2025-virtuoso.md#virtuoso-f2) · [原文](https://arxiv.org/pdf/2403.04635v2#page=4)。

**先看图：** 标注的67%和25%是异常值占样本数的比例吗？

<details><summary>核对答案与选图建议</summary>

横轴为 minor page fault latency（µs，对数刻度），上下比较 THP 开启与关闭。作者用超过10 µs 的缺页称为 outliers，红色标签67%和25%指它们对总缺页延迟的贡献而非样本数量；正文报告关闭时25.5%，图上取25%。THP开启的平均2.2 µs、标准差大于50 µs 来自正文而非箱体中心。图注没有给出胡须规则，不把胡须当最大最小或固定百分位。

**数据 → 画法：** 长尾跨越数个数量级时并列横向箱图；若少量慢请求占总成本很高，另加明确分母的贡献标注，避免用样本占比代替时间占比。 对读 [Virtuoso F1–F21 导读](reading-virtuoso-figures.md)。

</details>

<a id="virtuoso-f3"></a>
## 原图卡：Virtuoso F3：用有序基准点列展示实机页表遍历延迟跨度

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![实机不同基准平均页表遍历延迟的有序点列](../experimental/assets/asplos-2025-virtuoso-F3.png)](../experimental/assets/asplos-2025-virtuoso-F3.png)

**F3，物理 p4，arXiv:2403.04635v2，固定样本，论文实验轨（动机实测）。** [署名与 CC0 1.0](../experimental/credits-asplos-2025-virtuoso.md#virtuoso-f3) · [原文](https://arxiv.org/pdf/2403.04635v2#page=4)。

**先看图：** 左端 I/O stressor 到右端 SSSP 的连线代表时间演化吗？

<details><summary>核对答案与选图建议</summary>

纵轴各基准平均 PTW latency（cycles），不同负载的点按图中次序排列；左右区域标出低/高内存强度，正文举 I/O 39 cycles 与 SSSP 超180 cycles。横轴不是时间，也没有每点实际内存强度数值；连接线不能建立连续剂量响应。图注明确53个应用，正文称45个，保留原图不替作者统一计数。

**数据 → 画法：** 比较多个不同对象的有序分布可用连接点列突出跨度，不要把排名误作连续物理量；如需内存强度相关性，应另给有定量横轴的散点。 对读 [Virtuoso F1–F21 导读](reading-virtuoso-figures.md)。

</details>

<a id="loopfrog-f1"></a>
## 原图卡：LoopFrog F1：跨实机微架构的IPC与提交带宽利用率

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四代Intel微架构的几何平均IPC与提交利用率双轴图](../experimental/assets/micro-2025-loopfrog-F1.png)](../experimental/assets/micro-2025-loopfrog-F1.png)

**F1，物理 p2，MICRO 2025 作者托管会议排版稿，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-loopfrog.md#loopfrog-f1) · [原文](https://www.cl.cam.ac.uk/~tmj32/papers/docs/erdos25-micro.pdf#page=2)。

**先看图：** 为何 IPC 随处理器变宽而上升，而提交利用率下降？

<details><summary>核对答案与选图建议</summary>

§2 是商业 Intel 处理器上 SPEC CPU 2017 intrate C/C++ 实测；左轴蓝色 IPC，右轴粉色 commit utilization（已使用的提交带宽比例）。横轴四个不同设计的宽度与名称，并非仅改变宽度的对照实验；连线提示趋势，交点不代表两指标相等。提高 IPC 仍可能降低使用份额；这为并行利用后端闲置资源提供动机，不是 LoopFrog 性能验证。

**数据 → 画法：** 不同度量随同一组设备变化可用颜色、标志与绑定轴明确区分；有空间时用同序上下对齐的小图避免双轴交点误读。 对读 [LoopFrog F2–F5 机制图](../gallery/papers/micro-2025-loopfrog.md#图号导航)。

</details>

<a id="loopfrog-f9"></a>
## 原图卡：LoopFrog F9：容量变化下逐负载的离散敏感性

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![512B、2KB、8KB、32KB SSB容量扫描](../experimental/assets/micro-2025-loopfrog-F9.png)](../experimental/assets/micro-2025-loopfrog-F9.png)

**F9，物理 p11，MICRO 2025 作者托管会议排版稿，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-loopfrog.md#loopfrog-f9) · [原文](https://www.cl.cam.ac.uk/~tmj32/papers/docs/erdos25-micro.pdf#page=11)。

**先看图：** 默认8KiB的平均值几乎稳定，是否每个负载都不敏感？

<details><summary>核对答案与选图建议</summary>

§6.6 默认8KiB；扩大32KiB geomean提升不到0.1%，减到2KiB影响0.4%，512B仍有6.2%收益但个别负载下降明显。图纵轴截断从1开始且最高柱另标值；容量是 SSB 本身，默认4B granule 下512B只能保存至多128条，不能直接比较整个核心所有缓冲容量。

**数据 → 画法：** 按负载分组的离散容量柱保留默认设置与超轴标签；几何均值说明总体方向，反例另逐负载讨论。 对读 [LoopFrog F2–F5 机制图](../gallery/papers/micro-2025-loopfrog.md#图号导航)。

</details>

<a id="loopfrog-f10"></a>
## 原图卡：LoopFrog F10：粒度变大如何改变误冲突代价

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![1、4、16、64字节粒度的加速比分组柱](../experimental/assets/micro-2025-loopfrog-F10.png)](../experimental/assets/micro-2025-loopfrog-F10.png)

**F10，物理 p11，MICRO 2025 作者托管会议排版稿，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-loopfrog.md#loopfrog-f10) · [原文](https://www.cl.cam.ac.uk/~tmj32/papers/docs/erdos25-micro.pdf#page=11)。

**先看图：** 这是否只是把缓存容量从1改到64字节？

<details><summary>核对答案与选图建议</summary>

图改的是 SSB 和 conflict detector 的 granule size，默认4B；图例只给1、4、16、64 B，正文提到8B对x264约5% slowdown却未画该配置，不把它补成第五组。§6.6 更粗粒度引入假别名；16B几何均值6.5%增幅，缓存行粒度降至6%。纵轴从1起且超轴标数字。与F9容量扫描是不同参数，不能混成容量−粒度二维实验。

**数据 → 画法：** 每幅图一次改变一种设计参数，明确维持的默认配置并保留未画出的正文结果为文献说明，勿补造柱。 对读 [LoopFrog F2–F5 机制图](../gallery/papers/micro-2025-loopfrog.md#图号导航)。

</details>

<a id="cxlalloc-f7"></a>
## 原图卡：Cxlalloc F7：故障恢复时间与内存泄漏不能混成同一代价

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![队列和哈希表在0至2个线程崩溃下的执行时间与泄漏标注](../experimental/assets/asplos-2026-cxlalloc-F7.png)](../experimental/assets/asplos-2026-cxlalloc-F7.png)

**F7，物理 p11，ASPLOS 2026 作者托管会议排版稿，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-cxlalloc.md#cxlalloc-f7) · [原文](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=11)。

**先看图：** ralloc-leak柱为什么不一定最高？红字 KiB 和 GC% 能否相加？

<details><summary>核对答案与选图建议</summary>

§5.2.1 在 Memento recoverable queue/hashmap 中插入并删除1M个8B–1KiB对象，插入期使0、1或2个线程崩溃。柱高是实验总秒数，两面板纵轴尺度不同；ralloc-leak 的红字为泄漏KiB，ralloc-gc 的红字为GC时间百分比，二者不能当同一单位。黑色Cxlalloc在该实验中不泄漏也不阻塞恢复；不是所有故障模式证明。基于§5.2 的 Ice Lake DRAM 设置，物理CXL实验见后续§5.4。

**数据 → 画法：** 故障测试按次数分组、按数据结构分面；若某方案牺牲了其他指标，绝对时间柱旁需附该代价的独立单位，而不是仅按最快排序。 对读 [Cxlalloc F1–F6 分配器与一致性](../gallery/papers/asplos-2026-cxlalloc.md#图号导航)。

</details>

<a id="cxlalloc-f8"></a>
## 原图卡：Cxlalloc F8：多负载吞吐与内存随线程数变化的成对小多图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![七个YCSB/Twitter负载分别绘吞吐和PSS随线程数变化](../experimental/assets/asplos-2026-cxlalloc-F8.png)](../experimental/assets/asplos-2026-cxlalloc-F8.png)

**F8，物理 p12，ASPLOS 2026 作者托管会议排版稿，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-cxlalloc.md#cxlalloc-f8) · [原文](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=12)。

**先看图：** 灰区代表什么？没有 lightning PSS 或某些 cxl-shm 曲线的位置是零吗？

<details><summary>核对答案与选图建议</summary>

§5.2 是两路 Ice Lake DRAM 工作负载而非实体CXL pod；线程<=40单socket单NUMA，超过40（灰区）跨两个socket，内存仍绑NUMA0。每列负载上方画对数吞吐，下方PSS（GiB），不同列纵轴刻度可能不同，10次试验标准差误差线。Lightning PSS因过大未画；cxl-shm在MC-12/37不支持>1KiB分配而崩溃，并非0；mimalloc 不跨进程共享，仅作性能参照。正文报告Cxlalloc平均达 mimalloc 的93.9%性能，不是所有点。

**数据 → 画法：** 同一线程轴配对性能和空间，两种单位独立刻度；标记拓扑变化、失败或省略结果，避免把不可比功能和缺测当胜负。 对读 [Cxlalloc F1–F6 分配器与一致性](../gallery/papers/asplos-2026-cxlalloc.md#图号导航)。

</details>

<a id="cxlalloc-f9"></a>
## 原图卡：Cxlalloc F9：线程本地与跨线程释放的性能、内存对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![small heap threadtest与xmalloc吞吐和PSS随线程数变化](../experimental/assets/asplos-2026-cxlalloc-F9.png)](../experimental/assets/asplos-2026-cxlalloc-F9.png)

**F9，物理 p12，ASPLOS 2026 作者托管会议排版稿，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-cxlalloc.md#cxlalloc-f9) · [原文](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=12)。

**先看图：** 两个面板都叫小分配，能否把差异归于线程数本身？

<details><summary>核对答案与选图建议</summary>

§5.2.2 固定小对象，threadtest 主要为线程本地操作，xmalloc 为生产者消费者跨线程释放，需同步；均为 Ice Lake DRAM 平台10进程，线程超过40的灰区涉及双socket。吞吐上图对数轴，下图PSS GiB；作者报告threadtest Cxlalloc达mimalloc的47%、ralloc41%，xmalloc则81%与106%。这些是所报平均比率，不代表每个线程点。两组程序不同，不能据图分离某条CAS指令的独立代价。

**数据 → 画法：** 按操作局部性划分负载面板，同一横轴上下对齐吞吐/内存，读清误差线、不同尺度和硬件拓扑变化。 对读 [Cxlalloc F1–F6 机制](../gallery/papers/asplos-2026-cxlalloc.md#图号导航)。

</details>

<a id="cxlalloc-f10"></a>
## 原图卡：Cxlalloc F10：二维并发采样与仅一个可行配置点

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![huge allocation在不同进程数和线程数下的吞吐及PSS](../experimental/assets/asplos-2026-cxlalloc-F10.png)](../experimental/assets/asplos-2026-cxlalloc-F10.png)

**F10，物理 p12，ASPLOS 2026 作者托管会议排版稿，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-cxlalloc.md#cxlalloc-f10) · [原文](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=12)。

**先看图：** 为何80进程只有一个点？内存使用小意味着实际1GiB对象都驻留吗？

<details><summary>核对答案与选图建议</summary>

§5.3 固定1GiB对象与9.6M次操作；对比不同进程数（1/2/10/40/80）和线程数，80进程仅80线程一个点，不能虚构更小线程点。无其他分配器柱线，因为均崩溃或30分钟内未完成。图中PSS很小是微基准不访问完整分配数据，只主要反映元数据；不是9.6M GiB实物驻留。作者解释本地NUMA中映射开销制约扩展，跨NUMA的80线程代价不同。

**数据 → 画法：** 同一代码的二维并发用固定进程数的多曲线、线程数作横轴，保留不可行配置未采样；线性吞吐轴与PSS分面，另写实际触页范围。 对读 [Cxlalloc F1–F6 机制](../gallery/papers/asplos-2026-cxlalloc.md#图号导航)。

</details>

<a id="cxlalloc-f11"></a>
## 原图卡：Cxlalloc F11：对数轴上的CAS延迟分位与软件近似的适用性

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三种CAS实现的p50/p90/p99/p99.9随线程数变化](../experimental/assets/asplos-2026-cxlalloc-F11.png)](../experimental/assets/asplos-2026-cxlalloc-F11.png)

**F11，物理 p13，ASPLOS 2026 作者托管会议排版稿，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-cxlalloc.md#cxlalloc-f11) · [原文](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=13)。

**先看图：** 最快曲线的CAS是否就能在无跨主机HWcc的CXL pod保证原子性？

<details><summary>核对答案与选图建议</summary>

§5.4.1 三面板为CPU sw_cas、flush后CAS的软件近似 sw_flush_cas、设备近内存 hw_cas。四条百分位曲线在同一对数ns尺度；测到低延迟不等于跨主机原子性，前两个依赖HWcc，在无跨主机一致性的pod中不安全；第三为作者原型。16线程 hw_cas 相对 sw_flush_cas 的p50降低17.4%、p99降低20%；1线程反而更慢（p50 2.3µs、p99 2.8µs）。不能把模拟近似的语义和真实设备原语等同。

**数据 → 画法：** 按实现分面、共用对数轴，通过同色分位曲线区分典型值和尾部；完成语义与性能结论分别说明。 对读 [Cxlalloc F1–F6 机制](../gallery/papers/asplos-2026-cxlalloc.md#图号导航)。

</details>

<a id="diffuse-f10"></a>
## 原图卡：Diffuse F10 · 微基准弱扩展：最容易融合与几乎无收益

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Black-Scholes 和 Jacobi 两幅弱扩展吞吐折线图](../experimental/assets/asplos-2025-fusion-F10.png)](../experimental/assets/asplos-2025-fusion-F10.png)

**F10，物理 p11，ASPLOS 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-fusion.md#diffuse-f10) · [原文](https://rohany.github.io/publications/asplos2025-fusion.pdf#page=11)。

**先看图：** 两张折线的纵轴是否同尺度？GPU 越多时问题规模有无固定？为什么要保留 Jacobi？

<details><summary>核对答案与选图建议</summary>

§7：GPU 数每翻倍时问题规模相应增加、每处理器问题量保持不变，报告稳态每秒迭代数；不是固定总任务的强扩展速度。每点12次去除最快最慢后平均10次，排除预热。Black-Scholes 67个可融合操作，128 GPU 上融合相对未融合 10.7×；Jacobi 主要成本为稠密矩阵向量乘法，融合 0.93–1.08×，不能断言一定加速。两个面板纵轴上限50与100，跨面板比较位置会误导；图中未给误差条。F9 实为[物理 p10 的表格](https://rohany.github.io/publications/asplos2025-fusion.pdf#page=10)，67→1、3→2 是每轮 index task 数，不是 GPU 核时间之比。

**数据 → 画法：** 同一规模轴上的两条折线分面呈现正例和负例；固定每设备数据量时标注 weak scaling，不把 GPU 数的提升称为固定工作量加速。 同版机制图：[F2/F3/F4 分布式 IR 与依赖](design-specialized.md#diffuse-partition-dependencies)；[F1–F8](../gallery/papers/asplos-2025-fusion.md#图号导航)。

</details>

<a id="diffuse-f11"></a>
## 原图卡：Diffuse F11 · 稀疏求解器弱扩展与手工基线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CG 与 BiCGSTAB 弱扩展折线，包含 PETSc 等基线](../experimental/assets/asplos-2025-fusion-F11.png)](../experimental/assets/asplos-2025-fusion-F11.png)

**F11，物理 p11，ASPLOS 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-fusion.md#diffuse-f11) · [原文](https://rohany.github.io/publications/asplos2025-fusion.pdf#page=11)。

**先看图：** 为什么 CG 有 Manually Fused 而 BiCGSTAB 没有？是否能从曲线推出所有规模上都胜过 PETSc？

<details><summary>核对答案与选图建议</summary>

§7.1：CG 比较自然编写的高层程序、Diffuse 自动融合、已有手工融合、PETSc；BiCGSTAB 没有独立手工融合基线。对 PETSc 的比较将 Legate Sparse 的非零元坐标从64位调整为32位，以对齐 PETSc 的局部稀疏坐标优化。BiCGSTAB 相对 unfused 与 PETSc 的跨规模几何平均分别1.31×与1.15×，不能解释为每点最小值或固定规模的速度；相同迭代数也不必然等于完全一致的求解收敛率。

**数据 → 画法：** 多基线折线用一致的图例与线型；若只能对某些应用提供手工版本，就明确保留缺项，不用零填充。 同版机制图：[F2/F3/F4 分布式 IR 与依赖](design-specialized.md#diffuse-partition-dependencies)；[F1–F8](../gallery/papers/asplos-2025-fusion.md#图号导航)。

</details>

<a id="diffuse-f12"></a>
## 原图卡：Diffuse F12 · 三个实际应用的弱扩展和多GPU融合限制

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![GMG、CFD、TorchSWE 三面板随GPU数量变化的吞吐线](../experimental/assets/asplos-2025-fusion-F12.png)](../experimental/assets/asplos-2025-fusion-F12.png)

**F12，物理 p12，ASPLOS 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-fusion.md#diffuse-f12) · [原文](https://rohany.github.io/publications/asplos2025-fusion.pdf#page=12)。

**先看图：** 单 GPU 与多 GPU 相对收益是否相同？为何 TorchSWE 多出一条基线？

<details><summary>核对答案与选图建议</summary>

§7.1 原文：GMG 1.2×；CFD 1.8–2.3×，单 GPU 无分区因而可融合更长任务序列，多 GPU 时别名数据的依赖限制机会。TorchSWE 手工向量化基线使用 numpy.vectorize，Diffuse 相对 unfused 的几何平均1.61×，相对 Manually Fused 1.35×。不同面板纵轴不同，不能对曲线斜率或绝对高度直接横向比较。稳态与启动开销分开：F13 实为[物理 p12 的表格](https://rohany.github.io/publications/asplos2025-fusion.pdf#page=12)，8 GPU 的 standard/compiled warmup 与 break-even iterations；CG 99.44、CFD 25.21，不能把表中秒数当每轮时间。Black-Scholes 和 Jacobi 的 N/A 不等于零开销，分别涉及迅速摊销和编译与大核重叠。

**数据 → 画法：** 不同应用用小多图保留各自单位范围与基线；稳态趋势用折线、精确启动摊销用表，避免把两种实验混为一个归一化指标。 同版机制图：[F2/F3/F4 分布式 IR 与依赖](design-specialized.md#diffuse-partition-dependencies)；[F1–F8](../gallery/papers/asplos-2025-fusion.md#图号导航)。

</details>

<a id="netsparse-f10"></a>
## 原图卡：NetSparse F10 · 实测单机软件通信开销，用于校准模拟基线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![理想 SAOpt goodput 占链路速率百分比对数核数折线](../experimental/assets/micro-2025-netsparse-F10.png)](../experimental/assets/micro-2025-netsparse-F10.png)

**F10，物理 p10，MICRO 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-netsparse.md#netsparse-f10) · [原文](https://gergerog.github.io/files/micro25-3.pdf#page=10)。

**先看图：** 这是在128节点网络上测得的链路吞吐吗？64核端点百分数的分母是什么？

<details><summary>核对答案与选图建议</summary>

§8.1：作者在 NCSA Delta 64 OoO 核节点上进行理想化同节点核间通信，完全均衡、无网络开销；总传输量除以执行时间，再除以忽略包头的线速，得到 GPUT %。64核标注 K=128 为16.62%，K=1为2.25%；K{1,16,128} 对应4/64/512B属性。实测用于估计每个 PR 的软件开销以校准 SAOpt 模拟，不是 NetSparse 实物或跨机网络的实测。如实际存在负载不均衡和链路延迟，不能把此曲线直接移植为真实网络能力。

**数据 → 画法：** 对软件开销模型先展示可控制的实测，再在图注清楚写明测量域、单位和理想条件，避免将基线校准曲线误读为硬件有效性结果。 同版机制图：[F1、F4–F9 以及 F11 系统拓扑](../gallery/papers/micro-2025-netsparse.md#图号导航)。

</details>

<a id="netsparse-f15"></a>
## 原图卡：NetSparse F15 · 批大小扫描：控制软件开销和负载均衡

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五矩阵按 RIG batch size 分组的相对16k基线柱图](../experimental/assets/micro-2025-netsparse-F15.png)](../experimental/assets/micro-2025-netsparse-F15.png)

**F15，物理 p12，MICRO 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-netsparse.md#netsparse-f15) · [原文](https://gergerog.github.io/files/micro25-3.pdf#page=12)。

**先看图：** batch 越大越好吗？32k 是所有输入的最优值吗？

<details><summary>核对答案与选图建议</summary>

§9.3：128节点、K=16（64B属性）的模拟参数实验；batch 指每条 RIG 命令的非零元数，2k–128k，不是字节或交换机包大小；每个工作负载以其16k配置为分母。小 batch 增大软件开销，大 batch 可能增大 SNIC 线程不均衡。论文默认 arabic/queen/stokes 为32k，europe/uk 为8k，不保证每个输入都恰为最优。不同工作负载归一化基准不共享绝对时间。

**数据 → 画法：** 离散工作负载下多档参数用组柱保留中间峰值；图注明确单位及默认参数为何可能随输入变化。 同版机制图：[F4–F9 SNIC、交换机与缓存](../gallery/papers/micro-2025-netsparse.md#图号导航)。

</details>

<a id="netsparse-f16"></a>
## 原图卡：NetSparse F16 · RIG 单元数与收益饱和

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![2、4、8、16、32、64 个 RIG 单元的速度比例柱](../experimental/assets/micro-2025-netsparse-F16.png)](../experimental/assets/micro-2025-netsparse-F16.png)

**F16，物理 p12，MICRO 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-netsparse.md#netsparse-f16) · [原文](https://gergerog.github.io/files/micro25-3.pdf#page=12)。

**先看图：** 默认32个 RIG 单元为何合理？64个是否一定2×于32个？

<details><summary>核对答案与选图建议</summary>

§9.3 同128节点、K=16 模拟。以2个 RIG（1 server + 1 client）的配置为各矩阵基准，与 F15 的16k batch 分母完全不同。性能增长至默认32个单元后，64没有显著额外收益。此图能说明给定工作负载的速度饱和，但不能说明单元数增长的面积、能耗或硬件临界路径代价；应与 F20 成本图对照（[原文p13](https://gergerog.github.io/files/micro25-3.pdf#page=13)）。

**数据 → 画法：** 硬件资源数量的离散档位用单一基准归一化，并显式包括超过默认资源数的饱和点；速度饱和不是完整的设计成本结论。 同版机制图：[F4–F9 SNIC、交换机与缓存](../gallery/papers/micro-2025-netsparse.md#图号导航)。

</details>

<a id="netsparse-f17"></a>
## 原图卡：NetSparse F17 · 等待以换取包拼接，过长等待会回退

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![不同 CQ 最大拼接等待周期相对无拼接的分组柱图](../experimental/assets/micro-2025-netsparse-F17.png)](../experimental/assets/micro-2025-netsparse-F17.png)

**F17，物理 p12，MICRO 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-netsparse.md#netsparse-f17) · [原文](https://gergerog.github.io/files/micro25-3.pdf#page=12)。

**先看图：** 拼接等待为什么不是越长越好？0周期和500周期分别表示什么？

<details><summary>核对答案与选图建议</summary>

§9.3：128节点、K=16，扫描 PR 在 Concatenation Queue 中允许等待的最大值0至50000周期，以无拼接为基准；图中周期指 SNIC delay cycles，交换机等待也随之缩放，故不是只改变单个硬件时钟的受控实验。默认500周期；初期更多 PR 可拼接、改善流量开销，但过长等待可慢于无拼接。queen 的远端目的地时间局部性更高，收益最大；europe 最低。0周期不代表物理链路时延为零。

**数据 → 画法：** 参数既改变合并机会又增加等待时，显示零基线、默认值与极端失效点，避免只报告峰值；同时改动的参数在图注写明。 同版机制图：[F4–F9 SNIC、交换机与缓存](../gallery/papers/micro-2025-netsparse.md#图号导航)。

</details>

<a id="netsparse-f18"></a>
## 原图卡：NetSparse F18 · 缓存尺寸扫描：无缓存与无限容量边界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五个稀疏矩阵随每交换机缓存容量变化的多折线](../experimental/assets/micro-2025-netsparse-F18.png)](../experimental/assets/micro-2025-netsparse-F18.png)

**F18，物理 p12，MICRO 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-netsparse.md#netsparse-f18) · [原文](https://gergerog.github.io/files/micro25-3.pdf#page=12)。

**先看图：** 横轴 no cache、2、8、32、inf cache 是线性容量轴吗？所有工作负载都能从大缓存获益吗？

<details><summary>核对答案与选图建议</summary>

§9.3：仍是128节点、K=16 的模拟，纵轴相对于无 Property Cache 配置，容量从无缓存到每交换机2/8/32 MB及理想无限缓存。默认32 MB；arabic 最大约40%提升、stokes 即使无限缓存也几乎无收益，说明需求差异不能只按容量解决。两端 no cache/infinite 是类别边界，绝不是等距 MB 或真实可实现的无穷容量；容量档位间折线连接不构成连续测量。

**数据 → 画法：** 多输入共用离散容量轴可展示敏感性和收益上限；理想端点特别标记，避免把类别间斜率解释为每增加1MB的边际收益。 同版机制图：[F4–F9 SNIC、交换机与缓存](../gallery/papers/micro-2025-netsparse.md#图号导航)。

</details>

<a id="netsparse-f22"></a>
## 原图卡：NetSparse F22 · 拓扑鲁棒性：同一通信机制在三种网络中的加速

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![LeafSpine、HyperX、DragonFly 的对数分组柱图](../experimental/assets/micro-2025-netsparse-F22.png)](../experimental/assets/micro-2025-netsparse-F22.png)

**F22，物理 p14，MICRO 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-netsparse.md#netsparse-f22) · [原文](https://gergerog.github.io/files/micro25-3.pdf#page=14)。

**先看图：** 横轴的不同拓扑是否只改变了链路带宽？63×与45×能否解释为绝对网络速度之比？

<details><summary>核对答案与选图建议</summary>

§9.6：128节点、K=16，Leaf-Spine、HyperX、Dragonfly 的类似二分带宽、相同每链路延迟；后两者网络直径更大，拓扑与路由条件不同。纵轴是相对 SUOpt 的通信加速（对数轴），不是绝对通信时间；几何平均约63×、45×、57×，stokes 从LeafSpine 11×降到HyperX 4×，作者归因于更多跳数。比较的是机制在各网络的相对收益，不能直接从不同相对分母的柱推断两拓扑原始时间比。

**数据 → 画法：** 用同一工作负载分组的拓扑类别柱图表达鲁棒性，跨度大时对数轴加明确刻度和数值；反例与平均值一同保留。 同版机制图：[F5 RIG 与 F11 系统拓扑](../gallery/papers/micro-2025-netsparse.md#图号导航)。

</details>

<a id="revelator-f2"></a>
## 原图卡：Revelator F2 · 覆盖率和准确率分母不同的动机实验

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SpOT 在不同碎片化级别下的推测覆盖率和准确率两面板](../experimental/assets/isca-2026-revelator-F2.png)](../experimental/assets/isca-2026-revelator-F2.png)

**F2，物理 p4，arXiv:2508.02007v2（2026-06-25，同非实验图），固定样本，实验轨。** [署名与 CC0 1.0](../experimental/credits-isca-2026-revelator.md#revelator-f2) · [原文](https://arxiv.org/pdf/2508.02007v2#page=4)。

**先看图：** 覆盖率下降与准确率下降是同一事件吗？为什么右面板从70%起而左面板从0起？

<details><summary>核对答案与选图建议</summary>

§2.3.2：11个地址转换密集型负载上的平均推测覆盖率（被推测的TLB miss 的比例）与准确率（正确推测的比例），在不同内存碎片化条件下考察 SpOT；不是 Revelator 的实机速度。原文在低于1%时准确率接近100%且覆盖率>85%；正文描述10%时覆盖率约40%（图中约47%），并称10–20%时准确率约70%，但图示这两点约93%及87%。50%时覆盖率低于10%，准确率约74%。保留正文与图的差异，不用正文近似值替代图点。两面板轴尺度分别0–100与70–100%，横轴0.04%、0.05%、0.10%、10%等为不等量但等距类别，别把斜率解释成每百分点变化。

**数据 → 画法：** 覆盖与准确率分图且明确分母；同用百分比也不要将截断轴视觉幅度当作真实数值差异。 同版机制图：[F1传统／推测转换时序及F4/F5/F6机制](../gallery/papers/isca-2026-revelator.md)。

</details>

<a id="revelator-f3"></a>
## 原图卡：Revelator F3 · 分配干扰的四个机制相关实验

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![VMA和共运行应用数量、物理连续段数、连续段缩减和分配粒度四面板](../experimental/assets/isca-2026-revelator-F3.png)](../experimental/assets/isca-2026-revelator-F3.png)

**F3，物理 p4，arXiv:2508.02007v2（2026-06-25，同非实验图），固定样本，实验轨。** [署名与 CC0 1.0](../experimental/credits-isca-2026-revelator.md#revelator-f3) · [原文](https://arxiv.org/pdf/2508.02007v2#page=4)。

**先看图：** 哪些变量是并发数量，哪些是碎片结构的量化？原图 b/c 的总图注是否与轴匹配？

<details><summary>核对答案与选图建议</summary>

§2.3.3 使用初始利用率<1%的模拟，128GB、round-robin 调度、自定义1GB VMA分配微基准。(a) 多VMA（每VMA 1GB）与多应用两轴分别标示，64应用成功率约5–10%，64 VMA仍在60%以上。(b) 实际纵轴是连续物理段数量，(c) 是最大连续段尺寸缩减比例；总图注把(b)(c)的描述写反，按原面板轴及正文阅读并保留原图。hog rate是后台每前台100个分配页面对应后台分配量，不是CPU占比；(d) 16个并发应用，单次执行轮分配4096→16页，成功率100%→11%；这是分配模式，而非翻译命中率。正文80% hog rate 的约32页并非(c)图上最高40%的点。

**数据 → 画法：** 把干扰量、结构性中间指标与目标成功率分为多个面板；逐一核对图注和坐标，不用重复单位掩盖不同分母与条件。 同版机制图：[F1传统／推测转换时序及F4/F5/F6机制](../gallery/papers/isca-2026-revelator.md)。

</details>

<a id="revelator-f7"></a>
## 原图卡：Revelator F7 · 连续分配粒度与哈希重试数的联合敏感性

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![固定40%利用率下1–4个哈希层、不同碎片模式与连续页数的折线小多图](../experimental/assets/isca-2026-revelator-F7.png)](../experimental/assets/isca-2026-revelator-F7.png)

**F7，物理 p8，arXiv:2508.02007v2（2026-06-25，同非实验图），固定样本，实验轨。** [署名与 CC0 1.0](../experimental/credits-isca-2026-revelator.md#revelator-f7) · [原文](https://arxiv.org/pdf/2508.02007v2#page=8)。

**先看图：** k 是页数还是字节？同一利用率下为什么重试数与连续区域粒度都重要？

<details><summary>核对答案与选图建议</summary>

§4.4：自定义 allocation-heavy 微基准使用模拟基础设施，固定40%内存已分配，CityHash 在k页粒度选择候选物理区；横轴明确标为1、2¹…2¹⁰连续页，正文写k从1到10，存在记法差异，保留原轴。1–4 tier 表示独立候选尝试数而不是不同缓存层级；增加尝试提升找到可用范围的机会；k=1不要求跨页连续性，按作者分析只依赖空闲页比例。原图图例标为 High/Medium/Small fragmentation，深色 High 曲线在k大时位于上方，而§6高碎片定义为可用2MB页较少，不能未经核验将图例重标或声称高碎片必然帮助连续分配。它支持按k和tier观察边界，不独立证明真实系统的延迟或吞吐。

**数据 → 画法：** 两个离散参数用一维折线加小多图；保持同一纵轴，图例与实验条件的定义有疑点时标注而非改绘。 同版机制图：[F1传统／推测转换时序及F4/F5/F6机制](../gallery/papers/isca-2026-revelator.md)。

</details>

<a id="revelator-f15"></a>
## 原图卡：Revelator F15 · 哈希层数与内存利用率：固定分配策略的敏感性

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![中度碎片下0–80%利用率与1–5个分配层的成组柱](../experimental/assets/isca-2026-revelator-F15.png)](../experimental/assets/isca-2026-revelator-F15.png)

**F15，物理 p12，arXiv:2508.02007v2（2026-06-25，同非实验图），固定样本，实验轨。** [署名与 CC0 1.0](../experimental/credits-isca-2026-revelator.md#revelator-f15) · [原文](https://arxiv.org/pdf/2508.02007v2#page=12)。

**先看图：** 最优层数是否随内存占用变化？为什么多哈希层可能反而慢？

<details><summary>核对答案与选图建议</summary>

§7.1：11负载模拟，medium fragmentation，改变内存利用率0–80%，分组1至5个tier（候选hash尝试）；以对应THP为基准。空闲充足时一级候选就可能成功，额外候选引入无效推测请求；40%时两级更优，80%时四级可能低于1×，作者报告约4%减速。正文提80%时仍可取得8%平均收益，但图中80%固定档几乎均在1×附近或以下，不能把8%指定给图中的某个固定档。原图0.9起轴会放大差异；与F6动态过滤策略对读，但此图本身不是过滤器消融。

**数据 → 画法：** 离散负载压力×资源级别用分组柱保留峰值与负收益点；画出1×参考线并避免掩盖低于基线的档位。 同版机制图：[F4总体、F6度数过滤、F8虚拟化与F9 NUMA](../gallery/papers/isca-2026-revelator.md)。

</details>
