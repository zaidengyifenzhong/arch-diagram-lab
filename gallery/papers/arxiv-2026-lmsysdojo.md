# LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems

[返回图集](../README.md) · LMSysDojo

研究对象：分析型代理训练集群角色与推理引擎前缀缓存机制（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.31405v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.31405v1) · [DOI](https://doi.org/10.48550/arXiv.2612.31405)。53页，10,995,080 字节，SHA-256 `9243bacf162a71456645f070c1a7ebd0255ddc3d0fe89dd3582b19f478bc4762`；PDF不随库发布。

[F19](#f19) · [F30](#f30) · [实验轨](../../experimental/credits-arxiv-2026-lmsysdojo.md)。

精确CC BY 4.0 arXiv v1。F19和F30为作者角色分配及机制示意；F1/F2/F4/F6/F18含品牌、截图或未单独核实图标，仅原文链接，F17为伪代码；其余实证图独立实验轨。

## F19

**非实验图 · 资源角色与弹性节点分配示意图**

![driver与node agent/pool holder、policy服务器、trainer、measure pool、CPU worker seats，蓝虚框借入节点](../assets/arxiv-2026-lmsysdojo-F19-5864994bc15c67a6.png)

[原文物理 p33](https://arxiv.org/pdf/2612.31405v1#page=33) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-lmsysdojo-fleet-hashing)。

附录C.2/F19：112 GPU分布14节点，长期保留allocation。S1/S2各8个GPU replicas，T1–T3各8卡；虚蓝边框标记来自测量pool的借入节点，排空后可切换角色且不释放allocation。右侧384 seats是12 CPU worker×32席位，圆点分析/构建/空闲；不是GPU、也不是网络连接。左侧driver与文件控制协议分别对应node agent/pool holder；47.5小时是预约交接描述，图本身不统计动态吞吐。F20–F22另有阶段耗时/队列及训练吞吐。

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng. LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems. arXiv 2612.31405v1. DOI: https://doi.org/10.48550/arXiv.2612.31405. Source: https://arxiv.org/pdf/2612.31405v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.31405v1. Complete Figure 19 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 19 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F30

**非实验图 · 算法机制前后工作量阶数对照图**

![逐块重复哈希灰条随前缀增长，对照链式缓存蓝色固定块及前驱hash箭头](../assets/arxiv-2026-lmsysdojo-F30-d044e6568c928014.png)

[原文物理 p43](https://arxiv.org/pdf/2612.31405v1#page=43) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-lmsysdojo-fleet-hashing)。

§E.2/F30：vLLM 4696，原每块重哈希整个前缀（每块16 token），总工作量随L平方增长；改进以hi=hash(hi-1,block_i)并memoize不可变满块，递推上一块hash，总工作随L线性增长。条长度示意每块哈希输入工作，约7M→15k token/request为论文该案例工作量估计，不是时延或吞吐。原文明确同前缀相同链键仍受hash碰撞限制；§E.2及表18另给实测E2E 1.65×、专家1.29×（均基于相同sealed baseline），不能将token-work比例当实测加速；作者也不排除对既有后续vLLM机制的记忆。

署名：Junyan Cheng、Xingqi Cui、Kaiqiang Xu、Chun-Liang Li、Tomas Pfister、Jinsung Yoon、Rui Meng. LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems. arXiv 2612.31405v1. DOI: https://doi.org/10.48550/arXiv.2612.31405. Source: https://arxiv.org/pdf/2612.31405v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.31405v1. Complete Figure 30 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 30 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
