# 实验原图来源与署名 · Re-architecting End-host Networking with CXL: Coherence, Memory, and Offloading

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

固定100篇样本，和非实验图库完全相同的 PDF 哈希；物理 p1 印有 CC BY-NC-SA 4.0，原图仅限非商业使用；改编须相同许可共享。F1/F2/F5/F6/F8/F9 为非实验架构与机制图；F3/F4/F7/F10–F15 为实验结果，全部已整理。 [许可声明：PDF物理第1页](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf#page=1)。

<a id="cxl-nic-f3"></a>
## CXL-NIC F3：PCIe贡献与单往返延迟的测量边界

[原文物理 p4](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf#page=4) · [读图与统计边界](../docs/experimental-time.md#cxl-nic-f3)

![左右叠柱：包长扫描与固定64B包吞吐扫描，绝对微秒](assets/micro-2025-cxlnic-F3.png)

署名：Houxiang Ji、Yifan Yuan、Yang Zhou、Ipoom Jeong、Ren Wang、Saksham Agarwal、Nam Sung Kim。*Re-architecting End-host Networking with CXL: Coherence, Memory, and Offloading*。[DOI 10.1145/3725843.3756102](https://doi.org/10.1145/3725843.3756102)。固定100篇样本；15页 [MICRO 2025, pp. 1809–1823, exact author-hosted ACM conference-formatted PDF (15 pages); not claimed byte-identical to publisher download](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf) PDF，不混用其他版本图号及许可。源文件 946,525 字节，SHA-256 `9ec84fa467417d39daa8ebbec7ae15d359886b83b6064e0b8328b5b1926f8995`。

许可：作者托管会议排版稿 PDF 物理 p1 明确 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)；F3图内、图注及相应正文未见单独第三方署名或许可例外。仅限非商业使用；改编作品须以相同许可共享（CC BY-NC-SA 4.0），保留作者、来源与修改说明；无作者背书含义。

修改：完整F3以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。图像仍按 CC BY-NC-SA 4.0 使用。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="cxl-nic-f4"></a>
## CXL-NIC F4：数据搬运与同步操作的微基准

[原文物理 p5](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf#page=5) · [读图与统计边界](../docs/experimental-time.md#cxl-nic-f4)

![左5种读写路径随包长变化的折线，右3种同步的PCIe/CXL成对柱](assets/micro-2025-cxlnic-F4.png)

署名：Houxiang Ji、Yifan Yuan、Yang Zhou、Ipoom Jeong、Ren Wang、Saksham Agarwal、Nam Sung Kim。*Re-architecting End-host Networking with CXL: Coherence, Memory, and Offloading*。[DOI 10.1145/3725843.3756102](https://doi.org/10.1145/3725843.3756102)。固定100篇样本；15页 [MICRO 2025, pp. 1809–1823, exact author-hosted ACM conference-formatted PDF (15 pages); not claimed byte-identical to publisher download](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf) PDF，不混用其他版本图号及许可。源文件 946,525 字节，SHA-256 `9ec84fa467417d39daa8ebbec7ae15d359886b83b6064e0b8328b5b1926f8995`。

许可：作者托管会议排版稿 PDF 物理 p1 明确 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。仅限非商业使用；改编作品须以相同许可共享（CC BY-NC-SA 4.0），保留作者、来源与修改说明；无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。图像仍按 CC BY-NC-SA 4.0 使用。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="cxl-nic-f7"></a>
## CXL-NIC F7：设备内存访问延迟与越轴数值

[原文物理 p7](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf#page=7) · [读图与统计边界](../docs/experimental-time.md#cxl-nic-f7)

![MMIO读写与CXL.mem读写按包长分组，8µs以上显示精确标注](assets/micro-2025-cxlnic-F7.png)

署名：Houxiang Ji、Yifan Yuan、Yang Zhou、Ipoom Jeong、Ren Wang、Saksham Agarwal、Nam Sung Kim。*Re-architecting End-host Networking with CXL: Coherence, Memory, and Offloading*。[DOI 10.1145/3725843.3756102](https://doi.org/10.1145/3725843.3756102)。固定100篇样本；15页 [MICRO 2025, pp. 1809–1823, exact author-hosted ACM conference-formatted PDF (15 pages); not claimed byte-identical to publisher download](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf) PDF，不混用其他版本图号及许可。源文件 946,525 字节，SHA-256 `9ec84fa467417d39daa8ebbec7ae15d359886b83b6064e0b8328b5b1926f8995`。

许可：作者托管会议排版稿 PDF 物理 p1 明确 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。仅限非商业使用；改编作品须以相同许可共享（CC BY-NC-SA 4.0），保留作者、来源与修改说明；无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。图像仍按 CC BY-NC-SA 4.0 使用。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="cxl-nic-f10"></a>
## CXL-NIC F10：请求组合与相对BF-3的median/p99

[原文物理 p10](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf#page=10) · [读图与统计边界](../docs/experimental-network-interconnect.md#cxl-nic-f10)

![两组8组合×64B/1500B柱，图底嵌入组合编号与请求映射表](assets/micro-2025-cxlnic-F10.png)

署名：Houxiang Ji、Yifan Yuan、Yang Zhou、Ipoom Jeong、Ren Wang、Saksham Agarwal、Nam Sung Kim。*Re-architecting End-host Networking with CXL: Coherence, Memory, and Offloading*。[DOI 10.1145/3725843.3756102](https://doi.org/10.1145/3725843.3756102)。固定100篇样本；15页 [MICRO 2025, pp. 1809–1823, exact author-hosted ACM conference-formatted PDF (15 pages); not claimed byte-identical to publisher download](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf) PDF，不混用其他版本图号及许可。源文件 946,525 字节，SHA-256 `9ec84fa467417d39daa8ebbec7ae15d359886b83b6064e0b8328b5b1926f8995`。

许可：作者托管会议排版稿 PDF 物理 p1 明确 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)；F10图内、图注及相应正文未见单独第三方署名或许可例外。仅限非商业使用；改编作品须以相同许可共享（CC BY-NC-SA 4.0），保留作者、来源与修改说明；无作者背书含义。

修改：完整F10以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。图像仍按 CC BY-NC-SA 4.0 使用。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="cxl-nic-f11"></a>
## CXL-NIC F11：吞吐与理论上限归一化

[原文物理 p11](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf#page=11) · [读图与统计边界](../docs/experimental-network-interconnect.md#cxl-nic-f11)

![Rx三种、Tx三种请求类型独立分组，纵轴理论吞吐比例](assets/micro-2025-cxlnic-F11.png)

署名：Houxiang Ji、Yifan Yuan、Yang Zhou、Ipoom Jeong、Ren Wang、Saksham Agarwal、Nam Sung Kim。*Re-architecting End-host Networking with CXL: Coherence, Memory, and Offloading*。[DOI 10.1145/3725843.3756102](https://doi.org/10.1145/3725843.3756102)。固定100篇样本；15页 [MICRO 2025, pp. 1809–1823, exact author-hosted ACM conference-formatted PDF (15 pages); not claimed byte-identical to publisher download](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf) PDF，不混用其他版本图号及许可。源文件 946,525 字节，SHA-256 `9ec84fa467417d39daa8ebbec7ae15d359886b83b6064e0b8328b5b1926f8995`。

许可：作者托管会议排版稿 PDF 物理 p1 明确 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。仅限非商业使用；改编作品须以相同许可共享（CC BY-NC-SA 4.0），保留作者、来源与修改说明；无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。图像仍按 CC BY-NC-SA 4.0 使用。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="cxl-nic-f12"></a>
## CXL-NIC F12：批大小扫描与各数据路径实测上限

[原文物理 p11](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf#page=11) · [读图与统计边界](../docs/experimental-network-interconnect.md#cxl-nic-f12)

![1500B包，batch 1/2/4/8/16/32，Rx/Tx相对最大吞吐](assets/micro-2025-cxlnic-F12.png)

署名：Houxiang Ji、Yifan Yuan、Yang Zhou、Ipoom Jeong、Ren Wang、Saksham Agarwal、Nam Sung Kim。*Re-architecting End-host Networking with CXL: Coherence, Memory, and Offloading*。[DOI 10.1145/3725843.3756102](https://doi.org/10.1145/3725843.3756102)。固定100篇样本；15页 [MICRO 2025, pp. 1809–1823, exact author-hosted ACM conference-formatted PDF (15 pages); not claimed byte-identical to publisher download](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf) PDF，不混用其他版本图号及许可。源文件 946,525 字节，SHA-256 `9ec84fa467417d39daa8ebbec7ae15d359886b83b6064e0b8328b5b1926f8995`。

许可：作者托管会议排版稿 PDF 物理 p1 明确 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)；F12图内、图注及相应正文未见单独第三方署名或许可例外。仅限非商业使用；改编作品须以相同许可共享（CC BY-NC-SA 4.0），保留作者、来源与修改说明；无作者背书含义。

修改：完整F12以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。图像仍按 CC BY-NC-SA 4.0 使用。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="cxl-nic-f13"></a>
## CXL-NIC F13：四种packet buffer布局与分位数

[原文物理 p11](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf#page=11) · [读图与统计边界](../docs/experimental-network-interconnect.md#cxl-nic-f13)

![L1–L4在Median/p99中分别按64B/1500B归一化，纵轴从0.8开始](assets/micro-2025-cxlnic-F13.png)

署名：Houxiang Ji、Yifan Yuan、Yang Zhou、Ipoom Jeong、Ren Wang、Saksham Agarwal、Nam Sung Kim。*Re-architecting End-host Networking with CXL: Coherence, Memory, and Offloading*。[DOI 10.1145/3725843.3756102](https://doi.org/10.1145/3725843.3756102)。固定100篇样本；15页 [MICRO 2025, pp. 1809–1823, exact author-hosted ACM conference-formatted PDF (15 pages); not claimed byte-identical to publisher download](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf) PDF，不混用其他版本图号及许可。源文件 946,525 字节，SHA-256 `9ec84fa467417d39daa8ebbec7ae15d359886b83b6064e0b8328b5b1926f8995`。

许可：作者托管会议排版稿 PDF 物理 p1 明确 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)；F13图内、图注及相应正文未见单独第三方署名或许可例外。仅限非商业使用；改编作品须以相同许可共享（CC BY-NC-SA 4.0），保留作者、来源与修改说明；无作者背书含义。

修改：完整F13以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。图像仍按 CC BY-NC-SA 4.0 使用。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="cxl-nic-f14"></a>
## CXL-NIC F14：联合优化布局与CC-NIC对照

[原文物理 p12](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf#page=12) · [读图与统计边界](../docs/experimental-network-interconnect.md#cxl-nic-f14)

![64B至1500B包长两方案绝对延迟微秒柱](assets/micro-2025-cxlnic-F14.png)

署名：Houxiang Ji、Yifan Yuan、Yang Zhou、Ipoom Jeong、Ren Wang、Saksham Agarwal、Nam Sung Kim。*Re-architecting End-host Networking with CXL: Coherence, Memory, and Offloading*。[DOI 10.1145/3725843.3756102](https://doi.org/10.1145/3725843.3756102)。固定100篇样本；15页 [MICRO 2025, pp. 1809–1823, exact author-hosted ACM conference-formatted PDF (15 pages); not claimed byte-identical to publisher download](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf) PDF，不混用其他版本图号及许可。源文件 946,525 字节，SHA-256 `9ec84fa467417d39daa8ebbec7ae15d359886b83b6064e0b8328b5b1926f8995`。

许可：作者托管会议排版稿 PDF 物理 p1 明确 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)；F14图内、图注及相应正文未见单独第三方署名或许可例外。仅限非商业使用；改编作品须以相同许可共享（CC BY-NC-SA 4.0），保留作者、来源与修改说明；无作者背书含义。

修改：完整F14以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。图像仍按 CC BY-NC-SA 4.0 使用。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="cxl-nic-f15"></a>
## CXL-NIC F15：KVS读写混合与median/p99对照

[原文物理 p12](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf#page=12) · [读图与统计边界](../docs/experimental-network-interconnect.md#cxl-nic-f15)

![两对重复Read-only/Write-intensive分组，CXL-NIC与SNIC绝对微秒柱](assets/micro-2025-cxlnic-F15.png)

署名：Houxiang Ji、Yifan Yuan、Yang Zhou、Ipoom Jeong、Ren Wang、Saksham Agarwal、Nam Sung Kim。*Re-architecting End-host Networking with CXL: Coherence, Memory, and Offloading*。[DOI 10.1145/3725843.3756102](https://doi.org/10.1145/3725843.3756102)。固定100篇样本；15页 [MICRO 2025, pp. 1809–1823, exact author-hosted ACM conference-formatted PDF (15 pages); not claimed byte-identical to publisher download](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf) PDF，不混用其他版本图号及许可。源文件 946,525 字节，SHA-256 `9ec84fa467417d39daa8ebbec7ae15d359886b83b6064e0b8328b5b1926f8995`。

许可：作者托管会议排版稿 PDF 物理 p1 明确 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)；F15图内、图注及相应正文未见单独第三方署名或许可例外。仅限非商业使用；改编作品须以相同许可共享（CC BY-NC-SA 4.0），保留作者、来源与修改说明；无作者背书含义。

修改：完整F15以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。图像仍按 CC BY-NC-SA 4.0 使用。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
