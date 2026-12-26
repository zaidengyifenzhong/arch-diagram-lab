# Bodega: Localized Linearizable Reads at Anywhere Anytime via Roster Leases

[返回图集](../README.md) · OSDI 2026目录条目 · arXiv v1 作者预印本

研究对象：roster lease复制一致性协议。精确版本为 *Bodega: Serving Linearizable Reads Locally from Anywhere at Anytime via Roster Leases*，32页、2,556,101字节，SHA-256 `f37de434b77272787681312202f7a3dc9c9c9005ad84d43086da7d57282709fe`。不声明与正式会议版排版、字节相同，PDF不随库发布。

[固定PDF](https://arxiv.org/pdf/2509.07158v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2509.07158v1) · [图2](#f2) · [图3](#f3) · [F5原文 p6](https://arxiv.org/pdf/2509.07158v1#page=6)（含来源未独立核实的图标，仅原文链接）。

## F2

**非实验图 · 双节点租约承诺建立与安全过期的示意时序**

![Bodega F2：grantor/grantee两泳道，Guard、Renew、回复和安全到期条件。](../assets/osdi2026-bodega-F2-f11be65544edc850.png)

[原文物理 p3](https://arxiv.org/pdf/2509.07158v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#bodega-lease-classification)

图注与§2.2：首次Guard建立接收窗口，只有Renew在C < A′时及时收到，grantee才开始持有租约；grantor用B′起算并保守设置到期D′，即使RenewReply丢失也保持grantee到期C′早于grantor到期D′。后续Renew/Revoke无回复时，安全规则保证E′在F′之前，授出方可等待安全到期。预印本用endow/renew，正式版措辞另见既有导读。彩色区间与括号是约束及本地时钟区间，非实测延迟、无共享全局时钟刻度或固定比例。

署名：Guanzhou Hu, Andrea C. Arpaci-Dusseau, Remzi H. Arpaci-Dusseau. Bodega: Serving Linearizable Reads Locally from Anywhere at Anytime via Roster Leases. arXiv:2509.07158v1, September 2025, 32-page author preprint titled Bodega: Serving Linearizable Reads Locally from Anywhere at Anytime via Roster Leases. DOI: https://doi.org/10.48550/arXiv.2509.07158. Source: https://arxiv.org/pdf/2509.07158v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[53, 70, 298, 135]` PDF点；432 dpi；1470×390；PNG SHA-256 `f11be65544edc850e0e18baf875be37b3f4606ac70990818ee49833f20f01730`。

## F3

**非实验图 · 线性一致读协议的分类决策树**

![Bodega F3：外部成员信息、读响应位置及写干扰三层问题的既有协议分类。](../assets/osdi2026-bodega-F3-336a7a8563a97c0f.png)

[原文物理 p3](https://arxiv.org/pdf/2509.07158v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#bodega-lease-classification)

§2.3及图注：先按是否依赖外部成员oracle分支；自包含方案按线性一致读由何处服务分类，再对就近responder的方案区分写干扰是否破坏租约。绿色标注作者偏好的本地读性质，不是性能高低评分；节点是协议类别与实例，不是网络拓扑或执行阶段。Bodega与Quorum Leases在末级分支区别是作者分类框架，不能从树结构推导任意负载下的吞吐、时延胜负或正确性证明。

署名：Guanzhou Hu, Andrea C. Arpaci-Dusseau, Remzi H. Arpaci-Dusseau. Bodega: Serving Linearizable Reads Locally from Anywhere at Anytime via Roster Leases. arXiv:2509.07158v1, September 2025, 32-page author preprint titled Bodega: Serving Linearizable Reads Locally from Anywhere at Anytime via Roster Leases. DOI: https://doi.org/10.48550/arXiv.2509.07158. Source: https://arxiv.org/pdf/2509.07158v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 3 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[316, 70, 560, 186]` PDF点；432 dpi；1464×696；PNG SHA-256 `336a7a8563a97c0fd249c073fc958828b0ea6067cfbafe0d47ba0db1b0349364`。

## 同源实验与附录

[实验设置 F7](../../docs/experimental-validation.md#bodega-f7) 区分真实 WAN 和模拟 GEO RTT；[实验 F8](../../docs/experimental-sensitivity-reliability.md#bodega-f8) 按写比例、客户端位置和指标拆分对照。附录 [F17（p19）](https://arxiv.org/pdf/2509.07158v1#page=19) 是完整算法伪代码，可核对 F2 约束，不计图卡。
