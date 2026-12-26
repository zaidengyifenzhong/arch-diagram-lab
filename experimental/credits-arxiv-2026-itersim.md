# 实验原图来源与署名 · IterSim: Rethinking Training Simulation in the Agent Era

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="itersim-f6"></a>
## IterSim F6：精度—代价 Pareto 图：右上角更好，是否必须牺牲精度？

[原文物理 p9](https://arxiv.org/pdf/2612.21875v1#page=9) · [读图与统计边界](../docs/experimental-cost.md#itersim-f6)

![IterSim F6：35 组配置的 step accuracy 对 GPU·h 成本、E2E turnaround，横轴倒序且右图断轴。](assets/arxiv-2026-itersim-F6.png)

署名：Yanru Li、Ting Sun、Xiaojie Huang、Zeyu Li、Junfeng Lin、Zongle Huang、Xingyi Li、Zhehao Lin、Guangrong He、ChonLam Lao、Mingyu Gao。*IterSim: Rethinking Training Simulation in the Agent Era*。[arXiv DOI 10.48550/arXiv.2612.21875](https://doi.org/10.48550/arXiv.2612.21875)。样本外补充；17 页 [arXiv:2612.21875v1](https://arxiv.org/abs/2612.21875v1)，2026-12-14 预印本。源文件 610,345 字节，SHA-256 `e1756222c21545203ee05fb5970ca75a2c0eaa8ce062d7b2b5907560ddeb0c3d`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6 图内、图注与 §§8.1–8.3 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F6 以 432 dpi 裁切栅格化，保留图形、坐标、断轴、标注与图例，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。


<a id="itersim-f7"></a>
## IterSim F7：按目标规模分面的精度成本图，如何处理 OOM 与超时？

[原文物理 p10](https://arxiv.org/pdf/2612.21875v1#page=10) · [读图与统计边界](../docs/experimental-cost.md#itersim-f7)

![IterSim F7：32/64/128/256 GPU 四组规模、单配置成本与周转双列，含尺度均值和 OOM/Timeout。](assets/arxiv-2026-itersim-F7.png)

署名：Yanru Li、Ting Sun、Xiaojie Huang、Zeyu Li、Junfeng Lin、Zongle Huang、Xingyi Li、Zhehao Lin、Guangrong He、ChonLam Lao、Mingyu Gao。*IterSim: Rethinking Training Simulation in the Agent Era*。[arXiv DOI 10.48550/arXiv.2612.21875](https://doi.org/10.48550/arXiv.2612.21875)。样本外补充；17 页 [arXiv:2612.21875v1](https://arxiv.org/abs/2612.21875v1)，2026-12-14 预印本。源文件 610,345 字节，SHA-256 `e1756222c21545203ee05fb5970ca75a2c0eaa8ce062d7b2b5907560ddeb0c3d`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7 图内、图注与 §§8.1–8.3 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F7 以 432 dpi 裁切栅格化，保留图形、坐标、断轴、标注与图例，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。


<a id="itersim-f3"></a>
## IterSim F3：计算和通信重叠，怎样从时间线验证模拟器是否保留争用？

[原文物理 p5](https://arxiv.org/pdf/2612.21875v1#page=5) · [读图与统计边界](../docs/experimental-time.md#itersim-f3)

![IterSim F3：64 H200 的 overlap off/on 和一 GPU 模拟 on 的 Comp/Comm Nsight 轨迹。](assets/arxiv-2026-itersim-F3.png)

署名：Yanru Li、Ting Sun、Xiaojie Huang、Zeyu Li、Junfeng Lin、Zongle Huang、Xingyi Li、Zhehao Lin、Guangrong He、ChonLam Lao、Mingyu Gao。*IterSim: Rethinking Training Simulation in the Agent Era*。[arXiv DOI 10.48550/arXiv.2612.21875](https://doi.org/10.48550/arXiv.2612.21875)。样本外补充；17 页 [arXiv:2612.21875v1](https://arxiv.org/abs/2612.21875v1)，2026-12-14 预印本。源文件 610,345 字节，SHA-256 `e1756222c21545203ee05fb5970ca75a2c0eaa8ce062d7b2b5907560ddeb0c3d`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F3 图内、图注及对应正文未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F3 以 432 dpi 裁切栅格化，保留图形、坐标、标签与图例，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。


<a id="itersim-f8"></a>
## IterSim F8：为什么同时报告绝对步时误差与相对加速方向错误？

[原文物理 p10](https://arxiv.org/pdf/2612.21875v1#page=10) · [读图与统计边界](../docs/experimental-validation.md#itersim-f8)

![IterSim F8：overlap 13 对配置的 worst-arm step error 与 speedup error，红叉标符号翻转。](assets/arxiv-2026-itersim-F8.png)

署名：Yanru Li、Ting Sun、Xiaojie Huang、Zeyu Li、Junfeng Lin、Zongle Huang、Xingyi Li、Zhehao Lin、Guangrong He、ChonLam Lao、Mingyu Gao。*IterSim: Rethinking Training Simulation in the Agent Era*。[arXiv DOI 10.48550/arXiv.2612.21875](https://doi.org/10.48550/arXiv.2612.21875)。样本外补充；17 页 [arXiv:2612.21875v1](https://arxiv.org/abs/2612.21875v1)，2026-12-14 预印本。源文件 610,345 字节，SHA-256 `e1756222c21545203ee05fb5970ca75a2c0eaa8ce062d7b2b5907560ddeb0c3d`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8 图内、图注及对应正文未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F8 以 432 dpi 裁切栅格化，保留图形、坐标、标签与图例，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。


<a id="itersim-f9"></a>
## IterSim F9：峰值 HBM 的预测值如何与实测、容量上限及失败配置同图？

[原文物理 p11](https://arxiv.org/pdf/2612.21875v1#page=11) · [读图与统计边界](../docs/experimental-validation.md#itersim-f9)

![IterSim F9：分组峰值已分配 HBM，实测菱形折线、三种模拟器、141 GiB 容量线与不支持或超时的红叉。](assets/arxiv-2026-itersim-F9.png)

署名：Yanru Li、Ting Sun、Xiaojie Huang、Zeyu Li、Junfeng Lin、Zongle Huang、Xingyi Li、Zhehao Lin、Guangrong He、ChonLam Lao、Mingyu Gao。*IterSim: Rethinking Training Simulation in the Agent Era*。[arXiv DOI 10.48550/arXiv.2612.21875](https://doi.org/10.48550/arXiv.2612.21875)。样本外补充；17 页 [arXiv:2612.21875v1](https://arxiv.org/abs/2612.21875v1)，2026-12-14 预印本。源文件 610,345 字节，SHA-256 `e1756222c21545203ee05fb5970ca75a2c0eaa8ce062d7b2b5907560ddeb0c3d`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9 图内、图注及对应正文未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F9 以 432 dpi 裁切栅格化，保留图形、坐标、标注、图例及断轴（如有），不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。


<a id="itersim-f11"></a>
## IterSim F11：消融实验中的百分比、百分点和断轴，为什么要分面？

[原文物理 p12](https://arxiv.org/pdf/2612.21875v1#page=12) · [读图与统计边界](../docs/experimental-components.md#itersim-f11)

![IterSim F11：本地争用、到达重建、流水线事件 DAG、两层可信门四组组件消融。](assets/arxiv-2026-itersim-F11.png)

署名：Yanru Li、Ting Sun、Xiaojie Huang、Zeyu Li、Junfeng Lin、Zongle Huang、Xingyi Li、Zhehao Lin、Guangrong He、ChonLam Lao、Mingyu Gao。*IterSim: Rethinking Training Simulation in the Agent Era*。[arXiv DOI 10.48550/arXiv.2612.21875](https://doi.org/10.48550/arXiv.2612.21875)。样本外补充；17 页 [arXiv:2612.21875v1](https://arxiv.org/abs/2612.21875v1)，2026-12-14 预印本。源文件 610,345 字节，SHA-256 `e1756222c21545203ee05fb5970ca75a2c0eaa8ce062d7b2b5907560ddeb0c3d`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11 图内、图注及对应正文未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F11 以 432 dpi 裁切栅格化，保留图形、坐标、标注、图例及断轴（如有），不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。


<a id="itersim-f5"></a>
## IterSim F5：自动搜索的轨迹、评估成本和最终真机结果，为什么必须分开画？

[原文物理 p9](https://arxiv.org/pdf/2612.21875v1#page=9) · [读图与统计边界](../docs/experimental-cost.md#itersim-f5)

![IterSim F5：12h search trajectory、累计 GPU·h 的改善轨迹、独立32 H200 验证和 OOM。](assets/arxiv-2026-itersim-F5.png)

署名：Yanru Li、Ting Sun、Xiaojie Huang、Zeyu Li、Junfeng Lin、Zongle Huang、Xingyi Li、Zhehao Lin、Guangrong He、ChonLam Lao、Mingyu Gao。*IterSim: Rethinking Training Simulation in the Agent Era*。[arXiv DOI 10.48550/arXiv.2612.21875](https://doi.org/10.48550/arXiv.2612.21875)。样本外补充；[精确版本 arXiv:2612.21875v1, 14 December 2026, 17-page preprint](https://arxiv.org/abs/2612.21875v1)。源文件 610,345 字节，SHA-256 `e1756222c21545203ee05fb5970ca75a2c0eaa8ce062d7b2b5907560ddeb0c3d`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5 图内、图注及对应正文未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F5 以 432 dpi 裁切栅格化，保留原图坐标、分图标签、数字与图例；排除总图注与正文，不重绘、不改色。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。


<a id="itersim-f1"></a>
## IterSim F1：微小的重叠收益，为什么要同时展示实测与预测？

[原文物理 p3](https://arxiv.org/pdf/2612.21875v1#page=3) · [读图与统计边界](../docs/experimental-validation.md#itersim-f1)

![IterSim F1：DP overlap 与 EP overlap 的实测步时收益以及三个模拟器的预测，红叉表示不支持。](assets/arxiv-2026-itersim-F1.png)

署名：Yanru Li、Ting Sun、Xiaojie Huang、Zeyu Li、Junfeng Lin、Zongle Huang、Xingyi Li、Zhehao Lin、Guangrong He、ChonLam Lao、Mingyu Gao。*IterSim: Rethinking Training Simulation in the Agent Era*。[arXiv DOI 10.48550/arXiv.2612.21875](https://doi.org/10.48550/arXiv.2612.21875)。样本外补充；17 页 [arXiv:2612.21875v1](https://arxiv.org/abs/2612.21875v1)，2026-12-14 预印本。源文件 610,345 字节，SHA-256 `e1756222c21545203ee05fb5970ca75a2c0eaa8ce062d7b2b5907560ddeb0c3d`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F1 图内、图注与对应正文未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F1 以 432 dpi 裁切栅格化，保留图形、坐标、标签、标注与图例，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。


<a id="itersim-f10"></a>
## IterSim F10：跨框架与硬件的模型验证，如何避免把不同层次的时间混为一谈？

[原文物理 p11](https://arxiv.org/pdf/2612.21875v1#page=11) · [读图与统计边界](../docs/experimental-validation.md#itersim-f10)

![IterSim F10：MegaKernels kernel latency、TorchTitan step time、8 A100 PCIe step time 的实测与一 GPU 预测分面。](assets/arxiv-2026-itersim-F10.png)

署名：Yanru Li、Ting Sun、Xiaojie Huang、Zeyu Li、Junfeng Lin、Zongle Huang、Xingyi Li、Zhehao Lin、Guangrong He、ChonLam Lao、Mingyu Gao。*IterSim: Rethinking Training Simulation in the Agent Era*。[arXiv DOI 10.48550/arXiv.2612.21875](https://doi.org/10.48550/arXiv.2612.21875)。样本外补充；17 页 [arXiv:2612.21875v1](https://arxiv.org/abs/2612.21875v1)，2026-12-14 预印本。源文件 610,345 字节，SHA-256 `e1756222c21545203ee05fb5970ca75a2c0eaa8ce062d7b2b5907560ddeb0c3d`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10 图内、图注与对应正文未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F10 以 432 dpi 裁切栅格化，保留图形、坐标、标签、标注与图例，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。


