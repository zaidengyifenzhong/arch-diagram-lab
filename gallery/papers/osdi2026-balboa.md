# RoCE BALBOA: Service-Enhanced RDMA Offload Engine for Data Center SmartNICs

[返回图集](../README.md) · OSDI 2026 目录条目 · arXiv v1 作者预印本

研究对象：可扩展RoCE RDMA卸载引擎。精确来源为作者预印本 *RoCE BALBOA: Service-enhanced Data Center RDMA for SmartNICs*，16个物理页，不声明与正式论文版本排版或字节相同。

[固定 PDF](https://arxiv.org/pdf/2507.20412v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2507.20412v1) · [DOI](https://doi.org/10.48550/arXiv.2507.20412)。PDF 1,216,058 字节，SHA-256 `acbe84c7e24432b659b89eac0c74c958c3da3aa93137a9ac7139bce9726384a7`；不随库发布。F1含CPU/GPU及服务图标，暂只[链接原文物理p4](https://arxiv.org/pdf/2507.20412v1#page=4)。

[图2 收发流水线](#f2) · [图3 三配套模块](#f3)

## F2

**非实验图 · RX和TX相反方向的协议层流水线与共享状态**

![BALBOA F2：IP、UDP、InfiniBand层的RX/TX数据与控制流及共享QP状态表。](../assets/osdi2026-balboa-F2-239f82d45b36388f.png)

[原文物理 p5](https://arxiv.org/pdf/2507.20412v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#balboa-rx-tx-state)

§4.1：红色RX从network向memory剥离IP/UDP/IB报头，绿色TX逆方向生成报头并合并payload；实线DATA与虚线META等控制流分开。Connection、State、MSN等表记录每QP状态，读请求表和transport timer承担具体控制职责。RX不按箭头长度计时，也不能用层数推导单次往返延迟；该图是作者实现组织，实际吞吐另见测量。

署名：Maximilian Jakob Heer, Benjamin Ramhorst, Yu Zhu, Luhao Liu, Zhiyi Hu, Jonas Dann, Gustavo Alonso. RoCE BALBOA: Service-enhanced Data Center RDMA for SmartNICs. arXiv:2507.20412v1, July 2025, 16-page author preprint titled RoCE BALBOA: Service-enhanced Data Center RDMA for SmartNICs. DOI: https://doi.org/10.48550/arXiv.2507.20412. Source: https://arxiv.org/pdf/2507.20412v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[64, 71, 284, 290]` PDF点；432 dpi；1320×1314；PNG SHA-256 `239f82d45b36388f084976c4d611b0d1c5707c7eca33ae1db4c061a93645c763`。

## F3

**非实验图 · 流控、重传存储和ICRC流水线的并列局部视图**

![BALBOA F3：ACK驱动流控、HBM重传逻辑、并行ICRC计算三个编号子图。](../assets/osdi2026-balboa-F3-db5fa6c16312fbb8.png)

[原文物理 p5](https://arxiv.org/pdf/2507.20412v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#balboa-rx-tx-state)

图注与§4.2–4.4：①ACK驱动的流控用QPN/PSN Head/Tail和请求缓存表达请求与完成事件；②WRITE和READ RESPONSE数据经仲裁合流，发出的payload保留在专用HBM通道供重传，避免再次从host读取；③Bitmasking后由CRC512、CRC320及若干CRC32分支处理并插入CRC/生成beat。三个子图是配套模块而非一次请求串行经历的①→②→③三阶段；结构图没有测得的资源量、队列深度或逐包延迟。

署名：Maximilian Jakob Heer, Benjamin Ramhorst, Yu Zhu, Luhao Liu, Zhiyi Hu, Jonas Dann, Gustavo Alonso. RoCE BALBOA: Service-enhanced Data Center RDMA for SmartNICs. arXiv:2507.20412v1, July 2025, 16-page author preprint titled RoCE BALBOA: Service-enhanced Data Center RDMA for SmartNICs. DOI: https://doi.org/10.48550/arXiv.2507.20412. Source: https://arxiv.org/pdf/2507.20412v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 3 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[325, 70, 547, 241]` PDF点；432 dpi；1332×1026；PNG SHA-256 `db5fa6c16312fbb86f8773c21bccb900aaaa2ad6dca9c828047bd9cd4e60ce86`。
