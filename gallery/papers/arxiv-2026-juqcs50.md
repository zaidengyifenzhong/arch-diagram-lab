# Universal Quantum Computer Simulation of 50 Qubits on Europe’s First Exascale Supercomputer Harnessing Its Heterogeneous CPU-GPU Architecture

[返回图集](../README.md) · JUQCS-50

研究对象：基于CPU/GPU异构超算的全状态向量量子电路仿真（样本外）。

[精确PDF](https://arxiv.org/pdf/2511.03359v3) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2511.03359v3) · [DOI](https://doi.org/10.48550/arXiv.2511.03359)。18页，815,449 字节，SHA-256 `1f722d712cf93820a52af6eff781607867a1eba65a690f6fc1bb63d0387677a2`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F7](#f7) · [F8](#f8)。

精确 [arXiv:2511.03359v3 摘要页](https://arxiv.org/abs/2511.03359v3) 明确 CC BY 4.0，PDF未见冲突声明。F1是实际宿主JUPITER Booster节点结构，F2/F7/F8是量子门序列及工作负载电路示意，不是目标量子处理器微架构；F3–F6为运行时间、带宽及强弱扩展实验。§4明确软件内部实现未公开；论文和图的许可不等于模拟器软件开源。未运行仿真。样本外精确预印本。

## F1

**非实验图 · 四GH200宿主节点与异构内存互连**

![四个GH200超级芯片的CPU核、LPDDR5、GPU、HBM3、节点内互连与网络接口](../assets/arxiv-2026-juqcs50-F1-f53a08b5befcd9f2.png)

[原文物理 p3](https://arxiv.org/pdf/2511.03359v3#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-juqcs50)。

§2/§4：F1是运行JUQCS-50的JUPITER Booster物理节点，不是被模拟的量子处理器。每节点四个GH200，蓝色CPU/LPDDR5与绿色GPU/HBM3配对，紫色为网口。正文给每片96 GiB HBM3和120 GiB LPDDR5；由于状态向量规模必须为2的幂，每片可用128 GiB作为状态向量（两种内存各64 GiB），另有缓冲。标注带宽为连接规格，不是F5实测MPI有效带宽；计算、内存容量和通信分别限制软件扩展。

署名：Hans De Raedt、Jiri Kraus、Andreas Herten、Vrinda Mehta、Mathis Bode、Markus Hrywniak、Kristel Michielsen、Thomas Lippert. Universal Quantum Computer Simulation of 50 Qubits on Europe’s First Exascale Supercomputer Harnessing Its Heterogeneous CPU-GPU Architecture. arXiv:2511.03359v3 (2026-05-20), exact 18-page preprint. DOI: https://doi.org/10.48550/arXiv.2511.03359. Source: https://arxiv.org/pdf/2511.03359v3. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; arXiv version-specific abstract license https://arxiv.org/abs/2511.03359v3. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 量子仿真基准的门序列与测量边界**

![32量子比特的Hadamard门序列及右侧测量符号](../assets/arxiv-2026-juqcs50-F2-8b786589f09ab093.png)

[原文物理 p9](https://arxiv.org/pdf/2511.03359v3#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-juqcs50)。

§6.1/F2：横线表示逻辑量子比特，H为Hadamard门，输入为全零态，右端表示仿真中同时求三种Pauli自旋分量的测量；横向只给操作顺序，并非宿主时间刻度。每个H门都改变状态向量，按比特索引及分片边界可能需要跨超级芯片交换数据。此门序列用于测试byte encoding在特定电路的无精度损失情形，不保证任意电路FP64精度；F3/F4另报告每门宿主时间。

署名：Hans De Raedt、Jiri Kraus、Andreas Herten、Vrinda Mehta、Mathis Bode、Markus Hrywniak、Kristel Michielsen、Thomas Lippert. Universal Quantum Computer Simulation of 50 Qubits on Europe’s First Exascale Supercomputer Harnessing Its Heterogeneous CPU-GPU Architecture. arXiv:2511.03359v3 (2026-05-20), exact 18-page preprint. DOI: https://doi.org/10.48550/arXiv.2511.03359. Source: https://arxiv.org/pdf/2511.03359v3. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; arXiv version-specific abstract license https://arxiv.org/abs/2511.03359v3. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F7

**非实验图 · 量子加法电路的寄存器级抽象**

![R1/R2到R3的FT、两个CR、逆FT与测量](../assets/arxiv-2026-juqcs50-F7-c215e72d588d9058.png)

[原文物理 p13](https://arxiv.org/pdf/2511.03359v3#page=13) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-juqcs50)。

§7/F7：R1、R2、R3为量子寄存器，每个包含M个量子比特的抽象；FT、CR、逆FT依次累积信息到R3的相位并还原整数表示。斜杠表示多线寄存器抽象，不是物理互连，CR的控制关系也是逻辑门关系。正文引用Draper算法；图注未见单独转载署名，本文未声称发明量子傅里叶变换。图注写modulo M，与正文M比特/0至2^M−1的范围有文字不一致，保留原文而不代替作者修正。

署名：Hans De Raedt、Jiri Kraus、Andreas Herten、Vrinda Mehta、Mathis Bode、Markus Hrywniak、Kristel Michielsen、Thomas Lippert. Universal Quantum Computer Simulation of 50 Qubits on Europe’s First Exascale Supercomputer Harnessing Its Heterogeneous CPU-GPU Architecture. arXiv:2511.03359v3 (2026-05-20), exact 18-page preprint. DOI: https://doi.org/10.48550/arXiv.2511.03359. Source: https://arxiv.org/pdf/2511.03359v3. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; arXiv version-specific abstract license https://arxiv.org/abs/2511.03359v3. Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F8

**非实验图 · 加法算法的具体门级实例**

![四根逻辑量子比特线、输入X门、FT/CR/逆FT虚线区域](../assets/arxiv-2026-juqcs50-F8-2b31e1325c0b229f.png)

[原文物理 p14](https://arxiv.org/pdf/2511.03359v3#page=14) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-juqcs50)。

§7/F8：四根线表示两个2比特整数的实例；虚线框把FT、CR和逆FT具体展开为H及受控相移等门，前面的两个X用于编码输入1和2，非加法电路自身。正文后以25比特整数、50量子比特实例量测宿主运行时间；此门级图不是该规模完整电路，也不能直接由横向门数推断MPI开销。

署名：Hans De Raedt、Jiri Kraus、Andreas Herten、Vrinda Mehta、Mathis Bode、Markus Hrywniak、Kristel Michielsen、Thomas Lippert. Universal Quantum Computer Simulation of 50 Qubits on Europe’s First Exascale Supercomputer Harnessing Its Heterogeneous CPU-GPU Architecture. arXiv:2511.03359v3 (2026-05-20), exact 18-page preprint. DOI: https://doi.org/10.48550/arXiv.2511.03359. Source: https://arxiv.org/pdf/2511.03359v3. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; arXiv version-specific abstract license https://arxiv.org/abs/2511.03359v3. Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
