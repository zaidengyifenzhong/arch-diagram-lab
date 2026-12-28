# Generation of a QEMU based instruction set simulator from a processor description in OpenVADL

[返回图集](../README.md) · OpenVADL-QEMU

研究对象：从处理器描述生成QEMU功能性ISS及其中间表示、翻译流程（样本外）。

[精确PDF](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf) · [版本及 CC BY 4.0 声明](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=1) · [作者项目发表列表](https://www.complang.tuwien.ac.at/vadl/pubs)。16页，574,340 字节，SHA-256 `0c21046504d5d5b756b7d438c33dd34a2353baac4eb129a395df0cea7ad8a2ec`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4) · [F5](#f5)。

作者长预印本PDF物理p1明确CC BY 4.0，并声明并非审稿后的正式稿；正式短版DOI在该PDF仍是占位符，故不填写未经核验DOI，也不将长稿图号等同正式短版。F1–F5是生成工具、指令语义表示和翻译流程；F6–F8是宿主机上的性能评估。注意F1中QEMU Simulator与Cycle-Approximate Simulator是两条不同的产物路径，本文重点是前者，并非周期级目标硬件模型。

## F1

**非实验图 · 共享处理器描述与多类生成产物总览**

![VADL Specification经Frontend到VIAM，分支生成汇编链接器、编译器、QEMU、Architecture Synthesis及硬件和近似周期模拟器](../assets/samos-2025-openvadl-qemu-F1-011e9770d63ac179.png)

[原文物理 p4](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-openvadl-qemu)。

§3/F1：前端把统一VADL规格转为VIAM。黄色是工具链生成的产物，不是硬件模块；Architecture Synthesis映射指令行为到微架构构件，生成hardware及cycle-approximate simulator、面向microarchitecture的编译器信息；QEMU Simulator直接由VIAM生成独立功能ISS路径。本文聚焦QEMU frontend，不能因为同一IR连接近似周期模拟器就宣称本工作QEMU模型具有周期准确性。

署名：Johannes Zottele、Matthias Raschhofer、Benedikt Huber、Andreas Krall. Generation of a QEMU based instruction set simulator from a processor description in OpenVADL. 2025 long author preprint (SAMOS XXV associated; exact 16-page TU Wien PDF, not the short version of record). Source: https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; author preprint PDF first page https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 指令语义的控制流与数据依赖双语义图**

![RISC-V MULH的两个字段、两次寄存器读取、128位乘法、高64位切片及目标寄存器写；红色start→instr end，黑色依赖](../assets/samos-2025-openvadl-qemu-F2-dcca176f420cdcc9.png)

[原文物理 p4](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-openvadl-qemu)。

§3.1/F2：VIAM把控制流CFG与依赖图合为多重图；红色是显式CFG边，黑色为表达式及副作用依赖。MULH的两个源寄存器产生128位有符号乘积并取高64位后写目标寄存器；写是结束节点的依赖而非单独控制步骤，VADL语义定义同条指令的所有读在写之前。红边最简不等于操作无需发生，也不标出CPU乘法器时钟延迟。

署名：Johannes Zottele、Matthias Raschhofer、Benedikt Huber、Andreas Krall. Generation of a QEMU based instruction set simulator from a processor description in OpenVADL. 2025 long author preprint (SAMOS XXV associated; exact 16-page TU Wien PDF, not the short version of record). Source: https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; author preprint PDF first page https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 动态翻译的客体指令、中间表示与宿主指令**

![RISC-V ld→TCG add与q_ld→x86_64 leaq与movq三列示例](../assets/samos-2025-openvadl-qemu-F3-545b747d1b8b2383.png)

[原文物理 p5](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-openvadl-qemu)。

§4/F3：客体RISC-V指令由guest frontend翻为QEMU通用TCG IR，再经host backend编译为宿主x86_64 native指令。TB翻译后可缓存和直接执行，命中时可复用；例子说明语义映射，不是实际x86物理微操作、客体周期计数或所有访存路径模型。作者举的是简化指令序列。

署名：Johannes Zottele、Matthias Raschhofer、Benedikt Huber、Andreas Krall. Generation of a QEMU based instruction set simulator from a processor description in OpenVADL. 2025 long author preprint (SAMOS XXV associated; exact 16-page TU Wien PDF, not the short version of record). Source: https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; author preprint PDF first page https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · QEMU生成器的解码与lowering双路径**

![VIAM经Decoder Generation得到VDT，经TCG Transformation得到Lowered VIAM，两路供C-Code Generation；Guest Program在QEMU System执行](../assets/samos-2025-openvadl-qemu-F4-001762dd56bd2a3f.png)

[原文物理 p6](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-openvadl-qemu)。

§5–5.1/F4：由处理器描述产生VIAM，生成解码树VDT和降低后行为图，两路供生成C代码，生成的guest frontend成为QEMU System一部分。下方客体程序是在已生成的QEMU上执行的另一阶段，不是生成器IR输入。正文区分generation time（OpenVADL产出前端）、translation time（QEMU产TCG）、runtime（宿主执行原生代码）。目前machine模型生成RAM并省略外围设备，不能视为完整任意平台的SoC模型。

署名：Johannes Zottele、Matthias Raschhofer、Benedikt Huber、Andreas Krall. Generation of a QEMU based instruction set simulator from a processor description in OpenVADL. 2025 long author preprint (SAMOS XXV associated; exact 16-page TU Wien PDF, not the short version of record). Source: https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; author preprint PDF first page https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · LOWERED VIAM操作顺序与TCG变量依赖**

![RISC-V ADDI的字段与regfile/constant/tmp变量依赖，红色start→tcg_add→tcg_mov→instr end](../assets/samos-2025-openvadl-qemu-F5-17cd4afedf3b2cd2.png)

[原文物理 p9](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-openvadl-qemu)。

§5.1/F5：这里客体是ADDI，而F2是MULH，不能按节点数量直接比较前后优化。lowering后计划中的依赖节点转换成TCG操作的控制节点（一个前驱和一个后继），TCG变量以依赖节点表示。中间值tmp以SSA形式生成，红箭头是TCG操作顺序，不是硬件周期或真实host机器码条数。后端可能消去额外move，需用宿主实测验证速度。

署名：Johannes Zottele、Matthias Raschhofer、Benedikt Huber、Andreas Krall. Generation of a QEMU based instruction set simulator from a processor description in OpenVADL. 2025 long author preprint (SAMOS XXV associated; exact 16-page TU Wien PDF, not the short version of record). Source: https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; author preprint PDF first page https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf#page=1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
