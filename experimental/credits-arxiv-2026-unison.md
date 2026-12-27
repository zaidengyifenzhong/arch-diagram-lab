# 实验原图来源与署名 · Unison: Unifying Weight Synchronization and Weight Offloading for LLM RL Post-Training via CXL Memory Pool

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="unison-f7"></a>
## Unison F7：Unison F7：更新粒度决定同步字节数

[原文物理 p8](https://arxiv.org/pdf/2612.18092v1#page=8) · [读图与统计边界](../docs/experimental-specialized-performance.md#unison-f7)

![按element、64B、256B、4KB、row、2MB及整tensor比较移动字节占完整权重百分比](assets/arxiv-2026-unison-F7.png)

署名：Xi Wang、Yizhuo Liang、Taeyoon Kim、Vinicius Petrucci、Felippe Vieira Zacarias、Myeongjae Jeon、Seo Jin Park、Dong Li。*Unison: Unifying Weight Synchronization and Weight Offloading for LLM RL Post-Training via CXL Memory Pool*。[arXiv DOI 10.48550/arXiv.2612.18092](https://doi.org/10.48550/arXiv.2612.18092)。样本外；20页 [arXiv 2612.18092v1](https://arxiv.org/abs/2612.18092v1) PDF，不混用正式会议版图号及许可。源文件 407,975 字节，SHA-256 `d0705c661092ce357acc4b8a0654c8320ce962b61cabed00038517d6d0d2d0db`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="unison-f8"></a>
## Unison F8：Unison F8：同步时长与完整RL步耗时分面

[原文物理 p10](https://arxiv.org/pdf/2612.18092v1#page=10) · [读图与统计边界](../docs/experimental-specialized-performance.md#unison-f8)

![7B/30B/72B分别dense/sparse，400Gbps与200Gbps基线柱，CXL蓝纹单柱，上同步时长下完整RL步](assets/arxiv-2026-unison-F8.png)

署名：Xi Wang、Yizhuo Liang、Taeyoon Kim、Vinicius Petrucci、Felippe Vieira Zacarias、Myeongjae Jeon、Seo Jin Park、Dong Li。*Unison: Unifying Weight Synchronization and Weight Offloading for LLM RL Post-Training via CXL Memory Pool*。[arXiv DOI 10.48550/arXiv.2612.18092](https://doi.org/10.48550/arXiv.2612.18092)。样本外；20页 [arXiv 2612.18092v1](https://arxiv.org/abs/2612.18092v1) PDF，不混用正式会议版图号及许可。源文件 407,975 字节，SHA-256 `d0705c661092ce357acc4b8a0654c8320ce962b61cabed00038517d6d0d2d0db`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="unison-f9"></a>
## Unison F9：Unison F9：训练优化逐步消融及局部回退

[原文物理 p12](https://arxiv.org/pdf/2612.18092v1#page=12) · [读图与统计边界](../docs/experimental-specialized-performance.md#unison-f9)

![7B与30B trainer-only逐项加入GPU优化器、state in pool、layers from pool和multicast的横条及百分比](assets/arxiv-2026-unison-F9.png)

署名：Xi Wang、Yizhuo Liang、Taeyoon Kim、Vinicius Petrucci、Felippe Vieira Zacarias、Myeongjae Jeon、Seo Jin Park、Dong Li。*Unison: Unifying Weight Synchronization and Weight Offloading for LLM RL Post-Training via CXL Memory Pool*。[arXiv DOI 10.48550/arXiv.2612.18092](https://doi.org/10.48550/arXiv.2612.18092)。样本外；20页 [arXiv 2612.18092v1](https://arxiv.org/abs/2612.18092v1) PDF，不混用正式会议版图号及许可。源文件 407,975 字节，SHA-256 `d0705c661092ce357acc4b8a0654c8320ce962b61cabed00038517d6d0d2d0db`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="unison-f10"></a>
## Unison F10：Unison F10：rollout重启和训练停顿事件对照

[原文物理 p12](https://arxiv.org/pdf/2612.18092v1#page=12) · [读图与统计边界](../docs/experimental-specialized-performance.md#unison-f10)

![上下时间轴对齐，rollout worker数阶梯及trainer stall的离散同步点，停止与恢复标记](assets/arxiv-2026-unison-F10.png)

署名：Xi Wang、Yizhuo Liang、Taeyoon Kim、Vinicius Petrucci、Felippe Vieira Zacarias、Myeongjae Jeon、Seo Jin Park、Dong Li。*Unison: Unifying Weight Synchronization and Weight Offloading for LLM RL Post-Training via CXL Memory Pool*。[arXiv DOI 10.48550/arXiv.2612.18092](https://doi.org/10.48550/arXiv.2612.18092)。样本外；20页 [arXiv 2612.18092v1](https://arxiv.org/abs/2612.18092v1) PDF，不混用正式会议版图号及许可。源文件 407,975 字节，SHA-256 `d0705c661092ce357acc4b8a0654c8320ce962b61cabed00038517d6d0d2d0db`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F10以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="unison-f11"></a>
## Unison F11：Unison F11：相同种子训练奖励及不同种子对照

[原文物理 p12](https://arxiv.org/pdf/2612.18092v1#page=12) · [读图与统计边界](../docs/experimental-specialized-performance.md#unison-f11)

![7B共100 RL steps，veRL seed1/seed2和Unison seed1三条十步窗口平均reward曲线](assets/arxiv-2026-unison-F11.png)

署名：Xi Wang、Yizhuo Liang、Taeyoon Kim、Vinicius Petrucci、Felippe Vieira Zacarias、Myeongjae Jeon、Seo Jin Park、Dong Li。*Unison: Unifying Weight Synchronization and Weight Offloading for LLM RL Post-Training via CXL Memory Pool*。[arXiv DOI 10.48550/arXiv.2612.18092](https://doi.org/10.48550/arXiv.2612.18092)。样本外；20页 [arXiv 2612.18092v1](https://arxiv.org/abs/2612.18092v1) PDF，不混用正式会议版图号及许可。源文件 407,975 字节，SHA-256 `d0705c661092ce357acc4b8a0654c8320ce962b61cabed00038517d6d0d2d0db`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
