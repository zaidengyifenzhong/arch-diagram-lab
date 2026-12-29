# 固定100篇：原图与图号级导读入口盘点

由 `python scripts/report_catalog_access.py` 按唯一 paper_id 生成；可用 `--check` 检查。

本报告的非实验原图口径：gallery/figures.json 中至少有一个已发布条目（沿用项目条目口径，含明确标注的机制子区域）。导读口径：有图号及物理页／官方图锚点的专门原文指南，或下表明确登记的独立／跨论文练习。原图页自身的常规图注不重复算成专门导读。仅有论文首页链接、初读数量或题名不算导读。

这些都是入口覆盖，不是全篇深读、完整视觉审核、科学复现或授权完成率；导读引用的混合／实验图不计入本报告的非实验原图覆盖。以下第一表维持原有非实验原图与图号导读入口口径；实验原图单列于[双轨覆盖](#dual-track-coverage)。样本外补充论文不进入固定100篇分母。

| 口径 | 篇数 |
|---|---:|
| 至少一个原图条目 A | 46 |
| 至少一个图号级专门导读 B | 64 |
| 两者重叠 A∩B | 12 |
| 只有原图 | 34 |
| 只有导读 | 52 |
| 至少一种入口 A∪B | 98 |
| 两者均无 | 2 |

<a id="dual-track-coverage"></a>

## 固定样本：双轨原图及同源对读覆盖

按同一100个 paper_id 连接 gallery/figures.json 和 experimental/figures.json。这里的非实验条目含明确标注的机制子区域；实验图按独立清单计数。两者均有原图也只计一篇。

| 口径 | 篇数 |
|---|---:|
| 至少一个非实验原图条目 | 46 |
| 至少一张实验原图 | 42 |
| 只有非实验原图 | 6 |
| 只有实验原图 | 2 |
| 两轨均有原图 | 40 |
| 至少一轨有原图（去重） | 48 |
| 两轨均无原图 | 52 |
| 两轨均有原图且存在同源机制链接 | 40 |

固定样本实验原图共 315 张；以上是论文ID覆盖，不是图数、科学实验完成度或可再分发授权范围。原有 A∪B=98；如果再加入实验原图入口，则 A∪B∪实验=98。

同源对读仅要求同一 ID 下至少有一张非实验图，与实验源 PDF 的非空 SHA-256 一致；这一判断和[研究对象双轨入口](../catalog/by-object.md#experimental-by-object)的自动链接使用相同规则，不等于已经逐条证明机制与性能的因果关系。即使两条记录的 arXiv 版本号相同，文件哈希不一致或缺失时也不建立同源链接。

有同源入口的固定样本：[asplos-2025-chassis](../gallery/papers/asplos-2025-chassis.md) · [asplos-2025-fusion](../gallery/papers/asplos-2025-fusion.md) · [asplos-2025-pccheck](../gallery/papers/asplos-2025-pccheck.md) · [asplos-2025-tally](../gallery/papers/asplos-2025-tally.md) · [asplos-2025-virtuoso](../gallery/papers/asplos-2025-virtuoso.md) · [asplos-2026-cxlalloc](../gallery/papers/asplos-2026-cxlalloc.md) · [asplos-2026-cxlmodel](../gallery/papers/asplos-2026-cxlmodel.md) · [asplos-2026-naylor](../gallery/papers/asplos-2026-naylor.md) · [asplos-2026-rteaal](../gallery/papers/asplos-2026-rteaal.md) · [asplos-2026-step](../gallery/papers/asplos-2026-step.md) · [atc2025-asterinas](../gallery/papers/atc2025-asterinas.md) · [dac-2024-qpilot](../gallery/papers/dac-2024-qpilot.md) · [dac-2025-mage](../gallery/papers/dac-2025-mage.md) · [dac-2025-rights](../gallery/papers/dac-2025-rights.md) · [dac-2026-sandwich](../gallery/papers/dac-2026-sandwich.md) · [dac-2026-trace](../gallery/papers/dac-2026-trace.md) · [dac-2026-zkflex](../gallery/papers/dac-2026-zkflex.md) · [hpca-2025-vrpipe](../gallery/papers/hpca-2025-vrpipe.md) · [hpca-2026-bpsf](../gallery/papers/hpca-2026-bpsf.md) · [hpca-2026-sage](../gallery/papers/hpca-2026-sage.md) · [ipdps2025-xtask](../gallery/papers/ipdps2025-xtask.md) · [ipdps2026-uctrace](../gallery/papers/ipdps2026-uctrace.md) · [ipdps2026-vla-quantum](../gallery/papers/ipdps2026-vla-quantum.md) · [isca-2026-chime](../gallery/papers/isca-2026-chime.md) · [isca-2026-dcc](../gallery/papers/isca-2026-dcc.md) · [isca-2026-dicephy](../gallery/papers/isca-2026-dicephy.md) · [isca-2026-grains](../gallery/papers/isca-2026-grains.md) · [isca-2026-loadeddice](../gallery/papers/isca-2026-loadeddice.md) · [isca-2026-revelator](../gallery/papers/isca-2026-revelator.md) · [micro-2025-atr](../gallery/papers/micro-2025-atr.md) · [micro-2025-cxlnic](../gallery/papers/micro-2025-cxlnic.md) · [micro-2025-loopfrog](../gallery/papers/micro-2025-loopfrog.md) · [micro-2025-modern-gpu](../gallery/papers/micro-2025-modern-gpu.md) · [micro-2025-netsparse](../gallery/papers/micro-2025-netsparse.md) · [micro-2025-omnisim](../gallery/papers/micro-2025-omnisim.md) · [micro-2025-quartz](../gallery/papers/micro-2025-quartz.md) · [micro-2025-streamtensor](../gallery/papers/micro-2025-streamtensor.md) · [osdi2026-balboa](../gallery/papers/osdi2026-balboa.md) · [osdi2026-bodega](../gallery/papers/osdi2026-bodega.md) · [osdi2026-vtc](../gallery/papers/osdi2026-vtc.md)。

当前两轨均有图的固定样本均有同源入口。

## 样本构成与解读边界

目录名义范围为 2022–2026；按固定样本唯一 paper_id 的年份核算（不是下载或预印本上传年份）：

| 样本年份 | 篇数 |
|---|---:|
| 2022 | 0 |
| 2023 | 0 |
| 2024 | 1 |
| 2025 | 48 |
| 2026 | 51 |

样本集中在 2025–2026，不能据此概括五年演化规律。98/100 表示至少有一种入口，不表示完成读图或取得全篇／全部图像授权。

OSDI＋ATC 的固定样本共 18 篇，其中 18 篇有专门导读、4 篇有本报告口径的非实验原图。入口和可再分发素材的选择会影响读者看到的图，不能据这组覆盖数字推断会议论文的图形特征或图型比例。固定样本保持不变。

<a id="gallery-summary"></a>

## 非实验图库数量与许可汇总

数量按 gallery/figures.json 的唯一条目及论文ID核算，许可分布取自 gallery/licenses.json；两份清单的条目ID和许可必须一致。这里统计图示条目，包含明确标注的机制子区域，不表示全篇完成。

| 范围 | 论文数 | 图示条目数 |
|---|---:|---:|
| 非实验图库合计 | 214 | 771 |
| 固定100篇样本内 | 46 | 232 |
| 样本外补充 | 168 | 539 |

| 单条许可 | 条目数 |
|---|---:|
| CC BY 2.5 | 1 |
| CC BY 4.0 | 704 |
| CC BY-NC-SA 4.0 | 27 |
| CC BY-SA 4.0 | 17 |
| CC0 1.0 | 22 |

单图许可与署名仍以[逐图清单](../gallery/licenses.json)为准，许可汇总不改变任何条目的适用条件。样本外论文不计入固定100篇入口覆盖。

样本外图页：[arxiv-2020-gem5-20](../gallery/papers/arxiv-2020-gem5-20.md) · [arxiv-2022-optical-sensing](../gallery/papers/arxiv-2022-optical-sensing.md) · [arxiv-2022-photofourier](../gallery/papers/arxiv-2022-photofourier.md) · [arxiv-2023-coaxial](../gallery/papers/arxiv-2023-coaxial.md) · [arxiv-2023-dcra](../gallery/papers/arxiv-2023-dcra.md) · [arxiv-2023-dram-cache](../gallery/papers/arxiv-2023-dram-cache.md) · [arxiv-2023-hi-carbon](../gallery/papers/arxiv-2023-hi-carbon.md) · [arxiv-2023-obnocs](../gallery/papers/arxiv-2023-obnocs.md) · [arxiv-2023-ramulator2](../gallery/papers/arxiv-2023-ramulator2.md) · [arxiv-2023-ras-cache](../gallery/papers/arxiv-2023-ras-cache.md) · [arxiv-2024-blockllm](../gallery/papers/arxiv-2024-blockllm.md) · [arxiv-2024-caraserve](../gallery/papers/arxiv-2024-caraserve.md) · [arxiv-2024-chiplet-gym](../gallery/papers/arxiv-2024-chiplet-gym.md) · [arxiv-2024-keyformer](../gallery/papers/arxiv-2024-keyformer.md) · [arxiv-2024-serverlessllm](../gallery/papers/arxiv-2024-serverlessllm.md) · [arxiv-2025-chipsim](../gallery/papers/arxiv-2025-chipsim.md) · [arxiv-2025-concorde](../gallery/papers/arxiv-2025-concorde.md) · [arxiv-2025-kis-s](../gallery/papers/arxiv-2025-kis-s.md) · [arxiv-2025-laser-onn-training](../gallery/papers/arxiv-2025-laser-onn-training.md) · [arxiv-2025-mass-ladder](../gallery/papers/arxiv-2025-mass-ladder.md) · [arxiv-2025-mqns](../gallery/papers/arxiv-2025-mqns.md) · [arxiv-2025-occamy-offload](../gallery/papers/arxiv-2025-occamy-offload.md) · [arxiv-2025-parallel-gpu](../gallery/papers/arxiv-2025-parallel-gpu.md) · [arxiv-2025-scalesim-v3](../gallery/papers/arxiv-2025-scalesim-v3.md) · [arxiv-2025-sdr-rdma](../gallery/papers/arxiv-2025-sdr-rdma.md) · [arxiv-2025-straw](../gallery/papers/arxiv-2025-straw.md) · [arxiv-2026-acalsim](../gallery/papers/arxiv-2026-acalsim.md) · [arxiv-2026-agentfs](../gallery/papers/arxiv-2026-agentfs.md) · [arxiv-2026-amisim](../gallery/papers/arxiv-2026-amisim.md) · [arxiv-2026-amx-xmx](../gallery/papers/arxiv-2026-amx-xmx.md) · [arxiv-2026-archeval](../gallery/papers/arxiv-2026-archeval.md) · [arxiv-2026-beyond-binary](../gallery/papers/arxiv-2026-beyond-binary.md) · [arxiv-2026-blackwell-study](../gallery/papers/arxiv-2026-blackwell-study.md) · [arxiv-2026-brace](../gallery/papers/arxiv-2026-brace.md) · [arxiv-2026-bulkcommit](../gallery/papers/arxiv-2026-bulkcommit.md) · [arxiv-2026-coordflow](../gallery/papers/arxiv-2026-coordflow.md) · [arxiv-2026-copack-agents](../gallery/papers/arxiv-2026-copack-agents.md) · [arxiv-2026-coverpipe](../gallery/papers/arxiv-2026-coverpipe.md) · [arxiv-2026-cubesat-dpu](../gallery/papers/arxiv-2026-cubesat-dpu.md) · [arxiv-2026-decompresso](../gallery/papers/arxiv-2026-decompresso.md) · [arxiv-2026-dertl](../gallery/papers/arxiv-2026-dertl.md) · [arxiv-2026-duet](../gallery/papers/arxiv-2026-duet.md) · [arxiv-2026-edge-loop-spec](../gallery/papers/arxiv-2026-edge-loop-spec.md) · [arxiv-2026-endure](../gallery/papers/arxiv-2026-endure.md) · [arxiv-2026-epyc-power](../gallery/papers/arxiv-2026-epyc-power.md) · [arxiv-2026-evolving-workloads](../gallery/papers/arxiv-2026-evolving-workloads.md) · [arxiv-2026-fedsim](../gallery/papers/arxiv-2026-fedsim.md) · [arxiv-2026-foldsim](../gallery/papers/arxiv-2026-foldsim.md) · [arxiv-2026-fpga-tangent](../gallery/papers/arxiv-2026-fpga-tangent.md) · [arxiv-2026-gem5-cimd](../gallery/papers/arxiv-2026-gem5-cimd.md) · [arxiv-2026-gpu-locality](../gallery/papers/arxiv-2026-gpu-locality.md) · [arxiv-2026-grace-mn5](../gallery/papers/arxiv-2026-grace-mn5.md) · [arxiv-2026-gyres](../gallery/papers/arxiv-2026-gyres.md) · [arxiv-2026-hbf-eventlab](../gallery/papers/arxiv-2026-hbf-eventlab.md) · [arxiv-2026-hepscore-energy](../gallery/papers/arxiv-2026-hepscore-energy.md) · [arxiv-2026-heterogeneity](../gallery/papers/arxiv-2026-heterogeneity.md) · [arxiv-2026-heterogeneous-diloco](../gallery/papers/arxiv-2026-heterogeneous-diloco.md) · [arxiv-2026-hiva-grpo](../gallery/papers/arxiv-2026-hiva-grpo.md) · [arxiv-2026-hydra](../gallery/papers/arxiv-2026-hydra.md) · [arxiv-2026-itersim](../gallery/papers/arxiv-2026-itersim.md) · [arxiv-2026-juqcs50](../gallery/papers/arxiv-2026-juqcs50.md) · [arxiv-2026-lightspeed](../gallery/papers/arxiv-2026-lightspeed.md) · [arxiv-2026-llm-codec](../gallery/papers/arxiv-2026-llm-codec.md) · [arxiv-2026-lmsysdojo](../gallery/papers/arxiv-2026-lmsysdojo.md) · [arxiv-2026-loop-xpu](../gallery/papers/arxiv-2026-loop-xpu.md) · [arxiv-2026-lpfid](../gallery/papers/arxiv-2026-lpfid.md) · [arxiv-2026-lutram](../gallery/papers/arxiv-2026-lutram.md) · [arxiv-2026-macs-ssd](../gallery/papers/arxiv-2026-macs-ssd.md) · [arxiv-2026-mia-advisor](../gallery/papers/arxiv-2026-mia-advisor.md) · [arxiv-2026-mobidraft](../gallery/papers/arxiv-2026-mobidraft.md) · [arxiv-2026-mocha](../gallery/papers/arxiv-2026-mocha.md) · [arxiv-2026-moe-suika](../gallery/papers/arxiv-2026-moe-suika.md) · [arxiv-2026-naviq](../gallery/papers/arxiv-2026-naviq.md) · [arxiv-2026-ndguard](../gallery/papers/arxiv-2026-ndguard.md) · [arxiv-2026-nexkv](../gallery/papers/arxiv-2026-nexkv.md) · [arxiv-2026-openmp-offloading](../gallery/papers/arxiv-2026-openmp-offloading.md) · [arxiv-2026-openrdma](../gallery/papers/arxiv-2026-openrdma.md) · [arxiv-2026-ops-stencil](../gallery/papers/arxiv-2026-ops-stencil.md) · [arxiv-2026-ossim](../gallery/papers/arxiv-2026-ossim.md) · [arxiv-2026-page-parcels](../gallery/papers/arxiv-2026-page-parcels.md) · [arxiv-2026-pallasbench](../gallery/papers/arxiv-2026-pallasbench.md) · [arxiv-2026-pcm](../gallery/papers/arxiv-2026-pcm.md) · [arxiv-2026-perfguard](../gallery/papers/arxiv-2026-perfguard.md) · [arxiv-2026-portbench](../gallery/papers/arxiv-2026-portbench.md) · [arxiv-2026-qtss](../gallery/papers/arxiv-2026-qtss.md) · [arxiv-2026-rampmeter](../gallery/papers/arxiv-2026-rampmeter.md) · [arxiv-2026-reflex](../gallery/papers/arxiv-2026-reflex.md) · [arxiv-2026-retention-axi](../gallery/papers/arxiv-2026-retention-axi.md) · [arxiv-2026-rill](../gallery/papers/arxiv-2026-rill.md) · [arxiv-2026-root-rtl](../gallery/papers/arxiv-2026-root-rtl.md) · [arxiv-2026-rpc-accel-sched](../gallery/papers/arxiv-2026-rpc-accel-sched.md) · [arxiv-2026-rushhour](../gallery/papers/arxiv-2026-rushhour.md) · [arxiv-2026-sandglass](../gallery/papers/arxiv-2026-sandglass.md) · [arxiv-2026-sbox](../gallery/papers/arxiv-2026-sbox.md) · [arxiv-2026-scalesim-tpu](../gallery/papers/arxiv-2026-scalesim-tpu.md) · [arxiv-2026-scoreplace](../gallery/papers/arxiv-2026-scoreplace.md) · [arxiv-2026-self-sampling-gvr](../gallery/papers/arxiv-2026-self-sampling-gvr.md) · [arxiv-2026-sffs](../gallery/papers/arxiv-2026-sffs.md) · [arxiv-2026-shine](../gallery/papers/arxiv-2026-shine.md) · [arxiv-2026-short-prompts](../gallery/papers/arxiv-2026-short-prompts.md) · [arxiv-2026-sisyphus](../gallery/papers/arxiv-2026-sisyphus.md) · [arxiv-2026-snapweave](../gallery/papers/arxiv-2026-snapweave.md) · [arxiv-2026-spinnaker2-chip](../gallery/papers/arxiv-2026-spinnaker2-chip.md) · [arxiv-2026-starinfer](../gallery/papers/arxiv-2026-starinfer.md) · [arxiv-2026-stimforge](../gallery/papers/arxiv-2026-stimforge.md) · [arxiv-2026-subcubic-llm](../gallery/papers/arxiv-2026-subcubic-llm.md) · [arxiv-2026-tensix-pragmas](../gallery/papers/arxiv-2026-tensix-pragmas.md) · [arxiv-2026-tensorbridge](../gallery/papers/arxiv-2026-tensorbridge.md) · [arxiv-2026-terapool](../gallery/papers/arxiv-2026-terapool.md) · [arxiv-2026-tokensim-v3](../gallery/papers/arxiv-2026-tokensim-v3.md) · [arxiv-2026-topk-vector](../gallery/papers/arxiv-2026-topk-vector.md) · [arxiv-2026-uniference](../gallery/papers/arxiv-2026-uniference.md) · [arxiv-2026-unison](../gallery/papers/arxiv-2026-unison.md) · [arxiv-2026-unseen-delta](../gallery/papers/arxiv-2026-unseen-delta.md) · [arxiv-2026-verti-channel-hbm](../gallery/papers/arxiv-2026-verti-channel-hbm.md) · [asplos-2025-parendi](../gallery/papers/asplos-2025-parendi.md) · [asplos-2026-crest](../gallery/papers/asplos-2026-crest.md) · [asplos-2026-isamore](../gallery/papers/asplos-2026-isamore.md) · [asplos-2026-pipm](../gallery/papers/asplos-2026-pipm.md) · [asplos-2026-vcxlgen](../gallery/papers/asplos-2026-vcxlgen.md) · [atc-2025-deepserve](../gallery/papers/atc-2025-deepserve.md) · [carrv-2024-gem5-riscv-h](../gallery/papers/carrv-2024-gem5-riscv-h.md) · [dac-2026-gpower](../gallery/papers/dac-2026-gpower.md) · [dac-2026-hypas](../gallery/papers/dac-2026-hypas.md) · [ecoop-2025-pydrofoil](../gallery/papers/ecoop-2025-pydrofoil.md) · [ecrts-2022-duepco](../gallery/papers/ecrts-2022-duepco.md) · [ecrts-2022-pcc](../gallery/papers/ecrts-2022-pcc.md) · [ecrts-2023-grrof](../gallery/papers/ecrts-2023-grrof.md) · [ecrts-2023-mlddr](../gallery/papers/ecrts-2023-mlddr.md) · [ecrts-2025-dama](../gallery/papers/ecrts-2025-dama.md) · [ecrts-2025-gpu-wcet](../gallery/papers/ecrts-2025-gpu-wcet.md) · [ecrts-2026-cacheflow](../gallery/papers/ecrts-2026-cacheflow.md) · [ecrts-2026-daat-mcs](../gallery/papers/ecrts-2026-daat-mcs.md) · [ecrts-2026-dysm](../gallery/papers/ecrts-2026-dysm.md) · [ecrts-2026-wcet-hls](../gallery/papers/ecrts-2026-wcet-hls.md) · [ell-2025-punxa](../gallery/papers/ell-2025-punxa.md) · [eurosys-2026-fix](../gallery/papers/eurosys-2026-fix.md) · [eurosys-2026-ldc](../gallery/papers/eurosys-2026-ldc.md) · [frontiers-2025-procsim](../gallery/papers/frontiers-2025-procsim.md) · [grades-nda-2025-gnn-stream](../gallery/papers/grades-nda-2025-gnn-stream.md) · [ics-2025-fused3s](../gallery/papers/ics-2025-fused3s.md) · [iiswc-2026-cxlclustersim](../gallery/papers/iiswc-2026-cxlclustersim.md) · [iiswc-2026-memory-integration](../gallery/papers/iiswc-2026-memory-integration.md) · [isca-2025-assassyn](../gallery/papers/isca-2025-assassyn.md) · [ispass-2024-muchisim](../gallery/papers/ispass-2024-muchisim.md) · [ispass-2026-gem5-reproducible](../gallery/papers/ispass-2026-gem5-reproducible.md) · [mascots-2025-opencxd](../gallery/papers/mascots-2025-opencxd.md) · [nines-2026-accio](../gallery/papers/nines-2026-accio.md) · [nines-2026-dcsim](../gallery/papers/nines-2026-dcsim.md) · [parma-ditam-2023-adjacent-lstm](../gallery/papers/parma-ditam-2023-adjacent-lstm.md) · [parma-ditam-2023-montm](../gallery/papers/parma-ditam-2023-montm.md) · [parma-ditam-2024-bwma](../gallery/papers/parma-ditam-2024-bwma.md) · [parma-ditam-2024-fpga-graph](../gallery/papers/parma-ditam-2024-fpga-graph.md) · [parma-ditam-2024-zero-copy-vm](../gallery/papers/parma-ditam-2024-zero-copy-vm.md) · [parma-ditam-2025-cc4cs](../gallery/papers/parma-ditam-2025-cc4cs.md) · [parma-ditam-2025-gpu-memalloc](../gallery/papers/parma-ditam-2025-gpu-memalloc.md) · [parma-ditam-2025-hipart](../gallery/papers/parma-ditam-2025-hipart.md) · [parma-ditam-2025-truefloat-ode](../gallery/papers/parma-ditam-2025-truefloat-ode.md) · [parma-ditam-2026-gpgpu-parallel](../gallery/papers/parma-ditam-2026-gpgpu-parallel.md) · [parma-ditam-2026-lamina](../gallery/papers/parma-ditam-2026-lamina.md) · [parma-ditam-2026-vectorized-cgra](../gallery/papers/parma-ditam-2026-vectorized-cgra.md) · [samos-2025-openvadl-qemu](../gallery/papers/samos-2025-openvadl-qemu.md) · [socc-2025-hmfs](../gallery/papers/socc-2025-hmfs.md) · [sosp-2026-xtra](../gallery/papers/sosp-2026-xtra.md) · [taco-2026-looppoint](../gallery/papers/taco-2026-looppoint.md) · [tcad-2025-thermal](../gallery/papers/tcad-2025-thermal.md) · [todaes-2026-redon](../gallery/papers/todaes-2026-redon.md) · [wcet-2023-processor-timing](../gallery/papers/wcet-2023-processor-timing.md)。

## 历史入口扩充示例

本批将 Modern GPU 作者预印本 arXiv:2503.20481v1 的 F2/F3（物理p5）升级为核验原图入口；F1仍只链接原文。Nugget的F2–F11仅计实验轨，F1仍为图号级链接；固定样本不变。

该次入口扩充前：A=39、B=61、交集4、并集96、两者均无4。当前入口与图库数量见上述自动汇总；入口覆盖不表示全篇完成。

## 仍无两类入口：精确缺口

以下只表示仓库尚无所定义的入口，不表示论文没有非实验图或禁止转载；未核实的仍留作未完成。以下分别记录本轮读取阻碍与沿用的既有缺口，未重试此前被拒绝的下载。

- `dac-2025-chord` — CHORD: Composable Hybrid Optical Reconfigurable Diffractive Framework For Optical Neural Network：既有链接是 MDR-HDONN 前身稿，尚不能核定为 CHORD 的相应图。[正式 DOI](https://doi.org/10.1109/DAC63849.2025.11133168)提供检索入口；同作者的[DAC 2025 会议议程](https://62dac.conference-program.com/presentation/?id=RESEARCH147&sess=sess110)沿用 MDR-HDONN 标题，仅作演讲别名（talk alias），不能证明 arXiv 前序版与正式论文图相同，不转用前身图号。
- `isca-2026-dejavu` — DejaVu: Why You Should Write to Your DRAM Rows Twice, Carefully：此前正式论文网页读取因文件长度16087357字节超过工具上限而失败，未换路线获取。[作者 ISCA 演讲物理p5](https://people.inf.ethz.ch/omutlu/pub/DejaVu-isca26-talk.pdf#page=5)介绍普通 DRAM 单元与行，[演讲p6](https://people.inf.ethz.ch/omutlu/pub/DejaVu-isca26-talk.pdf#page=6)介绍访问命令及时序背景；只作背景检索入口，不涉及攻击细节，也不计为正式论文图号级导读或补齐覆盖。

## 逐 ID 明细

| 固定样本 ID | 原图入口 | 专门导读入口 |
|---|---|---|
| `asplos-2025-chassis` | [已发布](../gallery/papers/asplos-2025-chassis.md) | — |
| `asplos-2025-fusion` | [已发布](../gallery/papers/asplos-2025-fusion.md) | — |
| `asplos-2025-pccheck` | [已发布](../gallery/papers/asplos-2025-pccheck.md) | — |
| `asplos-2025-tally` | [已发布](../gallery/papers/asplos-2025-tally.md) | — |
| `asplos-2025-virtuoso` | [已发布](../gallery/papers/asplos-2025-virtuoso.md) | [图号级导读](../docs/reading-virtuoso-figures.md) |
| `asplos-2026-compass` | [已发布](../gallery/papers/asplos-2026-compass.md) | — |
| `asplos-2026-cxlalloc` | [已发布](../gallery/papers/asplos-2026-cxlalloc.md) | — |
| `asplos-2026-cxlmodel` | [已发布](../gallery/papers/asplos-2026-cxlmodel.md) | — |
| `asplos-2026-darth` | — | [图号级导读](../catalog/README.md#reading-guide-asplos-2026-darth) |
| `asplos-2026-lilac` | — | [图号级导读](../catalog/README.md#reading-guide-asplos-2026-lilac) |
| `asplos-2026-naylor` | [已发布](../gallery/papers/asplos-2026-naylor.md) | — |
| `asplos-2026-radshield` | [已发布](../gallery/papers/asplos-2026-radshield.md) | — |
| `asplos-2026-rteaal` | [已发布](../gallery/papers/asplos-2026-rteaal.md) | [图号级导读](../docs/tracing-data-across-figures.md) |
| `asplos-2026-step` | [已发布](../gallery/papers/asplos-2026-step.md) | — |
| `asplos-2026-xpdl` | — | [图号级导读](../catalog/README.md#reading-guide-asplos-2026-xpdl) |
| `atc2025-asterinas` | [已发布](../gallery/papers/atc2025-asterinas.md) | [图号级导读](../catalog/README.md#reading-guide-atc2025-asterinas) |
| `atc2025-fide` | — | [图号级导读](../catalog/README.md#reading-guide-atc2025-fide) |
| `atc2025-hotrap` | — | [图号级导读](../docs/reading-storage-figures.md) |
| `atc2025-leocraft` | — | [图号级导读](../catalog/README.md#reading-guide-atc2025-leocraft) |
| `atc2025-rhone` | — | [图号级导读](../catalog/README.md#reading-guide-atc2025-rhone) |
| `atc2025-solfs` | — | [图号级导读](../docs/reading-storage-figures.md) |
| `atc2025-voltrix` | — | [图号级导读](../catalog/README.md#reading-guide-atc2025-voltrix) |
| `atc2025-xrt` | — | [图号级导读](../catalog/README.md#reading-guide-atc2025-xrt) |
| `dac-2024-qpilot` | [已发布](../gallery/papers/dac-2024-qpilot.md) | — |
| `dac-2025-chord` | — | — |
| `dac-2025-dco` | — | [图号级导读](../catalog/README.md#reading-guide-dac-2025-dco) |
| `dac-2025-fastpath` | — | [图号级导读](../catalog/README.md#reading-guide-dac-2025-fastpath) |
| `dac-2025-gem` | — | [图号级导读](../catalog/README.md#reading-guide-dac-2025-gem) |
| `dac-2025-mage` | [已发布](../gallery/papers/dac-2025-mage.md) | — |
| `dac-2025-pacq` | — | [图号级导读](../catalog/README.md#reading-guide-dac-2025-pacq) |
| `dac-2025-rechisel` | — | [图号级导读](../catalog/README.md#reading-guide-dac-2025-rechisel) |
| `dac-2025-rights` | [已发布](../gallery/papers/dac-2025-rights.md) | — |
| `dac-2025-ruplace` | — | [图号级导读](../catalog/README.md#reading-guide-dac-2025-ruplace) |
| `dac-2025-simphony` | — | [图号级导读](../catalog/README.md#reading-guide-dac-2025-simphony) |
| `dac-2026-sandwich` | [已发布](../gallery/papers/dac-2026-sandwich.md) | — |
| `dac-2026-sp2rint` | — | [图号级导读](../catalog/README.md#reading-guide-dac-2026-sp2rint) |
| `dac-2026-trace` | [已发布](../gallery/papers/dac-2026-trace.md) | — |
| `dac-2026-zkflex` | [已发布](../gallery/papers/dac-2026-zkflex.md) | — |
| `hpca-2025-concord` | — | [图号级导读](../docs/reading-storage-figures.md) |
| `hpca-2025-lmi` | — | [图号级导读](../catalog/README.md#reading-guide-hpca-2025-lmi) |
| `hpca-2025-mascot` | — | [图号级导读](../catalog/README.md#reading-guide-hpca-2025-mascot) |
| `hpca-2025-pimnet` | — | [图号级导读](../catalog/README.md#reading-guide-hpca-2025-pimnet) |
| `hpca-2025-quclear` | — | [图号级导读](../catalog/README.md#reading-guide-hpca-2025-quclear) |
| `hpca-2025-row` | — | [图号级导读](../catalog/README.md#reading-guide-hpca-2025-row) |
| `hpca-2025-vrpipe` | [已发布](../gallery/papers/hpca-2025-vrpipe.md) | [图号级导读](../catalog/README.md#reading-guide-hpca-2025-vrpipe) |
| `hpca-2026-accelflow` | — | [图号级导读](../catalog/README.md#reading-guide-hpca-2026-accelflow) |
| `hpca-2026-bard` | — | [图号级导读](../catalog/README.md#reading-guide-hpca-2026-bard) |
| `hpca-2026-bpsf` | [已发布](../gallery/papers/hpca-2026-bpsf.md) | — |
| `hpca-2026-dsassassin` | — | [图号级导读](../catalog/README.md#reading-guide-hpca-2026-dsassassin) |
| `hpca-2026-nugget` | — | [图号级导读](../catalog/README.md#reading-guide-hpca-2026-nugget) |
| `hpca-2026-sage` | [已发布](../gallery/papers/hpca-2026-sage.md) | — |
| `hpca-2026-salt` | — | [图号级导读](../catalog/README.md#reading-guide-hpca-2026-salt) |
| `hpca-2026-tracertl` | — | [图号级导读](../catalog/README.md#reading-guide-hpca-2026-tracertl) |
| `ipdps2025-citroen` | — | [图号级导读](../catalog/README.md#reading-guide-ipdps2025-citroen) |
| `ipdps2025-falcon` | — | [图号级导读](../catalog/README.md#reading-guide-ipdps2025-falcon) |
| `ipdps2025-xtask` | [已发布](../gallery/papers/ipdps2025-xtask.md) | [图号级导读](../catalog/README.md#reading-guide-ipdps2025-xtask) |
| `ipdps2026-evalnet` | — | [图号级导读](../catalog/README.md#reading-guide-ipdps2026-evalnet) |
| `ipdps2026-move-brain` | — | [图号级导读](../catalog/README.md#reading-guide-ipdps2026-move-brain) |
| `ipdps2026-uctrace` | [已发布](../gallery/papers/ipdps2026-uctrace.md) | — |
| `ipdps2026-vla-quantum` | [已发布](../gallery/papers/ipdps2026-vla-quantum.md) | [图号级导读](../docs/tracing-data-across-figures.md) |
| `isca-2026-bullettime` | — | [图号级导读](../catalog/README.md#reading-guide-isca-2026-bullettime) |
| `isca-2026-bumper` | — | [图号级导读](../catalog/README.md#reading-guide-isca-2026-bumper) |
| `isca-2026-chime` | [已发布](../gallery/papers/isca-2026-chime.md) | — |
| `isca-2026-dcc` | [已发布](../gallery/papers/isca-2026-dcc.md) | — |
| `isca-2026-dejavu` | — | — |
| `isca-2026-dice` | — | [图号级导读](../catalog/README.md#reading-guide-isca-2026-dice) |
| `isca-2026-dicephy` | [已发布](../gallery/papers/isca-2026-dicephy.md) | [图号级导读](../docs/reading-dicephy-figures.md) |
| `isca-2026-grains` | [已发布](../gallery/papers/isca-2026-grains.md) | — |
| `isca-2026-hartbreaker` | — | [图号级导读](../catalog/README.md#reading-guide-isca-2026-hartbreaker) |
| `isca-2026-iroknight` | — | [图号级导读](../catalog/README.md#reading-guide-isca-2026-iroknight) |
| `isca-2026-loadeddice` | [已发布](../gallery/papers/isca-2026-loadeddice.md) | — |
| `isca-2026-lotus` | — | [图号级导读](../catalog/README.md#reading-guide-isca-2026-lotus) |
| `isca-2026-revelator` | [已发布](../gallery/papers/isca-2026-revelator.md) | — |
| `isca-2026-rhodes` | — | [图号级导读](../catalog/README.md#reading-guide-isca-2026-rhodes) |
| `isca-2026-tusq` | — | [图号级导读](../catalog/README.md#reading-guide-isca-2026-tusq) |
| `micro-2025-atr` | [已发布](../gallery/papers/micro-2025-atr.md) | — |
| `micro-2025-columndisturb` | [已发布](../gallery/papers/micro-2025-columndisturb.md) | — |
| `micro-2025-cxlnic` | [已发布](../gallery/papers/micro-2025-cxlnic.md) | — |
| `micro-2025-drishti` | — | [图号级导读](../catalog/README.md#reading-guide-micro-2025-drishti) |
| `micro-2025-leakyhammer` | [已发布](../gallery/papers/micro-2025-leakyhammer.md) | — |
| `micro-2025-loopfrog` | [已发布](../gallery/papers/micro-2025-loopfrog.md) | — |
| `micro-2025-lvm` | [已发布](../gallery/papers/micro-2025-lvm.md) | — |
| `micro-2025-modern-gpu` | [已发布](../gallery/papers/micro-2025-modern-gpu.md) | [图号级导读](../catalog/README.md#reading-guide-micro-2025-modern-gpu) |
| `micro-2025-netsparse` | [已发布](../gallery/papers/micro-2025-netsparse.md) | — |
| `micro-2025-omnisim` | [已发布](../gallery/papers/micro-2025-omnisim.md) | [图号级导读](../catalog/README.md#reading-guide-micro-2025-omnisim) |
| `micro-2025-quartz` | [已发布](../gallery/papers/micro-2025-quartz.md) | — |
| `micro-2025-shadow` | — | [图号级导读](../catalog/README.md#reading-guide-micro-2025-shadow) |
| `micro-2025-smx` | — | [图号级导读](../catalog/README.md#reading-guide-micro-2025-smx) |
| `micro-2025-stackengine` | [已发布](../gallery/papers/micro-2025-stackengine.md) | — |
| `micro-2025-streamtensor` | [已发布](../gallery/papers/micro-2025-streamtensor.md) | — |
| `osdi2026-arca` | — | [图号级导读](../catalog/README.md#reading-guide-osdi2026-arca) |
| `osdi2026-balboa` | [已发布](../gallery/papers/osdi2026-balboa.md) | [图号级导读](../catalog/README.md#reading-guide-osdi2026-balboa) |
| `osdi2026-bodega` | [已发布](../gallery/papers/osdi2026-bodega.md) | [图号级导读](../catalog/README.md#reading-guide-osdi2026-bodega) |
| `osdi2026-delfs` | — | [图号级导读](../catalog/README.md#reading-guide-osdi2026-delfs) |
| `osdi2026-farlock` | — | [图号级导读](../catalog/README.md#reading-guide-osdi2026-farlock) |
| `osdi2026-hs` | — | [图号级导读](../catalog/README.md#reading-guide-osdi2026-hs) |
| `osdi2026-mimesys` | — | [图号级导读](../catalog/README.md#reading-guide-osdi2026-mimesys) |
| `osdi2026-mushell` | — | [图号级导读](../catalog/README.md#reading-guide-osdi2026-mushell) |
| `osdi2026-sbb` | — | [图号级导读](../catalog/README.md#reading-guide-osdi2026-sbb) |
| `osdi2026-vtc` | [已发布](../gallery/papers/osdi2026-vtc.md) | [图号级导读](../catalog/README.md#reading-guide-osdi2026-vtc) |
