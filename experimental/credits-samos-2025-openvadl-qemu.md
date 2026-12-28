# 实验原图来源与署名 · Generation of a QEMU based instruction set simulator from a processor description in OpenVADL

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

作者预印本PDF物理p1明确CC BY 4.0；F6–F8 为宿主机运行性能，非目标周期误差。[F1–F5生成与翻译过程](../gallery/papers/samos-2025-openvadl-qemu.md)同源。 [许可声明：PDF物理第1页](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=1)。

<a id="openvadl-qemu-f6"></a>
## OpenVADL-QEMU F6：OpenVADL F6：x86-64宿主的模拟器速度及优化消融

[原文物理 p13](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=13) · [读图与统计边界](../docs/experimental-simulator-profiling.md#openvadl-qemu-f6)

![各Embench程序与mean的三类柱图，相对上游QEMU的速度倍率，跳转槽与参数优化消融](assets/samos-2025-openvadl-qemu-F6.png)

署名：Johannes Zottele、Matthias Raschhofer、Benedikt Huber、Andreas Krall。*Generation of a QEMU based instruction set simulator from a processor description in OpenVADL*。该作者长稿首页正式短版 DOI 仍为占位符，未核验具体 DOI；采用精确长稿 URL 和哈希，不指认为正式版本。样本外；16页 [2025 long author preprint (SAMOS XXV associated; exact 16-page TU Wien PDF, not the short version of record)](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf) PDF，不混用其他版本图号及许可。源文件 574,340 字节，SHA-256 `0c21046504d5d5b756b7d438c33dd34a2353baac4eb129a395df0cea7ad8a2ec`。

许可：作者长预印本 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="openvadl-qemu-f7"></a>
## OpenVADL-QEMU F7：OpenVADL F7：AArch64宿主的同一组优化对照

[原文物理 p13](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=13) · [读图与统计边界](../docs/experimental-simulator-profiling.md#openvadl-qemu-f7)

![同一Embench顺序与全优化、skip args、skip jump-slot柱图，AArch64宿主相对上游速度比](assets/samos-2025-openvadl-qemu-F7.png)

署名：Johannes Zottele、Matthias Raschhofer、Benedikt Huber、Andreas Krall。*Generation of a QEMU based instruction set simulator from a processor description in OpenVADL*。该作者长稿首页正式短版 DOI 仍为占位符，未核验具体 DOI；采用精确长稿 URL 和哈希，不指认为正式版本。样本外；16页 [2025 long author preprint (SAMOS XXV associated; exact 16-page TU Wien PDF, not the short version of record)](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf) PDF，不混用其他版本图号及许可。源文件 574,340 字节，SHA-256 `0c21046504d5d5b756b7d438c33dd34a2353baac4eb129a395df0cea7ad8a2ec`。

许可：作者长预印本 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="openvadl-qemu-f8"></a>
## OpenVADL-QEMU F8：OpenVADL F8：解码器微基准拆分字段抽取与判定过程

[原文物理 p14](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=14) · [读图与统计边界](../docs/experimental-simulator-profiling.md#openvadl-qemu-f8)

![base/simplified/no-extraction三模式中OpenVADL与QEMU Reduced相对upstream的速度](assets/samos-2025-openvadl-qemu-F8.png)

署名：Johannes Zottele、Matthias Raschhofer、Benedikt Huber、Andreas Krall。*Generation of a QEMU based instruction set simulator from a processor description in OpenVADL*。该作者长稿首页正式短版 DOI 仍为占位符，未核验具体 DOI；采用精确长稿 URL 和哈希，不指认为正式版本。样本外；16页 [2025 long author preprint (SAMOS XXV associated; exact 16-page TU Wien PDF, not the short version of record)](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf) PDF，不混用其他版本图号及许可。源文件 574,340 字节，SHA-256 `0c21046504d5d5b756b7d438c33dd34a2353baac4eb129a395df0cea7ad8a2ec`。

许可：作者长预印本 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
