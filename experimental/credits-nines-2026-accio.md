# 实验原图来源与署名 · Accio: Rethinking OS-Architecture Co-Design for Next-Gen I/O

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

正式出版PDF物理p1明确CC BY 4.0。F1为FreeBSD两台实机动机实验；F5/F6/F8含FPGA缩放后估计值，F7是人为放慢对端的CPU使用率实测。F2/F3/F4另在非实验轨；本文没有依赖仿真器做benchmark。 [许可声明：PDF物理第1页](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf#page=1)。

<a id="accio-f1"></a>
## Accio F1：Accio F1：RTT分布断轴与多进程复用代价

[原文物理 p6](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf#page=6) · [读图与统计边界](../docs/experimental-network-interconnect.md#accio-f1)

![六条RTT CDF曲线，横轴8–14与48–54微秒断开，DPDK单进程、1/8/32倍复用与TCP/UDP sockets](assets/nines-2026-accio-F1.png)

署名：Amirmohammad Nazari、Rajit Manohar、Robert Soulé。*Accio: Rethinking OS-Architecture Co-Design for Next-Gen I/O*。[DOI 10.4230/OASIcs.NINeS.2026.21](https://doi.org/10.4230/OASIcs.NINeS.2026.21)。样本外；24页 [NINeS 2026, OASIcs 139, article 21, pp. 21:1–21:24, publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf) PDF，不混用其他版本图号及许可。源文件 1,114,539 字节，SHA-256 `2859e57d249fe3991e8e66209b73aca2052eadf70d99be39a809f3141c3f9f9b`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F1图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F1以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="accio-f5"></a>
## Accio F5：Accio F5：FPGA频率缩放估计与真实服务器对照

[原文物理 p16](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf#page=16) · [读图与统计边界](../docs/experimental-network-interconnect.md#accio-f5)

![三条平均包处理时间曲线，64至1024字节，真实服务器与FPGA 40x和200x缩放](assets/nines-2026-accio-F5.png)

署名：Amirmohammad Nazari、Rajit Manohar、Robert Soulé。*Accio: Rethinking OS-Architecture Co-Design for Next-Gen I/O*。[DOI 10.4230/OASIcs.NINeS.2026.21](https://doi.org/10.4230/OASIcs.NINeS.2026.21)。样本外；24页 [NINeS 2026, OASIcs 139, article 21, pp. 21:1–21:24, publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf) PDF，不混用其他版本图号及许可。源文件 1,114,539 字节，SHA-256 `2859e57d249fe3991e8e66209b73aca2052eadf70d99be39a809f3141c3f9f9b`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="accio-f6"></a>
## Accio F6：Accio F6：处理时间断轴与四方案延迟尺度

[原文物理 p17](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf#page=17) · [读图与统计边界](../docs/experimental-network-interconnect.md#accio-f6)

![五条包大小对平均处理时间线，纵轴0–3.5与25–35µs断开，Accio 40x/200x与DPDK、Linux sockets、RDMA](assets/nines-2026-accio-F6.png)

署名：Amirmohammad Nazari、Rajit Manohar、Robert Soulé。*Accio: Rethinking OS-Architecture Co-Design for Next-Gen I/O*。[DOI 10.4230/OASIcs.NINeS.2026.21](https://doi.org/10.4230/OASIcs.NINeS.2026.21)。样本外；24页 [NINeS 2026, OASIcs 139, article 21, pp. 21:1–21:24, publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf) PDF，不混用其他版本图号及许可。源文件 1,114,539 字节，SHA-256 `2859e57d249fe3991e8e66209b73aca2052eadf70d99be39a809f3141c3f9f9b`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="accio-f7"></a>
## Accio F7：Accio F7：人为减速与单核CPU占用

[原文物理 p18](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf#page=18) · [读图与统计边界](../docs/experimental-network-interconnect.md#accio-f7)

![四方案单核CPU使用率，横轴测试服务器减速率0至40](assets/nines-2026-accio-F7.png)

署名：Amirmohammad Nazari、Rajit Manohar、Robert Soulé。*Accio: Rethinking OS-Architecture Co-Design for Next-Gen I/O*。[DOI 10.4230/OASIcs.NINeS.2026.21](https://doi.org/10.4230/OASIcs.NINeS.2026.21)。样本外；24页 [NINeS 2026, OASIcs 139, article 21, pp. 21:1–21:24, publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf) PDF，不混用其他版本图号及许可。源文件 1,114,539 字节，SHA-256 `2859e57d249fe3991e8e66209b73aca2052eadf70d99be39a809f3141c3f9f9b`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="accio-f8"></a>
## Accio F8：Accio F8：多连接CDF与核数边界

[原文物理 p19](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf#page=19) · [读图与统计边界](../docs/experimental-network-interconnect.md#accio-f8)

![三种方案、T=1/4/64并发进程的九条客户端处理时延CDF](assets/nines-2026-accio-F8.png)

署名：Amirmohammad Nazari、Rajit Manohar、Robert Soulé。*Accio: Rethinking OS-Architecture Co-Design for Next-Gen I/O*。[DOI 10.4230/OASIcs.NINeS.2026.21](https://doi.org/10.4230/OASIcs.NINeS.2026.21)。样本外；24页 [NINeS 2026, OASIcs 139, article 21, pp. 21:1–21:24, publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf) PDF，不混用其他版本图号及许可。源文件 1,114,539 字节，SHA-256 `2859e57d249fe3991e8e66209b73aca2052eadf70d99be39a809f3141c3f9f9b`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
