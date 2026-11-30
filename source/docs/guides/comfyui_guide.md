# ComfyUI 图片生成指南 - 小灰100%！ Mod

## 已安装模型清单

| 模型 | 文件名 | 版本 | 路径 |
|------|--------|------|------|
| SDXL Base | `sd_xl_base_1.0_0.9vae.safetensors` | 标准版 + 内置VAE | `models/checkpoints/SDXL/` |
| SDXL Refiner | `sd_xl_refiner_1.0_0.9vae.safetensors` | 标准版 + 内置VAE | `models/checkpoints/SDXL/` |
| RealVisXL V5 | `realvisxlV50_v50LightningBakedvae.safetensors` | ⚡ Lightning + 内置VAE | `models/checkpoints/RealVisXL/` |
| DreamShaper XL | `dreamshaperXL_lightningDPMSDE.safetensors` | ⚡ Lightning + 内置VAE | `models/checkpoints/DreamShaper/` |

---

## 参数设置速查

### 场景1：使用 RealVisXL 或 DreamShaper XL (Lightning模型)

```
Checkpoint: realvisxlV50_v50LightningBakedvae.safetensors
           或 dreamshaperXL_lightningDPMSDE.safetensors

KSampler 设置:
  - Steps: 4-8 (推荐 6)
  - CFG: 1.0-2.0 (推荐 1.5)
  - Sampler: dpmpp_sde_karras
  - Scheduler: karras
  - Denoise: 1.0

Empty Latent Image:
  - Width: 1024, Height: 576 (事件图)
  - Width: 512, Height: 512 (缩略图)
```

### 场景2：使用 SDXL Base (标准模型)

```
Checkpoint: sd_xl_base_1.0_0.9vae.safetensors

KSampler 设置:
  - Steps: 25-30
  - CFG: 7-8
  - Sampler: dpmpp_2m_karras
  - Scheduler: karras
  - Denoise: 1.0

Empty Latent Image:
  - Width: 1024, Height: 576 (事件图)
```

---

## 图片生成详细列表

### 主题概念图 (4张) - 1024x576

| 文件名 | 主题 | 推荐模型 | Steps | CFG |
|--------|------|----------|-------|-----|
| `xiaohui_starfield.png` | 神秘的星空 | **DreamShaper XL** | 6 | 1.5 |
| `xiaohui_encounter.png` | 浪漫的邂逅 | **RealVisXL** | 6 | 1.5 |
| `xiaohui_present.png` | 彼此的现在 | **RealVisXL** | 6 | 1.5 |
| `xiaohui_future.png` | 携手的未来 | **DreamShaper XL** | 6 | 1.5 |

**xiaohui_starfield.png 提示词:**
```
Endless cosmic void, silver stardust particles floating, distant nebula in purple and blue, a lone silver star glowing warmly in the darkness, mysterious and serene, sense of infinite loneliness, dreamlike, ethereal, 8k
```

**xiaohui_encounter.png 提示词:**
```
A photorealistic silver-haired woman emerging from a portal of liquid nanites, reaching out a hand towards the viewer, soft ethereal glow, L-gate energy swirling, first meeting, hope and curiosity, dreamlike atmosphere, cinematic lighting, romantic, 8k
```

**xiaohui_present.png 提示词:**
```
Photorealistic silver-haired woman standing side-by-side with a human silhouette, looking at a holographic star map together, warm domestic lighting in a futuristic observatory, shared intimacy, peaceful moment, nanite particles like fireflies around them, 8k
```

**xiaohui_future.png 提示词:**
```
Two figures merging into light, ascending into a cosmic flower of pure energy, transformation, transcendence, eternal bond, gold and silver light intertwining, creation of a new universe, ultimate romance, masterpiece, artistic, vibrant colors, 8k
```

---

### 缩略图 (1张) - 512x512

| 文件名 | 推荐模型 | Steps | CFG |
|--------|----------|-------|-----|
| `thumbnail.png` | **RealVisXL** | 6 | 1.5 |

**提示词:**
```
Photorealistic portrait of a mysterious silver-haired woman, eyes glowing with starlight, nanite tears on her cheek turning into stars, tragic beauty, cosmic background, deep blue and silver tones, "Gray" from Stellaris, masterpiece, best quality, highly detailed skin, professional photography, 8k
```

---

### 事件图片 (11张) - 1024x576

#### 推荐使用 RealVisXL 的图片 (⚡ Lightning模式: Steps=6, CFG=1.5)

| # | 文件名 | 提示词 |
|---|--------|--------|
| 1 | `xiaohui_nanite_research.png` | Photorealistic silver-haired woman sitting in a dark laboratory, holographic displays showing nanite neural networks, she is looking at a floating projection of the player's civilization, soft blue glow, lonely but hopeful, 8k |
| 5 | `xiaohui_nanite_command.png` | Photorealistic command throne for two, holographic star map showing paths traveled together, silver and gold decorations, a place of leadership and partnership, shared destiny, romantic regal atmosphere, 8k |
| 10 | `xiaohui_nanofusion.png` | Photorealistic two souls represented as light streams merging into one, silver and gold intertwined, dancing in space, becoming a new constellation, ultimate intimacy, spiritual romance, 8k |
| 11 | `xiaohui_nanoecho.png` | Photorealistic ghostly silhouettes of past civilizations made of nanite mist, watching over the present, ancestors and legacy, silver ghosts in blue fog, melancholic beauty, honoring the past, 8k |

#### 推荐使用 DreamShaper XL 的图片 (⚡ Lightning模式: Steps=6, CFG=1.5)

| # | 文件名 | 提示词 |
|---|--------|--------|
| 2 | `xiaohui_nanite_factory.png` | Dreamlike beautiful nanite factory that looks like a crystalline palace, liquid silver flowing like rivers of stars, organic curves mixed with high-tech, warm golden light from within, a place of creation and nurture, artistic, 8k |
| 4 | `xiaohui_nanite_reproduction.png` | Dreamlike nanites forming delicate flower-like structures, new life blooming from silver seeds, petals of light, garden of creation, organic and mechanical harmony, motherhood metaphor, soft pink and silver, artistic, 8k |
| 7 | `xiaohui_gray_temple.png` | Dreamlike beautiful temple with a statue of Gray crying silver tears that become stars, candles of nanite light, offerings of flowers made of light, place of worship and eternal memory, sacred romance, artistic, 8k |

#### 推荐使用 SDXL Base 的图片 (标准模式: Steps=25-30, CFG=7)

| # | 文件名 | 提示词 |
|---|--------|--------|
| 3 | `xiaohui_nanite_power_core.png` | Sci-fi pulsating core of energy shaped like a beating heart, made of pure nanites, radiating warmth and life, surrounded by floating silver petals, metaphor for emotional connection, romantic sci-fi, cinematic lighting, 8k |
| 6 | `xiaohui_nanite_jump.png` | Sci-fi jump drive activation showing two figures about to step through a portal together, silver light engulfing them, last moment before transcendence, promise of eternity, breathtaking, cinematic, 8k |
| 8 | `xiaohui_nanostorm.png` | Sci-fi beautiful but dangerous nanostorm, silver rain falling from the sky like tears of stars, two figures huddled together under a shield of light, finding warmth in chaos, poetic danger, cinematic, 8k |
| 9 | `xiaohui_nanoinvasion.png` | Sci-fi two silhouettes fighting back-to-back against a swarm of corrupted nanites, heroism and trust, protecting each other, dramatic battle lighting, silver weapons against dark enemies, cinematic, 8k |

---

## ComfyUI 工作流搭建步骤

### 步骤1：启动 ComfyUI
```bash
cd <ComfyUI>   # 换成你自己的 ComfyUI 目录
.\venv\Scripts\activate
python main.py
```

### 步骤2：搭建基础工作流
1. **CheckpointLoaderSimple** → 选择对应模型
2. **CLIPTextEncode** (正向) → 输入提示词
3. **CLIPTextEncode** (负向) → 输入负向提示词
4. **EmptyLatentImage** → 设置尺寸
5. **KSampler** → 设置 Steps/CFG/Sampler
6. **VAEDecode** → 解码图像
7. **SaveImage** → 保存到指定路径

### 步骤3：保存工作流模板
建议为不同模型保存不同的工作流模板：
- `workflow_lightning.json` (RealVisXL/DreamShaper)
- `workflow_standard.json` (SDXL Base)

这样每次只需切换提示词即可。

---

## 通用提示词模板

### 正向提示词基础（根据模型添加）

**SDXL Base 专用前缀:**
```
sci-fi, space, cosmic, high quality, detailed, 8k, cinematic lighting, silver and blue colors, nanotechnology aesthetic, Stellaris style
```

**RealVisXL 专用前缀:**
```
photorealistic, realistic portrait, detailed skin texture, professional photography, cinematic lighting, 8k, masterpiece
```

**DreamShaper XL 专用前缀:**
```
dreamlike, ethereal, fantasy art, vibrant colors, artistic, masterpiece, highly detailed, 8k
```

### 所有模型通用负向提示词
```
blurry, bad quality, distorted, deformed, low resolution, watermark, signature, text, ugly, duplicate, out of focus, extra fingers, bad anatomy, disfigured
```

### 提升质量关键词
- `masterpiece, best quality` - 最高质量
- `highly detailed, sharp focus` - 高细节
- `professional lighting, volumetric lighting` - 专业光照
- `cinematic, epic, dramatic` - 电影感

---

## 保存路径

### 缩略图
```
%USERPROFILE%\Documents\Paradox Interactive\Stellaris\mod\xiaohui_100\thumbnail.png
```

### 事件图片
```
%USERPROFILE%\Documents\Paradox Interactive\Stellaris\mod\xiaohui_100\gfx\event_pictures\
```

### ComfyUI 输出默认路径
```
<ComfyUI>/output/
```
（生成后手动移动到对应Mod目录）

---

## 常见问题排查

| 问题 | 可能原因 | 解决方法 |
|------|----------|----------|
| 画面过曝/发灰 | Lightning模型用了标准参数 | Steps调至4-8，CFG调至1.0-2.0 |
| 画面模糊 | Steps太少或CFG太低 | 适当增加Steps |
| 人物畸形 | 负向提示词不够 | 添加 `bad anatomy, extra fingers` |
| 色彩偏灰 | 模型不带VAE | 确认文件名含 `Bakedvae` 或 `0.9vae` |
| 生成太慢 | 分辨率太大 | 先用512x512测试，满意后再放大 |