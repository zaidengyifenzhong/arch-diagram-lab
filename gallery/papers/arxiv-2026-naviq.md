# Naviq: An Open-Source System-on-Chip Simulator for Rapid Prototyping, Verification, and Design Space Exploration

[返回图集](../README.md) · Naviq

研究对象：面向 Versal FPGA SoC 的混合 C++／RTL 周期级 NoC、内存及加速器全系统模拟（样本外）。

[精确PDF](https://arxiv.org/pdf/2611.02023v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2611.02023v1) · [DOI](https://doi.org/10.48550/arXiv.2611.02023)。9页，1,388,956 字节，SHA-256 `6cc12f10982a0b476b757b55f3d678661c7fdb416df1f02c21a2c99b31c37671`；PDF不随库发布。

[F2](#f2) · [F3](#f3) · [F4](#f4) · [实验轨](../../experimental/credits-arxiv-2026-naviq.md)。

精确 v1 的 F2/F3/F4 归非实验图； F4 为实验配置逻辑图而非数据结果。F1/F5–F10 归实验轨，包含动机、验证、配置扫描及诊断输出，不作为架构图。PDF 首页列五位作者、CC BY 4.0 及 ASPDAC 2027 会议参考信息；原图来自2026-11-01预印本。

## F2

**非实验图 · 仿真器模型和目标节点接口总览图**

![用户JSON/Vivado配置、测试控制器、C++ NoC模型及gem5内存、C++或Verilator节点](../assets/arxiv-2026-naviq-F2-7941799e4bac3680.png)

[原文物理 p3](https://arxiv.org/pdf/2611.02023v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#naviq-model-vs-target)。

§4.1：左为 connection JSON 与 Vivado 生成的拓扑/路由输入，中间 Test Controller 与 C++ NoC Model（NPS、NMU、NSU、I/F），右接 gem5 DRAM/HBM、C++硬件模型或 SystemVerilog Verilator。NPS 等表示目标网络资源的抽象；Test Controller、图形生成和流量监控是仿真工具功能，不是 Versal 物理模块。模型接口可选 AXI4-MM 或 AXI4-S，§4.1.2 端点最多每周期收/发一个 flit；图不能据此推断真实布局、频率或所有链路容量。

署名：Scott Smith、Lukas Zscherpel、Alyssa Huang、Marissa Lanz、Deming Chen. Naviq: An Open-Source System-on-Chip Simulator for Rapid Prototyping, Verification, and Design Space Exploration. arXiv:2611.02023v1 (2026-11-01；PDF 标注 ASPDAC 2027 与 DOI 10.1145/3840404.3848214，未声称已开会或与最终版本相同). DOI: https://doi.org/10.48550/arXiv.2611.02023. Source: https://arxiv.org/pdf/2611.02023v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2611.02023v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · RTL 自动分析与生成包装流程图**

![RTL输入经Verilator编译、设计AST解析、层级信息和C++ shim生成，Gem5 build flow产生模拟器可执行文件](../assets/arxiv-2026-naviq-F3-66f04f0b072db5a8.png)

[原文物理 p4](https://arxiv.org/pdf/2611.02023v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#naviq-model-vs-target)。

§4.3.1：Verilator 输出 C++ 模型及 AST，解析 AST 获得 NMU/NSU 层次，生成访问这些接口的 C++ shim；模板库、AXI 模块/其他 wrappers、Verilated Model 经 gem5 build flow 组成可执行文件。此图的箭头是源码到构建产物，不是每个模拟周期的 AXI 数据传输；图不提供构建耗时、自动支持所有 RTL 的证据。

署名：Scott Smith、Lukas Zscherpel、Alyssa Huang、Marissa Lanz、Deming Chen. Naviq: An Open-Source System-on-Chip Simulator for Rapid Prototyping, Verification, and Design Space Exploration. arXiv:2611.02023v1 (2026-11-01；PDF 标注 ASPDAC 2027 与 DOI 10.1145/3840404.3848214，未声称已开会或与最终版本相同). DOI: https://doi.org/10.48550/arXiv.2611.02023. Source: https://arxiv.org/pdf/2611.02023v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2611.02023v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 目标SoC逻辑资源与多实验配置图**

![HBM MC/NMUs、Top/Middle/Bottom SLR及Vertical NMUs、黄色调试设置的M1–M3/S和同步逻辑局部放大](../assets/arxiv-2026-naviq-F4-4e5dbe05ed2679a5.png)

[原文物理 p5](https://arxiv.org/pdf/2611.02023v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#naviq-model-vs-target)。

图示同一 Versal 类模拟目标内的逻辑设置及各 case study 的位置，§5.2 用 HBM-local、top/middle/bottom 与 vertical NMU 的放置比较吞吐。§5.5 黄色区域与右侧放大显示控制单元、三个 master、下游 slave、同步逻辑；控制路径 C 为清晰而省略，不能从省略得出不连接。位置与链路指的是逻辑配置而非芯片测量照片或一次运行的事件序列；数值结果回到 F6/F8/F9。

署名：Scott Smith、Lukas Zscherpel、Alyssa Huang、Marissa Lanz、Deming Chen. Naviq: An Open-Source System-on-Chip Simulator for Rapid Prototyping, Verification, and Design Space Exploration. arXiv:2611.02023v1 (2026-11-01；PDF 标注 ASPDAC 2027 与 DOI 10.1145/3840404.3848214，未声称已开会或与最终版本相同). DOI: https://doi.org/10.48550/arXiv.2611.02023. Source: https://arxiv.org/pdf/2611.02023v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2611.02023v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
