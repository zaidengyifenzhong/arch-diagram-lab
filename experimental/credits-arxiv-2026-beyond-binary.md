# 实验原图来源与署名 · Beyond Binary Priorities: Multi-Tier SLA Scheduling for Large Language Model Serving

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="beyond-binary-f5"></a>
## Beyond Binary Priorities F5：不同 SLA 优先级的尾部与分布形状，怎样用 CDF 和小提琴图对读？

[原文物理 p7](https://arxiv.org/pdf/2608.16336v1#page=7) · [读图与统计边界](../docs/experimental-sensitivity.md#beyond-binary-f5)

![Beyond Binary Priorities F5：均匀优先级分布下 K=1/3/5 三行，TTFT CDF、TBT CDF、按优先级端到端请求时延小提琴图三列。](assets/arxiv-2026-beyond-binary-F5.png)

署名：Anders Vestrum、Arya Raeesi、Hanna Roed。*Beyond Binary Priorities: Multi-Tier SLA Scheduling for Large Language Model Serving*。[arXiv DOI 10.48550/arXiv.2608.16336](https://doi.org/10.48550/arXiv.2608.16336)。样本外补充；13 页 [arXiv:2608.16336v1](https://arxiv.org/abs/2608.16336v1)，2026-08-17 预印本，不声明正式会议版本。源文件 8,227,400 字节，SHA-256 `4dce2d8b994f62cdabd7e2bbd6b0e1e0a403c379ff4fa976cb7f465ff221b036`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5 图内、图注与 §§4.1–4.4、5.1 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F5 以 432 dpi 裁切栅格化，保留九面板、坐标及图例，原嵌入位图分辨率限制细节，不重绘、不改色、不增强曲线；排除编号总图注、正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。

<a id="beyond-binary-f6"></a>
## Beyond-Binary F6：Beyond Binary Priorities：十种档数下的整体延迟百分位

[原文物理 p8](https://arxiv.org/pdf/2608.16336v1#page=8) · [读图与统计边界](../docs/experimental-sensitivity-reliability.md#beyond-binary-f6)

![Beyond Binary Priorities F6：K=1至10分面，四个调度器各P50/P90/P99分组柱。](assets/arxiv-2026-beyond-binary-F6.png)

署名：Anders Vestrum、Arya Raeesi、Hanna Roed。*Beyond Binary Priorities: Multi-Tier SLA Scheduling for Large Language Model Serving*。[arXiv DOI 10.48550/arXiv.2608.16336](https://doi.org/10.48550/arXiv.2608.16336)。样本外LLM服务调度模拟实验轨；13页 [arXiv:2608.16336v1](https://arxiv.org/abs/2608.16336v1) PDF，不混用正式会议版图号及许可。源文件 8,227,400 字节，SHA-256 `4dce2d8b994f62cdabd7e2bbd6b0e1e0a403c379ff4fa976cb7f465ff221b036`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="beyond-binary-f7"></a>
## Beyond-Binary F7：Beyond Binary Priorities：请求、prefill与decode的不同延迟统计

[原文物理 p8](https://arxiv.org/pdf/2608.16336v1#page=8) · [读图与统计边界](../docs/experimental-sensitivity-reliability.md#beyond-binary-f7)

![Beyond Binary Priorities F7：六个分面，K=1至10，Llumlet与Round-Robin的请求/prefill/decode P99与mean。](assets/arxiv-2026-beyond-binary-F7.png)

署名：Anders Vestrum、Arya Raeesi、Hanna Roed。*Beyond Binary Priorities: Multi-Tier SLA Scheduling for Large Language Model Serving*。[arXiv DOI 10.48550/arXiv.2608.16336](https://doi.org/10.48550/arXiv.2608.16336)。样本外LLM服务调度模拟实验轨；13页 [arXiv:2608.16336v1](https://arxiv.org/abs/2608.16336v1) PDF，不混用正式会议版图号及许可。源文件 8,227,400 字节，SHA-256 `4dce2d8b994f62cdabd7e2bbd6b0e1e0a403c379ff4fa976cb7f465ff221b036`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="beyond-binary-f8"></a>
## Beyond-Binary F8：Beyond Binary Priorities：高斯优先级下的条件CDF与小提琴

[原文物理 p11](https://arxiv.org/pdf/2608.16336v1#page=11) · [读图与统计边界](../docs/experimental-sensitivity-reliability.md#beyond-binary-f8)

![Beyond Binary Priorities F8：高斯采样优先级，K=1/3/5三行，TTFT/TBT CDF和分档E2E小提琴。](assets/arxiv-2026-beyond-binary-F8.png)

署名：Anders Vestrum、Arya Raeesi、Hanna Roed。*Beyond Binary Priorities: Multi-Tier SLA Scheduling for Large Language Model Serving*。[arXiv DOI 10.48550/arXiv.2608.16336](https://doi.org/10.48550/arXiv.2608.16336)。样本外LLM服务调度模拟实验轨；13页 [arXiv:2608.16336v1](https://arxiv.org/abs/2608.16336v1) PDF，不混用正式会议版图号及许可。源文件 8,227,400 字节，SHA-256 `4dce2d8b994f62cdabd7e2bbd6b0e1e0a403c379ff4fa976cb7f465ff221b036`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="beyond-binary-f9"></a>
## Beyond-Binary F9：Beyond Binary Priorities：企业型合成流量与均匀/高斯对读

[原文物理 p11](https://arxiv.org/pdf/2608.16336v1#page=11) · [读图与统计边界](../docs/experimental-sensitivity-reliability.md#beyond-binary-f9)

![Beyond Binary Priorities F9：企业型优先级分布的K=1/3/5三行和TTFT/TBT/E2E分布三列。](assets/arxiv-2026-beyond-binary-F9.png)

署名：Anders Vestrum、Arya Raeesi、Hanna Roed。*Beyond Binary Priorities: Multi-Tier SLA Scheduling for Large Language Model Serving*。[arXiv DOI 10.48550/arXiv.2608.16336](https://doi.org/10.48550/arXiv.2608.16336)。样本外LLM服务调度模拟实验轨；13页 [arXiv:2608.16336v1](https://arxiv.org/abs/2608.16336v1) PDF，不混用正式会议版图号及许可。源文件 8,227,400 字节，SHA-256 `4dce2d8b994f62cdabd7e2bbd6b0e1e0a403c379ff4fa976cb7f465ff221b036`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
