# 实验原图来源与署名 · LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

精确arXiv v1 CC BY 4.0，53页；实验轨F3/F5/F7–F16/F20–F29为原图，F1/F2/F4/F6含品牌、截图或未单独核实图标，暂保留原文链接。F17为伪代码双栏，仅原文链接；F18含未单独核实图标，仅原文链接；F19与F30归[非实验轨机制图](../gallery/papers/arxiv-2026-lmsysdojo.md)。全30图均已分类，24张原图（实验22、非实验2）及6项原文链接，非固定样本。

**原文对读（不计原图）：** [F1 p2](https://arxiv.org/pdf/2612.31405v1#page=2) 目标部署与分析选择评估的示意；[F2 p4](https://arxiv.org/pdf/2612.31405v1#page=4) PR筛选、基线/专家commit封存、目标GPU测量与sandbox评测，注意这是工具管线并非物理GPU拓扑；[F4 p7](https://arxiv.org/pdf/2612.31405v1#page=7) profile/evidence/assumptions产生可执行预测及反馈检验；[F6 p9](https://arxiv.org/pdf/2612.31405v1#page=9) 策略训练、测量和GPU弹性角色调度（时序/分配示意；4.7× valid groups/hour是作者测量，不是GPU计算速度）。F1/F6混合图不归非实验原图库。[F17 p28](https://arxiv.org/pdf/2612.31405v1#page=28) 左为敏感度筛查伪代码，右为只读审计；任何一方停止则过滤，不是GPU硬件流程或实测错误率；迭代重试另见附录B.2。[F18 p32](https://arxiv.org/pdf/2612.31405v1#page=32) 异步训练各阶段、跨版本权重加载；蓝色深浅是策略版本不是GPU利用率，组内方格是reward。与F20–F23实测轨迹对照，不计原图。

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

<a id="lmsysdojo-f20"></a>
## LMSysDojo F20：LMSysDojo F20：阶段平均耗时与条件分布并列

[原文物理 p33](https://arxiv.org/pdf/2612.31405v1#page=33) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#lmsysdojo-f20)

![上方各资源平均耗时堆叠条；下方各阶段中位数、IQR、p10–p90及样本数](assets/arxiv-2026-lmsysdojo-F20.png)

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng。*LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems*。[arXiv DOI 10.48550/arXiv.2612.31405](https://doi.org/10.48550/arXiv.2612.31405)。样本外；53页 [arXiv 2612.31405v1](https://arxiv.org/abs/2612.31405v1) PDF，不混用正式会议版图号及许可。源文件 10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F20图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F20以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="lmsysdojo-f21"></a>
## LMSysDojo F21：LMSysDojo F21：流水线实时快照与六小时队列变化

[原文物理 p34](https://arxiv.org/pdf/2612.31405v1#page=34) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#lmsysdojo-f21)

![顶部各阶段当前计数、左下缓冲组数及训练步骤、右下按组排列的rollout状态](assets/arxiv-2026-lmsysdojo-F21.png)

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng。*LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems*。[arXiv DOI 10.48550/arXiv.2612.31405](https://doi.org/10.48550/arXiv.2612.31405)。样本外；53页 [arXiv 2612.31405v1](https://arxiv.org/abs/2612.31405v1) PDF，不混用正式会议版图号及许可。源文件 10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F21图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F21以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="lmsysdojo-f22"></a>
## LMSysDojo F22：LMSysDojo F22：异步训练吞吐及局部机制异量纲收益

[原文物理 p34](https://arxiv.org/pdf/2612.31405v1#page=34) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#lmsysdojo-f22)

![左每小时有reward spread的训练组数，右各机制针对各自指标的对数倍数条](assets/arxiv-2026-lmsysdojo-F22.png)

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng。*LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems*。[arXiv DOI 10.48550/arXiv.2612.31405](https://doi.org/10.48550/arXiv.2612.31405)。样本外；53页 [arXiv 2612.31405v1](https://arxiv.org/abs/2612.31405v1) PDF，不混用正式会议版图号及许可。源文件 10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F22图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F22以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="lmsysdojo-f23"></a>
## LMSysDojo F23：LMSysDojo F23：训练会话负载的四面板轨迹

[原文物理 p35](https://arxiv.org/pdf/2612.31405v1#page=35) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#lmsysdojo-f23)

![200 gradient steps，输出token、输入token、轮数、交付分析字符中位数，各自轴域](assets/arxiv-2026-lmsysdojo-F23.png)

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng。*LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems*。[arXiv DOI 10.48550/arXiv.2612.31405](https://doi.org/10.48550/arXiv.2612.31405)。样本外；53页 [arXiv 2612.31405v1](https://arxiv.org/abs/2612.31405v1) PDF，不混用正式会议版图号及许可。源文件 10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F23图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F23以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="lmsysdojo-f24"></a>
## LMSysDojo F24：LMSysDojo F24：各split候选预算与选择曲线的三种口径

[原文物理 p36](https://arxiv.org/pdf/2612.31405v1#page=36) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#lmsysdojo-f24)

![dev/pre/post三分面，色区分分析方法，实线期望选择、浅线run order选择、点划线不选择](assets/arxiv-2026-lmsysdojo-F24.png)

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng。*LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems*。[arXiv DOI 10.48550/arXiv.2612.31405](https://doi.org/10.48550/arXiv.2612.31405)。样本外；53页 [arXiv 2612.31405v1](https://arxiv.org/abs/2612.31405v1) PDF，不混用正式会议版图号及许可。源文件 10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F24图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F24以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="lmsysdojo-f25"></a>
## LMSysDojo F25：LMSysDojo F25：成对显著性矩阵把效果值和p值分三角显示

[原文物理 p36](https://arxiv.org/pdf/2612.31405v1#page=36) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#lmsysdojo-f25)

![四个5×5矩阵，主对角方法值、上三角未校正p值、下三角差值百分点](assets/arxiv-2026-lmsysdojo-F25.png)

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng。*LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems*。[arXiv DOI 10.48550/arXiv.2612.31405](https://doi.org/10.48550/arXiv.2612.31405)。样本外；53页 [arXiv 2612.31405v1](https://arxiv.org/abs/2612.31405v1) PDF，不混用正式会议版图号及许可。源文件 10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F25图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F25以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="lmsysdojo-f26"></a>
## LMSysDojo F26：LMSysDojo F26：条件模型拟合迁移与有符号残差

[原文物理 p39](https://arxiv.org/pdf/2612.31405v1#page=39) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#lmsysdojo-f26)

![三split双层小图，实线实测候选选择曲线，点线Eq5预测，下层预测减观察值和RMS](assets/arxiv-2026-lmsysdojo-F26.png)

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng。*LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems*。[arXiv DOI 10.48550/arXiv.2612.31405](https://doi.org/10.48550/arXiv.2612.31405)。样本外；53页 [arXiv 2612.31405v1](https://arxiv.org/abs/2612.31405v1) PDF，不混用正式会议版图号及许可。源文件 10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F26图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F26以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="lmsysdojo-f27"></a>
## LMSysDojo F27：LMSysDojo F27：证据来源权重、准确性、排序和失败的六联诊断

[原文物理 p40](https://arxiv.org/pdf/2612.31405v1#page=40) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#lmsysdojo-f27)

![三指标权重堆叠、逐claim排序、准确率/失败率趋势及相关性和假设错误分组](assets/arxiv-2026-lmsysdojo-F27.png)

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng。*LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems*。[arXiv DOI 10.48550/arXiv.2612.31405](https://doi.org/10.48550/arXiv.2612.31405)。样本外；53页 [arXiv 2612.31405v1](https://arxiv.org/abs/2612.31405v1) PDF，不混用正式会议版图号及许可。源文件 10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F27图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F27以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="lmsysdojo-f28"></a>
## LMSysDojo F28：LMSysDojo F28：有反馈重试的选择增益与原候选池均值

[原文物理 p41](https://arxiv.org/pdf/2612.31405v1#page=41) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#lmsysdojo-f28)

![三split四种检查策略，实线反馈选择，点划线原池的通过集合均值](assets/arxiv-2026-lmsysdojo-F28.png)

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng。*LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems*。[arXiv DOI 10.48550/arXiv.2612.31405](https://doi.org/10.48550/arXiv.2612.31405)。样本外；53页 [arXiv 2612.31405v1](https://arxiv.org/abs/2612.31405v1) PDF，不混用正式会议版图号及许可。源文件 10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F28图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F28以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="lmsysdojo-f29"></a>
## LMSysDojo F29：LMSysDojo F29：分割下的检查通过/停止分布及筛选均值

[原文物理 p41](https://arxiv.org/pdf/2612.31405v1#page=41) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#lmsysdojo-f29)

![3×4组图，前三列停止/通过分布与比例，末列原池通过均值K曲线](assets/arxiv-2026-lmsysdojo-F29.png)

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng。*LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems*。[arXiv DOI 10.48550/arXiv.2612.31405](https://doi.org/10.48550/arXiv.2612.31405)。样本外；53页 [arXiv 2612.31405v1](https://arxiv.org/abs/2612.31405v1) PDF，不混用正式会议版图号及许可。源文件 10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F29图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F29以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
