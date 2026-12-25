# VTC: DNN Compilation with Virtual Tensors for Data Movement Elimination

[返回图集](../README.md) · OSDI 2026目录条目 · arXiv v2作者PDF

研究对象：虚拟张量DNN编译器。精确PDF 17页、856,004字节，SHA-256 `b12230ae4598d0e12036c521982740705f215db7fcdde1f748b70705a539c526`。PDF实际编号F6/F7/F8（物理p8/p8/p9），与先前HTML F7/F8/F9编号不同；不混用。新增F11/F12（物理p13）应用案例；F9/F10进入独立实验轨。PDF不随库发布。

[固定PDF](https://arxiv.org/pdf/2604.09558v2) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2604.09558v2) · [图6](#f6) · [图7](#f7) · [图8](#f8) · [图11](#f11) · [图12](#f12)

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

## F11

**非实验图 · YOLOv11块的虚拟张量与物理输出关系**

![VTC F11：C3K2计算图中Split/Concat和a,b,c,e虚拟张量，输出Y。](../assets/osdi2026-vtc-F11-9d7506bb4a0b26b7.png)

[原文物理 p13](https://arxiv.org/pdf/2604.09558v2#page=13) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#vtc-realized-kernels)

§7.6：左图保留YOLOv11 C3K2原计算依赖及张量shape，a、b、c、e被选择为Y的虚拟张量；Split/Concat这两个数据移动算子可消除，而Conv/Swish等计算仍存在。图中指向Y的橙色边表达计算图里的张量依赖，不是物理复制次数或互连流量。批16时连续块足够大是作者的性能解释，非图本身量测。

署名：Muyan Hu, Ahan Gupta, Jiachen Yuan, Vima Gupta, Taeksang Kim, Xin Xu, Janardhan Kulkarni, Ofer Dekel, Vikram Adve, Charith Mendis. VTC: DNN Compilation with Virtual Tensors for Data Movement Elimination. arXiv:2604.09558v2, 17-page author preprint PDF. DOI: https://doi.org/10.48550/arXiv.2604.09558. Source: https://arxiv.org/pdf/2604.09558v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 11 cropped from exact arXiv v2 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[416, 70, 530, 234]` PDF点；432 dpi；684×984；PNG SHA-256 `9d7506bb4a0b26b7701f93fc3d9e506bbb120cd5f728697f364e549a580a452b`。

## F12

**非实验图 · EfficientViT算子图、生成kernel与最终虚拟映射**

![VTC F12：EfficientViT attention的五个kernel虚线框及右侧points-to图。](../assets/osdi2026-vtc-F12-9b3de253b2e89613.png)

[原文物理 p13](https://arxiv.org/pdf/2604.09558v2#page=13) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#vtc-realized-kernels)

§7.6：左侧虚线框是VTC生成的5个计算kernel k1–k5，不是并行的5个硬件核心；未被框包住的数据移动算子被虚拟表示消除。右侧是points-to图，只有a、e、f、j物理存储，其余张量通过映射引用；例如k2/k3直接读k1输出a，k4读取k3物理输出f并写入k5物理输入j。右侧省略号不提供具体映射函数，不能推断地址、字节数或kernel并发。作者说部分优化基线的算子融合也能获得，对读F9/F10实际延迟并非必然同幅度改善。

署名：Muyan Hu, Ahan Gupta, Jiachen Yuan, Vima Gupta, Taeksang Kim, Xin Xu, Janardhan Kulkarni, Ofer Dekel, Vikram Adve, Charith Mendis. VTC: DNN Compilation with Virtual Tensors for Data Movement Elimination. arXiv:2604.09558v2, 17-page author preprint PDF. DOI: https://doi.org/10.48550/arXiv.2604.09558. Source: https://arxiv.org/pdf/2604.09558v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 12 cropped from exact arXiv v2 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[317, 307, 558, 517]` PDF点；432 dpi；1446×1260；PNG SHA-256 `9b3de253b2e896137edc640801ffa0fd8dd211e54485d57226654df3b2273c72`。
