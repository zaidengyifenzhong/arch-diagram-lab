# 实验原图来源与署名 · A Tight Holistic Memory Latency Bound Through Coordinated Management of Memory Resources

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

出版PDF物理p1明确CC BY 4.0。F5–F8为cycle-accurate cache simulator + MCsim评估及形式化分析界；[F1–F4系统与机制图](../gallery/papers/ecrts-2023-grrof.md)同源。默认4核2.4GHz OoO、16 outstanding、每核32 KB私有L1、共享4 MB八bank LLC（set-partitioned）、单通道单rank DDR4-2400U且DRAM银行分区；一核SPEC、其余IsolBench latency干扰。非实机测量。 [许可声明：PDF物理第1页](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf#page=1)。

<a id="grrof-f5"></a>
## GRROF F5：GRROF F5：单请求观测最坏延迟与理论上界

[原文物理 p20](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf#page=20) · [读图与统计边界](../docs/experimental-memory-arbitration.md#grrof-f5)

![SPEC各工作负载四种仲裁器实心柱和T形标记，纵轴断轴WCL cycles](assets/ecrts-2023-grrof-F5.png)

署名：Shorouk Abdelhalim、Danesh Germchi、Mohamed Hossam、Rodolfo Pellizzoni、Mohamed Hassan。*A Tight Holistic Memory Latency Bound Through Coordinated Management of Memory Resources*。[DOI 10.4230/LIPIcs.ECRTS.2023.17](https://doi.org/10.4230/LIPIcs.ECRTS.2023.17)。样本外；25页 [ECRTS 2023, LIPIcs 262, article 17, exact 25-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf) PDF，不混用其他版本图号及许可。源文件 1,568,791 字节，SHA-256 `95935a4992cb87f077d699ff95d10b8b8bf8d843ccadfcbb6b5f13076ffcc6d9`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="grrof-f6"></a>
## GRROF F6：GRROF F6：任务总内存时间与分析WCML

[原文物理 p21](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf#page=21) · [读图与统计边界](../docs/experimental-memory-arbitration.md#grrof-f6)

![三种仲裁器的SPEC任务级观测内存延迟柱与分析WCML T形标记，对数纵轴](assets/ecrts-2023-grrof-F6.png)

署名：Shorouk Abdelhalim、Danesh Germchi、Mohamed Hossam、Rodolfo Pellizzoni、Mohamed Hassan。*A Tight Holistic Memory Latency Bound Through Coordinated Management of Memory Resources*。[DOI 10.4230/LIPIcs.ECRTS.2023.17](https://doi.org/10.4230/LIPIcs.ECRTS.2023.17)。样本外；25页 [ECRTS 2023, LIPIcs 262, article 17, exact 25-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf) PDF，不混用其他版本图号及许可。源文件 1,568,791 字节，SHA-256 `95935a4992cb87f077d699ff95d10b8b8bf8d843ccadfcbb6b5f13076ffcc6d9`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="grrof-f7"></a>
## GRROF F7：GRROF F7：随干扰核数与未完成请求数变化的延迟界

[原文物理 p22](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf#page=22) · [读图与统计边界](../docs/experimental-memory-arbitration.md#grrof-f7)

![mcf两面板，1/4/8/16/32核及Npend 1/4/8/16扫描，实柱与T形界](assets/ecrts-2023-grrof-F7.png)

署名：Shorouk Abdelhalim、Danesh Germchi、Mohamed Hossam、Rodolfo Pellizzoni、Mohamed Hassan。*A Tight Holistic Memory Latency Bound Through Coordinated Management of Memory Resources*。[DOI 10.4230/LIPIcs.ECRTS.2023.17](https://doi.org/10.4230/LIPIcs.ECRTS.2023.17)。样本外；25页 [ECRTS 2023, LIPIcs 262, article 17, exact 25-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf) PDF，不混用其他版本图号及许可。源文件 1,568,791 字节，SHA-256 `95935a4992cb87f077d699ff95d10b8b8bf8d843ccadfcbb6b5f13076ffcc6d9`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="grrof-f8"></a>
## GRROF F8：GRROF F8：平均内存带宽归一化与个别反例

[原文物理 p22](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf#page=22) · [读图与统计边界](../docs/experimental-memory-arbitration.md#grrof-f8)

![四核SPEC每负载两种仲裁器归一化任务内存带宽柱图与Average，y轴从0.5起](assets/ecrts-2023-grrof-F8.png)

署名：Shorouk Abdelhalim、Danesh Germchi、Mohamed Hossam、Rodolfo Pellizzoni、Mohamed Hassan。*A Tight Holistic Memory Latency Bound Through Coordinated Management of Memory Resources*。[DOI 10.4230/LIPIcs.ECRTS.2023.17](https://doi.org/10.4230/LIPIcs.ECRTS.2023.17)。样本外；25页 [ECRTS 2023, LIPIcs 262, article 17, exact 25-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf) PDF，不混用其他版本图号及许可。源文件 1,568,791 字节，SHA-256 `95935a4992cb87f077d699ff95d10b8b8bf8d843ccadfcbb6b5f13076ffcc6d9`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
