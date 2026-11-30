# 参与共创

感谢你愿意为 **小灰100%！** 出一份力。这个项目长期开放，任何形式的贡献都欢迎。

## 快速开始

```bash
git clone https://github.com/aizexintong/xiaohui_100.git
cd xiaohui_100
```

把仓库目录软链接（或复制）到 Stellaris 的 mod 目录即可在游戏里测试：

```
%USERPROFILE%\Documents\Paradox Interactive\Stellaris\mod\xiaohui_100\
```

## 可以贡献什么

### 🐛 报告问题

提交 Issue 时请附上：

- 游戏版本（主菜单右下角）
- 所选**故事模式**与**爱意档位**
- 复现步骤
- 若涉及崩溃，附 `Documents\Paradox Interactive\Stellaris\` 下的 `error.log`

### 🌐 改进翻译

`localisation/` 下有 9 种语言：

```
braz_por  english  french  german  japanese  korean  russian  simp_chinese  spanish
```

**重要约定**：所有语言文件的 key 必须完全一致（目前各 426 个 key）。
新增文本时请同步全部 9 个文件 —— 缺失的 key 会在游戏内直接显示原始键名。

各文件编码为 **UTF-8 with BOM**，请保持不变，否则游戏读不到。

### 🎨 替换美术

原图放在 `source/art/`，改完后跑构建脚本重新生成游戏资源：

```bash
pip install Pillow
python source/tools/build_assets.py
```

转换规格：

| 目录 | 原图尺寸 | 输出 | 格式 |
|------|----------|------|------|
| `source/art/events/` | 1536×512 | `gfx/event_pictures/` 450×150 | PNG |
| `source/art/buildings/` | 512×512 | `gfx/interface/icons/buildings/` 544×544 | DDS/DXT5 |
| `source/art/technologies/` | 512×512 | `gfx/interface/icons/technologies/` 416×416 | DDS/DXT5 |
| `source/art/ship_parts/` | 512×512 | `gfx/ship_parts/` 54×54 | PNG |

DDS 编码需要 [texconv](https://github.com/microsoft/DirectXTex)（放到 `source/tools/texconv.exe` 即可自动识别）。

**请注意**：`gfx/` 是构建产物，但同时也是游戏实际加载的资源，两者都要提交。

### ⚖️ 调整平衡

| 目标 | 文件 |
|------|------|
| 档位数值、天灾强度 | `common/static_modifiers/xiaohui_100_modifiers.txt` |
| 公式与阈值 | `common/script_values/xiaohui_100_script_values.txt` |
| 科技树 | `common/technology/xiaohui_100_technology.txt` |
| 建筑数值 | `common/buildings/xiaohui_100_buildings.txt` |
| 舰船组件 | `common/component_templates/xiaohui_100_components.txt` |

### 📜 新增事件

事件在 `events/xiaohui_100_events.txt`（namespace `xiaohui_100`，当前编号 0..122）。

新增时请：

1. 在文件末尾追加，使用未占用的编号
2. 同步在 9 个语言文件中加入 `.t` / `.d` / `.a` 等文本键
3. 注意 `a_xiaohui_gray_override.txt` 的 `a_` 前缀是有意为之 —— 它需要在排序上排在原版 `gray_goo_events.txt` 之前才能覆盖生效，**不要改成 g 及之后的字母**

### 🧪 提交前自检

```bash
# 校验所有 .gfx 引用的图片是否存在
python source/tools/build_assets.py --check
```

另外建议手动确认：

- 大括号配对（`{` 与 `}` 数量相等）
- 9 个语言文件 key 数量一致
- 事件编号无重复

## 提交流程

1. Fork 本仓库
2. 新建分支：`git checkout -b feature/你的改动`
3. 提交：`git commit -m "feat: 简述改动"`
4. 推送：`git push origin feature/你的改动`
5. 发起 Pull Request

提交信息建议使用 `feat:` / `fix:` / `docs:` / `locale:` / `art:` 前缀。

## 设计原则

- **可重现** —— `gfx/` 中的任何资源都应能由 `source/art/` 的原图重新生成
- **不破坏原版** —— 尽量通过新增而非覆盖实现功能；必须覆盖原版事件时，文件名需排在原版之前（如 `a_` 前缀）
- **多语言同步** —— 新增文本必须补齐 9 种语言
- **档位 0 保持原版** —— 这是「什么都没变」的对照基准，不要给档位 0 加任何加成
