# 实验原图来源与署名 · DCC: Data-Centric Compilation of Machine Learning Kernels for Processing-In-Memory Architectures

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="dcc-f2"></a>
## DCC F2：针对同一内核的计算和数据重排时间分解

[原文物理 p4](https://arxiv.org/pdf/2511.15503v5#page=4) · [读图与统计边界](../docs/experimental-components-continued.md#dcc-f2)

![DCC F2：Reduction与GEMV尺寸/批次组合，T/B/D三种方案的时间堆叠和加速标记。](assets/isca-2026-dcc-F2.png)

署名：Peiming Yang、Sankeerth Durvasula、Ivan Fernandez、Mohammad Sadrosadati、Onur Mutlu、Gennady Pekhimenko、Christina Giannoula。*DCC: Data-Centric Compilation of Machine Learning Kernels for Processing-In-Memory Architectures*。[arXiv DOI 10.48550/arXiv.2511.15503](https://doi.org/10.48550/arXiv.2511.15503)。固定样本论文独立实验轨；19页 [arXiv:2511.15503v5](https://arxiv.org/abs/2511.15503v5) PDF，不混用正式会议版图号及许可。源文件 2,158,248 字节，SHA-256 `5682c7c0c805b3145b15eb5b55a1db81d491211b7fc0155cc919462c657ad349`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F2图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F2以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="dcc-f8"></a>
## DCC F8：AttAcc内核性能：相对于GPU的加速和DCC额外收益

[原文物理 p11](https://arxiv.org/pdf/2511.15503v5#page=11) · [读图与统计边界](../docs/experimental-sensitivity-continued.md#dcc-f8)

![DCC F8：ATTN、GEMV、RED三个面板，AttAcc和AttAcc+DCC相对GPU，红线1×。](assets/isca-2026-dcc-F8.png)

署名：Peiming Yang、Sankeerth Durvasula、Ivan Fernandez、Mohammad Sadrosadati、Onur Mutlu、Gennady Pekhimenko、Christina Giannoula。*DCC: Data-Centric Compilation of Machine Learning Kernels for Processing-In-Memory Architectures*。[arXiv DOI 10.48550/arXiv.2511.15503](https://doi.org/10.48550/arXiv.2511.15503)。固定样本论文独立实验轨；19页 [arXiv:2511.15503v5](https://arxiv.org/abs/2511.15503v5) PDF，不混用正式会议版图号及许可。源文件 2,158,248 字节，SHA-256 `5682c7c0c805b3145b15eb5b55a1db81d491211b7fc0155cc919462c657ad349`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="dcc-f9"></a>
## DCC F9：不同PIM后端的适用内核与图内反例

[原文物理 p11](https://arxiv.org/pdf/2511.15503v5#page=11) · [读图与统计边界](../docs/experimental-sensitivity-continued.md#dcc-f9)

![DCC F9：HBM-PIM和HBM-PIM+DCC的GEMV、RED、VA、RELU四面板，GPU-relative speedup。](assets/isca-2026-dcc-F9.png)

署名：Peiming Yang、Sankeerth Durvasula、Ivan Fernandez、Mohammad Sadrosadati、Onur Mutlu、Gennady Pekhimenko、Christina Giannoula。*DCC: Data-Centric Compilation of Machine Learning Kernels for Processing-In-Memory Architectures*。[arXiv DOI 10.48550/arXiv.2511.15503](https://doi.org/10.48550/arXiv.2511.15503)。固定样本论文独立实验轨；19页 [arXiv:2511.15503v5](https://arxiv.org/abs/2511.15503v5) PDF，不混用正式会议版图号及许可。源文件 2,158,248 字节，SHA-256 `5682c7c0c805b3145b15eb5b55a1db81d491211b7fc0155cc919462c657ad349`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="dcc-f10"></a>
## DCC F10：批次和输出维度对编译器增量收益的影响

[原文物理 p11](https://arxiv.org/pdf/2511.15503v5#page=11) · [读图与统计边界](../docs/experimental-sensitivity-continued.md#dcc-f10)

![DCC F10：HBM-PIM与AttAcc分别以默认后端为参照，输出维度与Batch Size 1/2/4/8。](assets/isca-2026-dcc-F10.png)

署名：Peiming Yang、Sankeerth Durvasula、Ivan Fernandez、Mohammad Sadrosadati、Onur Mutlu、Gennady Pekhimenko、Christina Giannoula。*DCC: Data-Centric Compilation of Machine Learning Kernels for Processing-In-Memory Architectures*。[arXiv DOI 10.48550/arXiv.2511.15503](https://doi.org/10.48550/arXiv.2511.15503)。固定样本论文独立实验轨；19页 [arXiv:2511.15503v5](https://arxiv.org/abs/2511.15503v5) PDF，不混用正式会议版图号及许可。源文件 2,158,248 字节，SHA-256 `5682c7c0c805b3145b15eb5b55a1db81d491211b7fc0155cc919462c657ad349`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F10以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="dcc-f11"></a>
## DCC F11：端到端推理的阶段分解：编译与卸载范围同时改变

[原文物理 p12](https://arxiv.org/pdf/2511.15503v5#page=12) · [读图与统计边界](../docs/experimental-components-continued.md#dcc-f11)

![DCC F11：GPT3-13B、LLaMA2-33B按batch及输入/输出长度分面，GPU、AttAccBase/Full与DCC变体五种归一化堆叠。](assets/isca-2026-dcc-F11.png)

署名：Peiming Yang、Sankeerth Durvasula、Ivan Fernandez、Mohammad Sadrosadati、Onur Mutlu、Gennady Pekhimenko、Christina Giannoula。*DCC: Data-Centric Compilation of Machine Learning Kernels for Processing-In-Memory Architectures*。[arXiv DOI 10.48550/arXiv.2511.15503](https://doi.org/10.48550/arXiv.2511.15503)。固定样本论文独立实验轨；19页 [arXiv:2511.15503v5](https://arxiv.org/abs/2511.15503v5) PDF，不混用正式会议版图号及许可。源文件 2,158,248 字节，SHA-256 `5682c7c0c805b3145b15eb5b55a1db81d491211b7fc0155cc919462c657ad349`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="dcc-f12"></a>
## DCC F12：扩大多GPU系统与数值精度后的时间组成

[原文物理 p12](https://arxiv.org/pdf/2511.15503v5#page=12) · [读图与统计边界](../docs/experimental-components-continued.md#dcc-f12)

![DCC F12：MT-NLG-310B，FP16/FP8，batch 16/32/64，含Communication阶段。](assets/isca-2026-dcc-F12.png)

署名：Peiming Yang、Sankeerth Durvasula、Ivan Fernandez、Mohammad Sadrosadati、Onur Mutlu、Gennady Pekhimenko、Christina Giannoula。*DCC: Data-Centric Compilation of Machine Learning Kernels for Processing-In-Memory Architectures*。[arXiv DOI 10.48550/arXiv.2511.15503](https://doi.org/10.48550/arXiv.2511.15503)。固定样本论文独立实验轨；19页 [arXiv:2511.15503v5](https://arxiv.org/abs/2511.15503v5) PDF，不混用正式会议版图号及许可。源文件 2,158,248 字节，SHA-256 `5682c7c0c805b3145b15eb5b55a1db81d491211b7fc0155cc919462c657ad349`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F12图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F12以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="dcc-f13"></a>
## DCC F13：两类PIM后端的计算与重排耗时对照

[原文物理 p12](https://arxiv.org/pdf/2511.15503v5#page=12) · [读图与统计边界](../docs/experimental-components-continued.md#dcc-f13)

![DCC F13：HBM-PIM与AttAcc的不同kernel、B=1/4，归一化计算和重排堆叠时间。](assets/isca-2026-dcc-F13.png)

署名：Peiming Yang、Sankeerth Durvasula、Ivan Fernandez、Mohammad Sadrosadati、Onur Mutlu、Gennady Pekhimenko、Christina Giannoula。*DCC: Data-Centric Compilation of Machine Learning Kernels for Processing-In-Memory Architectures*。[arXiv DOI 10.48550/arXiv.2511.15503](https://doi.org/10.48550/arXiv.2511.15503)。固定样本论文独立实验轨；19页 [arXiv:2511.15503v5](https://arxiv.org/abs/2511.15503v5) PDF，不混用正式会议版图号及许可。源文件 2,158,248 字节，SHA-256 `5682c7c0c805b3145b15eb5b55a1db81d491211b7fc0155cc919462c657ad349`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F13图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F13以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="dcc-f14"></a>
## DCC F14：能量分解与模拟器能耗模型

[原文物理 p13](https://arxiv.org/pdf/2511.15503v5#page=13) · [读图与统计边界](../docs/experimental-cost-continued.md#dcc-f14)

![DCC F14：GPT3-13B和LLaMA2-33B，GPU、AttAccFull、AttAccFull+DCC的归一化能耗与阶段。](assets/isca-2026-dcc-F14.png)

署名：Peiming Yang、Sankeerth Durvasula、Ivan Fernandez、Mohammad Sadrosadati、Onur Mutlu、Gennady Pekhimenko、Christina Giannoula。*DCC: Data-Centric Compilation of Machine Learning Kernels for Processing-In-Memory Architectures*。[arXiv DOI 10.48550/arXiv.2511.15503](https://doi.org/10.48550/arXiv.2511.15503)。固定样本论文独立实验轨；19页 [arXiv:2511.15503v5](https://arxiv.org/abs/2511.15503v5) PDF，不混用正式会议版图号及许可。源文件 2,158,248 字节，SHA-256 `5682c7c0c805b3145b15eb5b55a1db81d491211b7fc0155cc919462c657ad349`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F14图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F14以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="dcc-f15"></a>
## DCC F15：在线编译冷启动的序列与局部放大

[原文物理 p14](https://arxiv.org/pdf/2511.15503v5#page=14) · [读图与统计边界](../docs/experimental-time.md#dcc-f15)

![DCC F15：Online/Offline DCC随Batch ID的Speedup轨迹，左侧冷启动区域及局部放大框。](assets/isca-2026-dcc-F15.png)

署名：Peiming Yang、Sankeerth Durvasula、Ivan Fernandez、Mohammad Sadrosadati、Onur Mutlu、Gennady Pekhimenko、Christina Giannoula。*DCC: Data-Centric Compilation of Machine Learning Kernels for Processing-In-Memory Architectures*。[arXiv DOI 10.48550/arXiv.2511.15503](https://doi.org/10.48550/arXiv.2511.15503)。固定样本论文独立实验轨；19页 [arXiv:2511.15503v5](https://arxiv.org/abs/2511.15503v5) PDF，不混用正式会议版图号及许可。源文件 2,158,248 字节，SHA-256 `5682c7c0c805b3145b15eb5b55a1db81d491211b7fc0155cc919462c657ad349`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F15图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F15以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

