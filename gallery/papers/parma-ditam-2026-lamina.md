# LAMINA: An MLIR-Based Translation Library for Heterogeneous Quantum-Classical Compilation

[返回图集](../README.md) · LAMINA

研究对象：量子/经典异构编译与资源调度接口、跨MLIR方言转换及GPU仿真后端（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.5/OASIcs.PARMA-DITAM.2026.5.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.5/OASIcs.PARMA-DITAM.2026.5.pdf#page=1) · [DOI](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2026.5)。13页，1,477,065 字节，SHA-256 `502617d3570135bc69c77b5c32635b7cbd96cafc60111d00b9ae835f8e5ab259`；PDF不随库发布。

[F2](#f2)。

出版社PDF物理p1明确CC BY 4.0；作者列表包含六位作者，版权标注原文为 Marco De Pascale、Mario Hernández Vera、Muhammad Nufail Farooqi、Martin Schulz、Laura Schulz，保留两者差异。F1架构图含多个外部机构/产品logo，未单独核验，仅[原文物理p5](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.5/OASIcs.PARMA-DITAM.2026.5.pdf#page=5)入口；F2为作者集成设计，未见单独第三方署名，普通文字厂商名称不等于背书。§4明确当前Quake2IREE独立原型，尚未完整集成MQSS，未给端到端性能实证图。

## F2

**非实验图 · 多后端编译与资源选择接口的增量架构图**

![QRM CI Scheduler、Pass Runner与Pass DB、FoMaC、QDMI、LAMINA QDMI Device到HPC Resource Scheduler及不同GPU厂商](../assets/parma-ditam-2026-lamina-F2-d352e6b0f3a1de61.png)

[原文物理 p9](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.5/OASIcs.PARMA-DITAM.2026.5.pdf#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-lamina)。

§3.2–3.4/F2：QRM & CI中的Pass Runner做quake方言到IREE/OpenXLA可接受表示的转换；FoMaC查询目标GPU可用容量及调度入口/预计访问时间；LAMINA QDMI设备收取转换后的IR和目标资源信息，设计中负责后端代码生成、提交HPC scheduler并返回结果。其余QDMI Device代表既有量子设备接口。图中双向箭头是接口关系，不是实物NoC、运行周期或实测时间。§4说明当前已实现的是独立Quake2IREE跨方言映射原型，与MQSS完整整合、语义对比等仍是后续目标；没有逐平台的实证图证明所有绿线路径已部署。

署名：Marco De Pascale、Mario Hernández Vera、Jorge Echavarria、Muhammad Nufail Farooqi、Martin Schulz、Laura Schulz. LAMINA: An MLIR-Based Translation Library for Heterogeneous Quantum-Classical Compilation. PARMA-DITAM 2026, OASIcs 141, article 5, exact 13-page publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2026.5. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.5/OASIcs.PARMA-DITAM.2026.5.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.5/OASIcs.PARMA-DITAM.2026.5.pdf#page=1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
