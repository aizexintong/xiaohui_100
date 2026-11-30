# 资产清单

本文件记录 `source/art/`（原图）与 `gfx/`（游戏资源）之间的完整对应关系。

所有 `gfx/` 资源均可由 `source/art/` 原图通过 `source/tools/build_assets.py` 重新生成。

---

## 事件图

原图 1536×512 → 游戏内 450×150 PNG

| 原图 `source/art/events/` | 游戏资源 `gfx/event_pictures/` | 主题 |
|---|---|---|
| `xiaohui_encounter.png` | `xiaohui_encounter.png` | 浪漫的邂逅 |
| `xiaohui_future.png` | `xiaohui_future.png` | 携手的未来 |
| `xiaohui_present.png` | `xiaohui_present.png` | 彼此的现在 |
| `xiaohui_starfield.png` | `xiaohui_starfield.png` | 神秘的星空 |
| `xiaohui_nanite_research.png` | `xiaohui_nanite_research.png` | 深夜的共鸣 |
| `xiaohui_nanite_factory.png` | `xiaohui_nanite_factory.png` | 织梦之巢 |
| `xiaohui_nanite_power_core.png` | `xiaohui_nanite_power_core.png` | 心跳之源 |
| `xiaohui_nanite_reproduction.png` | `xiaohui_nanite_reproduction.png` | 生命之花 |
| `xiaohui_nanite_command.png` | `xiaohui_nanite_command.png` | 星海誓言 |
| `xiaohui_nanite_jump.png` | `xiaohui_nanite_jump.png` | 瞬间永恒 |
| `xiaohui_gray_temple.png` | `xiaohui_gray_temple.png` | 银色圣殿 |
| `xiaohui_nanostorm.png` | `xiaohui_nanostorm.png` | 星雨之夜 |
| `xiaohui_nanoinvasion.png` | `xiaohui_nanoinvasion.png` | 并肩之战 |
| `xiaohui_nanofusion.png` | `xiaohui_nanofusion.png` | 灵魂交融 |
| `xiaohui_nanoecho.png` | `xiaohui_nanoecho.png` | 记忆回声 |

**无对应原图**（直接制作的游戏资源）：

| 游戏资源 | 说明 |
|---|---|
| `gfx/event_pictures/xiaohui_gray_portrait.png` | 灰风肖像，450×150 |
| `gfx/event_pictures/xiaohui_gray_vanilla.dds` | 覆盖原版灰风事件图，450×150 DDS |

> 后两者在 `interface/xiaohui_100_vanilla_gray_pictures.gfx` 中重新定义了原版 `GFX_evt_gray_goo` 等精灵，让原版 L-星门 / 灰风剧情线显示本模组的美术，且**不修改任何原版事件文件**。

---

## 建筑图标

原图 512×512 → 游戏内 544×544 DDS（DXT5，单 mipmap）

| 原图 `source/art/buildings/` | 游戏资源 `gfx/interface/icons/buildings/` | 建筑 |
|---|---|---|
| `building_gray_temple.png` | `building_gray_temple.dds` | 银色圣殿 |
| `building_nanite_command_center.png` | `building_nanite_command_center.dds` | 星海誓言 |
| `building_nanite_factory.png` | `building_nanite_factory.dds` | 织梦之巢 |
| `building_nanite_jump_center.png` | `building_nanite_jump_center.dds` | 瞬间永恒 |
| `building_nanite_power_core.png` | `building_nanite_power_core.dds` | 心跳之源 |
| `building_nanite_reproduction_center.png` | `building_nanite_reproduction_center.dds` | 生命之花 |
| `building_nanite_research_lab.png` | `building_nanite_research_lab.dds` | 深夜共鸣实验室 |

---

## 科技图标

原图 512×512 → 游戏内 416×416 DDS（DXT5，单 mipmap）

| 原图 `source/art/technologies/` | 游戏资源 `gfx/interface/icons/technologies/` | 科技 |
|---|---|---|
| `tech_nano_armor_1.png` | `tech_nano_armor_1.dds` | 银月甲胄 |
| `tech_nano_jump_drive_1.png` | `tech_nano_jump_drive_1.dds` | 纳米跳跃引擎 |
| `tech_nano_reactor_1.png` | `tech_nano_reactor_1.dds` | 纳米反应堆 |
| `tech_nano_sensors_1.png` | `tech_nano_sensors_1.dds` | 纳米传感器 |
| `tech_nano_shields_1.png` | `tech_nano_shields_1.dds` | 星光护盾 |
| `tech_nano_thrusters_1.png` | `tech_nano_thrusters_1.dds` | 纳米推进器 |
| `tech_nano_weapons_1.png` | `tech_nano_weapons_1.dds` | 银刃之誓 |

---

## 舰船组件图标

原图 512×512 → 游戏内 54×54 PNG

| 原图 `source/art/ship_parts/` | 游戏资源 `gfx/ship_parts/` |
|---|---|
| `GFX_ship_part_nano_armor_1.png` | `GFX_ship_part_nano_armor_1.png` |
| `GFX_ship_part_nano_energy_weapon_1.png` | `GFX_ship_part_nano_energy_weapon_1.png` |
| `GFX_ship_part_nano_jump_drive_1.png` | `GFX_ship_part_nano_jump_drive_1.png` |
| `GFX_ship_part_nano_kinetic_weapon_1.png` | `GFX_ship_part_nano_kinetic_weapon_1.png` |
| `GFX_ship_part_nano_missile_weapon_1.png` | `GFX_ship_part_nano_missile_weapon_1.png` |
| `GFX_ship_part_nano_reactor_1.png` | `GFX_ship_part_nano_reactor_1.png` |
| `GFX_ship_part_nano_sensor_1.png` | `GFX_ship_part_nano_sensor_1.png` |
| `GFX_ship_part_nano_shield_1.png` | `GFX_ship_part_nano_shield_1.png` |
| `GFX_ship_part_nano_thruster_1.png` | `GFX_ship_part_nano_thruster_1.png` |

---

## 角色原画

仅用于设定参考与宣传，不直接进入游戏资源。

| 文件 | 尺寸 | 内容 |
|---|---|---|
| `source/art/character/gray_standalone.png` | 1024×1024 | 小灰立绘 |
| `source/art/character/gray_three_view.png` | 1216×832 | 小灰三视图 |
| `source/art/character/stellar_union_child_sheet.png` | 1536×1024 | 群星入联·幼年体角色设定集 |
| `source/art/character/stellar_union_military_agent.png` | 1896×830 | 银发红瞳的金饰军装少女 |

## 宣传素材

| 文件 | 尺寸 | 用途 |
|---|---|---|
| `source/art/promo/thumbnail_master.png` | 1024×1024 | 创意工坊封面原图 |
| `source/art/promo/thumbnail_cutout.png` | 1024×1024 | 抠图版本 |
| `source/art/promo/thumbnail_alt_gemini.png` | 1024×1024 | 备选封面 |

> 游戏与创意工坊实际读取的是根目录 `thumbnail.png`（1024×1024，已压缩）。

---

## 其他游戏资源

| 文件 | 尺寸 | 说明 |
|---|---|---|
| `gfx/models/portraits/xiaohui_gray.dds` | 800×350 | 立绘横幅 |
| `gfx/portraits/portraits/xiaohui_gray.txt` | — | 立绘定义 |
