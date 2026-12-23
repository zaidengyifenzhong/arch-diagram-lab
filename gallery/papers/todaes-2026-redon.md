# ReDON: Recurrent Diffractive Optical Neural Processor with Reconfigurable Self-Modulated Nonlinearity

[返回图集](../README.md) · ReDON · ACM TODAES 2026 · 样本外补充

研究对象：专用加速器与可重构/存内计算平台 / ReDON循环衍射光学神经处理器（样本外补充）

18页作者发布的ACM TODAES期刊稿，DOI 10.1145/3840398；不是arXiv版，也不是CHORD。样本外补充，不计入固定100篇。非实验收录范围以下方完整图卡为准；实验原图独立计数。

读图路径：[F2 软件与硬件](#f2) → [F5 参数共享](#f5) → [F13 误差模型](#f13)。先问光学传播、光学感知和电子变换各在哪里，再问共享的是加工后的相位 Φ，还是调制函数的系数 Θ。F2/F5 展示对应关系与参数组织，F13 画误差模型，三者均不是实验结果。

可选后读：[F10(a)，物理p11](https://raw.githubusercontent.com/ScopeX-ASU/ScopeX-ASU.github.io/f5836099359bb3f1341c54efbd1751620590049f/files/publications/ONN_TODAES2026_Gu_ReDON.pdf#page=11) 是空间分组粒度的评估；[完整实验原图与读法](../../docs/experimental-cost.md#redon-f10)在独立实验轨；不把某个配置的结果推广到全部共享策略。

作者发布入口：[ScopeX 论文列表](https://scopex-asu.github.io/publication.html)（同一固定 Git 提交中的 J30 条目链接此 PDF）。

版本与许可：[作者发布文件及固定版本](https://github.com/ScopeX-ASU/ScopeX-ASU.github.io/blob/f5836099359bb3f1341c54efbd1751620590049f/files/publications/ONN_TODAES2026_Gu_ReDON.pdf)，3,902,637字节、18个物理页。物理第1页可见 CC BY 4.0、作者版权声明和 DOI 10.1145/3840398。文内出版信息标 August 2026，卷期与文章号仍含占位信息；不声称与出版社最终字节相同，也不使用同名arXiv版替代。Git commit：`f5836099359bb3f1341c54efbd1751620590049f`；blob：`783f30764d3fb3da83fd5ed28996beb2ecc22c82`；源PDF SHA-256：`fd66071bbd88a0cb536552c8330f371b40377bc49d970b33f707ef826e97af69`。已目视核对首页、p4/p8整页和最终裁图，并核对图注及 §3–3.4；未发现这两图的第三方署名或单图许可例外。未审核其余图，不上传PDF。

实验对读：[F3 输入编码形态与分类准确率](../../docs/experimental-components.md#redon-f3)。上方是编码示意，下方是模型评估；图注与高亮候选名称的冲突保留在图卡中。

实验原图：[F7：读出公式的训练／测试准确率](../../docs/experimental-sensitivity.md#redon-f7)，与 F8 的非线性函数选择分开读；不作为光学训练硬件流程或实物性能证据。

## F2

[实验对读 F4：受控模拟的激活函数拟合，非器件实测校准](../../docs/experimental-validation.md#redon-f4)

**非实验图 · 软件与光电硬件的对应**

![ReDON F2，作者期刊稿物理p4：先对照 Software model 与 Hardware architecture：光学核心由输入编码、被动超表面与光学传播承担，传感器读出中间光场的一部分，经轻量电子变换 Ψ 驱动调制平面。结合 §3、§3.3，循环复用同一加工好的超表面堆叠，Φ 在推理迭代间固定共享，而 Θ 可随通道和迭代更新；不要把训练时可优化的 Φ 理解为每轮重新加工。图注的 titlename 是排版占位符，不是模块名称。](../assets/todaes-2026-redon-F2-c604ae5143df274d.png)

[原文物理页4](https://raw.githubusercontent.com/ScopeX-ASU/ScopeX-ASU.github.io/f5836099359bb3f1341c54efbd1751620590049f/files/publications/ONN_TODAES2026_Gu_ReDON.pdf#page=4) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

先对照 Software model 与 Hardware architecture：光学核心由输入编码、被动超表面与光学传播承担，传感器读出中间光场的一部分，经轻量电子变换 Ψ 驱动调制平面。结合 §3、§3.3，循环复用同一加工好的超表面堆叠，Φ 在推理迭代间固定共享，而 Θ 可随通道和迭代更新；不要把训练时可优化的 Φ 理解为每轮重新加工。图注的 titlename 是排版占位符，不是模块名称。 样本外补充，不计入固定100篇覆盖。

署名：Ziang Yin, Qi Jing, Raktim Sarma, Zhaoran Rena Huang, Yu Yao, and Jiaqi Gu. ReDON: Recurrent Diffractive Optical Neural Processor with Reconfigurable Self-Modulated Nonlinearity. ACM TODAES 2026. DOI: https://doi.org/10.1145/3840398. Copyright 2026 held by the owner/author(s). Source: https://github.com/ScopeX-ASU/ScopeX-ASU.github.io/blob/f5836099359bb3f1341c54efbd1751620590049f/files/publications/ONN_TODAES2026_Gu_ReDON.pdf. Version: 18-page author-hosted ACM TODAES journal manuscript, August 2026, Git commit f5836099359bb3f1341c54efbd1751620590049f, blob 783f30764d3fb3da83fd5ed28996beb2ecc22c82; not the arXiv version; publisher-byte identity not asserted. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figure cropped from the exact author-hosted journal PDF and rasterized at 300 dpi; caption and adjacent figures/text excluded, all diagram labels and panels retained; no redrawing or recoloring. No endorsement implied.

修改说明：Whole figure cropped from the exact author-hosted journal PDF and rasterized at 300 dpi; caption and adjacent figures/text excluded, all diagram labels and panels retained; no redrawing or recoloring.

**短自测：** 沿本图分光 → 传感 → 电子变换 → 光调制，指出算子实现跨过哪些物理环节；再去 [SimPhony F2 对照练习](../../docs/reading-simphony-figures.md#redon-device-dag-check)，辨认光路被抽象为带损耗权重的 DAG 后保留了什么。ReDON 解释算子到器件，SimPhony 的 TeMPO 示例服务于光路分析；两者不是同一设计或已验证的模拟对应关系。

## F5

[精选：共享结构与实验怎样对读](../../docs/design-execution.md#parameter-sharing)

**非实验图 · 组内与跨层参数共享**

![ReDON F5，作者期刊稿物理p8：F5(a) 把调制平面的像素划为组，组内共享 Ψ 的系数；F5(b) 则让多个被调制层共享系数，区别空间组内共享与跨层共享。结合 §3.4，练习：两种共享分别减少哪一个维度上的独立参数？底部参数表达式是结构计数，不是性能实测，也不说明所有共享设置效果相同。](../assets/todaes-2026-redon-F5-0355ff0c7c3ab802.png)

[原文物理页8](https://raw.githubusercontent.com/ScopeX-ASU/ScopeX-ASU.github.io/f5836099359bb3f1341c54efbd1751620590049f/files/publications/ONN_TODAES2026_Gu_ReDON.pdf#page=8) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

F5(a) 把调制平面的像素划为组，组内共享 Ψ 的系数；F5(b) 则让多个被调制层共享系数，区别空间组内共享与跨层共享。结合 §3.4，练习：两种共享分别减少哪一个维度上的独立参数？底部参数表达式是结构计数，不是性能实测，也不说明所有共享设置效果相同。 样本外补充，不计入固定100篇覆盖。

署名：Ziang Yin, Qi Jing, Raktim Sarma, Zhaoran Rena Huang, Yu Yao, and Jiaqi Gu. ReDON: Recurrent Diffractive Optical Neural Processor with Reconfigurable Self-Modulated Nonlinearity. ACM TODAES 2026. DOI: https://doi.org/10.1145/3840398. Copyright 2026 held by the owner/author(s). Source: https://github.com/ScopeX-ASU/ScopeX-ASU.github.io/blob/f5836099359bb3f1341c54efbd1751620590049f/files/publications/ONN_TODAES2026_Gu_ReDON.pdf. Version: 18-page author-hosted ACM TODAES journal manuscript, August 2026, Git commit f5836099359bb3f1341c54efbd1751620590049f, blob 783f30764d3fb3da83fd5ed28996beb2ecc22c82; not the arXiv version; publisher-byte identity not asserted. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figure cropped from the exact author-hosted journal PDF and rasterized at 300 dpi; caption and adjacent figures/text excluded, all diagram labels and panels retained; no redrawing or recoloring. No endorsement implied.

修改说明：Whole figure cropped from the exact author-hosted journal PDF and rasterized at 300 dpi; caption and adjacent figures/text excluded, all diagram labels and panels retained; no redrawing or recoloring.

## F13

[精选：按作用对象分开画误差来源](../../docs/design-systems.md#redon-error-locations) · [F2：光电硬件路径](#f2)。

**非实验图 · 用三面板区分误差来源与注入位置**

左面板以平面错位和方向箭头表示水平／垂直偏移；中面板把传感器与输入等系统噪声定位到读出链路，波形是无测量坐标的示意；右面板用 Designed／Fabricated 对照表示元原子尺寸变化与相位响应扰动。正文（物理p14–15）将三者分别建模为随机横向位移、感知光强上的独立同分布高斯噪声、元原子相位上的高斯扰动，用于五层、无 recurrence 的鲁棒性评估。这里画误差来源与注入位置，不是加工实物、训练流程或精度结果；不能从位移箭头长度或波形幅度读出实测误差。图注的示意强度与 Table 3 的评估档位分别保留，不把两者视为同一配置。

![ReDON F13：层间错位、读出噪声、元表面制造误差的三种建模位置。](../assets/todaes-2026-redon-F13-de39ca94e106c8f5.png)

[原文物理页15：F13 与图注](https://raw.githubusercontent.com/ScopeX-ASU/ScopeX-ASU.github.io/f5836099359bb3f1341c54efbd1751620590049f/files/publications/ONN_TODAES2026_Gu_ReDON.pdf#page=15) · [鲁棒性方法，p14](https://raw.githubusercontent.com/ScopeX-ASU/ScopeX-ASU.github.io/f5836099359bb3f1341c54efbd1751620590049f/files/publications/ONN_TODAES2026_Gu_ReDON.pdf#page=14) · [Table 3，p16（仅原文链接）](https://raw.githubusercontent.com/ScopeX-ASU/ScopeX-ASU.github.io/f5836099359bb3f1341c54efbd1751620590049f/files/publications/ONN_TODAES2026_Gu_ReDON.pdf#page=16) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

画法提示：不同非理想因素作用于不同对象时，像本图一样分别画位置偏移、读出扰动和器件响应变化；不要混成一条总噪声箭头。先以 [F2](#f2)定位光学传播和电子读出，再看本图的误差模型。图注为 ±1 pixel、读出 σ=0.01、相位 σφ=0.01 rad 的示意，Table 3 另列多个档位；本图没有量化鲁棒性结果，也不增加光学逆设计或固定样本覆盖。

修改：Complete Figure 13 cropped from the exact 18-page author Git journal manuscript and rasterized at 432 dpi; all three schematic panels, frames, direction arrows, waveforms, Designed/Fabricated comparison and bottom labels retained; caption, adjacent Figure 12 and prose excluded; no redrawing or recoloring.

署名：Ziang Yin, Qi Jing, Raktim Sarma, Zhaoran Rena Huang, Yu Yao, and Jiaqi Gu. ReDON: Recurrent Diffractive Optical Neural Processor with Reconfigurable Self-Modulated Nonlinearity. ACM TODAES 2026. DOI: https://doi.org/10.1145/3840398. Copyright 2026 held by the owner/author(s). Source: https://github.com/ScopeX-ASU/ScopeX-ASU.github.io/blob/f5836099359bb3f1341c54efbd1751620590049f/files/publications/ONN_TODAES2026_Gu_ReDON.pdf. Version: 18-page author-hosted ACM TODAES journal manuscript, August 2026, Git commit f5836099359bb3f1341c54efbd1751620590049f, blob 783f30764d3fb3da83fd5ed28996beb2ecc22c82; not the arXiv version; publisher-byte identity not asserted. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 13 cropped from the exact 18-page author Git journal manuscript and rasterized at 432 dpi; all three schematic panels, frames, direction arrows, waveforms, Designed/Fabricated comparison and bottom labels retained; caption, adjacent Figure 12 and prose excluded; no redrawing or recoloring. No endorsement implied.
