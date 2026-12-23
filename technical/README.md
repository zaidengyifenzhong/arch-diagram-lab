# 仿真器技术资料原图

[首页](../README.md) · [返回设计图鉴](../docs/design-figures.md) · [论文原图图库](../gallery/README.md)

此处单列 **1 份作者技术白皮书、2 张原图**，不计入 51 篇／246 条非实验论文图库、87 张实验原图、145 张设计精选或固定 100 篇。它不是同行评审论文收录，也不是 CloudSim Plus 的 2017 会议论文版。

[F1：工具模块](#cloudsimplus-f1) · [F3：模拟对象与策略接口](#cloudsimplus-f3) · [共同署名与许可](#来源署名与单图许可)

<a id="cloudsimplus-f1"></a>
## CloudSim Plus F1：画工具组成，还是画模拟场景？

[![CloudSim Plus 白皮书 F1：Examples、Testbeds、Benchmarks 通过虚线箭头连接 API，保留四个完整模块](assets/cloudsimplus-whitepaper-F1-b9408ce0b8c7be93.png)](assets/cloudsimplus-whitepaper-F1-b9408ce0b8c7be93.png)

*作者技术白皮书 · 完整 Figure 1，物理 p3 · [锁定原文页](https://raw.githubusercontent.com/cloudsimplus/cloudsimplus-whitepaper/7a16ace6c333e7f394e17cd343e394d1a02701bb/ebook.pdf#page=3) · [原始 PNG](https://raw.githubusercontent.com/cloudsimplus/cloudsimplus-whitepaper/7a16ace6c333e7f394e17cd343e394d1a02701bb/images/modules.png) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)*

**先看两张图：** F1 的 Benchmarks 是 F3 中的一台 Host 吗？要说明“我的策略插在哪个模拟对象上”，应先用哪张？

<details>
<summary>展开 F1／F3 对读</summary>

**图内可见：** F1 把 API 放在上方，Examples、Testbeds、Benchmarks 并排，三条虚线箭头指向 API；没有 Host、Vm 或 Cloudlet。F3 才画这些对象及它们与调度策略的关联。

**同版正文：** [§4／§4.1（p3–4）](https://raw.githubusercontent.com/cloudsimplus/cloudsimplus-whitepaper/7a16ace6c333e7f394e17cd343e394d1a02701bb/ebook.pdf#page=3)将 F1 定义为项目模块结构：API 提供构建仿真场景所需接口，Examples 是示例，Testbeds 提供可重复实验的基础支持；[p4](https://raw.githubusercontent.com/cloudsimplus/cloudsimplus-whitepaper/7a16ace6c333e7f394e17cd343e394d1a02701bb/ebook.pdf#page=4)说明 Benchmarks 用于内部测量部分工具功能的开销。高亮表示该版本新增模块，不表示负载、利用率或耗时。它们不是运行时必经的三个阶段，更不是被模拟的三台机器。

**选图建议：** 交代“研究工具由哪些模块组成、实验支持放在哪里”用 F1；交代“场景中有哪些模型对象、策略与谁关联”用 [F3](#cloudsimplus-f3)。不要把 Benchmarks 模块的存在写成已有性能数据，也不要把工具开销等同目标云系统性能；后者需要单独的数据与测量口径。

</details>

<a id="cloudsimplus-f3"></a>
## CloudSim Plus F3：模拟对象与调度策略怎样一起画？

[对照 F1 的工具模块](#cloudsimplus-f1)：此处切换到场景对象与策略接口，不是同一张图的物理放大。

[![CloudSim Plus 白皮书 F3：Datacenter、Host、Vm、Cloudlet 的关联与分配、调度策略接口；保留全部多重性标记](assets/cloudsimplus-whitepaper-F3-b193a2b48181696c.png)](assets/cloudsimplus-whitepaper-F3-b193a2b48181696c.png)

*作者技术白皮书 · 完整 Figure 3，物理 p5 · [锁定原文页](https://raw.githubusercontent.com/cloudsimplus/cloudsimplus-whitepaper/7a16ace6c333e7f394e17cd343e394d1a02701bb/ebook.pdf#page=5) · [原始 PNG](https://raw.githubusercontent.com/cloudsimplus/cloudsimplus-whitepaper/7a16ace6c333e7f394e17cd343e394d1a02701bb/images/reduced-main-classes-cloudforum.png) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)*

**先看图：** Host 连向 VmScheduler，Vm 连向 CloudletScheduler；这是否意味着把两个调度器部署在两台机器上？

<details>
<summary>展开读法与证据边界</summary>

**图内可见：** Datacenter、Host、Vm、Cloudlet 与各策略接口在一张简化类图中关联；连线旁保留 `1`、`0..*`、`0..1` 等多重性。它们不是带宽、执行次数或延迟。图上的接口符号与关系不表示实体服务器、网络消息或执行先后。

**正文解释：** [§4.3（p4–6）](https://raw.githubusercontent.com/cloudsimplus/cloudsimplus-whitepaper/7a16ace6c333e7f394e17cd343e394d1a02701bb/ebook.pdf#page=4)说明这是构建仿真场景涉及的主要接口，省略了方法、属性及部分实现类。[p5](https://raw.githubusercontent.com/cloudsimplus/cloudsimplus-whitepaper/7a16ace6c333e7f394e17cd343e394d1a02701bb/ebook.pdf#page=5)将 Host 解释为物理机器的**模型对象**，VmAllocationPolicy 选择放置／迁移 Vm 的 Host，VmScheduler 处理 Host 内的 Vm 调度；[p6](https://raw.githubusercontent.com/cloudsimplus/cloudsimplus-whitepaper/7a16ace6c333e7f394e17cd343e394d1a02701bb/ebook.pdf#page=6)将 CloudletScheduler 定位为 Vm 内的应用调度策略。两种调度职责不同，不是两台机器；也不能将类图当作真实部署或性能证据。

**什么时候用这种图：** 若研究问题是“替换哪一级策略，而保持哪些模拟实体关系”，保留实体接口、策略接口及关联多重性，比只画 Datacenter→Host→Vm 的层级更具体。若要讲一次请求如何执行，应另画事件或时序图，不能给这里的关系线直接添上耗时。

与 [Assassyn F2／F3](../docs/design-systems.md#assassyn-target-and-tool)对读：后者将目标流水线与工具流程分图；此处则用软件接口表达模拟对象和策略挂接位置。三者均不能仅凭相似的框与箭头当成物理芯片结构。

</details>

### 来源、署名与单图许可

- **作品与作者：** CloudSim Plus: A Modern Java 8 Framework for Modeling and Simulation of Cloud Computing Infrastructures and Services。Manoel C. Silva Filho; Raysa L. Oliveira; Claudio C. Monteiro; Pedro R. M. Inácio; Mário M. Freire。
- **精确版本：** 作者仓库发布提交 [`7a16ace6c333e7f394e17cd343e394d1a02701bb`](https://github.com/cloudsimplus/cloudsimplus-whitepaper/blob/7a16ace6c333e7f394e17cd343e394d1a02701bb/README.html)，15 页 PDF；文件元数据创建日期为 2022-06-13，仅用于识别发布文件，不据此声明论文发表年份。F1/F2/F3 分别位于物理 p3/p4/p5，本页转载 F1 与 F3，不转载 F2。
- **适用许可：** PDF p1 与该提交的 [LICENSE](https://github.com/cloudsimplus/cloudsimplus-whitepaper/blob/7a16ace6c333e7f394e17cd343e394d1a02701bb/LICENSE)明确为 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)，[本地许可全文](CC-BY-SA-4.0.txt)。F1、F3 均未发现单独第三方信用或许可例外。再分发须保留署名、来源与许可；若改编此图，须标明修改并按 CC BY-SA 4.0 共享。作者不为本项目背书。
- **调整说明：** 原始 PNG 字节不变，完整图及透明背景保留，无裁切、重绘或重着色；仅由页面按显示宽度缩放。图的 BY-SA 许可不改变仓库代码、其他作品或原创导读的许可。
- **核验记录：** [单独技术资料清单](sources.json)。PDF SHA256：`da0ab7c0f492eedec7f58124a52e898627809db333997fc8d8d7c17d0eb6a778`；F1 PNG SHA256：`b9408ce0b8c7be93af02d9c3c72019e0d4d742c5dd29b5ca7eed989400721a9b`；F3 PNG SHA256：`b193a2b48181696c105d99b516e5e908fc1beb3f2097f8905e5884e6d2cea4bb`。两张 PNG 的 RGB 与透明通道分别逐像素匹配 PDF p3、p5 内嵌图；不分发整份 PDF。
