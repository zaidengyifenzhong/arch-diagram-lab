# 异构内存放置：预测、命中与能耗

[实验图鉴总览](experimental-figures.md) · [缓存一致性实验](experimental-cache-coherence.md)

区别预测任务误差、DRAM服务的请求比例、能耗模型和替换策略边际贡献；不把代理指标当真实应用加速，也不忽略图注和数据的矛盾。

<a id="adjacent-lstm-f2"></a>
## 原图卡：Adjacent LSTM F2：DRAM命中率与Oracle基线措辞的冲突

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PARSEC/Rodinia八负载四页面调度方案的DRAM命中率柱状对比](../experimental/assets/parma-ditam-2023-adjacent-lstm-F2.png)](../experimental/assets/parma-ditam-2023-adjacent-lstm-F2.png)

**F2，物理 p8，PARMA-DITAM 2023, OASIcs 107, article 7, exact 12-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2023-adjacent-lstm.md#adjacent-lstm-f2) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.7/OASIcs.PARMA-DITAM.2023.7.pdf#page=8)。

**先看图：** 图注说以Oracle归一化，为什么Oracle各组柱高度并不都等于1？65.5%能否理解为程序加速比？

<details><summary>核对答案与选图建议</summary>

§4.2定义DRAM hit-rate为请求由DRAM服务的比例，纵轴也是DRAM hit-rate；图注却称归一化到Oracle，图中Oracle柱随负载变动并非恒1（RD3约0.53，RD4约0.56）。因此不擅自将任一负载柱解释为相对Oracle比，保留原图并提示图注/图轴冲突，具体归一化分母仍不明确。正文报告较History和Kleio最高命中率收益65.5%/32.7%，不是端到端加速；Oracle使用先验全信息穷举，不是实机可部署基线。

**数据 → 画法：** 命中率应明确命中请求/总请求；若改为相对于Oracle归一化，保证基准列恒1并声明分母，不能同时用原始命中率标签。

</details>

<a id="adjacent-lstm-f3"></a>
## 原图卡：Adjacent LSTM F3：预测RMSE的log箱线图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![八负载每负载三预测器RMSE箱线图和离散点，对数纵轴](../experimental/assets/parma-ditam-2023-adjacent-lstm-F3.png)](../experimental/assets/parma-ditam-2023-adjacent-lstm-F3.png)

**F3，物理 p8，PARMA-DITAM 2023, OASIcs 107, article 7, exact 12-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2023-adjacent-lstm.md#adjacent-lstm-f3) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.7/OASIcs.PARMA-DITAM.2023.7.pdf#page=8)。

**先看图：** 箱体中位数可直接代表作者报告的平均RMSE降低74.8%吗？最低误差是否能推出DRAM命中率最优？

<details><summary>核对答案与选图建议</summary>

§4.2：预测误差RMSE箱线图纵轴对数；作者报告相对History/Kleio平均RMSE降低74.8%/54.9%。箱体、须、离群点的具体统计定义或样本分组未在该图及正文明确，不能假定均值、标准误或精确四分位规则。预测准确度不等于放置结果，F2中PS1–PS3和RD2仍远离Oracle，容量与排序/迁移策略也影响最终命中。

**数据 → 画法：** 预测误差应另画分布，明确样本单位、轴变换和箱须定义；系统指标单列，不能将模型误差下降等同应用性能提升。

</details>

<a id="adjacent-lstm-f4"></a>
## 原图卡：Adjacent LSTM F4：能耗模型与归一化分母核对

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三个调度器在八负载的归一化能耗柱](../experimental/assets/parma-ditam-2023-adjacent-lstm-F4.png)](../experimental/assets/parma-ditam-2023-adjacent-lstm-F4.png)

**F4，物理 p9，PARMA-DITAM 2023, OASIcs 107, article 7, exact 12-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2023-adjacent-lstm.md#adjacent-lstm-f4) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.7/OASIcs.PARMA-DITAM.2023.7.pdf#page=9)。

**先看图：** History为何不是每组都等于1？正文对PS3读写比例的解释和Table 1能对应上吗？

<details><summary>核对答案与选图建议</summary>

§4.2/F4采用文献[21]的DRAM+NVM能耗模型，非实机功率/能耗。图注称以History归一化，但History柱从PS1约0.15到RD2约1变化，未说明共同分母还是另一种归一方式；不认为每工作负载已各自除以History。作者报告最多较History/Kleio少38.7%/24.3%。正文称PS3为read-heavy且write/read=0.19，而Table 1列中PS3写165495、读31915，write/read≈5.19，0.19是其倒数；保留图文表冲突，不能用其证明低能耗因读多。

**数据 → 画法：** 归一化能耗报告必须写明分母是按工作负载还是统一参考，明确单位和计算模型；使用读写计数支持机制解释时应核对比值方向。

</details>

<a id="adjacent-lstm-f5"></a>
## 原图卡：Adjacent LSTM F5：固定调度框架下替换策略的边际收益

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![八负载LRU与Clustered-LRU的DRAM hit-rate柱状对照](../experimental/assets/parma-ditam-2023-adjacent-lstm-F5.png)](../experimental/assets/parma-ditam-2023-adjacent-lstm-F5.png)

**F5，物理 p9，PARMA-DITAM 2023, OASIcs 107, article 7, exact 12-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2023-adjacent-lstm.md#adjacent-lstm-f5) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.7/OASIcs.PARMA-DITAM.2023.7.pdf#page=9)。

**先看图：** F5能否说明新LSTM预测器比History快？相较F2为什么是不同的一组柱？

<details><summary>核对答案与选图建议</summary>

§4.2/F5是在同一LSTM页面调度框架下比较替换策略（按页LRU vs 按访问行为聚类的Clustered-LRU），并非重新比较预测器。作者称最高命中率改善8.1%；图未提供数值表，注意区分相对百分比和命中率百分点，不由像素硬读精确值。指标仍是DRAM命中率，非端到端速度；图中的两组与F2四方案的基准、实验配置未明确全等，不能直接拼接数值。

**数据 → 画法：** 消融机制应固定主框架，只换待比较策略并标明指标与参数；说明收益是相对值还是百分点，并避免跨图拼接未匹配条件。

</details>
