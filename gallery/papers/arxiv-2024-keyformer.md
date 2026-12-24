# Keyformer: KV Cache Reduction through Key Tokens Selection for Efficient Generative Inference

[返回图集](../README.md) · Keyformer · arXiv v2 · 样本外补充

研究对象：生成式推理中的 KV cache token 选择、逐步更新与注意力算子（样本外）。精确来源：arXiv:2403.09054v2, 6 April 2024, 19-page preprint; formal proceedings edition not asserted。

[固定 PDF](https://arxiv.org/pdf/2403.09054v2) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2403.09054v2) · [DOI](https://doi.org/10.48550/arXiv.2403.09054)。PDF 2,711,945 字节，SHA-256 `e9504910654bb33fbf077824871124d5b0cf9b95f47569dbae60d67d4464cac5`；PDF 不随库发布。

[图号导航：F2 注意力选择](#f2) · [F6 缓存更新](#f6) · [F10 开销分解](../../docs/experimental-components.md#keyformer-f10)（实验轨）

## F2

**非实验图 · 四种注意力选择方式的迭代状态矩阵**

![Keyformer F2：四面板三次 token 生成迭代，蓝色、绿色和白色方格及选择箭头。](../assets/arxiv-2024-keyformer-F2-bfc47cd17227e62d.png)

[原文物理 p2](https://arxiv.org/pdf/2403.09054v2#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#keyformer-attention-state)

四幅图统一按 t−1、t、t+1 三个连续生成迭代画 token 位置：蓝色代表关注、白色代表不关注、绿色标记 Keyformer 的关键 token 与相应注意力；不是热图。Full Attention 行宽随新 token 增长，Window Attention 保持最近窗口，Dilated Window Attention 用间隔选取，Keyformer 同时保留近期及较早的重要 token。图注 F2 用 w=2、k=2 标注两类 token，而 §3.4 和 F6 中 k 表示总缓存预算（关键 token 数 k−w）；不能将两处 k 直接等同。这是离散机制示例，颜色不表示具体注意力权重、实际内存地址或时间尺度。

署名：Muhammad Adnan, Akhil Arunkumar, Gaurav Jain, Prashant J. Nair, Ilya Soloveychik, Purushotham Kamath. Keyformer: KV Cache Reduction through Key Tokens Selection for Efficient Generative Inference. Version: arXiv:2403.09054v2, 6 April 2024, 19-page preprint; formal proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2403.09054. Source: https://arxiv.org/pdf/2403.09054v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from exact arXiv v2 PDF at 432 dpi; original labels and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[305, 65, 542, 185]` PDF点；432 dpi；1422×720；PNG SHA-256 `bfc47cd17227e62d118b22bf04eb269ff823166d723220a2d50f9ba5e98f6481`。

## F6

**非实验图 · 从两次解码快照展开单层评分与缓存更新数据流**

![Keyformer F6：两次 Decoding Step 的 key/recent window、被删 token、分数累积与右侧单个 decoder layer 的 KV 更新路径。](../assets/arxiv-2024-keyformer-F6-47997cae7f0f0037.png)

[原文物理 p6](https://arxiv.org/pdf/2403.09054v2#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#keyformer-attention-state)

左两个面板用相同下标追踪两次解码迭代，初始 n 个 cached token 选出 w 个近期 token 和 k−w 个关键 token；红叉标移除项目，右移窗口，新 token n+1 加入，分数从上一轮累计。右面板标号③放大单个 decoder layer 的逻辑：QKᵀ logits 分流到原注意力 softmax 与引入 Gumbel 噪声的评分分支，后者累积 fθ 并选择 token 更新 KV cache。不是第三次解码、也不是三个硬件流水级。§3.3.2–3.4 与 p7 Algorithm 1 确认 k 是总预算、每层/头累计评分；红叉代表移除而非实际物理擦除地址，删去的 key/value 若要重新使用需重算。图不能证明缓存节省、latency、算子并行或周期时序；实证另看 F10。

署名：Muhammad Adnan, Akhil Arunkumar, Gaurav Jain, Prashant J. Nair, Ilya Soloveychik, Purushotham Kamath. Keyformer: KV Cache Reduction through Key Tokens Selection for Efficient Generative Inference. Version: arXiv:2403.09054v2, 6 April 2024, 19-page preprint; formal proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2403.09054. Source: https://arxiv.org/pdf/2403.09054v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 6 cropped from exact arXiv v2 PDF at 432 dpi; original labels and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[54, 65, 542, 235]` PDF点；432 dpi；2928×1020；PNG SHA-256 `47997cae7f0f00376d495bf40537f1be7ed4c060db97162701f60b9b41af617a`。
