# Load Balancing with Evolving Workloads in Large-Scale Language Model Serving

[返回图集](../README.md) · Evolving Workloads · arXiv v3 · 样本外补充

研究对象：同步解码组的请求接纳、路由与 KV 负载演化（样本外）。精确来源：arXiv:2601.17855v3, 17 Oct 2026, 54-page preprint; formal proceedings edition not asserted。

[固定 PDF](https://arxiv.org/pdf/2601.17855v3) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2601.17855v3) · [DOI](https://doi.org/10.48550/arXiv.2601.17855)。PDF 3,010,650 字节，SHA-256 `027e3aec19008cd25030e8ac7809eb3230e25e8a0d37aab84b75cc572135e85c`；PDF 不随库发布。

[图号导航：F2 同步组与屏障](#f2) · [F3 迭代前后状态](#f3) · [F4 负载轨迹](../../docs/experimental-time.md#evolving-workloads-f4) · [F5 规模比较](../../docs/experimental-cost.md#evolving-workloads-f5)（后两项为独立实验轨）。

## F2

**非实验图 · 同步解码组总览及屏障等待示意**

![Evolving Workloads F2：Prefill、Router、三个 decode worker 和同一 decode step 内按 KV token 负载绘制的屏障等待。](../assets/arxiv-2026-evolving-workloads-F2-7b07b04fddc03783.png)

[原文物理 p6](https://arxiv.org/pdf/2601.17855v3#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#evolving-workloads-state)

上半部以 Prefill 建好 KV cache 后交给 Router，按请求分到 A/B/C 三个 decode worker；下半部同一 decode step 中每个 worker 都有两个请求，但图示请求负载总和为 2,000、4,500、3,000 KV token。灰色斜纹为等待最大负载 worker 的示意。图例明确 Width ∝ KV load，数值是示意的 token 计数，不是测量的毫秒、缓存字节或带宽。§2.1–2.2 讨论共享模型组件造成同步的一组 worker，每个 worker 可是一或多个设备，不是三块物理 GPU 的拓扑；模型假定请求接纳后固定在该 worker 直到完成。

署名：Zixi Chen, Tianci Bu, Chendong Song, Xin Lu, Yinyu Ye, Zijie Zhou. Load Balancing with Evolving Workloads in Large-Scale Language Model Serving. Version: arXiv:2601.17855v3, 17 Oct 2026, 54-page preprint; formal proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2601.17855. Source: https://arxiv.org/pdf/2601.17855v3. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from the exact arXiv v3 PDF at 432 dpi; original labels, boundaries, arrows, illustrative numbers and legend retained; numbered caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[87, 70, 517, 369]` PDF点；432 dpi；2580×1794；PNG SHA-256 `7b07b04fddc03783812585dbf2d52d19403ecee6f11ba1e22342bb6dca2363c9`。

## F3

**非实验图 · 一次解码迭代前后的请求缓存状态变化**

![Evolving Workloads F3：k 接纳后与 k+1 接纳前四个 worker 的请求段、Load 和 Count 两列。](../assets/arxiv-2026-evolving-workloads-F3-5dfb20360689aa95.png)

[原文物理 p7](https://arxiv.org/pdf/2601.17855v3#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#evolving-workloads-state)

左为迭代 k 接纳后，右为 k+1 接纳前，R2/R4 完成并释放，其他请求负载各加 1；A/B/C/D 的 Load 从 (7,7,9,8) 变为 (5,6,12,11)，Count 从 (2,2,3,3) 到 (1,1,3,3)。图中既没有新接纳也没有迁移；段宽表示请求工作量。左右相同颜色与 ID 可追踪存活状态。按正文的 I(k)=G×max Lg−ΣLg，左状态的示意聚合差额为 5，右状态为 14，但右侧还未接纳新请求，不能当作下一轮接纳后的 I(k+1)；这不是实验轨迹或时间尺度。

署名：Zixi Chen, Tianci Bu, Chendong Song, Xin Lu, Yinyu Ye, Zijie Zhou. Load Balancing with Evolving Workloads in Large-Scale Language Model Serving. Version: arXiv:2601.17855v3, 17 Oct 2026, 54-page preprint; formal proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2601.17855. Source: https://arxiv.org/pdf/2601.17855v3. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 3 cropped from the exact arXiv v3 PDF at 432 dpi; original labels, boundaries, arrows, illustrative numbers and legend retained; numbered caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[66, 68, 548, 223]` PDF点；432 dpi；2892×930；PNG SHA-256 `5dfb20360689aa95cacfe0ae7ac22664e7053a1e2fbc0bea3dc3da844a68a4e4`。
