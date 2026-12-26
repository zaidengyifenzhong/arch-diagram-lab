# Pydrofoil: Accelerating Sail-Based Instruction Set Simulators

[返回图集](../README.md) · Pydrofoil · ECOOP 2025 · 样本外补充

研究对象：Sail指令集模拟器的静态编译、运行时JIT与模拟内存状态。样本外补充，不改变固定100篇分母。

[出版版 PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol333-ecoop2025/LIPIcs.ECOOP.2025.3/LIPIcs.ECOOP.2025.3.pdf) · [首页许可声明](https://drops.dagstuhl.de/storage/00lipics/lipics-vol333-ecoop2025/LIPIcs.ECOOP.2025.3/LIPIcs.ECOOP.2025.3.pdf#page=1) · [DOI](https://doi.org/10.4230/LIPIcs.ECOOP.2025.3)。31页，1,044,756 字节，SHA-256 `de5f3fadcfc39788b9f40c30c352be2586c20aa5c8298c9941de59a826fd70f9`；PDF不随库发布。

F2注明源自RISC-V指令格式文献[76]，仅给[原文 p4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol333-ecoop2025/LIPIcs.ECOOP.2025.3/LIPIcs.ECOOP.2025.3.pdf#page=4)；F3、F5–F7是代码示例，暂不作为架构图；同版 [F9–F11、F13–F14 实验原图](../../experimental/credits-ecoop-2025-pydrofoil.md) 已收录；F12虽由作者编号为Figure，但为精确数值表格，仅给[原文物理p21](https://drops.dagstuhl.de/storage/00lipics/lipics-vol333-ecoop2025/LIPIcs.ECOOP.2025.3/LIPIcs.ECOOP.2025.3.pdf#page=21)，不计作数据图。


## F1

**非实验图 · 静态生成指令集模拟器的编译与运行边界**

![Pydrofoil F1：Sail模型经frontend、JIB、backend、C程序与C编译器，形成运行在host的ISS；X binary从下方输入。](../assets/ecoop-2025-pydrofoil-F1-b5cead3716936965.png)

[原文物理 p3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol333-ecoop2025/LIPIcs.ECOOP.2025.3/LIPIcs.ECOOP.2025.3.pdf#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#pydrofoil-compile-runtime)

§2.1：Sail是用来表达ISA模型的DSL。F1把ISA描述、编译中间产物与编译器表示为左侧生成流程，右侧ISS解释guest二进制。灰框左右对应编译期和运行期，而非模拟目标CPU的流水级；本图没有周期准确性或真实硬件执行时间的证据。

署名：Carl Friedrich Bolz-Tereick, Luke Panayi, Ferdia McKeogh, Tom Spink, and Martin Berger. Pydrofoil: Accelerating Sail-Based Instruction Set Simulators. ECOOP 2025, LIPIcs 333, article 3, pp. 3:1–3:31, publisher PDF. Copyright 2025 the authors. DOI: https://doi.org/10.4230/LIPIcs.ECOOP.2025.3. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol333-ecoop2025/LIPIcs.ECOOP.2025.3/LIPIcs.ECOOP.2025.3.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from publisher PDF at 432 dpi; labels, arrows and all diagram boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[129, 98, 449, 173]` PDF点；432 dpi；1920×450；PNG SHA-256 `b5cead371693696506582a4444ed9386a5e850f76f5266128f625b3a249a5f5a`。

## F4

**非实验图 · Sail前端复用与运行时JIT编译边界对照**

![Pydrofoil F4：保留Sail frontend及JIB，用绿色Pydrofoil frontend生成RPython，再由JIT backend与运行中的ISS交换trace。](../assets/ecoop-2025-pydrofoil-F4-9b83f54e5bf771b3.png)

[原文物理 p9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol333-ecoop2025/LIPIcs.ECOOP.2025.3/LIPIcs.ECOOP.2025.3.pdf#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#pydrofoil-compile-runtime)

§3.1：复用Sail前端并把JIB转换成SSA IR，静态优化后生成RPython程序；RPython工具链生成可选带tracing JIT的二进制。对比F1，JIT backend与运行时ISS交互，红绿框指出路径差异、不是物理处理器组件或线程。F4是功能ISS生成方法，不代表目标芯片cycle-accurate pipeline。§4的KIPS、宿主执行时间比较才是效率证据。

署名：Carl Friedrich Bolz-Tereick, Luke Panayi, Ferdia McKeogh, Tom Spink, and Martin Berger. Pydrofoil: Accelerating Sail-Based Instruction Set Simulators. ECOOP 2025, LIPIcs 333, article 3, pp. 3:1–3:31, publisher PDF. Copyright 2025 the authors. DOI: https://doi.org/10.4230/LIPIcs.ECOOP.2025.3. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol333-ecoop2025/LIPIcs.ECOOP.2025.3/LIPIcs.ECOOP.2025.3.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from publisher PDF at 432 dpi; labels, arrows and all diagram boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[129, 98, 449, 173]` PDF点；432 dpi；1920×450；PNG SHA-256 `9b83f54e5bf771b38a43a34423c4fa68224322a955769557394864f2102c50f8`。

## F8

**非实验图 · 模拟内存64位字的JIT状态迁移图**

![Pydrofoil F8：default、immutable、mutable三种状态，read/write、fetch及any自环与迁移。](../assets/ecoop-2025-pydrofoil-F8-787102a16781c4d5.png)

[原文物理 p15](https://drops.dagstuhl.de/storage/00lipics/lipics-vol333-ecoop2025/LIPIcs.ECOOP.2025.3/LIPIcs.ECOOP.2025.3.pdf#page=15) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#pydrofoil-compile-runtime)

§3.5：每个模拟内存64位字初始default，普通读写不改状态；取指令后转immutable，可对读取常量折叠；若写入改变immutable字，相关宿主生成代码失效并将字标mutable，后续不再对该字读值作常量折叠。图的immutable是ISS内部优化状态，并非guest页的硬件只读权限、缓存一致性状态或物理内存结构，write箭头也不是固定周期。

署名：Carl Friedrich Bolz-Tereick, Luke Panayi, Ferdia McKeogh, Tom Spink, and Martin Berger. Pydrofoil: Accelerating Sail-Based Instruction Set Simulators. ECOOP 2025, LIPIcs 333, article 3, pp. 3:1–3:31, publisher PDF. Copyright 2025 the authors. DOI: https://doi.org/10.4230/LIPIcs.ECOOP.2025.3. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol333-ecoop2025/LIPIcs.ECOOP.2025.3/LIPIcs.ECOOP.2025.3.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 8 cropped from publisher PDF at 432 dpi; labels, arrows and all diagram boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[188, 96, 390, 128]` PDF点；432 dpi；1212×192；PNG SHA-256 `787102a16781c4d53f46040a70530df576b8f38033f8526cc1e034a6bc72d760`。
