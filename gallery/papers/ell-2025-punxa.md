# Punxa: A Python-Based RISC-V System Simulator for Education

[返回图集](../README.md) · Punxa

研究对象：教学用RISC-V单周期和多周期处理器系统模型、可观察系统状态与软硬件接口（样本外）。

[精确PDF](https://ddd.uab.cat/pub/artpub/2025/313505/Electronics_Letters_-_2025_-_Castells_Rufas_-_Punxa_A_Python_Based_RISC_V_System_Simulator_for_Education.pdf) · [版本及 CC BY 4.0 声明](https://ddd.uab.cat/pub/artpub/2025/313505/Electronics_Letters_-_2025_-_Castells_Rufas_-_Punxa_A_Python_Based_RISC_V_System_Simulator_for_Education.pdf#page=1) · [DOI](https://doi.org/10.1049/ell2.70300)。8页，615,565 字节，SHA-256 `f308b6a8475d1ef88688ecbf3059408942371da933e4c9e6c9ce12e190d0a802`；PDF不随库发布。

[F1](#f1) · [F2](#f2)。

出版社PDF物理p1明确 Creative Commons Attribution License，许可超链接为 https://creativecommons.org/licenses/by/4.0/ ，©2025 The Authors。大学机构库提供同一8页出版版，F1/F2图注无单独第三方署名；页边下载记录和总图注不纳入裁框。F3是源代码与执行得到的地址布局混合图，仅[原文物理p6](https://ddd.uab.cat/pub/artpub/2025/313505/Electronics_Letters_-_2025_-_Castells_Rufas_-_Punxa_A_Python_Based_RISC_V_System_Simulator_for_Education.pdf#page=6)入口；F4为模拟器采集的Perfetto trace，实验轨另分析。本文定位为教育与可观察性，不声称与任意真实RISC-V微架构时延一致。

## F1

**非实验图 · 单周期RISC-V算法级功能模型与系统总线**

![RISC-V Algorithmic Model、整数及浮点寄存器、CSR/TLB、符号追踪与栈、行为总线、PLIC/UART/CLINT/SparseMemory](../assets/ell-2025-punxa-F1-b223aec43465f590.png)

[原文物理 p3](https://ddd.uab.cat/pub/artpub/2025/313505/Electronics_Letters_-_2025_-_Castells_Rufas_-_Punxa_A_Python_Based_RISC_V_System_Simulator_for_Education.pdf#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-punxa)。

§2–3/F1：处理器用Python算法式协程描述，相邻yield之间定义为同一模拟周期；寄存器和CSR属于模型状态，symbols/traces/stack等用于符号、跟踪和调试的辅助数据不能等同物理存储。总线及PLIC、UART、CLINT采用行为建模，SparseMemory在宿主仅按需分配区域以覆盖大目标地址空间。系统调用可由代理内核截获，以免完整启动Linux；页表遍历在软件实现为零目标时间，不能借此宣称真实TLB miss没有代价。

署名：David Castells-Rufas、David Novo、Xavier Martorell. Punxa: A Python-Based RISC-V System Simulator for Education. Electronics Letters 61:e70300 (2025), exact 8-page publisher PDF mirrored by Universitat Autònoma de Barcelona repository. DOI: https://doi.org/10.1049/ell2.70300. Source: https://ddd.uab.cat/pub/artpub/2025/313505/Electronics_Letters_-_2025_-_Castells_Rufas_-_Punxa_A_Python_Based_RISC_V_System_Simulator_for_Education.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://ddd.uab.cat/pub/artpub/2025/313505/Electronics_Letters_-_2025_-_Castells_Rufas_-_Punxa_A_Python_Based_RISC_V_System_Simulator_for_Education.pdf#page=1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 多周期Von Neumann结构化数据通路与硬连线控制**

![RISC-V Structural Model、控制单元算法模型、数据通路结构模型及A/B/R/PC/IR/MAR、行为总线和外部存储](../assets/ell-2025-punxa-F2-b1fb9b001acd81bf.png)

[原文物理 p3](https://ddd.uab.cat/pub/artpub/2025/313505/Electronics_Letters_-_2025_-_Castells_Rufas_-_Punxa_A_Python_Based_RISC_V_System_Simulator_for_Education.pdf#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-punxa)。

§3/F2：保留PLIC、UART、CLINT、行为总线和存储器，处理器细化为结构数据通路DP与算法描述的控制单元CU；A/B/R、PC、IR、MAR和ALU等明确标出。图注特意注明寄存器文件及CSR在外部存储内，这是该教学多周期Von Neumann模型选择，非所有RISC-V核心通用设计。指令跨多个周期完成，但图未给每条指令的周期路径和守卫条件，需进一步查看时序信号或轨迹；不能数模块框推导IPC。

署名：David Castells-Rufas、David Novo、Xavier Martorell. Punxa: A Python-Based RISC-V System Simulator for Education. Electronics Letters 61:e70300 (2025), exact 8-page publisher PDF mirrored by Universitat Autònoma de Barcelona repository. DOI: https://doi.org/10.1049/ell2.70300. Source: https://ddd.uab.cat/pub/artpub/2025/313505/Electronics_Letters_-_2025_-_Castells_Rufas_-_Punxa_A_Python_Based_RISC_V_System_Simulator_for_Education.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://ddd.uab.cat/pub/artpub/2025/313505/Electronics_Letters_-_2025_-_Castells_Rufas_-_Punxa_A_Python_Based_RISC_V_System_Simulator_for_Education.pdf#page=1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
