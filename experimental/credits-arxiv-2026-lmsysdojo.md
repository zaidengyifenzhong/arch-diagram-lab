# 实验原图来源与署名 · LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

精确arXiv v1 CC BY 4.0，53页；当前F3/F5/F7–F16为原图，F1/F2/F4/F6含品牌、截图或未单独核实图标，暂保留原文链接。F17为伪代码双栏，仅原文链接；F18–F30待续。

**原文对读（不计原图）：** [F1 p2](https://arxiv.org/pdf/2612.31405v1#page=2) 目标部署与分析选择评估的示意；[F2 p4](https://arxiv.org/pdf/2612.31405v1#page=4) PR筛选、基线/专家commit封存、目标GPU测量与sandbox评测，注意这是工具管线并非物理GPU拓扑；[F4 p7](https://arxiv.org/pdf/2612.31405v1#page=7) profile/evidence/assumptions产生可执行预测及反馈检验；[F6 p9](https://arxiv.org/pdf/2612.31405v1#page=9) 策略训练、测量和GPU弹性角色调度（时序/分配示意；4.7× valid groups/hour是作者测量，不是GPU计算速度）。F1/F6混合图不归非实验原图库。[F17 p28](https://arxiv.org/pdf/2612.31405v1#page=28) 左为敏感度筛查伪代码，右为只读审计；任何一方停止则过滤，不是GPU硬件流程或实测错误率；迭代重试另见附录B.2。

<a id="lmsysdojo-f3"></a>
## LMSysDojo F3：LMSysDojo F3：benchmark筛选漏斗、组成与专家headroom

[原文物理 p5](https://arxiv.org/pdf/2612.31405v1#page=5) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#lmsysdojo-f3)

![子系统、工作负载横条，model type/bound phase环图，五项速度比及筛选表](assets/arxiv-2026-lmsysdojo-F3.png)

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng。*LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems*。[arXiv DOI 10.48550/arXiv.2612.31405](https://doi.org/10.48550/arXiv.2612.31405)。样本外；53页 [arXiv 2612.31405v1](https://arxiv.org/abs/2612.31405v1) PDF，不混用正式会议版图号及许可。源文件 10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F3图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F3以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="lmsysdojo-f5"></a>
## LMSysDojo F5：LMSysDojo F5：固定分析与整管线重跑的组内波动分布

[原文物理 p7](https://arxiv.org/pdf/2612.31405v1#page=7) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#lmsysdojo-f5)

![两种gap analysis的实心整管线/空心固定analysis，横轴log E2E speedup spread，ticks为中位数](assets/arxiv-2026-lmsysdojo-F5.png)

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng。*LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems*。[arXiv DOI 10.48550/arXiv.2612.31405](https://doi.org/10.48550/arXiv.2612.31405)。样本外；53页 [arXiv 2612.31405v1](https://arxiv.org/abs/2612.31405v1) PDF，不混用正式会议版图号及许可。源文件 10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="lmsysdojo-f7"></a>
## LMSysDojo F7：LMSysDojo F7：交付patch、可学习组与同实现者归一化收益

[原文物理 p8](https://arxiv.org/pdf/2612.31405v1#page=8) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#lmsysdojo-f7)

![上部两种未训练rollout诊断，下部相同Opus实现者的held-out normalized gain](assets/arxiv-2026-lmsysdojo-F7.png)

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng。*LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems*。[arXiv DOI 10.48550/arXiv.2612.31405](https://doi.org/10.48550/arXiv.2612.31405)。样本外；53页 [arXiv 2612.31405v1](https://arxiv.org/abs/2612.31405v1) PDF，不混用正式会议版图号及许可。源文件 10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="lmsysdojo-f8"></a>
## LMSysDojo F8：LMSysDojo F8：候选数量、oracle选择余量与检查筛选结果

[原文物理 p11](https://arxiv.org/pdf/2612.31405v1#page=11) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#lmsysdojo-f8)

![70 held-out items E2E，K扫描，mean/pick/oracle点及stopped/pass小提琴](assets/arxiv-2026-lmsysdojo-F8.png)

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng。*LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems*。[arXiv DOI 10.48550/arXiv.2612.31405](https://doi.org/10.48550/arXiv.2612.31405)。样本外；53页 [arXiv 2612.31405v1](https://arxiv.org/abs/2612.31405v1) PDF，不混用正式会议版图号及许可。源文件 10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="lmsysdojo-f9"></a>
## LMSysDojo F9：LMSysDojo F9：按数据分割及指标分面的候选质量—选择余量

[原文物理 p12](https://arxiv.org/pdf/2612.31405v1#page=12) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#lmsysdojo-f9)

![dev/pre/post三个面板，E2E、TTFT、ITL、TPS、RPS；颜色方法、点/带/三角/箭头/空圆各异](assets/arxiv-2026-lmsysdojo-F9.png)

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng。*LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems*。[arXiv DOI 10.48550/arXiv.2612.31405](https://doi.org/10.48550/arXiv.2612.31405)。样本外；53页 [arXiv 2612.31405v1](https://arxiv.org/abs/2612.31405v1) PDF，不混用正式会议版图号及许可。源文件 10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="lmsysdojo-f10"></a>
## LMSysDojo F10：LMSysDojo F10：预测与交付实测E2E速度的对数散点验证

[原文物理 p12](https://arxiv.org/pdf/2612.31405v1#page=12) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#lmsysdojo-f10)

![三分割双对数散点、两类分析、Theil–Sen拟合、y=x理想对角线，Spearman ρ及bootstrap CI](assets/arxiv-2026-lmsysdojo-F10.png)

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng。*LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems*。[arXiv DOI 10.48550/arXiv.2612.31405](https://doi.org/10.48550/arXiv.2612.31405)。样本外；53页 [arXiv 2612.31405v1](https://arxiv.org/abs/2612.31405v1) PDF，不混用正式会议版图号及许可。源文件 10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F10以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="lmsysdojo-f11"></a>
## LMSysDojo F11：LMSysDojo F11：分析候选预算扩展到50并对照专家水平

[原文物理 p13](https://arxiv.org/pdf/2612.31405v1#page=13) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#lmsysdojo-f11)

![post-cutoff n35，K=1/10/20/30/40/50，三策略normalized gain，100%专家线](assets/arxiv-2026-lmsysdojo-F11.png)

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng。*LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems*。[arXiv DOI 10.48550/arXiv.2612.31405](https://doi.org/10.48550/arXiv.2612.31405)。样本外；53页 [arXiv 2612.31405v1](https://arxiv.org/abs/2612.31405v1) PDF，不混用正式会议版图号及许可。源文件 10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="lmsysdojo-f12"></a>
## LMSysDojo F12：LMSysDojo F12：分析RL训练奖励与训练rollout收益双轴曲线

[原文物理 p13](https://arxiv.org/pdf/2612.31405v1#page=13) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#lmsysdojo-f12)

![200 gradient steps，左轴clipped median log speedup reward，右轴normalized gain](assets/arxiv-2026-lmsysdojo-F12.png)

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng。*LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems*。[arXiv DOI 10.48550/arXiv.2612.31405](https://doi.org/10.48550/arXiv.2612.31405)。样本外；53页 [arXiv 2612.31405v1](https://arxiv.org/abs/2612.31405v1) PDF，不混用正式会议版图号及许可。源文件 10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F12图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F12以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="lmsysdojo-f13"></a>
## LMSysDojo F13：LMSysDojo F13：语料季度规模与配置分布

[原文物理 p21](https://arxiv.org/pdf/2612.31405v1#page=21) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#lmsysdojo-f13)

![季度堆叠柱及GPU数、模型规模、模型类型、首声明指标、输入、负载、主题的横向条图](assets/arxiv-2026-lmsysdojo-F13.png)

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng。*LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems*。[arXiv DOI 10.48550/arXiv.2612.31405](https://doi.org/10.48550/arXiv.2612.31405)。样本外；53页 [arXiv 2612.31405v1](https://arxiv.org/abs/2612.31405v1) PDF，不混用正式会议版图号及许可。源文件 10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F13图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F13以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="lmsysdojo-f14"></a>
## LMSysDojo F14：LMSysDojo F14：候选筛选增益分布与镜像负对照

[原文物理 p22](https://arxiv.org/pdf/2612.31405v1#page=22) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#lmsysdojo-f14)

![语料及基准的分布、对数尺度镜像负对照、阈值扫描](assets/arxiv-2026-lmsysdojo-F14.png)

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng。*LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems*。[arXiv DOI 10.48550/arXiv.2612.31405](https://doi.org/10.48550/arXiv.2612.31405)。样本外；53页 [arXiv 2612.31405v1](https://arxiv.org/abs/2612.31405v1) PDF，不混用正式会议版图号及许可。源文件 10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F14图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F14以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="lmsysdojo-f15"></a>
## LMSysDojo F15：LMSysDojo F15：三组数据划分的九种构成百分比

[原文物理 p24](https://arxiv.org/pdf/2612.31405v1#page=24) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#lmsysdojo-f15)

![3×3多面板100%堆叠条，dev/pre/post，engine、GPU、规模、类型、workload、瓶颈、data、load、topic](assets/arxiv-2026-lmsysdojo-F15.png)

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng。*LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems*。[arXiv DOI 10.48550/arXiv.2612.31405](https://doi.org/10.48550/arXiv.2612.31405)。样本外；53页 [arXiv 2612.31405v1](https://arxiv.org/abs/2612.31405v1) PDF，不混用正式会议版图号及许可。源文件 10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F15图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F15以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="lmsysdojo-f16"></a>
## LMSysDojo F16：LMSysDojo F16：专家收益分位跨度与代码改动规模

[原文物理 p24](https://arxiv.org/pdf/2612.31405v1#page=24) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#lmsysdojo-f16)

![左五指标分割第10–90百分位及几何均值，右文件数和行数箱体](assets/arxiv-2026-lmsysdojo-F16.png)

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng。*LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems*。[arXiv DOI 10.48550/arXiv.2612.31405](https://doi.org/10.48550/arXiv.2612.31405)。样本外；53页 [arXiv 2612.31405v1](https://arxiv.org/abs/2612.31405v1) PDF，不混用正式会议版图号及许可。源文件 10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F16图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F16以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
