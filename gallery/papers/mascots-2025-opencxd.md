# OpenCXD: An Open Real-Device-Guided Hybrid Evaluation Framework for CXL-SSDs

[返回图集](../README.md) · OpenCXD · MASCOTS 2025 / arXiv v1 · 样本外补充

研究对象：模拟器与仿真平台。精确来源 arXiv:2508.11477v1，2025-08-15，8 页作者预印本，MASCOTS 2025 DOI 与题名匹配，不声明出版社文件字节相同。样本外补充。

[固定 PDF](https://arxiv.org/pdf/2508.11477v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2508.11477v1) · [DOI](https://doi.org/10.1109/mascots67699.2025.11283378)。PDF 2,626,232 字节，SHA-256 `92fdf972c9c18f7dd472338649b4b7dd00b0cc8528b4fa4e28a80dde138d3442`。PDF 不随库发布。

[图号导航：F1 目标硬件](#f1) · [F7 在环实现](#f7) · [F6 实测 NAND I/O CDF](../../docs/experimental-sensitivity.md#opencxd-f6) · [F11 NAND 读取时延直方图](../../docs/experimental-sensitivity.md#opencxd-f11)（独立实验轨）

## F1

**非实验图 · 目标 CXL-SSD 硬件与地址空间示意图**

![OpenCXD F1：虚拟地址映射至主机 DRAM 或 CXL 内存区域，展开 SSD 控制器、DRAM 与 NAND。](../assets/mascots-2025-opencxd-F1-7c64a8a604f11270.png)

[原文物理 p2](https://arxiv.org/pdf/2508.11477v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#opencxd-target-vs-hybrid)

F1 是目标 CXL-SSD 硬件抽象：应用虚拟地址映射到主机 DRAM 或 CXL 内存区域；CXL driver 经 CXL.mem 语义访问设备 HIL，紫色箭头标出控制器与 DRAM 间 64 B cacheline，以及经 FTL/FIL 到 NAND 的 16 KB page 粒度。正文 §II-A 指出这些是典型粒度、非所有 CXL-SSD 固定参数；图中地址关联线不代表实际物理连线，也不代表时延或保证每次写立即刷到 NAND。F1 是目标体系结构，不是 OpenCXD 实际实验装置。

署名：Hyunsun Chung, Junhyeok Park, Taewan Noh, Seonghoon Ahn, Kihwan Kim, Ming Zhao, Youngjae Kim. OpenCXD: An Open Real-Device-Guided Hybrid Evaluation Framework for CXL-SSDs. MASCOTS 2025; arXiv author preprint. DOI: https://doi.org/10.1109/mascots67699.2025.11283378. Version: arXiv:2508.11477v1, 15 August 2025, 8-page author preprint; publisher binary equivalence not asserted. Source: https://arxiv.org/pdf/2508.11477v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from the exact versioned arXiv PDF at 432 dpi; all labels, arrows and boundaries retained; caption excluded; no redrawing or recoloring. No endorsement implied.

裁框：`[329, 49, 540, 152]` PDF点；432 dpi；1266×618；PNG SHA-256 `7c64a8a604f11270c54f60e286a7e177ae8016b1ab68d6d5e31e68d54634db29`。

## F7

**非实验图 · 实物 SSD 接入宿主模拟器的联合评估流程图**

![OpenCXD F7：x86 模拟器执行 trace，LLC miss 经封装的 NVMe 命令触发实物 SSD 固件，再返回设备时延。](../assets/mascots-2025-opencxd-F7-506556b845b48fec.png)

[原文物理 p5](https://arxiv.org/pdf/2508.11477v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#opencxd-target-vs-hybrid)

F7 是评估框架的实现而非 F1 的目标连线。§IV-A/B：x86 模拟器重放 trace，① LLC miss 判断地址是否落在 CXL-SSD 映射区，② 用定制 NVMe 命令封装操作码与地址并经 PCIe 送至实物 OpenSSD，③ 设备固件执行时暂停 x86 模拟周期推进，④ CQE 返回测得的设备操作时延，⑤ 模拟器加入 CXL.mem 接口开销并恢复计时。正文说明 NVMe 数据负载搬运禁用；紫色箭头承载命令或时延反馈，不等于真实 CXL.mem 数据传输，也不能把宿主等待时间当目标延迟。编号是操作顺序，不是周期标尺。

署名：Hyunsun Chung, Junhyeok Park, Taewan Noh, Seonghoon Ahn, Kihwan Kim, Ming Zhao, Youngjae Kim. OpenCXD: An Open Real-Device-Guided Hybrid Evaluation Framework for CXL-SSDs. MASCOTS 2025; arXiv author preprint. DOI: https://doi.org/10.1109/mascots67699.2025.11283378. Version: arXiv:2508.11477v1, 15 August 2025, 8-page author preprint; publisher binary equivalence not asserted. Source: https://arxiv.org/pdf/2508.11477v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 7 cropped from the exact versioned arXiv PDF at 432 dpi; all labels, arrows and boundaries retained; caption excluded; no redrawing or recoloring. No endorsement implied.

裁框：`[90, 48, 254, 237]` PDF点；432 dpi；984×1134；PNG SHA-256 `506556b845b48fec6c33a7711b785232602e3d0ee6d33681adbeeb09fad61746`。
