# 实验原图来源与署名 · Re-architecting End-host Networking with CXL: Coherence, Memory, and Offloading

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

固定100篇样本，和非实验图库完全相同的 PDF 哈希；物理 p1 印有 CC BY-NC-SA 4.0，原图仅限非商业使用；改编须相同许可共享。F1/F2/F5/F6/F8/F9 为非实验架构与机制图；F3/F4/F7/F10–F15 为实验结果，分批整理。 [许可声明：PDF物理第1页](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf#page=1)。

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
