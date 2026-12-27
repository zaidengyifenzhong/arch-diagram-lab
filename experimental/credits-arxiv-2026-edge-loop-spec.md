# 实验原图来源与署名 · Enabling DRAM- and Energy-Efficient Pipelined Self-Speculative Decoding of Looped Transformers on an Edge GPU

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="edgeloopspec-f1"></a>
## EdgeLoopSpec F1：EdgeLoopSpec F1：DRAM访问量/容量与任务准确率—能耗

[原文物理 p1](https://arxiv.org/pdf/2612.34918v1#page=1) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#edgeloopspec-f1)

![上两组GB绝对堆叠按context；下不同模型各方法准确率对J/accepted token对数散点](assets/arxiv-2026-edge-loop-spec-F1.png)

署名：Stef Cuyckens、Robin Geens、Chao Fang、Marian Verhelst。*Enabling DRAM- and Energy-Efficient Pipelined Self-Speculative Decoding of Looped Transformers on an Edge GPU*。[arXiv DOI 10.48550/arXiv.2612.34918](https://doi.org/10.48550/arXiv.2612.34918)。样本外；11页 [arXiv 2612.34918v1](https://arxiv.org/abs/2612.34918v1) PDF，不混用正式会议版图号及许可。源文件 622,831 字节，SHA-256 `ec606329551aa7ce781b2b8d3741ce248296aaf3ca76370f68bf7c28eaccb6f0`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F1图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F1以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="edgeloopspec-f6"></a>
## EdgeLoopSpec F6：EdgeLoopSpec F6：Roofline与DRAM流量—整板每步能耗关联

[原文物理 p6](https://arxiv.org/pdf/2612.34918v1#page=6) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#edgeloopspec-f6)

![左对数roofline五解码方法不同context、右每step GB到J散点线](assets/arxiv-2026-edge-loop-spec-F6.png)

署名：Stef Cuyckens、Robin Geens、Chao Fang、Marian Verhelst。*Enabling DRAM- and Energy-Efficient Pipelined Self-Speculative Decoding of Looped Transformers on an Edge GPU*。[arXiv DOI 10.48550/arXiv.2612.34918](https://doi.org/10.48550/arXiv.2612.34918)。样本外；11页 [arXiv 2612.34918v1](https://arxiv.org/abs/2612.34918v1) PDF，不混用正式会议版图号及许可。源文件 622,831 字节，SHA-256 `ec606329551aa7ce781b2b8d3741ce248296aaf3ca76370f68bf7c28eaccb6f0`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="edgeloopspec-f7"></a>
## EdgeLoopSpec F7：EdgeLoopSpec F7：BF16共享KV的能效、流量和接受率解释

[原文物理 p7](https://arxiv.org/pdf/2612.34918v1#page=7) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#edgeloopspec-f7)

![左能量/accepted token随context；中4K/32K访问GB堆叠及a、tokens/s；右容量曲线](assets/arxiv-2026-edge-loop-spec-F7.png)

署名：Stef Cuyckens、Robin Geens、Chao Fang、Marian Verhelst。*Enabling DRAM- and Energy-Efficient Pipelined Self-Speculative Decoding of Looped Transformers on an Edge GPU*。[arXiv DOI 10.48550/arXiv.2612.34918](https://doi.org/10.48550/arXiv.2612.34918)。样本外；11页 [arXiv 2612.34918v1](https://arxiv.org/abs/2612.34918v1) PDF，不混用正式会议版图号及许可。源文件 622,831 字节，SHA-256 `ec606329551aa7ce781b2b8d3741ce248296aaf3ca76370f68bf7c28eaccb6f0`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="edgeloopspec-f8"></a>
## EdgeLoopSpec F8：EdgeLoopSpec F8：循环与非循环模型的长上下文板级能耗

[原文物理 p7](https://arxiv.org/pdf/2612.34918v1#page=7) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#edgeloopspec-f8)

![1K到32K，Ouro-1.4B LoopSpec、Qwen3-4B AR、四技术组合J/accepted token](assets/arxiv-2026-edge-loop-spec-F8.png)

署名：Stef Cuyckens、Robin Geens、Chao Fang、Marian Verhelst。*Enabling DRAM- and Energy-Efficient Pipelined Self-Speculative Decoding of Looped Transformers on an Edge GPU*。[arXiv DOI 10.48550/arXiv.2612.34918](https://doi.org/10.48550/arXiv.2612.34918)。样本外；11页 [arXiv 2612.34918v1](https://arxiv.org/abs/2612.34918v1) PDF，不混用正式会议版图号及许可。源文件 622,831 字节，SHA-256 `ec606329551aa7ce781b2b8d3741ce248296aaf3ca76370f68bf7c28eaccb6f0`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="edgeloopspec-f9"></a>
## EdgeLoopSpec F9：EdgeLoopSpec F9：早退与逐LI位宽的质量—每步能耗Pareto图

[原文物理 p7](https://arxiv.org/pdf/2612.34918v1#page=7) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#edgeloopspec-f9)

![三种marker位宽/早退、mean accuracy阈值、Pareto front与10.5%箭头](assets/arxiv-2026-edge-loop-spec-F9.png)

署名：Stef Cuyckens、Robin Geens、Chao Fang、Marian Verhelst。*Enabling DRAM- and Energy-Efficient Pipelined Self-Speculative Decoding of Looped Transformers on an Edge GPU*。[arXiv DOI 10.48550/arXiv.2612.34918](https://doi.org/10.48550/arXiv.2612.34918)。样本外；11页 [arXiv 2612.34918v1](https://arxiv.org/abs/2612.34918v1) PDF，不混用正式会议版图号及许可。源文件 622,831 字节，SHA-256 `ec606329551aa7ce781b2b8d3741ce248296aaf3ca76370f68bf7c28eaccb6f0`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="edgeloopspec-f10"></a>
## EdgeLoopSpec F10：EdgeLoopSpec F10：相同page预算下的每步KV流量与准确率标记

[原文物理 p8](https://arxiv.org/pdf/2612.34918v1#page=8) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#edgeloopspec-f10)

![HiKV channels、Quest pages；三cache/selection组合GB/step，虚线no-selection和下降箭头](assets/arxiv-2026-edge-loop-spec-F10.png)

署名：Stef Cuyckens、Robin Geens、Chao Fang、Marian Verhelst。*Enabling DRAM- and Energy-Efficient Pipelined Self-Speculative Decoding of Looped Transformers on an Edge GPU*。[arXiv DOI 10.48550/arXiv.2612.34918](https://doi.org/10.48550/arXiv.2612.34918)。样本外；11页 [arXiv 2612.34918v1](https://arxiv.org/abs/2612.34918v1) PDF，不混用正式会议版图号及许可。源文件 622,831 字节，SHA-256 `ec606329551aa7ce781b2b8d3741ce248296aaf3ca76370f68bf7c28eaccb6f0`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F10以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="edgeloopspec-f11"></a>
## EdgeLoopSpec F11：EdgeLoopSpec F11：投机集合单项收益与联合边际收益

[原文物理 p9](https://arxiv.org/pdf/2612.34918v1#page=9) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#edgeloopspec-f11)

![(a)32K各drafting set独立正负节能、(b)在已选择两组上再添加的边际变化、(c)4K/32K实测能耗及a](assets/arxiv-2026-edge-loop-spec-F11.png)

署名：Stef Cuyckens、Robin Geens、Chao Fang、Marian Verhelst。*Enabling DRAM- and Energy-Efficient Pipelined Self-Speculative Decoding of Looped Transformers on an Edge GPU*。[arXiv DOI 10.48550/arXiv.2612.34918](https://doi.org/10.48550/arXiv.2612.34918)。样本外；11页 [arXiv 2612.34918v1](https://arxiv.org/abs/2612.34918v1) PDF，不混用正式会议版图号及许可。源文件 622,831 字节，SHA-256 `ec606329551aa7ce781b2b8d3741ce248296aaf3ca76370f68bf7c28eaccb6f0`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="edgeloopspec-f12"></a>
## EdgeLoopSpec F12：EdgeLoopSpec F12：四项技术递进叠加的能耗与吞吐

[原文物理 p9](https://arxiv.org/pdf/2612.34918v1#page=9) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#edgeloopspec-f12)

![4K/32K两分面，横条mJ/accepted token、右侧tokens/s同配置；LoopSpec/LoopCache及累积四技术](assets/arxiv-2026-edge-loop-spec-F12.png)

署名：Stef Cuyckens、Robin Geens、Chao Fang、Marian Verhelst。*Enabling DRAM- and Energy-Efficient Pipelined Self-Speculative Decoding of Looped Transformers on an Edge GPU*。[arXiv DOI 10.48550/arXiv.2612.34918](https://doi.org/10.48550/arXiv.2612.34918)。样本外；11页 [arXiv 2612.34918v1](https://arxiv.org/abs/2612.34918v1) PDF，不混用正式会议版图号及许可。源文件 622,831 字节，SHA-256 `ec606329551aa7ce781b2b8d3741ce248296aaf3ca76370f68bf7c28eaccb6f0`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F12图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F12以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
