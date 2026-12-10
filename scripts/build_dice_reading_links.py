"""Maintain only DICE PHY's Markdown exercise links; leave assets and captions intact."""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INTRO = '[独立读图练习：从 flit 追到封包，再辨认时间口径](../../docs/reading-dicephy-figures.md)'
LINKS = {
    6: '只知道单个 flit，能否推出整个缓存行上链的字节数？先到 [F11](#f11) 找封包组成，再自行核算。',
    11: '回到 [F6](#f6) 核对每个 flit 的组成，再做[封包字节与时间口径练习](../../docs/reading-dicephy-figures.md)。封包字节账不等于吞吐：还须区分反馈、空闲与重传等条件。',
}


def render(text):
    text, n = re.subn(r'\[独立读图练习：[^\]]+\]\(../../docs/reading-dicephy-figures.md\)', INTRO, text)
    if n != 1:
        raise ValueError('Expected one DICE reading exercise entry')
    for number, prose in LINKS.items():
        start, end = f'<!-- dice-reading-f{number}:start -->', f'<!-- dice-reading-f{number}:end -->'
        block = f'{start}\n\n{prose}\n\n{end}'
        if start in text:
            text, n = re.subn(re.escape(start) + r'.*?' + re.escape(end), lambda _: block, text, flags=re.S)
            if n != 1:
                raise ValueError('Duplicate DICE reading block')
        else:
            heading = f'## F{number}\n'
            if text.count(heading) != 1:
                raise ValueError('Expected one figure heading')
            text = text.replace(heading, heading + '\n' + block + '\n')
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    path = ROOT / 'gallery/papers/isca-2026-dicephy.md'
    old = path.read_text()
    new = render(old)
    if args.check:
        if old != new:
            raise SystemExit('DICE reading links are stale')
        print('DICE reading links are current.')
    else:
        path.write_text(new)


if __name__ == '__main__':
    main()
