# 实验原图来源与署名 · Dissecting NVIDIA Blackwell: Tensor Memory And The Limits Of Isolated Kernel Benchmarks

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="blackwellstudy-f2"></a>
## BlackwellStudy F2：Blackwell F2：TMEM单warp与SM带宽层次

[原文物理 p5](https://arxiv.org/pdf/2612.19167v1#page=5) · [读图与统计边界](../docs/experimental-specialized-performance.md#blackwellstudy-f2)

![双分面：每warp每wait在途字节对B/cycle、warp数对SM聚合B/cycle，load/store多width点](assets/arxiv-2026-blackwell-study-F2.png)

署名：Yunwei Li、Zhongzhu Zhou、Zhaofu Li。*Dissecting NVIDIA Blackwell: Tensor Memory And The Limits Of Isolated Kernel Benchmarks*。[arXiv DOI 10.48550/arXiv.2612.19167](https://doi.org/10.48550/arXiv.2612.19167)。样本外；62页 [arXiv 2612.19167v1](https://arxiv.org/abs/2612.19167v1) PDF，不混用正式会议版图号及许可。源文件 680,873 字节，SHA-256 `c8b6329732fa4ff9ff0b95c24cad93417ab6b4de3b231107bf658d6b6477ac90`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F2图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F2以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="blackwellstudy-f3"></a>
## BlackwellStudy F3：Blackwell F3：热缓存偏差、flush方法与匹配工作集

[原文物理 p10](https://arxiv.org/pdf/2612.19167v1#page=10) · [读图与统计边界](../docs/experimental-specialized-performance.md#blackwellstudy-f3)

![三面板：循环权重reuse set的时间热基线比；flush差分与大工作集平台；匹配site的BF16加速](assets/arxiv-2026-blackwell-study-F3.png)

署名：Yunwei Li、Zhongzhu Zhou、Zhaofu Li。*Dissecting NVIDIA Blackwell: Tensor Memory And The Limits Of Isolated Kernel Benchmarks*。[arXiv DOI 10.48550/arXiv.2612.19167](https://doi.org/10.48550/arXiv.2612.19167)。样本外；62页 [arXiv 2612.19167v1](https://arxiv.org/abs/2612.19167v1) PDF，不混用正式会议版图号及许可。源文件 680,873 字节，SHA-256 `c8b6329732fa4ff9ff0b95c24cad93417ab6b4de3b231107bf658d6b6477ac90`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F3图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F3以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="blackwellstudy-f4"></a>
## BlackwellStudy F4：Blackwell F4：局部GEMM比值和完整服务步骤的测量边界

[原文物理 p12](https://arxiv.org/pdf/2612.19167v1#page=12) · [读图与统计边界](../docs/experimental-specialized-performance.md#blackwellstudy-f4)

![左每projection的isolated归一化点图；右GEMM-only三阶段与三种serving context速度比](assets/arxiv-2026-blackwell-study-F4.png)

署名：Yunwei Li、Zhongzhu Zhou、Zhaofu Li。*Dissecting NVIDIA Blackwell: Tensor Memory And The Limits Of Isolated Kernel Benchmarks*。[arXiv DOI 10.48550/arXiv.2612.19167](https://doi.org/10.48550/arXiv.2612.19167)。样本外；62页 [arXiv 2612.19167v1](https://arxiv.org/abs/2612.19167v1) PDF，不混用正式会议版图号及许可。源文件 680,873 字节，SHA-256 `c8b6329732fa4ff9ff0b95c24cad93417ab6b4de3b231107bf658d6b6477ac90`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="blackwellstudy-f5"></a>
## BlackwellStudy F5：Blackwell F5：精度阶梯的原生tensor-core峰值

[原文物理 p22](https://arxiv.org/pdf/2612.19167v1#page=22) · [读图与统计边界](../docs/experimental-specialized-performance.md#blackwellstudy-f5)

![B200 GB200 B300 GB300对FP16 FP8 MXFP8 MXFP4 NVFP4原生吞吐的分组柱](assets/arxiv-2026-blackwell-study-F5.png)

署名：Yunwei Li、Zhongzhu Zhou、Zhaofu Li。*Dissecting NVIDIA Blackwell: Tensor Memory And The Limits Of Isolated Kernel Benchmarks*。[arXiv DOI 10.48550/arXiv.2612.19167](https://doi.org/10.48550/arXiv.2612.19167)。样本外；62页 [arXiv 2612.19167v1](https://arxiv.org/abs/2612.19167v1) PDF，不混用正式会议版图号及许可。源文件 680,873 字节，SHA-256 `c8b6329732fa4ff9ff0b95c24cad93417ab6b4de3b231107bf658d6b6477ac90`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="blackwellstudy-f7"></a>
## BlackwellStudy F7：Blackwell F7：L2与HBM共享层吞吐对照

[原文物理 p26](https://arxiv.org/pdf/2612.19167v1#page=26) · [读图与统计边界](../docs/experimental-specialized-performance.md#blackwellstudy-f7)

![H100对照四Blackwell型号全GPU L2/HBM绝对TB/s分组柱](assets/arxiv-2026-blackwell-study-F7.png)

署名：Yunwei Li、Zhongzhu Zhou、Zhaofu Li。*Dissecting NVIDIA Blackwell: Tensor Memory And The Limits Of Isolated Kernel Benchmarks*。[arXiv DOI 10.48550/arXiv.2612.19167](https://doi.org/10.48550/arXiv.2612.19167)。样本外；62页 [arXiv 2612.19167v1](https://arxiv.org/abs/2612.19167v1) PDF，不混用正式会议版图号及许可。源文件 680,873 字节，SHA-256 `c8b6329732fa4ff9ff0b95c24cad93417ab6b4de3b231107bf658d6b6477ac90`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="blackwellstudy-f8"></a>
## BlackwellStudy F8：Blackwell F8：Grace C2C方向与NUMA距离对照

[原文物理 p47](https://arxiv.org/pdf/2612.19167v1#page=47) · [读图与统计边界](../docs/experimental-network-interconnect.md#blackwellstudy-f8)

![GB300 local/remote socket H2D、D2H、bidirectional三种绝对copy带宽柱](assets/arxiv-2026-blackwell-study-F8.png)

署名：Yunwei Li、Zhongzhu Zhou、Zhaofu Li。*Dissecting NVIDIA Blackwell: Tensor Memory And The Limits Of Isolated Kernel Benchmarks*。[arXiv DOI 10.48550/arXiv.2612.19167](https://doi.org/10.48550/arXiv.2612.19167)。样本外；62页 [arXiv 2612.19167v1](https://arxiv.org/abs/2612.19167v1) PDF，不混用正式会议版图号及许可。源文件 680,873 字节，SHA-256 `c8b6329732fa4ff9ff0b95c24cad93417ab6b4de3b231107bf658d6b6477ac90`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="blackwellstudy-f9"></a>
## BlackwellStudy F9：Blackwell F9：rack-scale总线与算法带宽对读

[原文物理 p50](https://arxiv.org/pdf/2612.19167v1#page=50) · [读图与统计边界](../docs/experimental-network-interconnect.md#blackwellstudy-f9)

![GB200 NVL72 上busbw多种collective，下同一all-reduce的algbw；log2 GPU数](assets/arxiv-2026-blackwell-study-F9.png)

署名：Yunwei Li、Zhongzhu Zhou、Zhaofu Li。*Dissecting NVIDIA Blackwell: Tensor Memory And The Limits Of Isolated Kernel Benchmarks*。[arXiv DOI 10.48550/arXiv.2612.19167](https://doi.org/10.48550/arXiv.2612.19167)。样本外；62页 [arXiv 2612.19167v1](https://arxiv.org/abs/2612.19167v1) PDF，不混用正式会议版图号及许可。源文件 680,873 字节，SHA-256 `c8b6329732fa4ff9ff0b95c24cad93417ab6b4de3b231107bf658d6b6477ac90`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="blackwellstudy-f10"></a>
## BlackwellStudy F10：Blackwell F10：同节点NVLink与InfiniBand控制变量对照

[原文物理 p50](https://arxiv.org/pdf/2612.19167v1#page=50) · [读图与统计边界](../docs/experimental-network-interconnect.md#blackwellstudy-f10)

![GB200同8GPU/2node各collective的NVLink与IB busbw成对柱和倍率](assets/arxiv-2026-blackwell-study-F10.png)

署名：Yunwei Li、Zhongzhu Zhou、Zhaofu Li。*Dissecting NVIDIA Blackwell: Tensor Memory And The Limits Of Isolated Kernel Benchmarks*。[arXiv DOI 10.48550/arXiv.2612.19167](https://doi.org/10.48550/arXiv.2612.19167)。样本外；62页 [arXiv 2612.19167v1](https://arxiv.org/abs/2612.19167v1) PDF，不混用正式会议版图号及许可。源文件 680,873 字节，SHA-256 `c8b6329732fa4ff9ff0b95c24cad93417ab6b4de3b231107bf658d6b6477ac90`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F10以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="blackwellstudy-f11"></a>
## BlackwellStudy F11：Blackwell F11：无多节点NVLink域的扩展反例

[原文物理 p51](https://arxiv.org/pdf/2612.19167v1#page=51) · [读图与统计边界](../docs/experimental-network-interconnect.md#blackwellstudy-f11)

![x86 B200 NDR-400 IB 8GPU/node，NVLS/NVLSTree、CollNet SHARP及Ring的8–512 GPU busbw](assets/arxiv-2026-blackwell-study-F11.png)

署名：Yunwei Li、Zhongzhu Zhou、Zhaofu Li。*Dissecting NVIDIA Blackwell: Tensor Memory And The Limits Of Isolated Kernel Benchmarks*。[arXiv DOI 10.48550/arXiv.2612.19167](https://doi.org/10.48550/arXiv.2612.19167)。样本外；62页 [arXiv 2612.19167v1](https://arxiv.org/abs/2612.19167v1) PDF，不混用正式会议版图号及许可。源文件 680,873 字节，SHA-256 `c8b6329732fa4ff9ff0b95c24cad93417ab6b4de3b231107bf658d6b6477ac90`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="blackwellstudy-f12"></a>
## BlackwellStudy F12：Blackwell F12：节点规模的离散带宽平台与未解因果

[原文物理 p52](https://arxiv.org/pdf/2612.19167v1#page=52) · [读图与统计边界](../docs/experimental-network-interconnect.md#blackwellstudy-f12)

![11–17节点all-gather/A2A按healthy/mild/deep背景三平台折线](assets/arxiv-2026-blackwell-study-F12.png)

署名：Yunwei Li、Zhongzhu Zhou、Zhaofu Li。*Dissecting NVIDIA Blackwell: Tensor Memory And The Limits Of Isolated Kernel Benchmarks*。[arXiv DOI 10.48550/arXiv.2612.19167](https://doi.org/10.48550/arXiv.2612.19167)。样本外；62页 [arXiv 2612.19167v1](https://arxiv.org/abs/2612.19167v1) PDF，不混用正式会议版图号及许可。源文件 680,873 字节，SHA-256 `c8b6329732fa4ff9ff0b95c24cad93417ab6b4de3b231107bf658d6b6477ac90`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F12图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F12以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="blackwellstudy-f13"></a>
## BlackwellStudy F13：Blackwell F13：单个multicast对象的原语聚合带宽上限

[原文物理 p52](https://arxiv.org/pdf/2612.19167v1#page=52) · [读图与统计边界](../docs/experimental-network-interconnect.md#blackwellstudy-f13)

![GB200 NVL72跨节点4到68 ranks的multimem.ld reduce aggregate曲线、746渐近线](assets/arxiv-2026-blackwell-study-F13.png)

署名：Yunwei Li、Zhongzhu Zhou、Zhaofu Li。*Dissecting NVIDIA Blackwell: Tensor Memory And The Limits Of Isolated Kernel Benchmarks*。[arXiv DOI 10.48550/arXiv.2612.19167](https://doi.org/10.48550/arXiv.2612.19167)。样本外；62页 [arXiv 2612.19167v1](https://arxiv.org/abs/2612.19167v1) PDF，不混用正式会议版图号及许可。源文件 680,873 字节，SHA-256 `c8b6329732fa4ff9ff0b95c24cad93417ab6b4de3b231107bf658d6b6477ac90`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F13图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F13以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="blackwellstudy-f14"></a>
## BlackwellStudy F14：Blackwell F14：同机架强制NCCL算法的两规模对照

[原文物理 p53](https://arxiv.org/pdf/2612.19167v1#page=53) · [读图与统计边界](../docs/experimental-network-interconnect.md#blackwellstudy-f14)

![GB200 NVL72 8和68 GPU各Ring Tree NVLS all-reduce busbw，NVLS相对Ring增幅](assets/arxiv-2026-blackwell-study-F14.png)

署名：Yunwei Li、Zhongzhu Zhou、Zhaofu Li。*Dissecting NVIDIA Blackwell: Tensor Memory And The Limits Of Isolated Kernel Benchmarks*。[arXiv DOI 10.48550/arXiv.2612.19167](https://doi.org/10.48550/arXiv.2612.19167)。样本外；62页 [arXiv 2612.19167v1](https://arxiv.org/abs/2612.19167v1) PDF，不混用正式会议版图号及许可。源文件 680,873 字节，SHA-256 `c8b6329732fa4ff9ff0b95c24cad93417ab6b4de3b231107bf658d6b6477ac90`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F14图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F14以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
