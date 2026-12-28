# The Unseen Delta: Characterizing the Compiler Optimization Landscape via Top-Down Differential Analysis

[返回图集](../README.md) · TDiff

研究对象：跨编译器性能差异的微架构计数器层级、事件采样与二进制性能验证（样本外）。

[精确PDF](https://arxiv.org/pdf/2608.09530v2) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2608.09530v2) · [DOI](https://doi.org/10.48550/arXiv.2608.09530)。24页，3,155,827 字节，SHA-256 `83f3336e92312dd38494c1c98a51ee772f71fbf209ea7acdbed4d08386eb5c2d`；PDF不随库发布。

[F1](#f1) · [F4](#f4) · [F13](#f13)。

精确 CC BY 4.0 arXiv v2，PDF 亦明确 ACM ISSTA 2026 DOI 10.1145/3832164。F1/F4/F13为作者的抽象执行、定位示例和验证工作流，非实验时序/计数实测图；F3编译器图标来源尚未独立确认，F2/F5–F12含引用或实际 benchmark 的代码片段，保留精确原文页定位，不计入复制原图。论文实证结果主要在表中。

## F1

**非实验图 · 简化乱序执行时序与指令依赖对比图**

![两种编译器生成小循环及红色依赖标注，对应的绿执行灰停顿时序，循环迭代间隔](../assets/arxiv-2026-unseen-delta-F1-4ff15f770a3e05d7.png)

[原文物理 p3](https://arxiv.org/pdf/2608.09530v2#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-unseen-delta)。

§1/F1：两段循环（a GCC、b Clang）在(c/d)的简化超标量乱序流水示意中出现不同执行/暂停安排。作者用假设性示例说明两迭代间隔可均为1 cycle，不能将执行长度相加得到稳态吞吐，也未给特定CPU参数、测量配置或周期精确验证。与F4的实际指标定位思路区别；不将示例结论推广到所有依赖/端口压力。

署名：Zhibo Liu、Huaijin Wang、Shuai Wang. The Unseen Delta: Characterizing the Compiler Optimization Landscape via Top-Down Differential Analysis. arXiv 2608.09530v2. DOI: https://doi.org/10.48550/arXiv.2608.09530. Source: https://arxiv.org/pdf/2608.09530v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2608.09530v2. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 层级微架构指标下钻与采样定位示例图**

![Backend→Memory→L3 Cache层级，示例百分比，L3_CACHE_MISS采样对应代码行及关键指令](../assets/arxiv-2026-unseen-delta-F4-bef9a4105cd43fb2.png)

[原文物理 p9](https://arxiv.org/pdf/2608.09530v2#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-unseen-delta)。

§4.1/F4：作者以示例演示GCC与Clang二进制的top-level slot分类，选有差异的backend、memory、L3指标进一步下钻；在对应事件上做硬件采样，通过debug信息定位源码行及汇编片段。比例按层级定义，不是可以重复相加的独立时间分量；事件命中计数也非延迟，图内为illustrative example不应作为实际benchmark结果。总体方法在F3，采样后仍需人工诊断及真实验证。

署名：Zhibo Liu、Huaijin Wang、Shuai Wang. The Unseen Delta: Characterizing the Compiler Optimization Landscape via Top-Down Differential Analysis. arXiv 2608.09530v2. DOI: https://doi.org/10.48550/arXiv.2608.09530. Source: https://arxiv.org/pdf/2608.09530v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2608.09530v2. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F13

**非实验图 · 性能差异二进制验证工作流**

![二进制A/B、差异定位、反汇编、对应函数修改替换、只读数据附加与重新汇编A′](../assets/arxiv-2026-unseen-delta-F13-766d2ab20752aad3.png)

[原文物理 p18](https://arxiv.org/pdf/2608.09530v2#page=18) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-unseen-delta)。

§5/F13：概念流程从TDiff定位目标A中有差异的函数，与B对应函数比较，通过可重汇编反汇编得到对应代码，可能要调整引用的只读数据，然后重新汇编生成A′对原A比较性能。此图展示验证方法，非通用兼容性或正确性证明；文中限制为无call的函数，复杂情况无法轻易替换，表8/9性能改善只适用于可报告的benchmark条件。图中箭头是工作流，不是运行CPU的数据流或性能量。

署名：Zhibo Liu、Huaijin Wang、Shuai Wang. The Unseen Delta: Characterizing the Compiler Optimization Landscape via Top-Down Differential Analysis. arXiv 2608.09530v2. DOI: https://doi.org/10.48550/arXiv.2608.09530. Source: https://arxiv.org/pdf/2608.09530v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2608.09530v2. Complete Figure 13 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 13 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## 原文定位：代码案例、工具总览及结果表

下列内容保留精确原文链接，不计入已收录的三张原图：

- [F2 · p6](https://arxiv.org/pdf/2608.09530v2#page=6)：优化缺陷的代码示例；注意区分代码差异与实际性能差异。
- [F3 · p8](https://arxiv.org/pdf/2608.09530v2#page=8)：TDiff 总体流程；编译器图标来源未独立核实，不转载整图。
- [F5、F6 · p14](https://arxiv.org/pdf/2608.09530v2#page=14)、[F7、F8 · p15](https://arxiv.org/pdf/2608.09530v2#page=15)、[F9、F10 · p16](https://arxiv.org/pdf/2608.09530v2#page=16)、[F11、F12 · p17](https://arxiv.org/pdf/2608.09530v2#page=17)：具体 benchmark 的代码案例，仅提供原文定位。
- [表 8、9 · p18](https://arxiv.org/pdf/2608.09530v2#page=18)：性能验证结果以表呈现；F13 是验证流程，不能替代数值证据。

**读图练习：** 如果要解释性能差异的来源，F4、F13 和结果表各负责回答什么问题？

<details><summary>核对答案</summary>

F4 说明从指标差异到事件采样及代码位置的定位过程，F13 说明进一步验证的工作流；实证结果表才回答在特定 benchmark 和替换条件下性能改善了多少。三者的证据角色不同，不能把示例数值、流程箭头与测量结果混为同一种证据。

</details>
