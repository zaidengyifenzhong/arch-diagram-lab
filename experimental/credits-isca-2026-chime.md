# 实验原图来源与署名 · CHIME: A Case for Efficient Long-Context Attention-FC Disaggregated Inference with DIMM-PIM

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="chime-f11"></a>
## CHIME F11：不同负载的吞吐量：OOM 时更换归一化基线

[原文物理 p11](https://arxiv.org/pdf/2504.17584v2#page=11) · [读图与统计边界](../docs/experimental-sensitivity-continued.md#chime-f11)

![CHIME F11：四种请求轨迹×三个模型，六种配置的归一化吞吐量；OPT-66B两组GPU OOM。](assets/isca-2026-chime-F11.png)

署名：Qingyuan Liu、Liyan Chen、Haocheng Wang、Yanning Yang、Dong Du、Zhigang Mao、Naifeng Jing、Yubin Xia、Haibo Chen。*CHIME: A Case for Efficient Long-Context Attention-FC Disaggregated Inference with DIMM-PIM*。[arXiv DOI 10.48550/arXiv.2504.17584](https://doi.org/10.48550/arXiv.2504.17584)。固定样本论文独立实验轨；17页 [arXiv:2504.17584v2](https://arxiv.org/abs/2504.17584v2) PDF，不混用正式会议版图号及许可。源文件 1,427,323 字节，SHA-256 `b8d1941104e11cb18c57cc767c788091869ab7bb4056d6ae4dbca499f0ed5f35`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="chime-f12"></a>
## CHIME F12：容量扫描中的批量、吞吐量与每批延迟三指标

[原文物理 p11](https://arxiv.org/pdf/2504.17584v2#page=11) · [读图与统计边界](../docs/experimental-sensitivity-continued.md#chime-f12)

![CHIME F12：GPT-175B与QWEN-72B；GPU、HBM-PIM、C-20%至C-80%、CHIME，两种柱和折线。](assets/isca-2026-chime-F12.png)

署名：Qingyuan Liu、Liyan Chen、Haocheng Wang、Yanning Yang、Dong Du、Zhigang Mao、Naifeng Jing、Yubin Xia、Haibo Chen。*CHIME: A Case for Efficient Long-Context Attention-FC Disaggregated Inference with DIMM-PIM*。[arXiv DOI 10.48550/arXiv.2504.17584](https://doi.org/10.48550/arXiv.2504.17584)。固定样本论文独立实验轨；17页 [arXiv:2504.17584v2](https://arxiv.org/abs/2504.17584v2) PDF，不混用正式会议版图号及许可。源文件 1,427,323 字节，SHA-256 `b8d1941104e11cb18c57cc767c788091869ab7bb4056d6ae4dbca499f0ed5f35`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F12图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F12以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="chime-f13"></a>
## CHIME F13：双资源扩展：单独变化和同步变化的分组柱

[原文物理 p12](https://arxiv.org/pdf/2504.17584v2#page=12) · [读图与统计边界](../docs/experimental-sensitivity-continued.md#chime-f13)

![CHIME F13：GPT-175B与QWEN-72B，Bw-only、Cap-only、Bw-Cap三种资源选择，1/2/4/8×。](assets/isca-2026-chime-F13.png)

署名：Qingyuan Liu、Liyan Chen、Haocheng Wang、Yanning Yang、Dong Du、Zhigang Mao、Naifeng Jing、Yubin Xia、Haibo Chen。*CHIME: A Case for Efficient Long-Context Attention-FC Disaggregated Inference with DIMM-PIM*。[arXiv DOI 10.48550/arXiv.2504.17584](https://doi.org/10.48550/arXiv.2504.17584)。固定样本论文独立实验轨；17页 [arXiv:2504.17584v2](https://arxiv.org/abs/2504.17584v2) PDF，不混用正式会议版图号及许可。源文件 1,427,323 字节，SHA-256 `b8d1941104e11cb18c57cc767c788091869ab7bb4056d6ae4dbca499f0ed5f35`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F13图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F13以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="chime-f14"></a>
## CHIME F14：硬件消融：两种注意力类型与超轴延迟标注

[原文物理 p12](https://arxiv.org/pdf/2504.17584v2#page=12) · [读图与统计边界](../docs/experimental-components-continued.md#chime-f14)

![CHIME F14：MHA/GQA两组，Token Length 512–8192，R-DP、Base、+Relayout、+Pipeline四类延迟柱，红字超轴标注。](assets/isca-2026-chime-F14.png)

署名：Qingyuan Liu、Liyan Chen、Haocheng Wang、Yanning Yang、Dong Du、Zhigang Mao、Naifeng Jing、Yubin Xia、Haibo Chen。*CHIME: A Case for Efficient Long-Context Attention-FC Disaggregated Inference with DIMM-PIM*。[arXiv DOI 10.48550/arXiv.2504.17584](https://doi.org/10.48550/arXiv.2504.17584)。固定样本论文独立实验轨；17页 [arXiv:2504.17584v2](https://arxiv.org/abs/2504.17584v2) PDF，不混用正式会议版图号及许可。源文件 1,427,323 字节，SHA-256 `b8d1941104e11cb18c57cc767c788091869ab7bb4056d6ae4dbca499f0ed5f35`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F14图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F14以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="chime-f15"></a>
## CHIME F15：容量变化下吞吐量与 token 间隔的双指标对照

[原文物理 p12](https://arxiv.org/pdf/2504.17584v2#page=12) · [读图与统计边界](../docs/experimental-sensitivity-continued.md#chime-f15)

![CHIME F15：GPT-175B和QWEN-72B，1×/1.5×/2×容量，以不同填充符号区分吞吐柱与TBT柱。](assets/isca-2026-chime-F15.png)

署名：Qingyuan Liu、Liyan Chen、Haocheng Wang、Yanning Yang、Dong Du、Zhigang Mao、Naifeng Jing、Yubin Xia、Haibo Chen。*CHIME: A Case for Efficient Long-Context Attention-FC Disaggregated Inference with DIMM-PIM*。[arXiv DOI 10.48550/arXiv.2504.17584](https://doi.org/10.48550/arXiv.2504.17584)。固定样本论文独立实验轨；17页 [arXiv:2504.17584v2](https://arxiv.org/abs/2504.17584v2) PDF，不混用正式会议版图号及许可。源文件 1,427,323 字节，SHA-256 `b8d1941104e11cb18c57cc767c788091869ab7bb4056d6ae4dbca499f0ed5f35`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F15图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F15以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="chime-f16"></a>
## CHIME F16：通信开销百分比与系统能耗构成：同图不同口径

[原文物理 p12](https://arxiv.org/pdf/2504.17584v2#page=12) · [读图与统计边界](../docs/experimental-cost-continued.md#chime-f16)

![CHIME F16：左六种预填充/解码批量组合的PCIe开销百分比；右四种配置的能耗堆叠，FC、Attn、BG、Other。](assets/isca-2026-chime-F16.png)

署名：Qingyuan Liu、Liyan Chen、Haocheng Wang、Yanning Yang、Dong Du、Zhigang Mao、Naifeng Jing、Yubin Xia、Haibo Chen。*CHIME: A Case for Efficient Long-Context Attention-FC Disaggregated Inference with DIMM-PIM*。[arXiv DOI 10.48550/arXiv.2504.17584](https://doi.org/10.48550/arXiv.2504.17584)。固定样本论文独立实验轨；17页 [arXiv:2504.17584v2](https://arxiv.org/abs/2504.17584v2) PDF，不混用正式会议版图号及许可。源文件 1,427,323 字节，SHA-256 `b8d1941104e11cb18c57cc767c788091869ab7bb4056d6ae4dbca499f0ed5f35`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F16图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F16以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="chime-f3"></a>
## CHIME F3：二维资源配置等高图：容量、带宽与模型吞吐

[原文物理 p5](https://arxiv.org/pdf/2504.17584v2#page=5) · [读图与统计边界](../docs/experimental-sensitivity-continued.md#chime-f3)

![CHIME F3：容量GB与带宽TB/s等高色块，红星表示引用的硬件配置，多类器件扩展轨迹，纵轴断开。](assets/isca-2026-chime-F3.png)

署名：Qingyuan Liu、Liyan Chen、Haocheng Wang、Yanning Yang、Dong Du、Zhigang Mao、Naifeng Jing、Yubin Xia、Haibo Chen。*CHIME: A Case for Efficient Long-Context Attention-FC Disaggregated Inference with DIMM-PIM*。[arXiv DOI 10.48550/arXiv.2504.17584](https://doi.org/10.48550/arXiv.2504.17584)。固定样本论文独立实验轨；17页 [arXiv:2504.17584v2](https://arxiv.org/abs/2504.17584v2) PDF，不混用正式会议版图号及许可。源文件 1,427,323 字节，SHA-256 `b8d1941104e11cb18c57cc767c788091869ab7bb4056d6ae4dbca499f0ed5f35`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F3图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F3以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="chime-f4"></a>
## CHIME F4：四场景等高图：各面板色标不同

[原文物理 p5](https://arxiv.org/pdf/2504.17584v2#page=5) · [读图与统计边界](../docs/experimental-sensitivity-continued.md#chime-f4)

![CHIME F4：四面板，同一容量/带宽空间下变化上下文或FC侧GPU，独立吞吐量色标。](assets/isca-2026-chime-F4.png)

署名：Qingyuan Liu、Liyan Chen、Haocheng Wang、Yanning Yang、Dong Du、Zhigang Mao、Naifeng Jing、Yubin Xia、Haibo Chen。*CHIME: A Case for Efficient Long-Context Attention-FC Disaggregated Inference with DIMM-PIM*。[arXiv DOI 10.48550/arXiv.2504.17584](https://doi.org/10.48550/arXiv.2504.17584)。固定样本论文独立实验轨；17页 [arXiv:2504.17584v2](https://arxiv.org/abs/2504.17584v2) PDF，不混用正式会议版图号及许可。源文件 1,427,323 字节，SHA-256 `b8d1941104e11cb18c57cc767c788091869ab7bb4056d6ae4dbca499f0ed5f35`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="chime-f17"></a>
## CHIME F17：代表性解码批次：GPU与PIM时间线重叠

[原文物理 p13](https://arxiv.org/pdf/2504.17584v2#page=13) · [读图与统计边界](../docs/experimental-time.md#chime-f17)

![CHIME F17：GPU与CHIME PIM两行，S0/S1子批的Proj/FF、QKV Gen、ATTENTION和传输时间，横轴μs。](assets/isca-2026-chime-F17.png)

署名：Qingyuan Liu、Liyan Chen、Haocheng Wang、Yanning Yang、Dong Du、Zhigang Mao、Naifeng Jing、Yubin Xia、Haibo Chen。*CHIME: A Case for Efficient Long-Context Attention-FC Disaggregated Inference with DIMM-PIM*。[arXiv DOI 10.48550/arXiv.2504.17584](https://doi.org/10.48550/arXiv.2504.17584)。固定样本论文独立实验轨；17页 [arXiv:2504.17584v2](https://arxiv.org/abs/2504.17584v2) PDF，不混用正式会议版图号及许可。源文件 1,427,323 字节，SHA-256 `b8d1941104e11cb18c57cc767c788091869ab7bb4056d6ae4dbca499f0ed5f35`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F17图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F17以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

