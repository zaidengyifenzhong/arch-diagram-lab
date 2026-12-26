# 实验原图来源与署名 · ServerlessLLM: Low-Latency Serverless Inference for Large Language Models

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="serverlessllm-f6"></a>
## ServerlessLLM F6：ServerlessLLM：checkpoint绝对加载延迟与相对设备带宽

[原文物理 p10](https://arxiv.org/pdf/2401.14351v2#page=10) · [读图与统计边界](../docs/experimental-tradeoffs.md#serverlessllm-f6)

![F6(a)不同模型checkpoint加载均值秒数；(b)各类存储介质带宽利用率。](assets/arxiv-2024-serverlessllm-F6.png)

署名：Yao Fu、Leyang Xue、Yeqi Huang、Andrei-Octavian Brabete、Dmitrii Ustiugov、Yuvraj Patel、Luo Mai。*ServerlessLLM: Low-Latency Serverless Inference for Large Language Models*。[arXiv DOI 10.48550/arXiv.2401.14351](https://doi.org/10.48550/arXiv.2401.14351)。样本外LLM serverless推理系统实验轨；19页 [arXiv:2401.14351v2](https://arxiv.org/abs/2401.14351v2) PDF，不混用正式会议版图号及许可。源文件 798,652 字节，SHA-256 `7b39c246c79218277ac1d1e1af213345721ed7977bb7643ad878ed58b8fc4424`。

许可：精确版本页明确 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。裁切栅格化版本按相同 CC BY-SA 4.0 许可共享；改编作品须沿用相同许可。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="serverlessllm-f7"></a>
## ServerlessLLM F7：ServerlessLLM：逐步累加I/O优化的吞吐变化

[原文物理 p11](https://arxiv.org/pdf/2401.14351v2#page=11) · [读图与统计边界](../docs/experimental-components-continued.md#serverlessllm-f7)

![F7 不同OPT尺寸在从逐tensor读取到加入Bulk/Direct/Thread/Pinned/Pipeline阶段的吞吐。](assets/arxiv-2024-serverlessllm-F7.png)

署名：Yao Fu、Leyang Xue、Yeqi Huang、Andrei-Octavian Brabete、Dmitrii Ustiugov、Yuvraj Patel、Luo Mai。*ServerlessLLM: Low-Latency Serverless Inference for Large Language Models*。[arXiv DOI 10.48550/arXiv.2401.14351](https://doi.org/10.48550/arXiv.2401.14351)。样本外LLM serverless推理系统实验轨；19页 [arXiv:2401.14351v2](https://arxiv.org/abs/2401.14351v2) PDF，不混用正式会议版图号及许可。源文件 798,652 字节，SHA-256 `7b39c246c79218277ac1d1e1af213345721ed7977bb7643ad878ed58b8fc4424`。

许可：精确版本页明确 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。裁切栅格化版本按相同 CC BY-SA 4.0 许可共享；改编作品须沿用相同许可。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="serverlessllm-f8"></a>
## ServerlessLLM F8：ServerlessLLM：负载扫描的时延CDF及超时分母

[原文物理 p11](https://arxiv.org/pdf/2401.14351v2#page=11) · [读图与统计边界](../docs/experimental-time.md#serverlessllm-f8)

![F8 OPT-6.7B在GSM8K/ShareGPT与0.2/0.8/1.4 RPS下的六个CDF。](assets/arxiv-2024-serverlessllm-F8.png)

署名：Yao Fu、Leyang Xue、Yeqi Huang、Andrei-Octavian Brabete、Dmitrii Ustiugov、Yuvraj Patel、Luo Mai。*ServerlessLLM: Low-Latency Serverless Inference for Large Language Models*。[arXiv DOI 10.48550/arXiv.2401.14351](https://doi.org/10.48550/arXiv.2401.14351)。样本外LLM serverless推理系统实验轨；19页 [arXiv:2401.14351v2](https://arxiv.org/abs/2401.14351v2) PDF，不混用正式会议版图号及许可。源文件 798,652 字节，SHA-256 `7b39c246c79218277ac1d1e1af213345721ed7977bb7643ad878ed58b8fc4424`。

许可：精确版本页明确 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。裁切栅格化版本按相同 CC BY-SA 4.0 许可共享；改编作品须沿用相同许可。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="serverlessllm-f9"></a>
## ServerlessLLM F9：ServerlessLLM：模型尺寸与数据集双因素下的CDF

[原文物理 p12](https://arxiv.org/pdf/2401.14351v2#page=12) · [读图与统计边界](../docs/experimental-time.md#serverlessllm-f9)

![F9 OPT-13B/30B分别在GSM8K及ShareGPT下的四个CDF。](assets/arxiv-2024-serverlessllm-F9.png)

署名：Yao Fu、Leyang Xue、Yeqi Huang、Andrei-Octavian Brabete、Dmitrii Ustiugov、Yuvraj Patel、Luo Mai。*ServerlessLLM: Low-Latency Serverless Inference for Large Language Models*。[arXiv DOI 10.48550/arXiv.2401.14351](https://doi.org/10.48550/arXiv.2401.14351)。样本外LLM serverless推理系统实验轨；19页 [arXiv:2401.14351v2](https://arxiv.org/abs/2401.14351v2) PDF，不混用正式会议版图号及许可。源文件 798,652 字节，SHA-256 `7b39c246c79218277ac1d1e1af213345721ed7977bb7643ad878ed58b8fc4424`。

许可：精确版本页明确 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。裁切栅格化版本按相同 CC BY-SA 4.0 许可共享；改编作品须沿用相同许可。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="serverlessllm-f10"></a>
## ServerlessLLM F10：ServerlessLLM：完整服务系统的模型启动延迟均值

[原文物理 p12](https://arxiv.org/pdf/2401.14351v2#page=12) · [读图与统计边界](../docs/experimental-tradeoffs.md#serverlessllm-f10)

![F10 Ray Serve、Ray Serve w/Cache与ServerlessLLM在两数据集、三模型尺寸下的平均延迟。](assets/arxiv-2024-serverlessllm-F10.png)

署名：Yao Fu、Leyang Xue、Yeqi Huang、Andrei-Octavian Brabete、Dmitrii Ustiugov、Yuvraj Patel、Luo Mai。*ServerlessLLM: Low-Latency Serverless Inference for Large Language Models*。[arXiv DOI 10.48550/arXiv.2401.14351](https://doi.org/10.48550/arXiv.2401.14351)。样本外LLM serverless推理系统实验轨；19页 [arXiv:2401.14351v2](https://arxiv.org/abs/2401.14351v2) PDF，不混用正式会议版图号及许可。源文件 798,652 字节，SHA-256 `7b39c246c79218277ac1d1e1af213345721ed7977bb7643ad878ed58b8fc4424`。

许可：精确版本页明确 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)；F10图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。裁切栅格化版本按相同 CC BY-SA 4.0 许可共享；改编作品须沿用相同许可。

修改：完整F10以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="serverlessllm-f11"></a>
## ServerlessLLM F11：ServerlessLLM：到达速率的敏感性与过载反例

[原文物理 p13](https://arxiv.org/pdf/2401.14351v2#page=13) · [读图与统计边界](../docs/experimental-components-continued.md#serverlessllm-f11)

![F11 不同RPS下GSM8K和ShareGPT的完整系统平均延迟。](assets/arxiv-2024-serverlessllm-F11.png)

署名：Yao Fu、Leyang Xue、Yeqi Huang、Andrei-Octavian Brabete、Dmitrii Ustiugov、Yuvraj Patel、Luo Mai。*ServerlessLLM: Low-Latency Serverless Inference for Large Language Models*。[arXiv DOI 10.48550/arXiv.2401.14351](https://doi.org/10.48550/arXiv.2401.14351)。样本外LLM serverless推理系统实验轨；19页 [arXiv:2401.14351v2](https://arxiv.org/abs/2401.14351v2) PDF，不混用正式会议版图号及许可。源文件 798,652 字节，SHA-256 `7b39c246c79218277ac1d1e1af213345721ed7977bb7643ad878ed58b8fc4424`。

许可：精确版本页明确 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。裁切栅格化版本按相同 CC BY-SA 4.0 许可共享；改编作品须沿用相同许可。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="serverlessllm-f12"></a>
## ServerlessLLM F12：ServerlessLLM：资源数量与服务模型数的两种扩展

[原文物理 p13](https://arxiv.org/pdf/2401.14351v2#page=13) · [读图与统计边界](../docs/experimental-components-continued.md#serverlessllm-f12)

![F12(a)每节点GPU数量1–4；(b)模型个数16–64；平均延迟。](assets/arxiv-2024-serverlessllm-F12.png)

署名：Yao Fu、Leyang Xue、Yeqi Huang、Andrei-Octavian Brabete、Dmitrii Ustiugov、Yuvraj Patel、Luo Mai。*ServerlessLLM: Low-Latency Serverless Inference for Large Language Models*。[arXiv DOI 10.48550/arXiv.2401.14351](https://doi.org/10.48550/arXiv.2401.14351)。样本外LLM serverless推理系统实验轨；19页 [arXiv:2401.14351v2](https://arxiv.org/abs/2401.14351v2) PDF，不混用正式会议版图号及许可。源文件 798,652 字节，SHA-256 `7b39c246c79218277ac1d1e1af213345721ed7977bb7643ad878ed58b8fc4424`。

许可：精确版本页明确 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)；F12图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。裁切栅格化版本按相同 CC BY-SA 4.0 许可共享；改编作品须沿用相同许可。

修改：完整F12以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
