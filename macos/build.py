#!/usr/bin/env python3
"""macOS 編の index.html を組み立てる。

src/src.html の %%JPG%% を、リポジトリ直下の src/blueprint.b64(Windows 編と共通の画像)で置き換える。
"""
from pathlib import Path

here = Path(__file__).resolve().parent
src = (here / 'src' / 'src.html').read_text(encoding='utf-8')
b64 = (here.parent / 'src' / 'blueprint.b64').read_text(encoding='utf-8').strip()
assert src.count('%%JPG%%') == 1, 'placeholder %%JPG%% must appear exactly once'
(here / 'index.html').write_text(src.replace('%%JPG%%', b64), encoding='utf-8')
print('wrote', here / 'index.html')
