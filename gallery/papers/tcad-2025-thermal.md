# 2D-ThermAl: Physics-Informed Framework for Thermal Analysis of Circuits using Generative AI

[返回图集](../README.md) · 2D-ThermAl · arXiv v2 / TCAD DOI · 样本外补充

研究对象：EDA工具与电路设计表示。精确来源：arXiv:2512.01163v2（2026-05-02，12 页作者稿）；arXiv 元数据列出 IEEE TCAD DOI，通用 LaTeX 页眉不作正式卷期证明。

[固定 PDF](https://arxiv.org/pdf/2512.01163v2) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2512.01163v2) · [DOI](https://doi.org/10.1109/TCAD.2025.3642715)。PDF 7,852,629 字节，SHA-256 `1b3f0ccb4e0943e1a1f2f22af37b3fd6774cc22aca596f1122903e04245a1557`；PDF 不随库发布。

[图号导航：F2 数据生成](#f2) · [F4 模型与训练约束](#f4) · [F5 热场演化](../../docs/experimental-validation.md#thermal-f5) · [F6 扩展范围验证](../../docs/experimental-validation.md#thermal-f6)（独立实验轨）

## F2

**非实验图 · EDA 功耗输入到有限元热场标签的数据生成流程**

![2D-ThermAl F2：电路 netlist 和活动表输入 EDA，再由 FEA 生成初始与后续热场。](../assets/tcad-2025-thermal-F2-762781101271bc7a.png)

[原文物理 p3](https://arxiv.org/pdf/2512.01163v2#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#thermal-data-model)

左绿框从 circuit netlist 和 activity table 进入 EDA，产生功耗分布；右橙框把热参数、3D 几何与电气数据交给有限元分析，输出温度场序列。小热图用来说明各阶段的数据对象，未提供定量色条、比较组或误差，不能从颜色重建实验数据。§III 说明使用 Cadence 与 COMSOL，生成 256×256 的二维温度图，映射到文中 1mm×1mm die；物理建模使用三维几何并不表示 ThermAl 推理输出是三维温度张量。材料、边界条件来自实验测得或文献值，不代表图中的温度本身经过真实芯片传感器测量。

署名：Soumyadeep Chandra, Sayeed Shafayet Chowdhury, Kaushik Roy. 2D-ThermAl: Physics-Informed Framework for Thermal Analysis of Circuits using Generative AI. Version: arXiv:2512.01163v2, 2 May 2026, 12-page author manuscript; arXiv metadata links DOI 10.1109/TCAD.2025.3642715; generic LaTeX journal header not treated as publication metadata; publisher binary equivalence not asserted. DOI: https://doi.org/10.1109/TCAD.2025.3642715. Source: https://arxiv.org/pdf/2512.01163v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from the exact arXiv v2 PDF at 432 dpi; original embedded illustrative thermal maps, labels, boundaries and arrows retained; numbered caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[310, 57, 565, 234]` PDF点；432 dpi；1530×1062；PNG SHA-256 `762781101271bc7a67490fa6635dfa17c0944045c3948c1c1046e78e3b1f2fb9`。

## F4

**非实验图 · 热场生成模型的输入、网络、训练约束与时间步递推**

![2D-ThermAl F4：条件图像编码、特征拼接、位置编码、解码、物理损失和多步预测。](../assets/tcad-2025-thermal-F4-1c8fcdefcadea7e9.png)

[原文物理 p6](https://arxiv.org/pdf/2512.01163v2#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#thermal-data-model)

上方绿框画图像对 E/E′ 与 query I 的特征编码、拼接、位置编码及解码输出 I′；GT 和 RMSE、自动微分及物理正则化位于训练约束侧。图内参考图像对边标 Training only*，§IV-A 也称其在训练中提供上下文，但同节又定义模型输入含该图像对；不擅自推断推理阶段其具体缓存或省略实现。下方展开神经网络的编码/解码和 skip/residual 连接；右侧 X_t1→ThermAl→X_t2…表示温度场逐步预测，重复模块不是多个物理硬件实例、箭头间距也非真实或宿主运行时间。小温度图是输入输出表示示例，无独立定量评估标尺。

署名：Soumyadeep Chandra, Sayeed Shafayet Chowdhury, Kaushik Roy. 2D-ThermAl: Physics-Informed Framework for Thermal Analysis of Circuits using Generative AI. Version: arXiv:2512.01163v2, 2 May 2026, 12-page author manuscript; arXiv metadata links DOI 10.1109/TCAD.2025.3642715; generic LaTeX journal header not treated as publication metadata; publisher binary equivalence not asserted. DOI: https://doi.org/10.1109/TCAD.2025.3642715. Source: https://arxiv.org/pdf/2512.01163v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from the exact arXiv v2 PDF at 432 dpi; original embedded illustrative thermal maps, labels, boundaries and arrows retained; numbered caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[48, 58, 565, 353]` PDF点；432 dpi；3102×1770；PNG SHA-256 `1c8fcdefcadea7e91ffe09863af0df035a445f864b5fac104de1eaeffb5b70ca`。
