# VTC: DNN Compilation with Virtual Tensors for Data Movement Elimination

[返回图集](../README.md) · OSDI 2026目录条目 · arXiv v2作者PDF

研究对象：虚拟张量DNN编译器。精确PDF 17页、856,004字节，SHA-256 `b12230ae4598d0e12036c521982740705f215db7fcdde1f748b70705a539c526`。PDF实际编号F6/F7/F8（物理p8/p8/p9），与先前HTML F7/F8/F9编号不同；不混用。PDF不随库发布。

[固定PDF](https://arxiv.org/pdf/2604.09558v2) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2604.09558v2) · [图6](#f6) · [图7](#f7) · [图8](#f8)

## F6

**非实验图 · 计算图与虚拟张量机会图的表示转换**

![VTC F6：MatMul、Split、Reshape、ScatterND计算图及张量候选指向边。](../assets/osdi2026-vtc-F6-e02b2585e2c6d334.png)

[原文物理 p8](https://arxiv.org/pdf/2604.09558v2#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#vtc-candidate-points-to)

§5.1、Definition 6：左图计算节点是算子，橙色边是张量；右图节点改为张量，蓝色有向边u→v表示u有机会成为v的虚拟张量，且只消去一个数据移动算子。Split其他输出被图注明确省略。双向候选不代表已选策略、读写流量方向或硬件互连；K Cache是输入物理张量。

署名：Muyan Hu, Ahan Gupta, Jiachen Yuan, Vima Gupta, Taeksang Kim, Xin Xu, Janardhan Kulkarni, Ofer Dekel, Vikram Adve, Charith Mendis. VTC: DNN Compilation with Virtual Tensors for Data Movement Elimination. arXiv:2604.09558v2, 17-page author preprint PDF. DOI: https://doi.org/10.48550/arXiv.2604.09558. Source: https://arxiv.org/pdf/2604.09558v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 6 cropped from exact arXiv v2 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[318, 73, 561, 160]` PDF点；432 dpi；1458×522；PNG SHA-256 `e02b2585e2c6d3341082e8409485ece0c17f79fb6b4f7369b71c275545b726d4`。

## F7

**非实验图 · 候选边冲突与可共存的独立示例**

![VTC F7：Concat和Transpose计算图及编号1、2、3的冲突候选关系。](../assets/osdi2026-vtc-F7-0d3222bce97ccf50.png)

[原文物理 p8](https://arxiv.org/pdf/2604.09558v2#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#vtc-candidate-points-to)

§5.1：这是另一个由Concat、Transpose构成的计算图，并不是F6的下一步。按图注，候选1与3冲突、2与3冲突、1与2可共存；将c同时映射为a与d的虚拟表示会使部分索引对应多个物理位置，违反映射一一性。这里的选择条件不是调度时间冲突或执行先后关系。

署名：Muyan Hu, Ahan Gupta, Jiachen Yuan, Vima Gupta, Taeksang Kim, Xin Xu, Janardhan Kulkarni, Ofer Dekel, Vikram Adve, Charith Mendis. VTC: DNN Compilation with Virtual Tensors for Data Movement Elimination. arXiv:2604.09558v2, 17-page author preprint PDF. DOI: https://doi.org/10.48550/arXiv.2604.09558. Source: https://arxiv.org/pdf/2604.09558v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 7 cropped from exact arXiv v2 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[318, 218, 559, 296]` PDF点；432 dpi；1446×468；PNG SHA-256 `0d3222bce97ccf507cf6610f759efca95cbedb2d1eff2aaedd243d9e24582f19`。

## F8

**非实验图 · 同一候选图的三个合法虚拟张量策略**

![VTC F8：三个points-to策略，灰色物理张量与白色虚拟张量。](../assets/osdi2026-vtc-F8-59f2e8d39395e482.png)

[原文物理 p9](https://arxiv.org/pdf/2604.09558v2#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#vtc-candidate-points-to)

§5.1：回到F6。Strategy1令a/b/c/d都经指向链映射至物理K Cache；Strategy2的b与K Cache为物理张量，a/c指b、d指K Cache；Strategy3无选边且均为物理张量。K Cache作为输入在三种方案中保持物理。三排是兼容策略候选而非三次运行或算法按行执行；§5.2还需按profile估计收益，合法性不等于最优。

署名：Muyan Hu, Ahan Gupta, Jiachen Yuan, Vima Gupta, Taeksang Kim, Xin Xu, Janardhan Kulkarni, Ofer Dekel, Vikram Adve, Charith Mendis. VTC: DNN Compilation with Virtual Tensors for Data Movement Elimination. arXiv:2604.09558v2, 17-page author preprint PDF. DOI: https://doi.org/10.48550/arXiv.2604.09558. Source: https://arxiv.org/pdf/2604.09558v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 8 cropped from exact arXiv v2 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[58, 324, 293, 402]` PDF点；432 dpi；1410×468；PNG SHA-256 `59f2e8d39395e482b12b39bf68dce249cd921b84abfcede699fe3049ecbe8d47`。
