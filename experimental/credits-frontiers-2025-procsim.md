# 实验原图来源与署名 · Processor simulation as a tool for performance engineering

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

出版PDF物理p1明确CC BY，[Frontiers版权声明](https://www.frontiersin.org/legal/copyright-statement)确认当前版本为CC BY 4.0；保留2026年1月8日更正后的2025年文章版本。F1为非实验的统计方法示意，F2–F6为gem5模拟结果，实机效果在表格中另报。 [许可声明：PDF物理第1页](https://www.frontiersin.org/journals/high-performance-computing/articles/10.3389/fhpcp.2025.1669101/pdf#page=1)。

<a id="procsimprofile-f2"></a>
## ProcSimProfile F2：ProcSimProfile F2：指令提交率时间序列与代码区间对齐

[原文物理 p4](https://www.frontiersin.org/journals/high-performance-computing/articles/10.3389/fhpcp.2025.1669101/pdf#page=4) · [读图与统计边界](../docs/experimental-simulator-profiling.md#procsimprofile-f2)

![GROMACS三面板，load/store和浮点等提交率随模拟cycles变化，下方代码块色带](assets/frontiers-2025-procsim-F2.png)

署名：Carlos Falquez、Shiting Long、Nam Ho、Estela Suarez、Dirk Pleiter。*Processor simulation as a tool for performance engineering*。[DOI 10.3389/fhpcp.2025.1669101](https://doi.org/10.3389/fhpcp.2025.1669101)。样本外；13页 [Frontiers in High Performance Computing 3:1669101, published 2025-12-02, corrected 2026-01-08, publisher PDF](https://www.frontiersin.org/journals/high-performance-computing/articles/10.3389/fhpcp.2025.1669101/pdf) PDF，不混用其他版本图号及许可。源文件 12,200,698 字节，SHA-256 `36b81b47410e68087c9af040a5a3a18c7515c24cb4f3b1c55c496ebf784af0ad`。

许可：出版 PDF 物理 p1 明确 CC BY；[Frontiers版权声明](https://www.frontiersin.org/legal/copyright-statement)明确版本为 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F2图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F2以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="procsimprofile-f3"></a>
## ProcSimProfile F3：ProcSimProfile F3：改变SIMD延迟后区分执行单元忙与依赖等待

[原文物理 p6](https://www.frontiersin.org/journals/high-performance-computing/articles/10.3389/fhpcp.2025.1669101/pdf#page=6) · [读图与统计边界](../docs/experimental-simulator-profiling.md#procsimprofile-f3)

![三幅相同模拟周期轴的ROB提交、就绪但执行单元忙、IQ依赖等待，对比lat2/4/6/8](assets/frontiers-2025-procsim-F3.png)

署名：Carlos Falquez、Shiting Long、Nam Ho、Estela Suarez、Dirk Pleiter。*Processor simulation as a tool for performance engineering*。[DOI 10.3389/fhpcp.2025.1669101](https://doi.org/10.3389/fhpcp.2025.1669101)。样本外；13页 [Frontiers in High Performance Computing 3:1669101, published 2025-12-02, corrected 2026-01-08, publisher PDF](https://www.frontiersin.org/journals/high-performance-computing/articles/10.3389/fhpcp.2025.1669101/pdf) PDF，不混用其他版本图号及许可。源文件 12,200,698 字节，SHA-256 `36b81b47410e68087c9af040a5a3a18c7515c24cb4f3b1c55c496ebf784af0ad`。

许可：出版 PDF 物理 p1 明确 CC BY；[Frontiers版权声明](https://www.frontiersin.org/legal/copyright-statement)明确版本为 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F3图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F3以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="procsimprofile-f4"></a>
## ProcSimProfile F4：ProcSimProfile F4：不同分块大小的ROB load提交率

[原文物理 p8](https://www.frontiersin.org/journals/high-performance-computing/articles/10.3389/fhpcp.2025.1669101/pdf#page=8) · [读图与统计边界](../docs/experimental-simulator-profiling.md#procsimprofile-f4)

![DD-αAMG的b4/8/16/32负载指令提交率，模拟周期轴1e8](assets/frontiers-2025-procsim-F4.png)

署名：Carlos Falquez、Shiting Long、Nam Ho、Estela Suarez、Dirk Pleiter。*Processor simulation as a tool for performance engineering*。[DOI 10.3389/fhpcp.2025.1669101](https://doi.org/10.3389/fhpcp.2025.1669101)。样本外；13页 [Frontiers in High Performance Computing 3:1669101, published 2025-12-02, corrected 2026-01-08, publisher PDF](https://www.frontiersin.org/journals/high-performance-computing/articles/10.3389/fhpcp.2025.1669101/pdf) PDF，不混用其他版本图号及许可。源文件 12,200,698 字节，SHA-256 `36b81b47410e68087c9af040a5a3a18c7515c24cb4f3b1c55c496ebf784af0ad`。

许可：出版 PDF 物理 p1 明确 CC BY；[Frontiers版权声明](https://www.frontiersin.org/legal/copyright-statement)明确版本为 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="procsimprofile-f5"></a>
## ProcSimProfile F5：ProcSimProfile F5：内存控制器读请求率与ROB提交证据的差别

[原文物理 p8](https://www.frontiersin.org/journals/high-performance-computing/articles/10.3389/fhpcp.2025.1669101/pdf#page=8) · [读图与统计边界](../docs/experimental-simulator-profiling.md#procsimprofile-f5)

![DD-αAMG在b4/8/16/32下内存控制器request rate，x轴1e7](assets/frontiers-2025-procsim-F5.png)

署名：Carlos Falquez、Shiting Long、Nam Ho、Estela Suarez、Dirk Pleiter。*Processor simulation as a tool for performance engineering*。[DOI 10.3389/fhpcp.2025.1669101](https://doi.org/10.3389/fhpcp.2025.1669101)。样本外；13页 [Frontiers in High Performance Computing 3:1669101, published 2025-12-02, corrected 2026-01-08, publisher PDF](https://www.frontiersin.org/journals/high-performance-computing/articles/10.3389/fhpcp.2025.1669101/pdf) PDF，不混用其他版本图号及许可。源文件 12,200,698 字节，SHA-256 `36b81b47410e68087c9af040a5a3a18c7515c24cb4f3b1c55c496ebf784af0ad`。

许可：出版 PDF 物理 p1 明确 CC BY；[Frontiers版权声明](https://www.frontiersin.org/legal/copyright-statement)明确版本为 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="procsimprofile-f6"></a>
## ProcSimProfile F6：ProcSimProfile F6：ROB commit/squash与BFS源代码区域

[原文物理 p10](https://www.frontiersin.org/journals/high-performance-computing/articles/10.3389/fhpcp.2025.1669101/pdf#page=10) · [读图与统计边界](../docs/experimental-simulator-profiling.md#procsimprofile-f6)

![Ligra三面板提交率、squash率和代码块时间带](assets/frontiers-2025-procsim-F6.png)

署名：Carlos Falquez、Shiting Long、Nam Ho、Estela Suarez、Dirk Pleiter。*Processor simulation as a tool for performance engineering*。[DOI 10.3389/fhpcp.2025.1669101](https://doi.org/10.3389/fhpcp.2025.1669101)。样本外；13页 [Frontiers in High Performance Computing 3:1669101, published 2025-12-02, corrected 2026-01-08, publisher PDF](https://www.frontiersin.org/journals/high-performance-computing/articles/10.3389/fhpcp.2025.1669101/pdf) PDF，不混用其他版本图号及许可。源文件 12,200,698 字节，SHA-256 `36b81b47410e68087c9af040a5a3a18c7515c24cb4f3b1c55c496ebf784af0ad`。

许可：出版 PDF 物理 p1 明确 CC BY；[Frontiers版权声明](https://www.frontiersin.org/legal/copyright-statement)明确版本为 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
