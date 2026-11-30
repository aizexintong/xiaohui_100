# ComfyUI 快速清单

## 模型文件（已完成）

### 已安装模型
| 模型 | 文件名 | 放置位置 | 版本说明 |
|------|--------|----------|----------|
| SDXL Base | `sd_xl_base_1.0_0.9vae.safetensors` | `checkpoints/SDXL/` | 标准版，内置VAE |
| SDXL Refiner | `sd_xl_refiner_1.0_0.9vae.safetensors` | `checkpoints/SDXL/` | 标准版，内置VAE |
| RealVisXL V5 | `realvisxlV50_v50LightningBakedvae.safetensors` | `checkpoints/RealVisXL/` | ⚡ Lightning版，内置VAE |
| DreamShaper XL | `dreamshaperXL_lightningDPMSDE.safetensors` | `checkpoints/DreamShaper/` | ⚡ Lightning版，内置VAE |

### 模型推荐用途
| 模型 | 最佳用途 | 参数模式 |
|------|----------|----------|
| SDXL Base | 科幻场景、战斗、能量核心、星空 | 标准 (Steps: 25-30, CFG: 7-8) |
| RealVisXL | 人物肖像、浪漫邂逅、情感特写 | ⚡ Lightning (Steps: 4-8, CFG: 1.0-2.0) |
| DreamShaper XL | 梦幻氛围、艺术插画、圣殿神殿 | ⚡ Lightning (Steps: 4-8, CFG: 1.0-2.0) |

---

## 自定义节点

### 必需
- **ComfyUI-Manager** - 节点管理器 ✅

### 推荐（按需安装）
- **ComfyUI-DD-Translation** - 汉化插件
- **ComfyUI-DD-Nodes** - 提示词管理器 + 连线动画
- **ComfyUI Impact Pack** - 图像质量提升
- **ComfyUI Ultimate SD Upscale** - 高清放大

---

## 图片生成清单

### 主题概念图 (4张)
保存到 `gfx/event_pictures/` 目录：

- [ ] `xiaohui_starfield.png` - 神秘的星空 → **DreamShaper XL**
- [ ] `xiaohui_encounter.png` - 浪漫的邂逅 → **RealVisXL**
- [ ] `xiaohui_present.png` - 彼此的现在 → **RealVisXL**
- [ ] `xiaohui_future.png` - 携手的未来 → **DreamShaper XL**

### 缩略图 (1张)
- [ ] `thumbnail.png` - Steam创意工坊封面 → **RealVisXL**
  保存到：`%USERPROFILE%\Documents\Paradox Interactive\Stellaris\mod\xiaohui_100\`

### 事件图片 (11张)
保存到 `gfx/event_pictures/` 目录：

| # | 文件名 | 场景 | 推荐模型 |
|---|--------|------|----------|
| 1 | `xiaohui_nanite_research.png` | 深夜的共鸣 | **RealVisXL** |
| 2 | `xiaohui_nanite_factory.png` | 织梦之巢 | DreamShaper XL |
| 3 | `xiaohui_nanite_power_core.png` | 心跳之源 | **SDXL Base** |
| 4 | `xiaohui_nanite_reproduction.png` | 生命之花 | DreamShaper XL |
| 5 | `xiaohui_nanite_command.png` | 星海誓言 | **RealVisXL** |
| 6 | `xiaohui_nanite_jump.png` | 瞬间永恒 | **SDXL Base** |
| 7 | `xiaohui_gray_temple.png` | 银色圣殿 | DreamShaper XL |
| 8 | `xiaohui_nanostorm.png` | 星雨之夜 | **SDXL Base** |
| 9 | `xiaohui_nanoinvasion.png` | 并肩之战 | **SDXL Base** |
| 10 | `xiaohui_nanofusion.png` | 灵魂交融 | **RealVisXL** |
| 11 | `xiaohui_nanoecho.png` | 记忆回声 | **RealVisXL** |

### 总计：16张图片

---

## 参数设置（重要！）

### ⚡ Lightning 模型参数 (RealVisXL / DreamShaper XL)
```yaml
Steps: 4-8 (推荐 6)
CFG: 1.0-2.0 (推荐 1.5)
Sampler: DPM++ SDE Karras
Scheduler: Karras
Denoise: 1.0
```
⚠️ **千万不要用标准模型参数跑Lightning模型，否则画面会过曝/鬼图！**

### 标准模型参数 (SDXL Base)
```yaml
Steps: 25-30
CFG: 7-8
Sampler: DPM++ 2M Karras
Scheduler: Karras
Denoise: 1.0
```

### 图片尺寸
| 类型 | 尺寸 |
|------|------|
| 事件图片 | 1024 x 576 (16:9) |
| 缩略图 | 512 x 512 (1:1) |

---

## 详细提示词

### 通用正向词（根据模型添加）
- SDXL Base: `sci-fi, space, cosmic, high quality, detailed, 8k, cinematic lighting, silver and blue colors, nanotechnology aesthetic, Stellaris style`
- RealVisXL: `photorealistic, realistic portrait, detailed skin texture, professional photography, 8k, cinematic lighting`
- DreamShaper XL: `dreamlike, ethereal, fantasy art, vibrant colors, artistic, masterpiece, 8k`

### 通用负向提示词
```
blurry, bad quality, distorted, deformed, low resolution, watermark, signature, text, ugly, duplicate, out of focus, extra fingers, bad anatomy
```

---

## 保存路径汇总

| 类型 | 路径 |
|------|------|
| 缩略图 | `%USERPROFILE%\Documents\Paradox Interactive\Stellaris\mod\xiaohui_100\thumbnail.png` |
| 事件图片 | `%USERPROFILE%\Documents\Paradox Interactive\Stellaris\mod\xiaohui_100\gfx\event_pictures\` |

---

## 生成流程

1. 启动 ComfyUI: `python main.py`
2. 加载模型（根据目标图片选择）
3. 设置对应参数（⚠️ 注意Lightning/标准模式切换）
4. 输入提示词
5. 设置保存路径
6. 点击 Queue Prompt
7. 等待生成完成
8. 检查效果，如有需要调整种子/参数重新生成

### 🧪 建议先测试
用任意模型 + 简单提示词跑一张 512x512 测试参数是否正常，再批量生成 16 张图。