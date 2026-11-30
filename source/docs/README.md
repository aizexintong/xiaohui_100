# 文档索引

本目录保存美术与文案的生产资料。

| 文件 | 内容 |
|------|------|
| [art_pipeline.md](guides/art_pipeline.md) | 全部图片的逐张生成信息、DDS 转换教程、.gfx 写法 |
| [comfyui_guide.md](guides/comfyui_guide.md) | ComfyUI 模型清单、参数速查、提示词模板 |
| [comfyui_checklist.md](guides/comfyui_checklist.md) | ComfyUI 快速清单与参数对照表 |
| [ASSETS.md](ASSETS.md) | **原图 ↔ 游戏资源** 完整对应表 |
| [descriptions/](descriptions/) | 创意工坊 9 语言介绍文案 |
| [screenshots/](screenshots/) | 游戏内实机截图 |

## 常见任务

**我想换一张事件图**
1. 替换 `source/art/events/` 下的原图
2. 运行 `python source/tools/build_assets.py`
3. 游戏资源自动更新到 `gfx/event_pictures/`

**我想加一种语言**
1. 参考 `localisation/english/` 新建目录与文件
2. 复制全部 395 个 key 并翻译
3. 保持 UTF-8 with BOM 编码

**我想了解某张图对应哪个游戏资源**
查 [ASSETS.md](ASSETS.md)。

## 历史说明

早期美术在临时工作目录 **A/B/C/D/E** 中生产，这些目录已按用途归入 `source/art/`。
`art_pipeline.md` 保留了原始的 A/B/C/D/E 标记，对照表见该文件开头的「迁移说明」。
