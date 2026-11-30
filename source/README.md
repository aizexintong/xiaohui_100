# 小灰100%！ 素材源材料

本目录保存模组的**创作源材料**，不参与游戏加载。

```
source/
├── art/                    原图（全部为无损/高分辨率母版）
│   ├── events/             事件图原图      1536×512
│   ├── buildings/          建筑图标原图    512×512
│   ├── technologies/       科技图标原图    512×512
│   ├── ship_parts/         组件图标原图    512×512
│   ├── character/          角色立绘 / 三视图 / 设定集
│   └── promo/              封面与宣传图
├── docs/                   文档、文案、截图（见 docs/README.md）
└── tools/
    └── build_assets.py     原图 → 游戏资源 构建脚本
```

## 原图与成品的关系

`source/art/` 里的是**原图**；`gfx/` 里的是**游戏实际加载的资源**（经过缩放与格式转换）。
任何 `gfx/` 资源都能由原图重新生成，规则固定：

| 类型 | 原图 | 游戏资源 | 格式 |
|------|------|----------|------|
| 事件图 | 1536×512 | 450×150 | PNG |
| 建筑图标 | 512×512 | 544×544 | DDS / DXT5 |
| 科技图标 | 512×512 | 416×416 | DDS / DXT5 |
| 舰船组件 | 512×512 | 54×54 | PNG |

完整的文件级对应表见 [docs/ASSETS.md](docs/ASSETS.md)。

## 构建

```bash
pip install Pillow
python source/tools/build_assets.py           # 生成全部游戏资源
python source/tools/build_assets.py --check   # 只校验 .gfx 引用
```

DDS 编码需要 [texconv](https://github.com/microsoft/DirectXTex)：
放到 `source/tools/texconv.exe`，脚本会自动识别。没有它时 PNG 目标照常生成，DDS 会被跳过。

## 说明

早期美术是在临时目录 `A/B/C/D/E` 中生产的，现已按用途归入 `art/`。
原文档中仍保留 A/B/C/D/E 标记，对照关系见 [docs/guides/art_pipeline.md](docs/guides/art_pipeline.md) 开头的迁移说明。
