# 实验原图来源与署名 · StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="starinfer-f2"></a>
## StarInfer F2：StarInfer F2：跨GPU代际资源趋势与机架传输带宽

[原文物理 p2](https://arxiv.org/pdf/2612.35240v1#page=2) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f2)

![a per-GPU H100相对提升、b随传输size H2D/D2H/GPU–GPU带宽与公开规格虚线](assets/arxiv-2026-starinfer-F2.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F2图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F2以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f3"></a>
## StarInfer F3：StarInfer F3：重算前缀与多种缓存恢复路径

[原文物理 p3](https://arxiv.org/pdf/2612.35240v1#page=3) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f3)

![a不同prefix长度的绝对恢复时间对数；b比本地cache hit增加TTFT (%)](assets/arxiv-2026-starinfer-F3.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F3图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F3以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f4"></a>
## StarInfer F4：StarInfer F4：两副本NVLink发送利用率在两个时间尺度

[原文物理 p3](https://arxiv.org/pdf/2612.35240v1#page=3) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f4)

![a14s内10ms均值，tray发送及between trays；b单prefill 20ms、50µs采样](assets/arxiv-2026-starinfer-F4.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f5"></a>
## StarInfer F5：StarInfer F5：Copy Engine与SM copy资源竞争

[原文物理 p3](https://arxiv.org/pdf/2612.35240v1#page=3) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f5)

![a sender带宽每pair、b并发NCCL all-reduce p99 slowdown，横轴copy CTA limit](assets/arxiv-2026-starinfer-F5.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f6"></a>
## StarInfer F6：StarInfer F6：本地miss可由peer满足与两副本KV重复的不同构成

[原文物理 p4](https://arxiv.org/pdf/2612.35240v1#page=4) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f6)

![五工作负载双横条，a peer可复用tokens／local-miss tokens，b两副本共同KV／任一副本KV](assets/arxiv-2026-starinfer-F6.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f7"></a>
## StarInfer F7：StarInfer F7：前台KV与背景传输、解码吞吐干扰

[原文物理 p5](https://arxiv.org/pdf/2612.35240v1#page=5) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f7)

![a接收KV下decode吞吐损失；b–d背景传输数量和前台延迟，分别所有source被D拉、多个receiver拉P0、各source推D](assets/arxiv-2026-starinfer-F7.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f9"></a>
## StarInfer F9：StarInfer F9：大权重fetch阻塞小KV的时间线实证

[原文物理 p6](https://arxiv.org/pdf/2612.35240v1#page=6) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f9)

![两面板D→P weights与P→D KV，KV ready为t=0，等待8.34/0.65ms](assets/arxiv-2026-starinfer-F9.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f10"></a>
## StarInfer F10：StarInfer F10：大KV传输对权重截止期的影响

[原文物理 p6](https://arxiv.org/pdf/2612.35240v1#page=6) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f10)

![GPU0层、GPU1→0 weights、GPU2→0 KV三泳道，ready/deadline和1.7ms等待](assets/arxiv-2026-starinfer-F10.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F10以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f11"></a>
## StarInfer F11：StarInfer F11：all-reduce被weight copy干扰与分块后避让

[原文物理 p7](https://arxiv.org/pdf/2612.35240v1#page=7) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f11)

![t=0 collective start，−0.4到+0.4ms，weight复制与TP all-reduce重叠/非重叠，323µs／139µs](assets/arxiv-2026-starinfer-F11.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f13"></a>
## StarInfer F13：StarInfer F13：缓存容量扫描下多工作负载的命中比

[原文物理 p7](https://arxiv.org/pdf/2612.35240v1#page=7) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f13)

![三策略StarInfer/LRU/LFU分面，七workloads，cache 16/64/184 GiB per GPU，% of offline best](assets/arxiv-2026-starinfer-F13.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F13图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F13以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f15"></a>
## StarInfer F15：StarInfer F15：四种模型×四种负载的吞吐量—首token延迟矩阵

[原文物理 p10](https://arxiv.org/pdf/2612.35240v1#page=10) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f15)

![16个小图，五种引擎，四模型两类硬件配置及四负载，横轴吞吐tokens/s，纵轴平均TTFT(s)](assets/arxiv-2026-starinfer-F15.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F15图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F15以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f16"></a>
## StarInfer F16：StarInfer F16：端到端TTFT与通信p99配对的分块消融

[原文物理 p10](https://arxiv.org/pdf/2612.35240v1#page=10) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f16)

![五负载同列对齐，上排平均首token延迟(log)，下排所施压通信类型p99延迟(ms)](assets/arxiv-2026-starinfer-F16.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F16图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F16以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f17"></a>
## StarInfer F17：StarInfer F17：给定TTFT目标的host memory容量—goodput

[原文物理 p11](https://arxiv.org/pdf/2612.35240v1#page=11) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f17)

![两负载GLM-5.3 Mooncake/Claude Code，容量0–180 GB每prefill GPU，goodput tokens/s](assets/arxiv-2026-starinfer-F17.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F17图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F17以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f18"></a>
## StarInfer F18：StarInfer F18：跨副本fetch、驱逐、路由阈值及驻留比例的成组消融

[原文物理 p12](https://arxiv.org/pdf/2612.35240v1#page=12) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f18)

![六面板，(a/b)绝对TTFT-吞吐，(c/d)阈值-平均TTFT/TPOT，(e/f)驻留率-归一TTFT/权重等待份额](assets/arxiv-2026-starinfer-F18.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F18图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F18以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f19"></a>
## StarInfer F19：StarInfer F19：部署并行度组合的端到端和GPU核时间对读

[原文物理 p12](https://arxiv.org/pdf/2612.35240v1#page=12) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f19)

![(a/b) prefill TTFT vs input、decode TPOT vs output throughput，(c/d) attention与MoE communication kernel-time boxplots](assets/arxiv-2026-starinfer-F19.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F19图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F19以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f20"></a>
## StarInfer F20：StarInfer F20：宏基准输入与输出长度CDF

[原文物理 p22](https://arxiv.org/pdf/2612.35240v1#page=22) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f20)

![两个log-x累计请求比例，ISL与OSL，四负载](assets/arxiv-2026-starinfer-F20.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F20图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F20以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f21"></a>
## StarInfer F21：StarInfer F21：缓存冗余、路由负载不均和decode代价

[原文物理 p23](https://arxiv.org/pdf/2612.35240v1#page=23) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f21)

![(a) 重复KV与max/mean load散点含尺寸，(b) 副本数扫描，(c) sticky/LB TPOT均值±标准差](assets/arxiv-2026-starinfer-F21.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F21图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F21以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f22"></a>
## StarInfer F22：StarInfer F22：移除GPU池化后基础引擎的对照

[原文物理 p23](https://arxiv.org/pdf/2612.35240v1#page=23) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f22)

![三引擎两面板，平均TTFT与每输出token时间相对吞吐](assets/arxiv-2026-starinfer-F22.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F22图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F22以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f23"></a>
## StarInfer F23：StarInfer F23：共享decode条件下prefill副本扩展

[原文物理 p23](https://arxiv.org/pdf/2612.35240v1#page=23) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f23)

![三面板1P1D、2P1D、3P1D，平均TTFT—token/s曲线，vLLM前缀感知仅2/3P1D](assets/arxiv-2026-starinfer-F23.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F23图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F23以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f24"></a>
## StarInfer F24：StarInfer F24：短prefill span的权重等待与decode慢化折中

[原文物理 p23](https://arxiv.org/pdf/2612.35240v1#page=23) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f24)

![两面板prefill步token数与权重等待份额、送decode span与TPOT slowdown，散点/均值](assets/arxiv-2026-starinfer-F24.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F24图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F24以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f25"></a>
## StarInfer F25：StarInfer F25：驱逐打分CPU开销与请求TTFT

[原文物理 p24](https://arxiv.org/pdf/2612.35240v1#page=24) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f25)

![累积优化横向log条形、median(p10–p90)，右图TTFT—每pass打分ms](assets/arxiv-2026-starinfer-F25.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F25图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F25以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f26"></a>
## StarInfer F26：StarInfer F26：fetch卡住时两端内存占用引发的准入延迟

[原文物理 p24](https://arxiv.org/pdf/2612.35240v1#page=24) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f26)

![source/destination并排，横轴排队后时间s、纵轴delay ms，No pause/Naive/Revocation](assets/arxiv-2026-starinfer-F26.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F26图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F26以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f27"></a>
## StarInfer F27：StarInfer F27：chunk粒度影响CPU/传输时间占比及有效带宽

[原文物理 p24](https://arxiv.org/pdf/2612.35240v1#page=24) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f27)

![15种chunk大小，百分比堆叠柱+有效带宽折线，单次4GB peer DMA](assets/arxiv-2026-starinfer-F27.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F27图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F27以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="starinfer-f28"></a>
## StarInfer F28：StarInfer F28：固定分块本身与deadline调度的反例

[原文物理 p25](https://arxiv.org/pdf/2612.35240v1#page=25) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#starinfer-f28)

![相同NarrativeQA请求率扫描，平均TTFT(ms)与p99 all-reduce(ms)，三种策略](assets/arxiv-2026-starinfer-F28.png)

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica。*StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains*。[arXiv DOI 10.48550/arXiv.2612.35240](https://doi.org/10.48550/arXiv.2612.35240)。样本外；26页 [arXiv 2612.35240v1](https://arxiv.org/abs/2612.35240v1) PDF，不混用正式会议版图号及许可。源文件 1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F28图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F28以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
