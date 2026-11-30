# -*- coding: utf-8 -*-
"""生成给 Gemini 审核用的单文件合集：目录树 + 全部逻辑代码 + 中文翻译。"""
import os, re, glob

ROOT = r'C:\Users\Admin\Desktop\xiaohui_100'
OUT = os.path.join(ROOT, 'REVIEW_PACK.md')

SKIP_DIRS = {'.git', 'source', 'node_modules', '__pycache__', '.idea', '.vscode'}
SKIP_FILES = {'REVIEW_PACK.md', '.gitignore', '.gitattributes'}
BINARY_EXT = {'.png', '.dds', '.jpg', '.jpeg', '.webp', '.ico'}


def rel(p):
    return os.path.relpath(p, ROOT).replace('\\', '/')


def build_tree():
    """生成 ASCII 目录树。"""
    lines = ['xiaohui_100/']

    def walk(d, prefix=''):
        entries = []
        try:
            names = sorted(os.listdir(d))
        except PermissionError:
            return
        for n in names:
            if n in SKIP_DIRS or n in SKIP_FILES:
                continue
            full = os.path.join(d, n)
            if os.path.isdir(full):
                entries.append((n, full, True))
            elif os.path.splitext(n)[1].lower() not in BINARY_EXT:
                entries.append((n, full, False))
        for i, (n, full, is_dir) in enumerate(entries):
            last = (i == len(entries) - 1)
            lines.append(prefix + ('└── ' if last else '├── ') + n + ('/' if is_dir else ''))
            if is_dir:
                walk(full, prefix + ('    ' if last else '│   '))

    walk(ROOT)
    return '\n'.join(lines)


# ---------- 代码文件分类 ----------
CODE_ORDER = [
    ('descriptor.mod', '模组描述文件'),
    ('xiaohui_100.mod', '手动安装描述文件'),
]

CATEGORIES = [
    ('common/on_actions', '开局钩子 / 周期脉冲（核心入口）'),
    ('common/scripted_effects', '脚本效果（核心逻辑）'),
    ('common/script_values', '数值公式'),
    ('common/static_modifiers', '静态修正（六档数值）'),
    ('common/component_templates', '舰船组件'),
    ('common/component_sets', '组件集'),
    ('common/global_ship_designs', '舰船设计'),
    ('common/buildings', '建筑'),
    ('common/technology', '科技'),
    ('common/policies', '政策'),
    ('common/decisions', '决策'),
    ('common/country_focus', '聚焦卡 / 任务树'),
    ('common/country_types', '国家类型'),
    ('events', '事件脚本'),
    ('gfx/portraits', '肖像定义'),
    ('interface', '精灵定义 (.gfx)'),
    ('localisation/simp_chinese', '本地化（仅简体中文）'),
]


def files_under(path):
    full = os.path.join(ROOT, *path.split('/'))
    if os.path.isfile(full):
        return [full]
    out = []
    for dp, dn, fn in os.walk(full):
        for f in sorted(fn):
            if os.path.splitext(f)[1].lower() in BINARY_EXT:
                continue
            out.append(os.path.join(dp, f))
    return sorted(out)


def read_text(p):
    raw = open(p, 'rb').read()
    for enc in ('utf-8-sig', 'utf-8', 'gbk'):
        try:
            return raw.decode(enc), enc
        except UnicodeDecodeError:
            continue
    return raw.decode('utf-8', errors='replace'), 'utf-8(replace)'


def main():
    parts = []

    # ---------- 封面 ----------
    parts.append("""# 小灰100%！（Xiaohui 100%）— 代码审核包

> **用途**：供外部审核（Gemini）阅读的完整聚合文件。
> **包含**：完整目录树 + 全部逻辑代码 + 简体中文翻译。
> **不含**：图片二进制、其他 8 种语言（仅附中文）。

## 项目简介

Stellaris（群星）模组，v4.5.*，需 Distant Stars DLC。

- **核心机制**：开局锁定 L-星门结局为「宁静的星空」，确保 100% 遇到「小灰（灰风 / Gray）」
- **三种故事模式**：挑战（无馈赠，天灾更强）/ 均衡（原样）/ 登神（馈赠照常，无天灾）
- **六档爱意**：档位越高，小灰给予的资源上限与各类加成越强，同时天灾越凶
- **天灾体系**：半天灾、全天灾、百年风暴三套独立概率阶梯，互不替代

## 审核重点建议

1. **事件链完整性**：事件跳转是否有断链、循环或永不触发的分支
2. **变量生命周期**：`xiaohui_mode` / `xiaohui_tier` / `xiaohui_bond` 等变量是否在所有路径上都被正确初始化与重置
3. **触发条件**：`is_ai = no`、`is_triggered_only = yes` 与 `on_actions` 的配合是否正确
4. **数值平衡**：六档倍数与天灾强度是否匹配（档位 0 应完全等于原版）
5. **多语言键**：事件引用的本地化键是否在中文包里都存在
6. **性能**：`monthly_pulse_country` 等高频脉冲里的逻辑是否过重
7. **兼容性**：对原版的覆写是否可能与其他模组冲突

---

## 一、目录树

```
""")
    parts.append(build_tree())
    parts.append("""```

---

## 二、代码文件清单

""")

    # 文件清单表
    total_files = 0
    total_lines = 0
    manifest = []
    for path, desc in CATEGORIES:
        fl = files_under(path)
        if not fl:
            continue
        manifest.append((path, desc, fl))
        for f in fl:
            total_files += 1
            total_lines += read_text(f)[0].count('\n') + 1

    parts.append('| # | 路径 | 说明 | 行数 |')
    parts.append('|---|------|------|------|')
    idx = 0
    for path, desc, fl in manifest:
        for f in fl:
            idx += 1
            n = read_text(f)[0].count('\n') + 1
            parts.append('| %d | `%s` | %s | %d |' % (idx, rel(f), desc, n))
    parts.append('')
    parts.append('**合计：%d 个代码文件，约 %d 行**' % (total_files, total_lines))
    parts.append('')
    parts.append('---')
    parts.append('')

    # ---------- 代码正文 ----------
    parts.append('## 三、代码正文\n')
    for path, desc, fl in manifest:
        parts.append('### %s — %s\n' % (path, desc))
        for f in fl:
            content, enc = read_text(f)
            lang = {
                '.mod': 'ini', '.txt': 'text', '.yml': 'yaml',
                '.gfx': 'text', '.py': 'python', '.json': 'json',
            }.get(os.path.splitext(f)[1].lower(), 'text')
            parts.append('#### `%s`\n' % rel(f))
            parts.append('```%s' % lang)
            parts.append(content.rstrip('\n'))
            parts.append('```\n')

    # ---------- 中文翻译说明 ----------
    parts.append('---\n')
    parts.append("""## 四、关于翻译

- 本项目共 **9 种语言**：简体中文、英语、日语、韩语、俄语、法语、德语、西班牙语、巴西葡语
- 各语言均为 **395 个键**，键名完全一致
- 本审核包**仅包含简体中文**（已在上方「代码正文 → localisation/simp_chinese」中完整列出）
- 其余 8 种语言结构完全相同，仅文本内容不同

### 翻译规范

Stellaris 本地化使用 `键名:版本号 "文本"` 格式，文件需 **UTF-8 with BOM** 编码：

```
l_simp_chinese:
 xiaohui_100.0.t:0 "银色回响"
 xiaohui_100.0.d:0 "昨夜，你从一场奇异的梦境中醒来。"
```

常用格式标签：`[b]粗体[/b]`、`[h1]标题[/h1]`、`[Root.GetName]` 变量插值、`§Y黄色§!` 颜色。
""")

    parts.append("""---

## 五、说明

- `events/` 目录遵循 Stellaris 的 First-In-Only-Serve 规则：`a_xiaohui_gray_override.txt` 的 `a_` 前缀是为了在排序上先于原版 `gray_goo_events.txt`，从而覆盖其立绘（仅改 `portrait`，其余与原版逐字一致）。
- 图片资源为二进制，未包含在本文件中。
- 本文件由 `source/tools/make_review_pack.py` 自动生成，请勿手动编辑。
""")

    text = '\n'.join(parts)
    open(OUT, 'w', encoding='utf-8', newline='\n').write(text)
    size = os.path.getsize(OUT)
    print('已生成: %s' % rel(OUT))
    print('  大小: %.1f KB' % (size / 1024))
    print('  行数: %d' % (text.count('\n') + 1))
    print('  代码文件: %d' % total_files)


if __name__ == '__main__':
    main()
