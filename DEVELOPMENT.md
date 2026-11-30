# 开发笔记

面向未来的维护者与共创者。

## 快速上手

```bash
git clone https://github.com/aizexintong/xiaohui_100.git
cd xiaohui_100
```

### 在游戏里测试

把仓库目录加入 Stellaris 的 mod 目录（Windows）：

```
%USERPROFILE%\Documents\Paradox Interactive\Stellaris\mod\xiaohui_100\
```

然后在启动器里启用。改动脚本后重启游戏即可，改动图片需重跑构建脚本见 `source/`。

## 代码地图

### 游戏数据 `common/`

| 文件 | 职责 |
|------|------|
| `static_modifiers/xiaohui_100_modifiers.txt` | 六档爱意的全部数值修饰 |
| `script_values/xiaohui_100_script_values.txt` | 档位倍率、天灾强度等公式 |
| `scripted_effects/xiaohui_100_effects.txt` | 核心脚本效果（约 497 个块，改动需谨慎） |
| `scripted_triggers/xiaohui_100_triggers.txt` | 通用触发器（`xiaohui_has_gray`：统一识别小灰的国家 / 领袖 / 战舰 / 陆军形态） |
| `on_actions/xiaohui_100_actions.txt` | 开局锁定、周期检查钩子 |
| `on_actions/xiaohui_100_portrait_actions.txt` | 立绘相关钩子 |
| `buildings/xiaohui_100_buildings.txt` | 7 座建筑 |
| `technology/xiaohui_100_technology.txt` | 7 项纳米科技 |
| `component_templates/xiaohui_100_components.txt` | 20 个组件模板（`NANO_*`） |
| `component_sets/xiaohui_100_component_sets.txt` | 9 个组件集 |
| `global_ship_designs/xiaohui_100_ship_designs.txt` | 5 款专属舰船设计 |
| `country_focus/focus_cards/xiaohui_100_focus_cards.txt` | 10 张聚焦卡（任务树） |
| `policies/xiaohui_100_policies.txt` | 6 项政策（`nanite_technology` / `nanite_military` / `nanite_population` / `nanite_resources` / `nanite_diplomacy` / `nanite_privacy`） |
| `decisions/xiaohui_100_decisions.txt` | 2 项决策（`xiaohui_talk_with_gray` / `xiaohui_find_gray`） |
| `country_types/xiaohui_100_country_types.txt` | 国家类型 |

### 事件 `events/`

| 文件 | namespace | 事件数 | 说明 |
|------|-----------|--------|------|
| `xiaohui_100_events.txt` | `xiaohui_100` | 54 | 主事件链（编号 0..122） |
| `xiaohui_100_portrait.txt` | `xiaohui_gray_portrait` | 5 | 立绘/肖像相关 |
| `a_xiaohui_gray_override.txt` | `graygoo` | 6 | 覆盖原版灰风事件 |

> **`a_` 前缀是有意为之** —— Stellaris 的 `events/` 目录是 First-In-Only-Serve（先读到的生效）。原版 `gray_goo_events.txt` 以 `g` 开头，本文件以 `a_`（0x61 < 0x67）开头可确保先被读取从而覆盖原版。**不要改成 g 及之后的字母。**

### 资源 `gfx/` + `interface/`

- `gfx/` 存放图片本体（构建产物，同时也是游戏加载目标）
- `interface/*.gfx` 是精灵定义，把 `spriteType` 名字映射到图片路径

新增图片时必须同时做两件事：**放进 `gfx/`** 且**在 `interface/*.gfx` 里声明 sprite**。

### 本地化 `localisation/`

9 个语言目录，各 426 个 key，必须保持完全一致。编码 **UTF-8 with BOM**。

## 关键设计决策

### 开局锁定 L-星门结果

原版 L-星门结局在开局随机锁定。本模组通过 `on_actions` 在游戏开局时把结果强制为「宁静的星空」，从而实现 100% 遇到小灰。灰风事件本身的加入概率不受影响。

### 档位 0 是原版基准

档位 0（携手共进）不施加任何加成，是「什么都没变」的对照。这是刻意设计，方便对比与排查平衡问题——**不要给档位 0 加任何东西**。

### 天灾共三套独立阶梯

半天灾、全天灾、百年风暴各自掷骰、互不替代。任意一场触发时，另外两场会被压制一段时间（避免短窗口内叠加）。相关逻辑在 `common/scripted_effects/` 与 `common/script_values/`。

### 修改原版的方式

不直接改原版文件，而是：
- 用排序在前的文件（如 `a_` 前缀）覆盖原版**事件**
- 用 `interface/xiaohui_100_vanilla_gray_pictures.gfx` 重新定义原版 `GFX_evt_gray_goo` 等**精灵**

这样能最大限度减少与其他模组的冲突。

## 常见陷阱

| 现象 | 原因 |
|------|------|
| 游戏内显示 `xiaohui_100.1.t` 之类原始键名 | 某语言文件缺该 key，或编码不是 UTF-8 BOM |
| 图片不显示 | `interface/*.gfx` 里没声明 sprite，或路径大小写不符 |
| 改动没生效 | 正在运行的存档已缓存事件状态，需新开一局验证 |
| 改了原版事件但没覆盖 | 覆盖文件排序在原版之后（events 目录是先读先用），被原版抢先 |

## 自检命令

```bash
# 校验所有 .gfx 引用的图片是否存在
python source/tools/build_assets.py --check
```

建议提交前另外手动确认：大括号配对、9 个语言 key 数一致、事件编号无重复。

## 已知遗留

- `art_pipeline.md` 中的「最终目录结构」一节是历史版本，与当前仓库结构不同，以 `README.md` 与 `source/docs/ASSETS.md` 为准
- 创意工坊介绍文案称"53个事件"，实际主事件链为 54 个
