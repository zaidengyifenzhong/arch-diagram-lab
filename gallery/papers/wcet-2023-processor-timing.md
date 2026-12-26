# Validation of Processor Timing Models Using Cycle-Accurate Timing Simulators

[返回图集](../README.md) · Processor Timing Validation · WCET 2023 · 样本外补充

研究对象：形式处理器时序模型的自动模拟器生成与轨迹验证。样本外补充，不改变固定100篇分母。

[出版版 PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol114-wcet2023/OASIcs.WCET.2023.2/OASIcs.WCET.2023.2.pdf) · [首页许可声明](https://drops.dagstuhl.de/storage/01oasics/oasics-vol114-wcet2023/OASIcs.WCET.2023.2/OASIcs.WCET.2023.2.pdf#page=1) · [DOI](https://doi.org/10.4230/OASIcs.WCET.2023.2)。12页，761,936 字节，SHA-256 `49086585aa8e877a24d2f289effcef110464d3f6a376cb033d52a15b90af73b0`；PDF不随库发布。

F1（[物理 p3](https://drops.dagstuhl.de/storage/01oasics/oasics-vol114-wcet2023/OASIcs.WCET.2023.2/OASIcs.WCET.2023.2.pdf#page=3)）图注明确取自文献[8]，本页仅链接不复制；F2为本文验证工作流。§4是文本评估和限制，不把它计为实验原图。

## F2

**非实验图 · 参考RTL模拟、事件回放与提交轨迹对照的验证工作流**

![WCET 2023 F2：上部Verilog参考模拟产生事件与提交轨迹，模型模拟器回放事件并比较提交；下部由形式模型生成模拟器。](../assets/wcet-2023-processor-timing-F2-dfe0f9ae958876c2.png)

[原文物理 p4（印刷页2:4）](https://drops.dagstuhl.de/storage/01oasics/oasics-vol114-wcet2023/OASIcs.WCET.2023.2/OASIcs.WCET.2023.2.pdf#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#wcet-processor-timing-replay)

§3把参考路径分成两路：Verilog模拟器记录指令和数据缓存访问、除法、分支错误预测等事件，作为模型模拟器的回放输入；同时记录参考commit轨迹，与模型输出对照。§3末说明比较字段是指令地址和提交周期，并非所有寄存器值或每个流水级状态。下方生成路径由形式模型自动生成C++模拟器（§5），不是运行时的后续硬件阶段。§4.1发现数据依赖、cache miss后空闲周期及CSR限制的模型差异；§4.2明确测试不能保证覆盖全部错误。两路共享参考事件，不是独立预测缓存、分支等行为；一致只支持这些benchmark的回放条件下所比较的提交时序，不是物理芯片实测或形式等价证明。

署名：Alban Gruin, Thomas Carle, Christine Rochange, and Pascal Sainrat. Validation of Processor Timing Models Using Cycle-Accurate Timing Simulators. WCET 2023, OASIcs 114, article 2, pp. 2:1–2:12, publisher PDF. Copyright 2023 the authors. DOI: https://doi.org/10.4230/OASIcs.WCET.2023.2. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol114-wcet2023/OASIcs.WCET.2023.2/OASIcs.WCET.2023.2.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from the publisher PDF at 432 dpi; labels, arrows and both dashed boundaries retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[106, 347, 506, 583]` PDF点；432 dpi；2400×1416；PNG SHA-256 `dfe0f9ae958876c2f4b6a3aa5c7d0dc5e148a504b9308c560aafe6c7408a3891`。
