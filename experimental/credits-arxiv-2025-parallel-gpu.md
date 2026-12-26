# 实验原图来源与署名 · Parallelizing a modern GPU simulator

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="parallel-gpu-f1"></a>
## Parallel-GPU F1：Parallel GPU：模拟耗时的数量级跨度

[原文物理 p1](https://arxiv.org/pdf/2502.14691v1#page=1) · [读图与统计边界](../docs/experimental-time.md#parallel-gpu-f1)

![F1 不同 workload 的单线程宿主运行秒数，对数纵轴。](assets/arxiv-2025-parallel-gpu-F1.png)

署名：Rodrigo Huerta、Antonio González。*Parallelizing a modern GPU simulator*。[arXiv DOI 10.48550/arXiv.2502.14691](https://doi.org/10.48550/arXiv.2502.14691)。样本外 GPU 模拟器并行化实验轨；6页 [arXiv:2502.14691v1](https://arxiv.org/abs/2502.14691v1) PDF，不混用正式会议版图号及许可。源文件 701,556 字节，SHA-256 `deb1f61451989556e62fd373a61da007a8553d58e1659365bfa65944085d35a1`。

许可：精确版本页明确 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)；F1图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。裁切栅格化版本按相同 CC BY-SA 4.0 许可共享；改编作品须沿用相同许可。

修改：完整F1以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="parallel-gpu-f4"></a>
## Parallel-GPU F4：Parallel GPU：用宿主剖析树找并行化对象

[原文物理 p3](https://arxiv.org/pdf/2502.14691v1#page=3) · [读图与统计边界](../docs/experimental-tradeoffs.md#parallel-gpu-f4)

![F4 宿主 CPU profiler 的 main/cycle/SM 和内存相关函数执行时间占比。](assets/arxiv-2025-parallel-gpu-F4.png)

署名：Rodrigo Huerta、Antonio González。*Parallelizing a modern GPU simulator*。[arXiv DOI 10.48550/arXiv.2502.14691](https://doi.org/10.48550/arXiv.2502.14691)。样本外 GPU 模拟器并行化实验轨；6页 [arXiv:2502.14691v1](https://arxiv.org/abs/2502.14691v1) PDF，不混用正式会议版图号及许可。源文件 701,556 字节，SHA-256 `deb1f61451989556e62fd373a61da007a8553d58e1659365bfa65944085d35a1`。

许可：精确版本页明确 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。裁切栅格化版本按相同 CC BY-SA 4.0 许可共享；改编作品须沿用相同许可。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="parallel-gpu-f5"></a>
## Parallel-GPU F5：Parallel GPU：宿主线程数扩展的工作负载分组

[原文物理 p5](https://arxiv.org/pdf/2502.14691v1#page=5) · [读图与统计边界](../docs/experimental-tradeoffs.md#parallel-gpu-f5)

![F5 五种宿主线程数相对单线程的模拟速度比，末列为Average。](assets/arxiv-2025-parallel-gpu-F5.png)

署名：Rodrigo Huerta、Antonio González。*Parallelizing a modern GPU simulator*。[arXiv DOI 10.48550/arXiv.2502.14691](https://doi.org/10.48550/arXiv.2502.14691)。样本外 GPU 模拟器并行化实验轨；6页 [arXiv:2502.14691v1](https://arxiv.org/abs/2502.14691v1) PDF，不混用正式会议版图号及许可。源文件 701,556 字节，SHA-256 `deb1f61451989556e62fd373a61da007a8553d58e1659365bfa65944085d35a1`。

许可：精确版本页明确 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。裁切栅格化版本按相同 CC BY-SA 4.0 许可共享；改编作品须沿用相同许可。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="parallel-gpu-f6"></a>
## Parallel-GPU F6：Parallel GPU：调度策略与线程数的交互作用

[原文物理 p5](https://arxiv.org/pdf/2502.14691v1#page=5) · [读图与统计边界](../docs/experimental-tradeoffs.md#parallel-gpu-f6)

![F6 static/dynamic 两种 OpenMP 调度策略与2/16宿主线程交叉比较。](assets/arxiv-2025-parallel-gpu-F6.png)

署名：Rodrigo Huerta、Antonio González。*Parallelizing a modern GPU simulator*。[arXiv DOI 10.48550/arXiv.2502.14691](https://doi.org/10.48550/arXiv.2502.14691)。样本外 GPU 模拟器并行化实验轨；6页 [arXiv:2502.14691v1](https://arxiv.org/abs/2502.14691v1) PDF，不混用正式会议版图号及许可。源文件 701,556 字节，SHA-256 `deb1f61451989556e62fd373a61da007a8553d58e1659365bfa65944085d35a1`。

许可：精确版本页明确 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。裁切栅格化版本按相同 CC BY-SA 4.0 许可共享；改编作品须沿用相同许可。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="parallel-gpu-f7"></a>
## Parallel-GPU F7：Parallel GPU：工作负载可并行性解释图

[原文物理 p5](https://arxiv.org/pdf/2502.14691v1#page=5) · [读图与统计边界](../docs/experimental-tradeoffs.md#parallel-gpu-f7)

![F7 每个workload每kernel的CTA数量，对数纵轴。](assets/arxiv-2025-parallel-gpu-F7.png)

署名：Rodrigo Huerta、Antonio González。*Parallelizing a modern GPU simulator*。[arXiv DOI 10.48550/arXiv.2502.14691](https://doi.org/10.48550/arXiv.2502.14691)。样本外 GPU 模拟器并行化实验轨；6页 [arXiv:2502.14691v1](https://arxiv.org/abs/2502.14691v1) PDF，不混用正式会议版图号及许可。源文件 701,556 字节，SHA-256 `deb1f61451989556e62fd373a61da007a8553d58e1659365bfa65944085d35a1`。

许可：精确版本页明确 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。裁切栅格化版本按相同 CC BY-SA 4.0 许可共享；改编作品须沿用相同许可。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
