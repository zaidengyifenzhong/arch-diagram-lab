# Accelerating Large-Scale Graph Processing with FPGAs: Lesson Learned and Future Directions

[返回图集](../README.md) · FPGA-Graph

研究对象：GridGraph划分、单FPGA图处理与Hadoop集群抽象（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf#page=1) · [DOI](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.6)。12页，938,939 字节，SHA-256 `d4496310acdbe86f1f41d9e2e7e1c2bee609eb7b1a1412488e3e090cc785cf15`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3)。

出版PDF物理p1明确CC BY 4.0，©六位作者。F1为样例，F2/F3图注明确引用同作者[19]（Amin Sahebi, Marco Barbone, Marco Procaccini, Wayne Luk, Georgi Gaydadjiev, Roberto Giorgi. Distributed large-scale graph processing on FPGAs. Journal of Big Data 10, 95 (2023). DOI: https://doi.org/10.1186/s40537-023-00756-x. CC BY 4.0 rights and permissions: https://link.springer.com/article/10.1186/s40537-023-00756-x.）；此前出版文章也明确CC BY 4.0。本图库只裁切当前版本图号与物理页，不猜测原文章图号，不把两个版本当不同系统。§3–4单FPGA Alveo U250/Vitis 2022.2实机，分布式无Hadoop集群可用、为数学模型估计。

## F1

**非实验图 · 有向图的二维分块示例**

![六顶点有向样例图及P=2时四组有向边块](../assets/parma-ditam-2024-fpga-graph-F1-3a9e2b76ab62a2c7.png)

[原文物理 p4](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-fpga-graph)。

§2.1/F1：顶点分成两个范围，边同时按源和目的顶点范围分组，因此P²=4个边块；同一顶点ID可以在不同边块/边中重复出现，表示边的端点，不意味着四份独立物理顶点。右侧末块边更多，是分区失衡的样例；F6在真实LiveJournal的P=4展示16块边数差异。边图不包含物理存储地址或执行顺序的时间标度。

署名：Marco Procaccini、Amin Sahebi、Marco Barbone、Wayne Luk、Georgi Gaydadjiev、Roberto Giorgi. Accelerating Large-Scale Graph Processing with FPGAs: Lesson Learned and Future Directions. PARMA-DITAM 2024, OASIcs 116, article 6, exact 12-page publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.6. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf#page=1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 单卡FPGA的Host、存储层与计算单元**

![Host CPU/DDR、XRT/PCIe、FPGA全局存储、B/URAM与HLS kernels，左上双端口存储构造放大](../assets/parma-ditam-2024-fpga-graph-F2-1f2624536c2ff4c0.png)

[原文物理 p4](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-fpga-graph)。

§2.1/F2：主机文件系统的预处理边块进入Host DDR，再由XRT及PCIe交换到设备全局/片上存储，HLS kernels读取Src/Dst/Edge缓冲送Compute/Update Output，聚合写回。左上虚线放大片上存储的双端口组织（图示51块/1024宽，18 Kb单元18 bits×1024），未解释51与总宽度的完整算术，不能擅自推导具体bank数与带宽。Host DDR和FPGA off-chip device memory是不同边界。§3可链接多CU，但图中堆叠框不表示已测量具体单元数量或流水级时间。

署名：Marco Procaccini、Amin Sahebi、Marco Barbone、Wayne Luk、Georgi Gaydadjiev、Roberto Giorgi. Accelerating Large-Scale Graph Processing with FPGAs: Lesson Learned and Future Directions. PARMA-DITAM 2024, OASIcs 116, article 6, exact 12-page publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.6. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf#page=1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied. Earlier source cited by current caption [19]: Amin Sahebi, Marco Barbone, Marco Procaccini, Wayne Luk, Georgi Gaydadjiev, Roberto Giorgi. Distributed large-scale graph processing on FPGAs. Journal of Big Data 10, 95 (2023). DOI: https://doi.org/10.1186/s40537-023-00756-x. CC BY 4.0 rights and permissions: https://link.springer.com/article/10.1186/s40537-023-00756-x.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · Hadoop逻辑工作流与迭代图**

![Graph输入、Split Input、Map workers、Reduce workers及迭代反馈](../assets/parma-ditam-2024-fpga-graph-F3-c19dcf469b77d4cb.png)

[原文物理 p6](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-fpga-graph)。

§2.1/F3：预处理边块分组→Map执行图算法局部结果→Reduce聚合，可选，PageRank重复Map与Reduce直到收敛。设想每张FPGA映射为一个Hadoop实例（同一物理节点可有多个）；但§3明确在分布式模型中accelerator仅服务mapper，Reduce聚合，并且未访问实际Hadoop集群，性能用Eq.1预测。图上CPU/FPGA文字和交叉箭头不证明Reducer已在FPGA运行，也不表示具体物理网络拓扑或每条边有固定延迟。

署名：Marco Procaccini、Amin Sahebi、Marco Barbone、Wayne Luk、Georgi Gaydadjiev、Roberto Giorgi. Accelerating Large-Scale Graph Processing with FPGAs: Lesson Learned and Future Directions. PARMA-DITAM 2024, OASIcs 116, article 6, exact 12-page publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.6. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf#page=1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied. Earlier source cited by current caption [19]: Amin Sahebi, Marco Barbone, Marco Procaccini, Wayne Luk, Georgi Gaydadjiev, Roberto Giorgi. Distributed large-scale graph processing on FPGAs. Journal of Big Data 10, 95 (2023). DOI: https://doi.org/10.1186/s40537-023-00756-x. CC BY 4.0 rights and permissions: https://link.springer.com/article/10.1186/s40537-023-00756-x.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
