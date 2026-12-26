"""Check GitHub reading entry links and image-backed vs source-only track boundaries."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = ['README.md', 'CONTRIBUTING.md', 'docs/experimental-figures.md', 'docs/design-figures.md', 'experimental/README.md']


def check():
    import sys
    sys.path.insert(0, str(ROOT))
    from scripts.build_design_navigation import DESIGN_FILES, combined_text, build
    build(check=True)
    from scripts.build_experimental_navigation import EXPERIMENTAL_FILES, combined_text as experimental_text, build as build_experimental
    build_experimental(check=True)
    links = 0
    for name in [*FILES, *DESIGN_FILES, *EXPERIMENTAL_FILES,
                 *(str(p.relative_to(ROOT)) for p in (ROOT / "experimental").glob("credits-*.md"))]:
        path = ROOT / name
        text = path.read_text()
        for target in re.findall(r'\]\(([^)]+)\)', text):
            if '://' in target:
                continue
            rel, _, fragment = target.partition('#')
            dest = (path.parent / rel) if rel else path
            assert dest.exists(), (name, target)
            if fragment:
                content = dest.read_text()
                headings = [re.sub(r'[^\w\- ]', '', h.lower()).replace(' ', '-') for h in re.findall(r'^#+ (.+)$', content, re.M)]
                assert fragment in headings or f'id="{fragment}"' in content, (name, target)
            links += 1
    exp = experimental_text()
    design = combined_text()
    import json
    figures = json.loads((ROOT / 'experimental/figures.json').read_text())['figures']
    assert len(re.findall(r'!\[', exp)) == len(figures)
    # Reader-facing totals must follow manifests/cards, not a second figure list.
    readme = (ROOT / 'README.md').read_text()
    credits = (ROOT / 'experimental/README.md').read_text()
    papers = len({f['source_id'] for f in figures})
    summary = f"{len(figures)} 张实验原图（{papers} 篇论文）"
    assert summary in readme and summary in exp, 'Experimental entry totals drifted'
    assert f"{papers} 篇、{len(figures)} 张实验原图" in credits
    design_cards = len(re.findall(r'!\[', design))
    design_cases = len(re.findall(r'^## \d+\.', design, re.M))
    assert f"{design_cards} 张原图卡（{design_cases} 个案例）" in readme
    assert f"{design_cases} 个案例、{design_cards} 张原图卡" in design
    for figure in figures:
        assert '../experimental/' + figure['asset'] in exp
    import sys
    sys.path.insert(0, str(ROOT))
    from scripts.validate_experimental_gallery import check as check_experiments
    check_experiments()
    experimental_thumbnails = re.findall(r'<img src="([^"]+)" alt="([^"]+)" width="(\d+)">', exp)
    expected = {'../experimental/' + f['asset'] for f in figures}
    assert {x[0] for x in experimental_thumbnails} == expected
    assert len(experimental_thumbnails) == len(expected)
    assert all(alt.strip() and width == '260' for _, alt, width in experimental_thumbnails)
    thumbnail_groups = {
        'browse-time': ('fedsim-f3', 'duet-f12', 'naviq-f10', 'naviq-f9', 'naviq-f8', 'tokensimv3-f8', 'mqns-f13', 'mqns-f12', 'mqns-f11', 'chipsim-f8', 'xtask-f6', 'acalsim-f8', 'acalsim-f7', 'terapool-f14', 'serverlessllm-f9', 'serverlessllm-f8', 'hydra-f14', 'hydra-f11', 'parallel-gpu-f1', 'q-pilot-f10', 'revelator-f10', 'asterinas-f7', 'sage-f1', 'sp2rint-f8', 'bpsf-f16', 'bpsf-f15', 'bpsf-f14', 'dicephy-f22', 'tally-f6', 'chime-f17', 'dcc-f15', 'bodega-f13', 'modern-gpu-f4', 'bodega-f10', 'chiplet-gym-f10', 'chiplet-gym-f9', 'chiplet-gym-f8', 'chiplet-gym-f7', 'kis-s-f2', 'kis-s-f3', 'uniference-f2', 'itersim-f3', 'hbf-eventlab-f10', 'hbf-eventlab-f11', 'laser-onn-f32', 'pcm-f7', 'evolving-workloads-f4', 'blockllm-f17', 'looppoint-f3', 'opencxd-f3', 'opencxd-f4'),
        'browse-validation': ('tensorbridge-f6', 'nexkv-f14', 'nexkv-f4', 'rill-f1', 'duet-f2', 'dram-cache-f6', 'dram-cache-f4', 'gpu-locality-f4', 'naviq-f5', 'mass-f8', 'mass-f7', 'mass-f6', 'tokensimv3-f10', 'tokensimv3-f9', 'tokensimv3-f7', 'mqns-f5', 'mqns-f4', 'memory-integration-f13', 'memory-integration-f12', 'memory-integration-f11', 'memory-integration-f10', 'memory-integration-f9', 'memory-integration-f8', 'memory-integration-f4', 'memory-integration-f3', 'memory-integration-f2', 'chipsim-f11', 'occamy-offload-f12', 'step-f8', 'virtuoso-f10', 'virtuoso-f9', 'virtuoso-f8', 'g-power-f5', 'g-power-f7', 'scale-tpu-f5', 'scale-tpu-f4', 'scale-tpu-f2', 'bodega-f7', 'sage-f10', 'sage-f7', 'sp2rint-f16', 'sp2rint-f15', 'sp2rint-f14', 'sp2rint-f13', 'sp2rint-f6', 'bpsf-f3', 'bpsf-f2', 'mage-f4', 'mage-f2', 'trace-f4', 'dicephy-f12', 'chassis-f10', 'tally-f5', 'rteaal-f20', 'omnisim-f8', 'uctrace-f7', 'modern-gpu-f5', 'nugget-f11', 'nugget-f8', 'nugget-f9', 'nugget-f10', 'nugget-f6', 'nugget-f7', 'nugget-f5', 'chiplet-gym-f11', 'itersim-f1', 'itersim-f10', 'itersim-f9', 'itersim-f8', 'laser-onn-f27', 'laser-onn-f24', 'straw-f4', 'laser-onn-f34', 'laser-onn-f35', 'pcm-f11', 'pcm-f6', 'straw-f2', 'thermal-f5', 'thermal-f6', 'looppoint-f10', 'looppoint-f7', 'looppoint-f6', 'looppoint-f9', 'assassyn-f15', 'looppoint-f5', 'looppoint-f8', 'looppoint-f11', 'looppoint-f12', 'redon-f4'),
        'browse-sensitivity-cards': ('agentfs-f15', 'agentfs-f13', 'agentfs-f12', 'agentfs-f11', 'agentfs-f10', 'agentfs-f9', 'agentfs-f8', 'agentfs-f7', 'agentfs-f3', 'tensorbridge-f13', 'tensorbridge-f12', 'qtss-f6', 'qtss-f4', 'fedsim-f5', 'nexkv-f12', 'nexkv-f11', 'nexkv-f10', 'nexkv-f9', 'nexkv-f3', 'duet-f13', 'duet-f8', 'vc-hbm-f3', 'vc-hbm-f2', 'dram-cache-f12', 'naviq-f6', 'naviq-f1', 'gem5-cimd-f4', 'tokensimv3-f16', 'tokensimv3-f13', 'mqns-f7', 'mqns-f6', 'xtask-f10', 'xtask-f9', 'xtask-f8', 'xtask-f7', 'vr-pipe-f21', 'vr-pipe-f11', 'pccheck-f14', 'pccheck-f13', 'pccheck-f12', 'revelator-f15', 'revelator-f7', 'revelator-f3', 'revelator-f2', 'netsparse-f22', 'netsparse-f18', 'netsparse-f17', 'netsparse-f16', 'netsparse-f15', 'netsparse-f10', 'diffuse-f12', 'diffuse-f11', 'diffuse-f10', 'cxlalloc-f11', 'cxlalloc-f10', 'cxlalloc-f9', 'cxlalloc-f8', 'cxlalloc-f7', 'loopfrog-f10', 'loopfrog-f9', 'loopfrog-f1', 'virtuoso-f3', 'virtuoso-f2', 'virtuoso-f21', 'virtuoso-f20', 'virtuoso-f19', 'virtuoso-f16', 'virtuoso-f13', 'ossim-f5', 'laser-onn-f31', 'laser-onn-f29', 'laser-onn-f28', 'laser-onn-f26', 'laser-onn-f25', 'laser-onn-f22', 'scale-tpu-f3', 'beyond-binary-f9', 'beyond-binary-f8', 'beyond-binary-f7', 'beyond-binary-f6', 'photofourier-f2', 'scale-sim-v3-f13', 'scale-sim-v3-f12', 'scale-sim-v3-f8', 'scale-sim-v3-f5', 'scale-sim-v3-f9', 'asterinas-f5', 'bodega-f8', 'grains-f17', 'sp2rint-f7', 'sp2rint-f5', 'sp2rint-f12', 'sp2rint-f10', 'sp2rint-f9', 'bpsf-f17', 'bpsf-f11', 'bpsf-f10', 'bpsf-f9', 'bpsf-f8', 'bpsf-f7', 'bpsf-f6', 'bpsf-f5', 'balboa-f10', 'bpsf-f13', 'bpsf-f12', 'dicephy-f20', 'dicephy-f19', 'dicephy-f18', 'dicephy-f17', 'dicephy-f16', 'dicephy-f15', 'dicephy-f14', 'dicephy-f13', 'dicephy-f10', 'dicephy-f9', 'dicephy-f5', 'chassis-f9', 'chassis-f8', 'chassis-f7', 'tally-f7', 'grains-f5', 'grains-f4', 'rteaal-f8', 'rteaal-f21', 'rteaal-f19', 'rteaal-f18', 'rteaal-f17', 'rteaal-f16', 'rteaal-f15', 'chime-f4', 'chime-f3', 'chime-f15', 'chime-f13', 'chime-f12', 'chime-f11', 'sage-f15', 'sage-f14', 'sage-f13', 'sage-f4', 'dcc-f10', 'dcc-f9', 'dcc-f8', 'vla-quantum-f14', 'vla-quantum-f13', 'vla-quantum-f11', 'vla-quantum-f10', 'vla-quantum-f6', 'uctrace-f8', 'bodega-f15', 'bodega-f14', 'bodega-f12', 'bodega-f11', 'bodega-f9', 'balboa-f4', 'dcra-f6', 'nugget-f4', 'dcra-f10', 'dcra-f11', 'obnocs-f14', 'obnocs-f12', 'obnocs-f13', 'dcra-f5', 'dcra-f7', 'sdr-rdma-f2', 'beyond-binary-f5', 'coaxial-f6', 'caraserve-f10', 'blockllm-f18', 'gnn-stream-f6', 'gnn-stream-f8', 'muchisim-f2', 'deepserve-f4', 'deepserve-f6', 'opencxd-f11', 'opencxd-f6', 'pipm-f10', 'xtra-f1', 'ldc-f7', 'crest-f2', 'pipm-f14', 'ldc-f12', 'redon-f7', 'xtra-f8', 'crest-f11', 'hmfs-f15', 'ldc-f6', 'vcxlgen-f14', 'vcxlgen-f15', 'hmfs-f13', 'crest-f16', 'hmfs-f14', 'crest-f18', 'fused3s-f6', 'ldc-f9', 'pipm-f15', 'pipm-f16', 'ldc-f10', 'hmfs-f9', 'xtra-f9', 'fix-f9', 'xtra-f10', 'fused3s-f5', 'vcxlgen-f12', 'hmfs-f12', 'xtra-f11', 'crest-f12', 'crest-f13', 'ldc-f14', 'hmfs-f11'),
        'browse-components-cards': ('agentfs-f14', 'agentfs-f2', 'tensorbridge-f14', 'tensorbridge-f11', 'tensorbridge-f1', 'qtss-f5', 'fedsim-f4', 'nexkv-f13', 'duet-f10', 'vc-hbm-f4', 'dram-cache-f9', 'dram-cache-f8', 'dram-cache-f7', 'foldsim-f14', 'foldsim-f13', 'foldsim-f11', 'foldsim-f10', 'naviq-f7', 'tokensimv3-f14', 'tokensimv3-f12', 'tokensimv3-f11', 'mqns-f10', 'mqns-f9', 'chipsim-f9', 'chipsim-f7', 'xtask-f3', 'vr-pipe-f23', 'vr-pipe-f20', 'vr-pipe-f18', 'vr-pipe-f9', 'vr-pipe-f7', 'vr-pipe-f6', 'vr-pipe-f1', 'acalsim-f10', 'acalsim-f9', 'terapool-f13', 'terapool-f12', 'terapool-f11', 'terapool-f10', 'terapool-f3', 'occamy-offload-f11', 'serverlessllm-f7', 'hydra-f6', 'hydra-f5', 'parallel-gpu-f7', 'parallel-gpu-f4', 'assertsolver-f3', 'q-pilot-f9', 'sandwich-f10', 'sandwich-f2', 'cheri-simt-f10', 'cheri-simt-f6', 'atr-f14', 'atr-f12', 'atr-f6', 'atr-f4', 'step-f13', 'revelator-f11', 'netsparse-f20', 'netsparse-f19', 'netsparse-f14', 'quartz-f17', 'quartz-f16', 'quartz-f1', 'loopfrog-f8', 'loopfrog-f7', 'streamtensor-f10', 'virtuoso-f1', 'virtuoso-f18', 'virtuoso-f17', 'virtuoso-f15', 'virtuoso-f14', 'g-power-f8', 'pydrofoil-f11', 'pydrofoil-f10', 'scale-sim-v3-f7', 'scale-sim-v3-f10', 'grains-f16', 'grains-f15', 'sage-f17', 'vtc-f2', 'dicephy-f8', 'dicephy-f23', 'dicephy-f21', 'dicephy-f3', 'rteaal-f7', 'chime-f14', 'photofourier-f11', 'photofourier-f10', 'sage-f18', 'dcc-f13', 'dcc-f12', 'dcc-f11', 'dcc-f2', 'vla-quantum-f12', 'vla-quantum-f9', 'vla-quantum-f8', 'vla-quantum-f7', 'uctrace-f4', 'uctrace-f6', 'uctrace-f5', 'balboa-f6', 'balboa-f5', 'vtc-f10', 'dcra-f9', 'dcra-f8', 'chiplet-gym-f3', 'chiplet-gym-f12', 'hi-carbon-f5', 'hi-carbon-f3', 'hi-carbon-f7', 'hi-carbon-f6', 'sdr-rdma-f13', 'sdr-rdma-f11', 'sdr-rdma-f10', 'itersim-f11', 'openrdma-f17', 'openrdma-f16', 'hbf-eventlab-f12', 'straw-f3', 'laser-onn-f33', 'pcm-f8', 'openrdma-f18', 'photofourier-f12', 'photofourier-f6', 'straw-f8', 'keyformer-f10', 'coaxial-f2', 'caraserve-f11', 'opencxd-f5', 'opencxd-f10', 'cxlclustersim-f6', 'isamore-f11', 'ldc-f2', 'ldc-f19', 'ldc-f18', 'ldc-f3', 'redon-f3', 'crest-f4', 'xtra-f2', 'crest-f3', 'pipm-f12', 'pipm-f5', 'pipm-f11', 'crest-f14', 'crest-f15', 'fused3s-f7', 'fused3s-f8', 'ldc-f8', 'vcxlgen-f13', 'fix-f8', 'pipm-f13', 'hmfs-f2', 'pipm-f4'),
        'browse-cost-cards': ('agentfs-f16', 'duet-f14', 'duet-f11', 'duet-f9', 'dram-cache-f13', 'dram-cache-f11', 'dram-cache-f10', 'dram-cache-f5', 'gpu-locality-f3', 'foldsim-f16', 'foldsim-f15', 'foldsim-f12', 'foldsim-f9', 'mass-f13', 'mass-f12', 'mass-f11', 'mass-f10', 'mass-f9', 'tokensimv3-f15', 'chipsim-f10', 'chipsim-f6', 'xtask-f11', 'xtask-f5', 'xtask-f4', 'xtask-f1', 'vr-pipe-f22', 'vr-pipe-f19', 'vr-pipe-f17', 'vr-pipe-f16', 'vr-pipe-f10', 'vr-pipe-f8', 'vr-pipe-f5', 'acalsim-f11', 'acalsim-f3', 'terapool-f9', 'occamy-offload-f10', 'occamy-offload-f9', 'occamy-offload-f8', 'occamy-offload-f7', 'serverlessllm-f12', 'serverlessllm-f11', 'serverlessllm-f10', 'serverlessllm-f6', 'hydra-f20', 'hydra-f19', 'hydra-f18', 'hydra-f17', 'hydra-f16', 'hydra-f15', 'hydra-f13', 'hydra-f12', 'hydra-f10', 'hydra-f3', 'hydra-f2', 'parallel-gpu-f6', 'parallel-gpu-f5', 'assertsolver-f5', 'assertsolver-f4', 'q-pilot-f16', 'q-pilot-f15', 'q-pilot-f14', 'q-pilot-f13', 'q-pilot-f12', 'q-pilot-f11', 'sandwich-f11', 'sandwich-f9', 'sandwich-f8', 'sandwich-f7', 'sandwich-f4', 'sandwich-f3', 'cheri-simt-f14', 'cheri-simt-f13', 'cheri-simt-f12', 'cheri-simt-f11', 'atr-f15', 'atr-f13', 'atr-f11', 'atr-f10', 'atr-f1', 'step-f21', 'step-f20', 'step-f19', 'step-f17', 'step-f15', 'step-f14', 'step-f12', 'step-f10', 'step-f9', 'pccheck-f11', 'pccheck-f10', 'pccheck-f9', 'pccheck-f8', 'pccheck-f2', 'pccheck-f1', 'revelator-f18', 'revelator-f17', 'revelator-f16', 'revelator-f14', 'revelator-f13', 'revelator-f12', 'netsparse-f21', 'netsparse-f13', 'netsparse-f12', 'cxlalloc-f12', 'cxl0-f5', 'quartz-f15', 'quartz-f14', 'quartz-f13', 'loopfrog-f6', 'streamtensor-f9', 'virtuoso-f12', 'virtuoso-f11', 'g-power-f6', 'ossim-f6', 'laser-onn-f30', 'laser-onn-f23', 'pydrofoil-f14', 'pydrofoil-f13', 'pydrofoil-f9', 'photofourier-f8', 'scale-sim-v3-f15', 'scale-sim-v3-f3', 'asterinas-f6', 'grains-f20', 'grains-f19', 'grains-f14', 'grains-f13', 'grains-f18', 'pcm-f5', 'balboa-f8', 'balboa-f7', 'sp2rint-f11', 'vtc-f1', 'balboa-f11', 'zkflex-f8', 'chime-f16', 'sage-f16', 'dcc-f14', 'vla-quantum-f15', 'vla-quantum-f2', 'bodega-f16', 'vtc-f9', 'nugget-f2', 'nugget-f3', 'dcra-f4', 'sdr-rdma-f3', 'ras-cache-f8', 'ras-cache-f7', 'sdr-rdma-f12', 'sdr-rdma-f9', 'itersim-f5', 'kis-s-f4', 'itersim-f7', 'itersim-f6', 'openrdma-f15', 'hbf-eventlab-f9', 'hbf-eventlab-f7', 'pcm-f9', 'pcm-f10', 'openrdma-f14', 'openrdma-f13', 'openrdma-f12', 'photofourier-f13', 'photofourier-f7', 'optical-sensing-f4', 'straw-f9', 'sdr-rdma-f14', 'sdr-rdma-f15', 'sdr-rdma-f16', 'evolving-workloads-f5', 'muchisim-f3', 'muchisim-f4', 'opencxd-f12', 'isamore-f12', 'isamore-f10', 'hmfs-f7', 'looppoint-f1', 'assassyn-f12', 'assassyn-f13', 'hypas-f6', 'hypas-f5', 'ldc-f11', 'redon-f10', 'xtra-f12', 'ldc-f13', 'redon-f8', 'hmfs-f8', 'fix-f7', 'hmfs-f10', 'assassyn-f17', 'redon-f11', 'assassyn-f16', 'vcxlgen-f11', 'fix-f10', 'redon-f9', 'assassyn-f11'),
    }
    for legacy in ("browse-components", "browse-cost", "browse-sensitivity"):
        assert f'<a id="{legacy}"></a>' in exp
        assert f"](#{legacy}-cards)" in exp
    for fragment, anchors in thumbnail_groups.items():
        assert f'](#{fragment})' in exp
        sections = [exp.split(f'<a id="{fragment}"></a>')[1].split('<a id=')[0]]
        continued = f'<a id="{fragment}-continued"></a>'
        if continued in exp:
            sections.append(exp.split(continued)[1].split('<a id=')[0])
        group = '\n'.join(sections)
        assert group.count('<img ') == len(anchors)
        assert all(f'[读法](#{anchor})' in group for anchor in anchors)
        for section in sections:
            rows = section.splitlines()
            header = rows.index('|---|---|')
            last_image = max(i for i, row in enumerate(rows) if '<img ' in row)
            assert all('<img ' in row and row.startswith('| ') and row.endswith(' |')
                       for row in rows[header + 1:last_image + 1])
            assert '[返回图册分组](#browse-experiments)' in section
    navigation = exp.split('<a id="choose-by-data"></a>')[1].split('<a id="looppoint-f5"></a>')[0]
    assert exp.index('<a id="browse-experiments"></a>') < exp.index('<a id="choose-by-data"></a>') < exp.index('## 原图卡：')
    assert exp.count('<a id="按问题选图"></a>') == 1
    card_anchors = re.findall(r'<a id="([^"]+)"></a>\n## 原图卡：', exp)
    assert len(card_anchors) == len(figures)
    assert all(f'](#{anchor})' in navigation for anchor in card_anchors), 'Data index must reach every displayed figure card'
    assert exp.count('**可直接看原图** · [返回选图索引]') == len(figures)
    before, after = exp.split('<a id="source-only-cases"></a>')
    assert len(re.findall(r'!\[', before)) == len(figures)
    assert not re.search(r'!\[|<img ', after), 'Source-only cases must not imply local images'
    thumbnails = re.findall(r'<img src="([^"]+)" alt="([^"]+)" width="(\d+)">', design)
    full_design_assets = re.findall(r'!\[[^\]]*\]\(([^)]+)\)', design)
    thumbnail_assets = [src for src, _, _ in thumbnails]
    assert len(thumbnail_assets) == len(set(thumbnail_assets)), 'Duplicate design thumbnail'
    assert set(thumbnail_assets) == set(full_design_assets), 'Every full design card needs a thumbnail, and vice versa'
    purpose_groups = {
        'browse-hardware-tool': ('arxiv-2026-tensorbridge-F3', 'arxiv-2026-nexkv-F1', 'arxiv-2025-chipsim-F1', 'arxiv-2024-chiplet-gym-F4', 'arxiv-2024-chiplet-gym-F6', 'arxiv-2026-itersim-F2', 'arxiv-2026-hbf-eventlab-F1', 'arxiv-2026-hbf-eventlab-F2', 'ispass-2024-muchisim-F1', 'mascots-2025-opencxd-F1', 'mascots-2025-opencxd-F7', 'iiswc-2026-cxlclustersim-F1', 'dac-2026-zkflex-F4', 'arxiv-2511.15503v5-dcc-F5', 'arxiv-2511.15503v5-dcc-F3', 'arxiv-2511.15503v5-dcc-F4', 'micro-2025-quartz-F7', 'isca-2025-assassyn-F2', 'micro-2025-quartz-F3', 'isca-2025-assassyn-F3', 'isca-2026-dicephy-F1'),
        'browse-structure': ('arxiv-2026-tensorbridge-F10', 'arxiv-2026-tensorbridge-F8', 'arxiv-2026-tensorbridge-F5', 'arxiv-2026-qtss-F3', 'arxiv-2026-fedsim-F2', 'arxiv-2026-nexkv-F7', 'arxiv-2026-nexkv-F6', 'arxiv-2026-nexkv-F2', 'arxiv-2026-duet-F7', 'arxiv-2026-duet-F5', 'arxiv-2026-duet-F3', 'arxiv-2026-verti-channel-hbm-F1', 'arxiv-2023-dram-cache-F2', 'arxiv-2026-gpu-locality-F1', 'arxiv-2026-foldsim-F5', 'arxiv-2026-naviq-F4', 'hpca-2025-vrpipe-F12', 'arxiv-2026-terapool-F6', 'arxiv-2026-terapool-F5', 'arxiv-2026-terapool-F2', 'arxiv-2026-terapool-F1', 'arxiv-2025-occamy-offload-F2', 'arxiv-2025-occamy-offload-F1', 'arxiv-2024-serverlessllm-F1', 'arxiv-2026-hydra-F1', 'arxiv-2023-obnocs-F5', 'arxiv-2025-scalesim-v3-F4', 'atc2025-asterinas-F4', 'atc2025-asterinas-F1', 'arxiv-2606.26468v1-grains-F3', 'arxiv-2024-chiplet-gym-F1', 'micro-2025-modern-gpu-F3', 'arxiv-2023-obnocs-F4', 'arxiv-2023-obnocs-F9', 'arxiv-2023-obnocs-F1', 'arxiv-2023-obnocs-F2', 'arxiv-2023-dcra-F1', 'arxiv-2023-dcra-F12', 'arxiv-2023-dcra-F3', 'arxiv-2023-dcra-F2', 'arxiv-2024-chiplet-gym-F2', 'arxiv-2023-hi-carbon-F4', 'arxiv-2023-hi-carbon-F2', 'arxiv-2023-ras-cache-F2', 'arxiv-2026-openrdma-F3', 'arxiv-2026-openrdma-F2', 'arxiv-2022-photofourier-F5', 'arxiv-2025-sdr-rdma-F1', 'arxiv-2026-beyond-binary-F1', 'arxiv-2023-coaxial-F4', 'arxiv-2026-evolving-workloads-F2', 'arxiv-2024-caraserve-F6', 'atc-2025-deepserve-F1', 'micro-2025-lvm-F7', 'micro-2025-netsparse-F11', 'asplos-2026-naylor-F9', 'micro-2025-columndisturb-F3', 'isca-2026-loadeddice-F3', 'arxiv-2504.03732v4-sage-F11', 'todaes-2026-redon-F13', 'arxiv-2508.02007v2-revelator-F4', 'micro-2025-loopfrog-F5', 'micro-2025-netsparse-F6', 'micro-2025-atr-F9', 'isca-2026-dicephy-F11', 'asplos-2026-crest-F5', 'micro-2025-atr-F7', 'arxiv-2504.03732v4-sage-F12', 'arxiv-2504.17584v2-chime-F6', 'dac-2024-qpilot-F2', 'asplos-2026-cxlmodel-F4', 'micro-2025-netsparse-F5', 'dac-2026-sandwich-F6', 'asplos-2026-crest-F8', 'arxiv-2606.26468v1-grains-F6', 'micro-2025-loopfrog-F3', 'micro-2025-loopfrog-F4', 'sosp-2026-xtra-F4', 'asplos-2026-pipm-F1', 'asplos-2026-vcxlgen-F3', 'asplos-2026-pipm-F6', 'eurosys-2026-ldc-F4', 'socc-2025-hmfs-F3', 'sosp-2026-xtra-F3', 'isca-2025-assassyn-F10', 'eurosys-2026-ldc-F1', 'micro-2025-netsparse-F4'),
        'browse-flow': ('arxiv-2026-tensorbridge-F9', 'arxiv-2026-tensorbridge-F7', 'arxiv-2026-tensorbridge-F4', 'arxiv-2026-qtss-F2', 'arxiv-2026-qtss-F1', 'arxiv-2026-nexkv-F5', 'arxiv-2026-rill-F2', 'arxiv-2026-duet-F6', 'arxiv-2026-duet-F4', 'arxiv-2023-dram-cache-F1', 'arxiv-2026-gpu-locality-F2', 'arxiv-2026-foldsim-F4', 'arxiv-2025-mass-ladder-F5', 'arxiv-2025-mass-ladder-F4', 'hpca-2025-vrpipe-F14', 'hpca-2025-vrpipe-F4', 'hpca-2025-vrpipe-F2', 'arxiv-2026-terapool-F8', 'arxiv-2026-terapool-F7', 'arxiv-2026-terapool-F4', 'arxiv-2025-occamy-offload-F4', 'arxiv-2024-serverlessllm-F3', 'arxiv-2024-serverlessllm-F2', 'arxiv-2026-hydra-F7', 'arxiv-2026-hydra-F4', 'arxiv-2025-scalesim-v3-F2', 'arxiv-2025-scalesim-v3-F11', 'atc2025-asterinas-F2', 'arxiv-2504.03732v4-sage-F9', 'arxiv-2504.03732v4-sage-F6', 'arxiv-2504.03732v4-sage-F3', 'arxiv-2606.26468v1-grains-F2', 'arxiv-2606.26468v1-grains-F12', 'arxiv-2606.26468v1-grains-F11', 'arxiv-2606.26468v1-grains-F10', 'arxiv-2606.26468v1-grains-F9', 'arxiv-2504.17584v2-chime-F1', 'arxiv-2504.17584v2-chime-F10', 'arxiv-2504.17584v2-chime-F9', 'osdi2026-balboa-F2', 'arxiv-2026-openrdma-F6', 'arxiv-2024-chiplet-gym-F5', 'arxiv-2023-ras-cache-F3', 'arxiv-2026-hbf-eventlab-F8', 'arxiv-2025-sdr-rdma-F5', 'arxiv-2026-hbf-eventlab-F3', 'arxiv-2026-openrdma-F4', 'arxiv-2025-laser-onn-training-F19', 'arxiv-2025-laser-onn-training-F18', 'arxiv-2025-laser-onn-training-F17', 'arxiv-2026-openrdma-F1', 'arxiv-2022-photofourier-F9', 'arxiv-2022-photofourier-F3', 'arxiv-2022-photofourier-F4', 'arxiv-2022-optical-sensing-F1', 'arxiv-2025-sdr-rdma-F7', 'arxiv-2026-beyond-binary-F4', 'arxiv-2024-keyformer-F6', 'arxiv-2024-caraserve-F8', 'arxiv-2024-caraserve-F7', 'tcad-2025-thermal-F4', 'grades-nda-2025-gnn-stream-F3', 'atc-2025-deepserve-F2', 'ipdps2026-vla-quantum-F1', 'ics-2025-fused3s-F4', 'arxiv-2508.02007v2-revelator-F6', 'arxiv-2504.03732v4-sage-F5', 'arxiv-2508.02007v2-revelator-F8', 'micro-2025-netsparse-F1', 'micro-2025-quartz-F4', 'asplos-2026-step-F6', 'micro-2025-quartz-F6', 'micro-2025-loopfrog-F2', 'micro-2025-streamtensor-F8', 'micro-2025-stackengine-F1', 'asplos-2026-step-F3', 'dac-2026-sandwich-F1', 'ics-2025-fused3s-F3', 'isca-2026-dicephy-F2', 'micro-2025-netsparse-F8', 'micro-2025-quartz-F9', 'isca-2026-dicephy-F6', 'micro-2025-quartz-F10', 'arxiv-2504.17584v2-chime-F7', 'dac-2026-trace-F3', 'isca-2025-assassyn-F7', 'isca-2025-assassyn-F5', 'isca-2025-assassyn-F8', 'eurosys-2026-fix-F4', 'asplos-2026-naylor-F8', 'dac-2026-trace-F2', 'isca-2026-dicephy-F4', 'todaes-2026-redon-F2', 'ics-2025-fused3s-F2', 'ipdps2026-vla-quantum-F4', 'asplos-2026-crest-F9', 'todaes-2026-redon-F5', 'micro-2025-streamtensor-F5', 'micro-2025-streamtensor-F1'),
        'browse-software-cards': ('arxiv-2026-agentfs-F4', 'arxiv-2026-agentfs-F1', 'arxiv-2026-naviq-F3', 'iiswc-2026-memory-integration-F14', 'ipdps2025-xtask-F2', 'arxiv-2024-serverlessllm-F5', 'asplos-2026-step-F18', 'atc2025-asterinas-F3', 'arxiv-2511.15503v5-dcc-F6', 'arxiv-2511.15503v5-dcc-F7', 'arxiv-2026-hbf-eventlab-F5', 'arxiv-2026-pcm-F3', 'tcad-2025-thermal-F2', 'arxiv-2024-blockllm-F1', 'asplos-2026-isamore-F1', 'asplos-2026-isamore-F13', 'asplos-2026-isamore-F6', 'asplos-2026-isamore-F8', 'asplos-2026-isamore-F9', 'asplos-2026-isamore-F3', 'asplos-2026-isamore-F4', 'micro-2025-streamtensor-F7', 'asplos-2025-fusion-F4', 'asplos-2025-chassis-F4', 'asplos-2026-compass-F1', 'dac-2025-rights-F1', 'dac-2025-mage-F3', 'asplos-2026-radshield-F3', 'dac-2026-hypas-F3', 'asplos-2025-chassis-F1', 'asplos-2025-pccheck-F7', 'asplos-2025-pccheck-F5', 'micro-2025-streamtensor-F3', 'asplos-2025-tally-F4', 'ipdps2026-uctrace-F1', 'dac-2026-trace-F1', 'asplos-2025-tally-F1', 'asplos-2025-fusion-F2', 'asplos-2025-tally-F3', 'dac-2026-hypas-F2', 'dac-2026-hypas-F1', 'eurosys-2026-fix-F6', 'eurosys-2026-fix-F1', 'asplos-2025-fusion-F3', 'asplos-2025-chassis-F3', 'ipdps2026-uctrace-F2', 'dac-2026-sandwich-F5', 'eurosys-2026-fix-F5',),
        'browse-state-cards': ('arxiv-2026-agentfs-F6', 'arxiv-2026-agentfs-F5', 'arxiv-2026-foldsim-F6', 'arxiv-2026-tokensim-v3-F4', 'hpca-2025-vrpipe-F15', 'hpca-2025-vrpipe-F13', 'arxiv-2025-occamy-offload-F6', 'arxiv-2025-occamy-offload-F5', 'arxiv-2025-occamy-offload-F3', 'arxiv-2024-serverlessllm-F4', 'arxiv-2026-hydra-F9', 'arxiv-2026-hydra-F8', 'ecoop-2025-pydrofoil-F8', 'arxiv-2026-beyond-binary-F2', 'arxiv-2026-beyond-binary-F3', 'arxiv-2025-scalesim-v3-F6', 'arxiv-2606.26468v1-grains-F8', 'arxiv-2606.26468v1-grains-F1', 'arxiv-2606.26468v1-grains-F7', 'asplos-2026-rteaal-F22', 'asplos-2026-rteaal-F23', 'arxiv-2504.17584v2-chime-F5', 'arxiv-2504.17584v2-chime-F2', 'arxiv-2504.17584v2-chime-F8', 'arxiv-2504.03732v4-sage-F8', 'osdi2026-vtc-F3', 'osdi2026-vtc-F5', 'osdi2026-vtc-F12', 'osdi2026-vtc-F11', 'osdi2026-vtc-F6', 'osdi2026-vtc-F7', 'osdi2026-vtc-F8', 'osdi2026-bodega-F3', 'osdi2026-bodega-F2', 'osdi2026-balboa-F3', 'micro-2025-modern-gpu-F2', 'arxiv-2026-openrdma-F9', 'arxiv-2026-openrdma-F10', 'arxiv-2026-openrdma-F11', 'arxiv-2026-openrdma-F8', 'arxiv-2026-openrdma-F7', 'arxiv-2026-openrdma-F5', 'arxiv-2025-sdr-rdma-F4', 'arxiv-2025-sdr-rdma-F8', 'arxiv-2025-sdr-rdma-F6', 'arxiv-2026-hbf-eventlab-F6', 'arxiv-2026-hbf-eventlab-F4', 'arxiv-2025-straw-F6', 'arxiv-2025-straw-F7', 'arxiv-2024-keyformer-F2', 'arxiv-2026-evolving-workloads-F3', 'arxiv-2024-blockllm-F6', 'asplos-2026-rteaal-F14', 'micro-2025-cxlnic-F8', 'micro-2025-lvm-F5', 'asplos-2026-rteaal-F12', 'asplos-2026-cxlalloc-F2', 'micro-2025-netsparse-F9', 'asplos-2026-crest-F10', 'socc-2025-hmfs-F4', 'arxiv-2508.02007v2-revelator-F1', 'micro-2025-netsparse-F7', 'micro-2025-cxlnic-F5', 'micro-2025-cxlnic-F6', 'micro-2025-lvm-F4', 'sosp-2026-xtra-F5', 'asplos-2026-cxlmodel-F1', 'asplos-2026-vcxlgen-F4', 'micro-2025-lvm-F8', 'asplos-2026-crest-F7', 'asplos-2026-crest-F6', 'socc-2025-hmfs-F6', 'asplos-2026-vcxlgen-F6', 'asplos-2026-pipm-F9', 'asplos-2026-cxlalloc-F4', 'arxiv-2507.00254v3-bpsf-F4', 'asplos-2026-cxlalloc-F6', 'asplos-2026-rteaal-F13', 'socc-2025-hmfs-F5', 'micro-2025-atr-F3'),
        'browse-simulation-cards': ('arxiv-2026-fedsim-F1', 'arxiv-2023-dram-cache-F3', 'arxiv-2026-foldsim-F7', 'arxiv-2026-foldsim-F3', 'arxiv-2026-naviq-F2', 'arxiv-2026-gem5-cimd-F2', 'arxiv-2025-mass-ladder-F3', 'arxiv-2026-tokensim-v3-F3', 'arxiv-2026-tokensim-v3-F1', 'arxiv-2025-mqns-F3', 'arxiv-2025-mqns-F1', 'iiswc-2026-memory-integration-F7', 'iiswc-2026-memory-integration-F6', 'iiswc-2026-memory-integration-F5', 'iiswc-2026-memory-integration-F1', 'arxiv-2025-chipsim-F5', 'arxiv-2025-chipsim-F4', 'arxiv-2025-chipsim-F3', 'arxiv-2025-chipsim-F2', 'arxiv-2026-acalsim-F6', 'arxiv-2026-acalsim-F5', 'arxiv-2026-acalsim-F4', 'arxiv-2026-acalsim-F2', 'arxiv-2026-acalsim-F1', 'arxiv-2025-parallel-gpu-F3', 'arxiv-2025-parallel-gpu-F2', 'dac-2026-gpower-F3', 'dac-2026-gpower-F4', 'arxiv-2026-ossim-F4', 'arxiv-2026-ossim-F3', 'arxiv-2026-ossim-F2', 'arxiv-2026-ossim-F1', 'ecoop-2025-pydrofoil-F4', 'ecoop-2025-pydrofoil-F1', 'wcet-2023-processor-timing-F2', 'arxiv-2026-scalesim-tpu-F1', 'atc2025-asterinas-F8', 'arxiv-2020-gem5-20-F3', 'arxiv-2020-gem5-20-F4', 'arxiv-2020-gem5-20-F5', 'arxiv-2023-ramulator2-F1', 'arxiv-2025-kis-s-F1', 'arxiv-2026-uniference-F1', 'arxiv-2026-itersim-F4', 'arxiv-2026-pcm-F4', 'iiswc-2026-cxlclustersim-F3', 'iiswc-2026-cxlclustersim-F4', 'ispass-2026-gem5-reproducible-F2', 'asplos-2025-virtuoso-F7', 'micro-2025-omnisim-F3', 'asplos-2026-vcxlgen-F8', 'asplos-2026-vcxlgen-F5', 'taco-2026-looppoint-F2', 'isca-2025-assassyn-F9', 'asplos-2025-virtuoso-F4', 'asplos-2025-virtuoso-F5', 'asplos-2025-virtuoso-F6', 'micro-2025-omnisim-F2', 'micro-2025-omnisim-F7'),
    }
    browse = design.split('<a id="browse-design"></a>')[1].split('按名称找：')[0]
    for fragment, assets in purpose_groups.items():
        assert f'](#{fragment})' in browse
        sections = [browse.split(f'<a id="{fragment}"></a>')[1].split('<a id=')[0]]
        continued = f'<a id="{fragment}-continued"></a>'
        if continued in browse:
            sections.append(browse.split(continued)[1].split('<a id=')[0])
        section = '\n'.join(sections)
        assert section.count('<img ') == len(assets)
        assert all(f'/assets/{asset}-' in section for asset in assets)
        for section in sections:
            rows = section.splitlines()
            header = rows.index('|---|---|')
            last_image = max(i for i, row in enumerate(rows) if '<img ' in row)
            assert all(row.startswith('| ') and row.endswith(' |')
                       for row in rows[header + 1:last_image + 1]), 'Design thumbnails must remain in a continuous Markdown table'


    from PIL import Image
    for src, alt, width in thumbnails:
        assert alt.strip() and int(width) == 240
        dest = (ROOT / 'docs' / src).resolve()
        assert dest.parent == (ROOT / 'gallery/assets').resolve()
        assert f']({src})' in design, 'Thumbnail must reuse a full card image'
        with Image.open(dest) as im:
            im.verify()
    assert len(re.findall(r'!\[', design)) == 394
    assert len(re.findall(r'^## \d+\.', exp, re.M)) == 7
    assert len(re.findall(r'^## \d+\.', design, re.M)) == 146
    print(f'Reading tracks: {links} local links/anchors valid; {len(figures)} experimental images + 7 source-only cases; {design_cards} published-image design cards across {design_cases} cases; {len(thumbnails)} decodable linked thumbnails.')


if __name__ == '__main__':
    check()
