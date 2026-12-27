# Demystifying the Microarchitectural Bottlenecks of Agentic Coding Workloads using Sisyphus: Characterization, Analysis, and Implications for Future CPUs

[返回图集](../README.md) · Sisyphus

研究对象：Agentic coding CPU微架构剖析、运行轨迹回放与验证（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.31724v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.31724v1) · [DOI](https://doi.org/10.48550/arXiv.2612.31724)。16页，1,083,145 字节，SHA-256 `0fb8f589dc56b9d072e3176c2fba6757cd80efc80168594e338c3cac85496f2b`；PDF不随库发布。

[F2](#f2) · [实验轨](../../experimental/credits-arxiv-2026-sisyphus.md)。

精确预印本11张编号图全部收录：F2非实验，F1/F3–F11实验。以真实CPU上agent工具重复回放而非硬件模拟器；系统只控制LLM轨迹、记录延迟和网络依赖，不保证所有实时因素相同。

## F2

**非实验图 · live与replay执行架构、域边界和验收**

![蓝live run、橙replay、Trajectory Recorder、Model Gateway、CPU harness/tool domain、Replay Engine/Profiler](../assets/arxiv-2026-sisyphus-F2-12d788054d021c5e.png)

[原文物理 p4](https://arxiv.org/pdf/2612.31724v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-sisyphus)。

§5：live Model Gateway转发LLM调用并记录响应与完整响应延迟，同时CPU实际执行harness及工具；replay在无外部网络的新容器中返回录制响应并保留延迟、工具仍在真实CPU执行。流程编号分别属于两种运行，非连续8步。验收最终代码patch与官方测试evaluation result都等于live run；不控制工具自身时序波动。此外harness代码域、tool calls（含in-process）与profiling分开，不代表独立硬件。

署名：Jeferson Morales Mariciano、Tianrui Hu、Giulio Ferraro、Alesio Demiri、Jianming Cheng、Cheng Zhang、Bingyang Liu、Konstantinos Kanellopoulos、Onur Mutlu、Javier Picorel、Rahul Bera. Demystifying the Microarchitectural Bottlenecks of Agentic Coding Workloads using Sisyphus: Characterization, Analysis, and Implications for Future CPUs. arXiv 2612.31724v1. DOI: https://doi.org/10.48550/arXiv.2612.31724. Source: https://arxiv.org/pdf/2612.31724v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.31724v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
