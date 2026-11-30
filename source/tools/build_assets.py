# -*- coding: utf-8 -*-
"""小灰100%！ 素材构建脚本 — 从原图重新生成游戏内资源.

原图 (source/art/)  ->  游戏资源 (gfx/)

现有游戏资源的真实规格（已按实际 DDS 头核对）：
    事件图        原图 1536x512 -> 450x150   PNG
    建筑图标      原图 512x512  -> 544x544   DDS / DXT5 / 单 mipmap
    科技图标      原图 512x512  -> 416x416   DDS / DXT5 / 单 mipmap
    舰船组件      原图 512x512  -> 54x54     PNG

用法:
    pip install Pillow
    python source/tools/build_assets.py            # 生成全部
    python source/tools/build_assets.py --check    # 只校验 gfx 引用完整性

说明:
    DDS 编码需要 texconv (DirectXTex)。放在 source/tools/texconv.exe 即可自动识别。
    若没有 texconv，PNG 目标照常生成，DDS 目标会跳过并提示。
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys

try:
    from PIL import Image
except ImportError:
    sys.exit('需要 Pillow:  pip install Pillow')

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ART = os.path.join(ROOT, 'source', 'art')
GFX = os.path.join(ROOT, 'gfx')

# ---------- 规格（与现有成品一致，勿随意改动）----------
SPEC = {
    'events':       {'size': (450, 150), 'out': ('gfx', 'event_pictures'), 'ext': '.png'},
    'buildings':    {'size': (544, 544), 'out': ('gfx', 'interface', 'icons', 'buildings'), 'ext': '.dds'},
    'technologies': {'size': (416, 416), 'out': ('gfx', 'interface', 'icons', 'technologies'), 'ext': '.dds'},
    'ship_parts':   {'size': (54, 54), 'out': ('gfx', 'ship_parts'), 'ext': '.png'},
}


def find_texconv() -> str | None:
    exe = shutil.which('texconv')
    if exe:
        return exe
    for cand in (
        os.path.join(ROOT, 'source', 'tools', 'texconv.exe'),
        os.path.join(ROOT, 'tools', 'texconv.exe'),
    ):
        if os.path.isfile(cand):
            return cand
    return None


TEXCONV = find_texconv()


def resize(src: str, size: tuple[int, int]) -> Image.Image:
    im = Image.open(src)
    if im.mode != 'RGBA':
        im = im.convert('RGBA')
    if im.size != size:
        im = im.resize(size, Image.LANCZOS)
    return im


def to_dds(png_path: str) -> bool:
    """PNG -> DDS (BC3/DXT5, 单 mipmap)。原地生成同名 .dds。"""
    if not TEXCONV:
        return False
    d = os.path.dirname(png_path)
    stem = os.path.splitext(os.path.basename(png_path))[0]
    cmd = [TEXCONV, '-f', 'BC3_UNORM', '-m', '1', '-y', '-o', d, os.path.basename(png_path)]
    r = subprocess.run(cmd, cwd=d, capture_output=True, text=True)
    produced = os.path.join(d, stem + '.dds')
    if os.path.exists(produced):
        return True
    msg = (r.stderr or r.stdout or '').strip().splitlines()
    print('    [texconv 失败] %s' % (msg[-1] if msg else '未知错误'))
    return False


def build_group(name: str) -> tuple[int, int]:
    spec = SPEC[name]
    src_dir = os.path.join(ART, name)
    out_dir = os.path.join(ROOT, *spec['out'])
    if not os.path.isdir(src_dir):
        print('  跳过（无原图目录）: %s' % src_dir)
        return 0, 0
    os.makedirs(out_dir, exist_ok=True)
    ok = skipped = 0
    for f in sorted(os.listdir(src_dir)):
        if not f.lower().endswith(('.png', '.jpg')):
            continue
        stem = os.path.splitext(f)[0]
        im = resize(os.path.join(src_dir, f), spec['size'])
        if spec['ext'] == '.png':
            im.save(os.path.join(out_dir, f), 'PNG', optimize=True)
            print('  %-46s -> %dx%d png' % (name + '/' + f, *spec['size']))
            ok += 1
        else:
            tmp_png = os.path.join(out_dir, stem + '.png')
            im.save(tmp_png, 'PNG')
            if to_dds(tmp_png):
                os.remove(tmp_png)
                print('  %-46s -> %dx%d dds' % (name + '/' + stem, *spec['size']))
                ok += 1
            else:
                print('  %-46s -> png 保留（缺 texconv）' % (name + '/' + stem))
                skipped += 1
    return ok, skipped


def check_references() -> bool:
    """检查每个 .gfx 声明的 texturefile 是否真实存在。"""
    iface = os.path.join(ROOT, 'interface')
    ok = True
    total = 0
    for g in sorted(os.listdir(iface)):
        if not g.endswith('.gfx'):
            continue
        text = open(os.path.join(iface, g), encoding='utf-8-sig', errors='replace').read()
        for m in re.finditer(r'texturefile\s*=\s*"([^"]+)"', text, re.I):
            total += 1
            rel = m.group(1).replace('\\', '/')
            p = os.path.join(ROOT, *rel.split('/'))
            if os.path.exists(p):
                print('  [ok]   %s' % rel)
            else:
                print('  [缺失] %-45s <- %s' % (rel, g))
                ok = False
    print('\n共 %d 条 texturefile 引用' % total)
    return ok


def main() -> None:
    ap = argparse.ArgumentParser(description='小灰100%！素材构建')
    ap.add_argument('--check', action='store_true', help='只校验 gfx 资源引用')
    ap.add_argument('--only', choices=sorted(SPEC), help='只构建某一类')
    args = ap.parse_args()

    if args.check:
        print('=== 校验 gfx 引用 ===')
        ok = check_references()
        print('结果:', '全部通过' if ok else '存在问题')
        sys.exit(0 if ok else 1)

    print('原图目录:', ART)
    print('输出目录:', GFX)
    print('texconv :', TEXCONV or '未找到（DDS 将跳过，改为输出 PNG）')
    print()
    groups = [args.only] if args.only else list(SPEC)
    tot_ok = tot_skip = 0
    for g in groups:
        print('=== %s ===' % g)
        a, b = build_group(g)
        tot_ok += a
        tot_skip += b
    print()
    print('完成: 生成 %d 个，跳过 %d 个' % (tot_ok, tot_skip))


if __name__ == '__main__':
    main()
