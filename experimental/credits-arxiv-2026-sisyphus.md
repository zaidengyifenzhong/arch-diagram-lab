# 实验原图来源与署名 · Demystifying the Microarchitectural Bottlenecks of Agentic Coding Workloads using Sisyphus: Characterization, Analysis, and Implications for Future CPUs

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="sisyphus-f1"></a>
## Sisyphus F1：Sisyphus F1：四真实LLM provider下agent延迟和CPU时间份额

[原文物理 p3](https://arxiv.org/pdf/2612.31724v1#page=3) · [读图与统计边界](../docs/experimental-specialized-performance.md#sisyphus-f1)

![两harness×四provider，E2E log秒和CPU百分比箱形图，红方为两agent中位均值](assets/arxiv-2026-sisyphus-F1.png)

署名：Jeferson Morales Mariciano、Tianrui Hu、Giulio Ferraro、Alesio Demiri、Jianming Cheng、Cheng Zhang、Bingyang Liu、Konstantinos Kanellopoulos、Onur Mutlu、Javier Picorel、Rahul Bera。*Demystifying the Microarchitectural Bottlenecks of Agentic Coding Workloads using Sisyphus: Characterization, Analysis, and Implications for Future CPUs*。[arXiv DOI 10.48550/arXiv.2612.31724](https://doi.org/10.48550/arXiv.2612.31724)。样本外；16页 [arXiv 2612.31724v1](https://arxiv.org/abs/2612.31724v1) PDF，不混用正式会议版图号及许可。源文件 1,083,145 字节，SHA-256 `0fb8f589dc56b9d072e3176c2fba6757cd80efc80168594e338c3cac85496f2b`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F1图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F1以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="sisyphus-f3"></a>
## Sisyphus F3：Sisyphus F3：live-replay和replay-replay的微架构重现验证

[原文物理 p6](https://arxiv.org/pdf/2612.31724v1#page=6) · [读图与统计边界](../docs/experimental-specialized-performance.md#sisyphus-f3)

![2×5散点，106与103通过validity的trajectories，IPC和四类Top-Down share，容忍带](assets/arxiv-2026-sisyphus-F3.png)

署名：Jeferson Morales Mariciano、Tianrui Hu、Giulio Ferraro、Alesio Demiri、Jianming Cheng、Cheng Zhang、Bingyang Liu、Konstantinos Kanellopoulos、Onur Mutlu、Javier Picorel、Rahul Bera。*Demystifying the Microarchitectural Bottlenecks of Agentic Coding Workloads using Sisyphus: Characterization, Analysis, and Implications for Future CPUs*。[arXiv DOI 10.48550/arXiv.2612.31724](https://doi.org/10.48550/arXiv.2612.31724)。样本外；16页 [arXiv 2612.31724v1](https://arxiv.org/abs/2612.31724v1) PDF，不混用正式会议版图号及许可。源文件 1,083,145 字节，SHA-256 `0fb8f589dc56b9d072e3176c2fba6757cd80efc80168594e338c3cac85496f2b`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F3图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F3以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="sisyphus-f4"></a>
## Sisyphus F4：Sisyphus F4：IPC分布与Top-Down槽位分解

[原文物理 p7](https://arxiv.org/pdf/2612.31724v1#page=7) · [读图与统计边界](../docs/experimental-specialized-performance.md#sisyphus-f4)

![五工作负载组violin IPC中位、100%堆叠四类slots均值](assets/arxiv-2026-sisyphus-F4.png)

署名：Jeferson Morales Mariciano、Tianrui Hu、Giulio Ferraro、Alesio Demiri、Jianming Cheng、Cheng Zhang、Bingyang Liu、Konstantinos Kanellopoulos、Onur Mutlu、Javier Picorel、Rahul Bera。*Demystifying the Microarchitectural Bottlenecks of Agentic Coding Workloads using Sisyphus: Characterization, Analysis, and Implications for Future CPUs*。[arXiv DOI 10.48550/arXiv.2612.31724](https://doi.org/10.48550/arXiv.2612.31724)。样本外；16页 [arXiv 2612.31724v1](https://arxiv.org/abs/2612.31724v1) PDF，不混用正式会议版图号及许可。源文件 1,083,145 字节，SHA-256 `0fb8f589dc56b9d072e3176c2fba6757cd80efc80168594e338c3cac85496f2b`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="sisyphus-f5"></a>
## Sisyphus F5：Sisyphus F5：六种分支和取指诊断指标分布

[原文物理 p8](https://arxiv.org/pdf/2612.31724v1#page=8) · [读图与统计边界](../docs/experimental-specialized-performance.md#sisyphus-f5)

![2列×3行 violin branch direction/BTB/L1I/micro-op cache MPKI及覆盖率，顶端median标签](assets/arxiv-2026-sisyphus-F5.png)

署名：Jeferson Morales Mariciano、Tianrui Hu、Giulio Ferraro、Alesio Demiri、Jianming Cheng、Cheng Zhang、Bingyang Liu、Konstantinos Kanellopoulos、Onur Mutlu、Javier Picorel、Rahul Bera。*Demystifying the Microarchitectural Bottlenecks of Agentic Coding Workloads using Sisyphus: Characterization, Analysis, and Implications for Future CPUs*。[arXiv DOI 10.48550/arXiv.2612.31724](https://doi.org/10.48550/arXiv.2612.31724)。样本外；16页 [arXiv 2612.31724v1](https://arxiv.org/abs/2612.31724v1) PDF，不混用正式会议版图号及许可。源文件 1,083,145 字节，SHA-256 `0fb8f589dc56b9d072e3176c2fba6757cd80efc80168594e338c3cac85496f2b`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="sisyphus-f6"></a>
## Sisyphus F6：Sisyphus F6：LBR采样的分支容量和指令footprint

[原文物理 p8](https://arxiv.org/pdf/2612.31724v1#page=8) · [读图与统计边界](../docs/experimental-specialized-performance.md#sisyphus-f6)

![BTB miss对unique branches、L1I miss对code footprint散点、indirect targets箱图及non-return branch热度CDF](assets/arxiv-2026-sisyphus-F6.png)

署名：Jeferson Morales Mariciano、Tianrui Hu、Giulio Ferraro、Alesio Demiri、Jianming Cheng、Cheng Zhang、Bingyang Liu、Konstantinos Kanellopoulos、Onur Mutlu、Javier Picorel、Rahul Bera。*Demystifying the Microarchitectural Bottlenecks of Agentic Coding Workloads using Sisyphus: Characterization, Analysis, and Implications for Future CPUs*。[arXiv DOI 10.48550/arXiv.2612.31724](https://doi.org/10.48550/arXiv.2612.31724)。样本外；16页 [arXiv 2612.31724v1](https://arxiv.org/abs/2612.31724v1) PDF，不混用正式会议版图号及许可。源文件 1,083,145 字节，SHA-256 `0fb8f589dc56b9d072e3176c2fba6757cd80efc80168594e338c3cac85496f2b`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="sisyphus-f7"></a>
## Sisyphus F7：Sisyphus F7：三级数据cache load-MPKI和DRAM带宽的分布

[原文物理 p9](https://arxiv.org/pdf/2612.31724v1#page=9) · [读图与统计边界](../docs/experimental-specialized-performance.md#sisyphus-f7)

![2×2 violin五组工作负载，L1D/L2/LLC load-MPKI及DRAM read GB/s](assets/arxiv-2026-sisyphus-F7.png)

署名：Jeferson Morales Mariciano、Tianrui Hu、Giulio Ferraro、Alesio Demiri、Jianming Cheng、Cheng Zhang、Bingyang Liu、Konstantinos Kanellopoulos、Onur Mutlu、Javier Picorel、Rahul Bera。*Demystifying the Microarchitectural Bottlenecks of Agentic Coding Workloads using Sisyphus: Characterization, Analysis, and Implications for Future CPUs*。[arXiv DOI 10.48550/arXiv.2612.31724](https://doi.org/10.48550/arXiv.2612.31724)。样本外；16页 [arXiv 2612.31724v1](https://arxiv.org/abs/2612.31724v1) PDF，不混用正式会议版图号及许可。源文件 1,083,145 字节，SHA-256 `0fb8f589dc56b9d072e3176c2fba6757cd80efc80168594e338c3cac85496f2b`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="sisyphus-f8"></a>
## Sisyphus F8：Sisyphus F8：地址转换缺失和page-walk进行周期份额

[原文物理 p9](https://arxiv.org/pdf/2612.31724v1#page=9) · [读图与统计边界](../docs/experimental-specialized-performance.md#sisyphus-f8)

![dTLB/iTLB MPKI、data/code page walk cycles share四分面](assets/arxiv-2026-sisyphus-F8.png)

署名：Jeferson Morales Mariciano、Tianrui Hu、Giulio Ferraro、Alesio Demiri、Jianming Cheng、Cheng Zhang、Bingyang Liu、Konstantinos Kanellopoulos、Onur Mutlu、Javier Picorel、Rahul Bera。*Demystifying the Microarchitectural Bottlenecks of Agentic Coding Workloads using Sisyphus: Characterization, Analysis, and Implications for Future CPUs*。[arXiv DOI 10.48550/arXiv.2612.31724](https://doi.org/10.48550/arXiv.2612.31724)。样本外；16页 [arXiv 2612.31724v1](https://arxiv.org/abs/2612.31724v1) PDF，不混用正式会议版图号及许可。源文件 1,083,145 字节，SHA-256 `0fb8f589dc56b9d072e3176c2fba6757cd80efc80168594e338c3cac85496f2b`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="sisyphus-f9"></a>
## Sisyphus F9：Sisyphus F9：活跃CPU工作域和上下文切换粒度

[原文物理 p10](https://arxiv.org/pdf/2612.31724v1#page=10) · [读图与统计边界](../docs/experimental-specialized-performance.md#sisyphus-f9)

![顶排三agent tool share/calls/duration；底排五组per CPU-second context switches和两切换间instructions](assets/arxiv-2026-sisyphus-F9.png)

署名：Jeferson Morales Mariciano、Tianrui Hu、Giulio Ferraro、Alesio Demiri、Jianming Cheng、Cheng Zhang、Bingyang Liu、Konstantinos Kanellopoulos、Onur Mutlu、Javier Picorel、Rahul Bera。*Demystifying the Microarchitectural Bottlenecks of Agentic Coding Workloads using Sisyphus: Characterization, Analysis, and Implications for Future CPUs*。[arXiv DOI 10.48550/arXiv.2612.31724](https://doi.org/10.48550/arXiv.2612.31724)。样本外；16页 [arXiv 2612.31724v1](https://arxiv.org/abs/2612.31724v1) PDF，不混用正式会议版图号及许可。源文件 1,083,145 字节，SHA-256 `0fb8f589dc56b9d072e3176c2fba6757cd80efc80168594e338c3cac85496f2b`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="sisyphus-f10"></a>
## Sisyphus F10：Sisyphus F10：8C/4C/4C+SMT资源扫描及利用率解释

[原文物理 p11](https://arxiv.org/pdf/2612.31724v1#page=11) · [读图与统计边界](../docs/experimental-specialized-performance.md#sisyphus-f10)

![(a)相对8C E2E变化箱图，(b)busy窗口CPU数堆叠，(c)IPC/thread，(d)/(e)slots前端/后端](assets/arxiv-2026-sisyphus-F10.png)

署名：Jeferson Morales Mariciano、Tianrui Hu、Giulio Ferraro、Alesio Demiri、Jianming Cheng、Cheng Zhang、Bingyang Liu、Konstantinos Kanellopoulos、Onur Mutlu、Javier Picorel、Rahul Bera。*Demystifying the Microarchitectural Bottlenecks of Agentic Coding Workloads using Sisyphus: Characterization, Analysis, and Implications for Future CPUs*。[arXiv DOI 10.48550/arXiv.2612.31724](https://doi.org/10.48550/arXiv.2612.31724)。样本外；16页 [arXiv 2612.31724v1](https://arxiv.org/abs/2612.31724v1) PDF，不混用正式会议版图号及许可。源文件 1,083,145 字节，SHA-256 `0fb8f589dc56b9d072e3176c2fba6757cd80efc80168594e338c3cac85496f2b`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F10以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="sisyphus-f11"></a>
## Sisyphus F11：Sisyphus F11：x86和ARM上的相对微架构压力

[原文物理 p12](https://arxiv.org/pdf/2612.31724v1#page=12) · [读图与统计边界](../docs/experimental-specialized-performance.md#sisyphus-f11)

![五工作负载组×两平台Top-Down分解，底部各agent相对同机Server指标的log ratio](assets/arxiv-2026-sisyphus-F11.png)

署名：Jeferson Morales Mariciano、Tianrui Hu、Giulio Ferraro、Alesio Demiri、Jianming Cheng、Cheng Zhang、Bingyang Liu、Konstantinos Kanellopoulos、Onur Mutlu、Javier Picorel、Rahul Bera。*Demystifying the Microarchitectural Bottlenecks of Agentic Coding Workloads using Sisyphus: Characterization, Analysis, and Implications for Future CPUs*。[arXiv DOI 10.48550/arXiv.2612.31724](https://doi.org/10.48550/arXiv.2612.31724)。样本外；16页 [arXiv 2612.31724v1](https://arxiv.org/abs/2612.31724v1) PDF，不混用正式会议版图号及许可。源文件 1,083,145 字节，SHA-256 `0fb8f589dc56b9d072e3176c2fba6757cd80efc80168594e338c3cac85496f2b`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
