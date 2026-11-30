# 美术生成管线

> 本文档记录全部美术资源的生成方式：ComfyUI 工作流、逐张提示词、DDS 转换与目录结构。
>
> **迁移说明**：早期文档中的 **A / B / C / D / E** 是临时工作目录，现已按用途重新归属：
>
> | 旧目录 | 内容 | 现位置 | 原图尺寸 |
> |--------|------|--------|----------|
> | A | 人物类事件图（4 张） | `source/art/events/` | 1536×512 |
> | B | 场景类事件图（11 张） | `source/art/events/` | 1536×512 |
> | C | 建筑图标（7 张） | `source/art/buildings/` | 512×512 |
> | D | 科技图标（7 张） | `source/art/technologies/` | 512×512 |
> | E | 组件图标（9 张） | `source/art/ship_parts/` | 512×512 |
>
> 文中出现的"最终目录结构"一节为历史版本，**以仓库当前的 `README.md` 结构与 `source/docs/ASSETS.md` 为准**。
> 原图到游戏资源的转换已脚本化，见 `source/tools/build_assets.py`。

---

## 第一部分：完整生成清单（逐张图片全部信息）

### 图例

| 符号 | 含义 | 原图归入 |
|------|------|----------|
| **A** | 使用「灰风真可爱.json」工作流，人物类事件图（4张） | `source/art/events/` |
| **B** | 使用「风景.json」工作流，场景类事件图（11张） | `source/art/events/` |
| **C** | 使用「风景.json」工作流，建筑图标（7张） | `source/art/buildings/` |
| **D** | 使用「风景.json」工作流，科技图标（7张） | `source/art/technologies/` |
| **E** | 使用「风景.json」工作流，组件图标（9张） | `source/art/ship_parts/` |


### 第一张：xiaohui_encounter.png

| 项目 | 内容 |
|------|------|
| 分类 | **A - 人物类事件图** |
| 使用工作流 | 灰风真可爱.json |
| 生成宽度 | 1024 |
| 生成高度 | 576 |
| 最终宽度 | 450 |
| 最终高度 | 150 |
| 最终格式 | PNG |
| 放置路径 | gfx/event_pictures/xiaohui_encounter.png |
| 种子 | 随机（每张独立，记录种子值方便复现） |
| 步数 | 4 |
| CFG | 1.1 |
| 采样器名称 | euler_ancestral |
| 调度器 | normal |
| 降噪 | 0.75 |
| 参考图 | thumbnail.png |
| 正向提示词 | `根据图1人物生成，masterpiece, best quality, 1girl, solo, silver hair, very long flowing hair, glowing blue eyes, starry pupils, ethereal, dreamlike, wearing elegant flowing white dress, standing in a void of stars, soft smile, looking at viewer, warm welcoming atmosphere, cinematic lighting, volumetric fog, magical` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, bad anatomy, bad hands, missing fingers, extra digit, fewer digits, poorly drawn face, mutation, extra limbs, twisted body, distorted face, extra fingers, missing fingers, bad proportions, contorted pose, unnatural posture, stiff expression, blank stare, empty eyes, asymmetrical face, cropped head, floating limbs, disconnected body parts, messy hair, tangled hair, cluttered background, noisy background, overexposed, underexposed, harsh lighting, flat lighting` |


### 第二张：xiaohui_future.png

| 项目 | 内容 |
|------|------|
| 分类 | **A - 人物类事件图** |
| 使用工作流 | 灰风真可爱.json |
| 生成宽度 | 1024 |
| 生成高度 | 576 |
| 最终宽度 | 450 |
| 最终高度 | 150 |
| 最终格式 | PNG |
| 放置路径 | gfx/event_pictures/xiaohui_future.png |
| 种子 | 随机（每张独立） |
| 步数 | 4 |
| CFG | 1.1 |
| 采样器名称 | euler_ancestral |
| 调度器 | normal |
| 降噪 | 0.75 |
| 参考图 | thumbnail.png |
| 正向提示词 | `根据图1人物生成，masterpiece, best quality, 1girl, solo, silver hair, very long flowing hair, glowing intense blue eyes, majestic, radiant aura, surrounded by floating nanite particles, wearing futuristic white and gold royal attire, floating in space, epic perspective, dynamic lighting, looking into distance, powerful presence` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, bad anatomy, bad hands, missing fingers, extra digit, fewer digits, poorly drawn face, mutation, extra limbs, twisted body, distorted face, extra fingers, missing fingers, bad proportions, stiff expression, blank stare, asymmetrical face, cluttered background, noisy background, overexposed, underexposed, weak aura, dull colors, flat composition, boring pose, common outfit, ordinary, mundane, no presence, floating debris, messy particles` |


### 第三张：xiaohui_present.png

| 项目 | 内容 |
|------|------|
| 分类 | **A - 人物类事件图** |
| 使用工作流 | 灰风真可爱.json |
| 生成宽度 | 1024 |
| 生成高度 | 576 |
| 最终宽度 | 450 |
| 最终高度 | 150 |
| 最终格式 | PNG |
| 放置路径 | gfx/event_pictures/xiaohui_present.png |
| 种子 | 随机（每张独立） |
| 步数 | 4 |
| CFG | 1.1 |
| 采样器名称 | euler_ancestral |
| 调度器 | normal |
| 降噪 | 0.75 |
| 参考图 | thumbnail.png |
| 正向提示词 | `根据图1人物生成，masterpiece, best quality, 1girl, solo, silver hair, gentle expression, warm smile, reaching out hand, intimate atmosphere, portrait, warm golden lighting, soft focus, dreamy style, tender nostalgic mood, beautiful detailed eyes` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, bad anatomy, bad hands, missing fingers, extra digit, fewer digits, poorly drawn face, mutation, extra limbs, twisted body, distorted face, extra fingers, missing fingers, bad proportions, stiff expression, blank stare, asymmetrical face, cropped head, floating limbs, disconnected body parts, messy hair, tangled hair, cluttered background, noisy background, overexposed, underexposed, harsh lighting, cold lighting, harsh shadows, unflattering angle, awkward pose, forced smile, unnatural expression` |


### 第四张：xiaohui_nanite_research.png

| 项目 | 内容 |
|------|------|
| 分类 | **B - 场景类事件图** |
| 使用工作流 | 风景.json |
| 生成宽度 | 1024 |
| 生成高度 | 576 |
| 最终宽度 | 450 |
| 最终高度 | 150 |
| 最终格式 | PNG |
| 放置路径 | gfx/event_pictures/xiaohui_nanite_research.png |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| 正向提示词 | `masterpiece, best quality, futuristic nanite research laboratory interior, glowing silver and blue, floating holographic screens, crystalline structures, clean sci-fi design, warm interior lighting, high tech, intricate machinery, professional atmosphere` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, cluttered composition, messy layout, dirty, rusty, broken, dark, gloomy, cold lighting, empty space, barren, ordinary lab, modern office, hospital, classroom, no nanites, no silver, no glow, dull colors, flat design, asymmetric, off-center, crooked, tilted, chaotic, distracting background` |


### 第五张：xiaohui_nanite_factory.png

| 项目 | 内容 |
|------|------|
| 分类 | **B - 场景类事件图** |
| 使用工作流 | 风景.json |
| 生成宽度 | 1024 |
| 生成高度 | 576 |
| 最终宽度 | 450 |
| 最终高度 | 150 |
| 最终格式 | PNG |
| 放置路径 | gfx/event_pictures/xiaohui_nanite_factory.png |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| 正向提示词 | `masterpiece, best quality, nanite factory interior, liquid silver flowing like rivers of stars, organic curves mixed with high-tech, warm golden light glowing from within, dreamlike architecture, peaceful industrial beauty, highly detailed, advanced manufacturing` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, cluttered composition, messy layout, dirty, rusty, broken, dark, gloomy, cold lighting, empty space, barren, ordinary factory, modern factory, no nanites, no silver, no glow, dull colors, flat design, industrial decay, abandoned, ruined, dystopian, oppressive, no organic curves, all sharp angles, straight lines, boring` |


### 第六张：xiaohui_nanite_power_core.png

| 项目 | 内容 |
|------|------|
| 分类 | **B - 场景类事件图** |
| 使用工作流 | 风景.json |
| 生成宽度 | 1024 |
| 生成高度 | 576 |
| 最终宽度 | 450 |
| 最终高度 | 150 |
| 最终格式 | PNG |
| 放置路径 | gfx/event_pictures/xiaohui_nanite_power_core.png |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| 正向提示词 | `masterpiece, best quality, giant nanite power core, pulsating blue energy, floating energy rings, sci-fi reactor room, dramatic lighting, epic scale, intricate machinery, glowing crystal, technological marvel` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, cluttered composition, messy layout, dirty, rusty, broken, dark, gloomy, cold lighting, empty space, barren, ordinary reactor, small scale, no rings, no glow, dull colors, flat design, weak core, dim light, no energy, stationary, dead, no pulse, no movement, static` |


### 第七张：xiaohui_nanite_reproduction.png

| 项目 | 内容 |
|------|------|
| 分类 | **B - 场景类事件图** |
| 使用工作流 | 风景.json |
| 生成宽度 | 1024 |
| 生成高度 | 576 |
| 最终宽度 | 450 |
| 最终高度 | 150 |
| 最终格式 | PNG |
| 放置路径 | gfx/event_pictures/xiaohui_nanite_reproduction.png |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| 正向提示词 | `masterpiece, best quality, nanite reproduction center, glowing pods, new life forming, organic and mechanical fusion, bioluminescent atmosphere, peaceful and hopeful, warm nurturing light, futuristic nursery` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, cluttered composition, messy layout, dirty, rusty, broken, dark, gloomy, cold lighting, empty space, barren, no glowing pods, no bioluminescence, dull colors, flat design, ordinary room, no new life, no fusion, all organic or all mechanical, no blend, lifeless, sterile, cold, clinical` |


### 第八张：xiaohui_nanite_command.png

| 项目 | 内容 |
|------|------|
| 分类 | **B - 场景类事件图** |
| 使用工作流 | 风景.json |
| 生成宽度 | 1024 |
| 生成高度 | 576 |
| 最终宽度 | 450 |
| 最终高度 | 150 |
| 最终格式 | PNG |
| 放置路径 | gfx/event_pictures/xiaohui_nanite_command.png |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| 正向提示词 | `masterpiece, best quality, futuristic command center, holographic star map, central console, panoramic view of space, advanced technology, clean aesthetic, war room, glowing screens, high-tech` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, cluttered composition, messy layout, dirty, rusty, broken, dark, gloomy, cold lighting, empty space, barren, no holographic map, no star map, dull colors, flat design, ordinary room, no panoramic view, no space view, small cramped, no screens, no glow, primitive technology` |


### 第九张：xiaohui_nanite_jump.png

| 项目 | 内容 |
|------|------|
| 分类 | **B - 场景类事件图** |
| 使用工作流 | 风景.json |
| 生成宽度 | 1024 |
| 生成高度 | 576 |
| 最终宽度 | 450 |
| 最终高度 | 150 |
| 最终格式 | PNG |
| 放置路径 | gfx/event_pictures/xiaohui_nanite_jump.png |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| 正向提示词 | `masterpiece, best quality, a massive portal opening in space, swirling nanite energy, silver and blue light bursting through, cosmic background, dramatic transition, breathtaking view, space opera` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, cluttered composition, messy layout, no portal, no swirl, no burst, dull colors, flat design, weak cosmic background, empty space, no drama, small portal, dim light, no transition, static, boring, ordinary space, no nanites, no silver glow` |


### 第十张：xiaohui_gray_temple.png

| 项目 | 内容 |
|------|------|
| 分类 | **B - 场景类事件图** |
| 使用工作流 | 风景.json |
| 生成宽度 | 1024 |
| 生成高度 | 576 |
| 最终宽度 | 450 |
| 最终高度 | 150 |
| 最终格式 | PNG |
| 放置路径 | gfx/event_pictures/xiaohui_gray_temple.png |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| 正向提示词 | `masterpiece, best quality, ancient futuristic nanite temple, silver architecture, floating nanite particles, sacred atmosphere, ethereal light, grand columns, religious sci-fi fusion, peaceful solemn mood, divine` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, cluttered composition, messy layout, dirty, rusty, broken, dark, gloomy, cold lighting, empty space, barren, no columns, no silver, no particles, dull colors, flat design, ordinary temple, no sacred feel, no ethereal light, no divine, all organic or all mechanical, no fusion, cluttered, too busy, distracting` |


### 第十一张：xiaohui_nanostorm.png

| 项目 | 内容 |
|------|------|
| 分类 | **B - 场景类事件图** |
| 使用工作流 | 风景.json |
| 生成宽度 | 1024 |
| 生成高度 | 576 |
| 最终宽度 | 450 |
| 最终高度 | 150 |
| 最终格式 | PNG |
| 放置路径 | gfx/event_pictures/xiaohui_nanostorm.png |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| 正向提示词 | `masterpiece, best quality, a fierce nanite storm in deep space, silver particles swirling violently, glowing energy, dramatic dark clouds, dangerous atmosphere, cosmic storm, sci-fi disaster` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, cluttered composition, messy layout, weak swirl, no violence, no energy, dull colors, flat design, weak clouds, no danger, calm, peaceful, no storm, no nanites, no silver glow, empty space, small scale, no drama, static, boring` |


### 第十二张：xiaohui_nanoinvasion.png

| 项目 | 内容 |
|------|------|
| 分类 | **B - 场景类事件图** |
| 使用工作流 | 风景.json |
| 生成宽度 | 1024 |
| 生成高度 | 576 |
| 最终宽度 | 450 |
| 最终高度 | 150 |
| 最终格式 | PNG |
| 放置路径 | gfx/event_pictures/xiaohui_nanoinvasion.png |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| 正向提示词 | `masterpiece, best quality, nanite invasion fleet approaching a planet, glowing silver ships, dramatic space battle, red alert atmosphere, lasers and explosions, epic conflict, overwhelming force` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, cluttered composition, messy layout, no fleet, no ships, no planet, dull colors, flat design, weak battle, no lasers, no explosions, no drama, no danger, weak force, small scale, static, boring, no red alert, no conflict, peaceful` |


### 第十三张：xiaohui_nanofusion.png

| 项目 | 内容 |
|------|------|
| 分类 | **A - 混合类事件图（人物+特效）** |
| 使用工作流 | 灰风真可爱.json |
| 生成宽度 | 1024 |
| 生成高度 | 576 |
| 最终宽度 | 450 |
| 最终高度 | 150 |
| 最终格式 | PNG |
| 放置路径 | gfx/event_pictures/xiaohui_nanofusion.png |
| 种子 | 随机（每张独立） |
| 步数 | 4 |
| CFG | 1.1 |
| 采样器名称 | euler_ancestral |
| 调度器 | normal |
| 降噪 | 0.75 |
| 参考图 | thumbnail.png |
| 正向提示词 | `根据图1人物生成，masterpiece, best quality, nanite fusion happening around a figure, glowing particles converging, body made of nanites, soft silver and gold light, transformative moment, powerful energy, silhouette of a woman, transcendence` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, bad anatomy, bad hands, missing fingers, extra digit, fewer digits, poorly drawn face, mutation, extra limbs, twisted body, distorted face, extra fingers, missing fingers, bad proportions, stiff expression, blank stare, asymmetrical face, cluttered background, noisy background, overexposed, underexposed, no fusion, no convergence, no glow, weak particles, dull colors, flat composition, ordinary pose, no transcendence, no transformation, static, boring` |


### 第十四张：xiaohui_nanoecho.png

| 项目 | 内容 |
|------|------|
| 分类 | **B - 场景类事件图** |
| 使用工作流 | 风景.json |
| 生成宽度 | 1024 |
| 生成高度 | 576 |
| 最终宽度 | 450 |
| 最终高度 | 150 |
| 最终格式 | PNG |
| 放置路径 | gfx/event_pictures/xiaohui_nanoecho.png |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| 正向提示词 | `masterpiece, best quality, a subspace echo anomaly, ripples in spacetime, blue and silver energy waves, abstract sci-fi visualization, mysterious, distant, cosmic phenomenon` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, cluttered composition, messy layout, no ripples, no waves, dull colors, flat design, no mystery, weak anomaly, no cosmic feel, ordinary space, no distance, no depth, flat, boring, static, no movement, no energy` |


### 第十五张：xiaohui_starfield.png

| 项目 | 内容 |
|------|------|
| 分类 | **B - 场景类事件图** |
| 使用工作流 | 风景.json |
| 生成宽度 | 1024 |
| 生成高度 | 576 |
| 最终宽度 | 450 |
| 最终高度 | 150 |
| 最终格式 | PNG |
| 放置路径 | gfx/event_pictures/xiaohui_starfield.png |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| 正向提示词 | `masterpiece, best quality, breathtaking deep space starfield, colorful nebula, distant galaxy, beautiful cosmic view, highly detailed, stars, universe, peaceful, awe-inspiring` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, cluttered composition, messy layout, no stars, no nebula, no galaxy, dull colors, flat design, weak cosmic view, empty space, boring, static, no awe, no beauty, weak colors, overexposed, underexposed, too bright, too dark, noisy, grainy, fake` |


### 第十六张：building_nanite_research_lab.dds

| 项目 | 内容 |
|------|------|
| 分类 | **C - 建筑图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/buildings/building_nanite_research_lab.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, futuristic nanite research laboratory, silver and blue color scheme, glowing holographic displays, sci-fi lab equipment, clean minimal background, flat design, centered composition, high contrast, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, too detailed for icon, too simple, boring, generic, not recognizable as research lab` |


### 第十七张：building_nanite_factory.dds

| 项目 | 内容 |
|------|------|
| 分类 | **C - 建筑图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/buildings/building_nanite_factory.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, nanite factory, liquid silver flowing, glowing industrial machinery, sci-fi manufacturing, clean minimal background, flat design, centered composition, high contrast, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, not recognizable as factory, no liquid, no silver` |


### 第十八张：building_nanite_power_core.dds

| 项目 | 内容 |
|------|------|
| 分类 | **C - 建筑图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/buildings/building_nanite_power_core.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, nanite power core, pulsating blue energy ball, floating energy rings, sci-fi reactor, clean minimal background, flat design, centered composition, high contrast, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, no energy ring, no glow, not recognizable as power core` |


### 第十九张：building_nanite_reproduction_center.dds

| 项目 | 内容 |
|------|------|
| 分类 | **C - 建筑图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/buildings/building_nanite_reproduction_center.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, nanite reproduction center, glowing pod with DNA helix, bioluminescent, organic sci-fi, clean minimal background, flat design, centered composition, high contrast, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, no DNA, no pod, not recognizable as reproduction center` |


### 第二十张：building_nanite_command_center.dds

| 项目 | 内容 |
|------|------|
| 分类 | **C - 建筑图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/buildings/building_nanite_command_center.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, nanite command center, holographic star map, central command chair, sci-fi military, clean minimal background, flat design, centered composition, high contrast, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, no star map, no chair, not recognizable as command center` |


### 第二十一张：building_nanite_jump_center.dds

| 项目 | 内容 |
|------|------|
| 分类 | **C - 建筑图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/buildings/building_nanite_jump_center.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, nanite jump center, swirling portal, dimensional rift, silver and purple energy, clean minimal background, flat design, centered composition, high contrast, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, no portal, no dimensional rift, not recognizable as jump center` |


### 第二十二张：building_gray_temple.dds

| 项目 | 内容 |
|------|------|
| 分类 | **C - 建筑图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/buildings/building_gray_temple.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, gray temple, silver architecture, floating nanite particles, glowing cross, ethereal, divine sci-fi, clean minimal background, flat design, centered composition, high contrast, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, no cross, no silver architecture, not recognizable as temple` |


### 第二十三张：tech_nano_weapons_1.dds

| 项目 | 内容 |
|------|------|
| 分类 | **D - 科技图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/technologies/tech_nano_weapons_1.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, nano energy weapon, silver energy cannon, glowing blue beam, sci-fi technology, clean minimal background, flat design, centered composition, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, not recognizable as weapon, no beam, no silver, no glow` |


### 第二十四张：tech_nano_shields_1.dds

| 项目 | 内容 |
|------|------|
| 分类 | **D - 科技图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/technologies/tech_nano_shields_1.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, nano shield, hexagonal barrier, silver and blue, protective energy field, sci-fi, clean minimal background, flat design, centered composition, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, no hexagonal, no energy field, not recognizable as shield` |


### 第二十五张：tech_nano_armor_1.dds

| 项目 | 内容 |
|------|------|
| 分类 | **D - 科技图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/technologies/tech_nano_armor_1.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, nano armor, silver hexagon plating, bulletproof panel, sci-fi armor, clean minimal background, flat design, centered composition, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, no hexagon, no armor look, not recognizable as armor` |


### 第二十六张：tech_nano_thrusters_1.dds

| 项目 | 内容 |
|------|------|
| 分类 | **D - 科技图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/technologies/tech_nano_thrusters_1.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, nano thruster, silver rocket engine, blue flame, sci-fi propulsion, clean minimal background, flat design, centered composition, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, no flame, no engine shape, not recognizable as thruster` |


### 第二十七张：tech_nano_reactor_1.dds

| 项目 | 内容 |
|------|------|
| 分类 | **D - 科技图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/technologies/tech_nano_reactor_1.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, nano reactor, glowing energy core, silver housing, sci-fi power plant, clean minimal background, flat design, centered composition, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, no core glow, no housing, not recognizable as reactor` |


### 第二十八张：tech_nano_sensors_1.dds

| 项目 | 内容 |
|------|------|
| 分类 | **D - 科技图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/technologies/tech_nano_sensors_1.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, nano sensor, silver radar dish, scanning wave, sci-fi detection, clean minimal background, flat design, centered composition, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, no dish, no scanning wave, not recognizable as sensor` |


### 第二十九张：tech_nano_jump_drive_1.dds

| 项目 | 内容 |
|------|------|
| 分类 | **D - 科技图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/technologies/tech_nano_jump_drive_1.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, nano jump drive, portal generator, spacetime warp, sci-fi ftl, clean minimal background, flat design, centered composition, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, no portal, no warp, not recognizable as jump drive` |


### 第三十张：GFX_ship_part_nano_energy_weapon_1.dds

| 项目 | 内容 |
|------|------|
| 分类 | **E - 组件图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/ship_parts/GFX_ship_part_nano_energy_weapon_1.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, nano energy weapon for spaceship, silver cannon, glowing blue, sci-fi ship weapon, clean minimal background, flat design, centered composition, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, not recognizable as ship weapon, no cannon, no blue glow` |


### 第三十一张：GFX_ship_part_nano_kinetic_weapon_1.dds

| 项目 | 内容 |
|------|------|
| 分类 | **E - 组件图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/ship_parts/GFX_ship_part_nano_kinetic_weapon_1.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, nano kinetic weapon for spaceship, silver projectile cannon, railgun style, sci-fi ship weapon, clean minimal background, flat design, centered composition, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, no railgun shape, not recognizable as kinetic weapon` |


### 第三十二张：GFX_ship_part_nano_missile_weapon_1.dds

| 项目 | 内容 |
|------|------|
| 分类 | **E - 组件图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/ship_parts/GFX_ship_part_nano_missile_weapon_1.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, nano missile launcher for spaceship, silver missile pod, sci-fi ship weapon, clean minimal background, flat design, centered composition, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, no missile shape, not recognizable as launcher` |


### 第三十三张：GFX_ship_part_nano_shield_1.dds

| 项目 | 内容 |
|------|------|
| 分类 | **E - 组件图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/ship_parts/GFX_ship_part_nano_shield_1.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, nano shield generator for spaceship, hexagonal blue barrier, sci-fi ship defense, clean minimal background, flat design, centered composition, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, no hexagonal, not recognizable as shield generator` |


### 第三十四张：GFX_ship_part_nano_armor_1.dds

| 项目 | 内容 |
|------|------|
| 分类 | **E - 组件图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/ship_parts/GFX_ship_part_nano_armor_1.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, nano armor plating for spaceship, silver hexagon panels, sci-fi ship armor, clean minimal background, flat design, centered composition, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, no hexagon, not recognizable as armor` |


### 第三十五张：GFX_ship_part_nano_thruster_1.dds

| 项目 | 内容 |
|------|------|
| 分类 | **E - 组件图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/ship_parts/GFX_ship_part_nano_thruster_1.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, nano thruster for spaceship, silver engine, blue flame, sci-fi ship propulsion, clean minimal background, flat design, centered composition, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, no flame, no engine, not recognizable as thruster` |


### 第三十六张：GFX_ship_part_nano_reactor_1.dds

| 项目 | 内容 |
|------|------|
| 分类 | **E - 组件图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/ship_parts/GFX_ship_part_nano_reactor_1.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, nano reactor for spaceship, glowing core, silver housing, sci-fi ship power, clean minimal background, flat design, centered composition, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, no core, no housing, not recognizable as reactor` |


### 第三十七张：GFX_ship_part_nano_sensor_1.dds

| 项目 | 内容 |
|------|------|
| 分类 | **E - 组件图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/ship_parts/GFX_ship_part_nano_sensor_1.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, nano sensor for spaceship, silver scanning array, sci-fi ship detection, clean minimal background, flat design, centered composition, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, no array, not recognizable as sensor` |


### 第三十八张：GFX_ship_part_nano_jump_drive_1.dds

| 项目 | 内容 |
|------|------|
| 分类 | **E - 组件图标** |
| 使用工作流 | 风景.json |
| 生成宽度 | 512 |
| 生成高度 | 512 |
| 种子 | 随机（每张独立） |
| 步数 | 6 |
| CFG | 2 |
| 采样器名称 | dpmpp_sde |
| 调度器 | karras |
| 降噪 | 1 |
| PNG基础尺寸 | 512×512 |
| DDS基础尺寸 | 512×512（直接用原图转，不缩放） |
| DDS压缩 | DXT5 |
| Mipmap | ✅ 开启 |
| 最终格式 | DDS |
| 放置路径 | gfx/interface/icons/ship_parts/GFX_ship_part_nano_jump_drive_1.dds |
| 正向提示词 | `masterpiece, best quality, game icon design, nano jump drive for spaceship, portal generator, sci-fi ship ftl, clean minimal background, flat design, centered composition, 2d game asset style` |
| 负向提示词 | `worst quality, low quality, normal quality, lowres, cropped, jpeg artifacts, signature, watermark, username, blurry, ugly, deformed, text, 3d, photorealistic, realistic, render, cinematic, shadow, gradient, complex background, multiple objects, messy, off-center, cropped off, dark, gloomy, dull colors, low contrast, white background, cluttered, noisy, blurry edges, poorly defined shape, no focal point, no portal, not recognizable as jump drive` |


## 第二部分：DDS转换完整教程

### 方法一：使用 PngPortrait2DDS（推荐，批量处理）

| 步骤 | 操作 | 说明 |
|------|------|------|
| 1 | 下载并打开 PngPortrait2DDS.exe | 从 GitHub 下载最新 Release |
| 2 | 将 24 张图标 PNG 放入一个文件夹 | 全部是 512×512 |
| 3 | PNG目录 → 选择该文件夹 | - |
| 4 | 输出目录 → 选择一个空文件夹 | 存放生成的 DDS |
| 5 | 目标尺寸（宽×高）→ 填 **512×512** | 保持原尺寸，不缩放 |
| 6 | ✅ 勾选"是否转换DDS" | - |
| 7 | ✅ 勾选"是否生成Mipmap" | **关键！** 自动生成所有尺寸 |
| 8 | 点击"开始转换" | 等待完成 |
| 9 | 将生成的 24 个 DDS 文件移动到对应目录 | buildings/、technologies/、ship_parts/ |

### 方法二：使用 Photoshop（单张处理）

| 步骤 | 操作 | 说明 |
|------|------|------|
| 1 | 打开 512×512 PNG | - |
| 2 | 文件 → 另存为 → 选择 DDS 格式 | - |
| 3 | 压缩方式：**DXT5 ARGB 8 bpp** | - |
| 4 | ✅ 勾选"Generate Mipmaps" | **关键！** |
| 5 | 保存 | - |

### 方法三：使用 texconv 命令行（批量处理）

```cmd
# 将当前目录下所有 PNG 转为 DDS，生成完整 Mipmap 链
texconv -ft DDS -f BC3_UNORM -m 10 -o output_folder *.png
```

| 参数 | 含义 |
|------|------|
| `-ft DDS` | 输出 DDS 格式 |
| `-f BC3_UNORM` | DXT5 压缩（支持透明通道） |
| `-m 10` | 生成 10 级 Mipmap（512→256→128→64→32→16→8→4→2→1） |
| `-o output_folder` | 输出到指定文件夹 |

**为什么 -m 用 10？** 512 是 2^9，Mipmap 从 0 级开始计数，所以需要 10 级（0-9）覆盖 512 到 1。

### Mipmap 链对应关系

| Mipmap 级别 | 尺寸 | 游戏调用场景 |
|-------------|------|-------------|
| 0（原图） | 512×512 | 最高质量显示 |
| 1 | 256×256 | 大图标显示 |
| 2 | 128×128 | 中等图标显示 |
| 3 | 64×64 | 科技/组件图标默认尺寸 |
| 4 | 32×32 | 小图标显示 |
| 5 | 16×16 | 极小图标显示 |
| 6 | 8×8 | 列表缩略图 |
| 7 | 4×4 | 极远显示 |
| 8 | 2×2 | 最远显示 |
| 9 | 1×1 | 像素级显示 |

游戏会根据当前界面需要自动选择最合适的 Mipmap 级别。建筑图标需要 24×24 时，用 32×32（Mipmap 4）缩放；需要 72×72 时，用 128×128（Mipmap 2）缩放。


## 第三部分：最终目录结构

```
gfx/
├── event_pictures/                    ← 15个PNG（450×150）
│   ├── xiaohui_encounter.png
│   ├── xiaohui_future.png
│   ├── xiaohui_present.png
│   ├── xiaohui_nanite_research.png
│   ├── xiaohui_nanite_factory.png
│   ├── xiaohui_nanite_power_core.png
│   ├── xiaohui_nanite_reproduction.png
│   ├── xiaohui_nanite_command.png
│   ├── xiaohui_nanite_jump.png
│   ├── xiaohui_gray_temple.png
│   ├── xiaohui_nanostorm.png
│   ├── xiaohui_nanoinvasion.png
│   ├── xiaohui_nanofusion.png
│   ├── xiaohui_nanoecho.png
│   └── xiaohui_starfield.png
│
└── interface/
    └── icons/
        ├── buildings/                 ← 7个DDS（512×512基础，Mipmap全尺寸）
        │   ├── building_nanite_research_lab.dds
        │   ├── building_nanite_factory.dds
        │   ├── building_nanite_power_core.dds
        │   ├── building_nanite_reproduction_center.dds
        │   ├── building_nanite_command_center.dds
        │   ├── building_nanite_jump_center.dds
        │   └── building_gray_temple.dds
        │
        ├── technologies/              ← 7个DDS（512×512基础，Mipmap全尺寸）
        │   ├── tech_nano_weapons_1.dds
        │   ├── tech_nano_shields_1.dds
        │   ├── tech_nano_armor_1.dds
        │   ├── tech_nano_thrusters_1.dds
        │   ├── tech_nano_reactor_1.dds
        │   ├── tech_nano_sensors_1.dds
        │   └── tech_nano_jump_drive_1.dds
        │
        └── ship_parts/                ← 9个DDS（512×512基础，Mipmap全尺寸）
            ├── GFX_ship_part_nano_energy_weapon_1.dds
            ├── GFX_ship_part_nano_kinetic_weapon_1.dds
            ├── GFX_ship_part_nano_missile_weapon_1.dds
            ├── GFX_ship_part_nano_shield_1.dds
            ├── GFX_ship_part_nano_armor_1.dds
            ├── GFX_ship_part_nano_thruster_1.dds
            ├── GFX_ship_part_nano_reactor_1.dds
            ├── GFX_ship_part_nano_sensor_1.dds
            └── GFX_ship_part_nano_jump_drive_1.dds
```

**总计：15个PNG + 24个DDS = 39个文件**


## 第四部分：xiaohui_100_eventpictures.gfx 文件内容

在 `gfx/` 目录下创建 `xiaohui_100_eventpictures.gfx` 文件，内容如下：

```gfx
spriteTypes = {
    # ==========================================
    # 小灰100% 事件图片定义
    # 所有图片尺寸：450×150 PNG
    # 放置路径：gfx/event_pictures/
    # ==========================================

    spriteType = {
        name = "xiaohui_encounter"
        texturefile = "gfx/event_pictures/xiaohui_encounter.png"
        noOfFrames = 1
    }

    spriteType = {
        name = "xiaohui_future"
        texturefile = "gfx/event_pictures/xiaohui_future.png"
        noOfFrames = 1
    }

    spriteType = {
        name = "xiaohui_present"
        texturefile = "gfx/event_pictures/xiaohui_present.png"
        noOfFrames = 1
    }

    spriteType = {
        name = "xiaohui_nanite_research"
        texturefile = "gfx/event_pictures/xiaohui_nanite_research.png"
        noOfFrames = 1
    }

    spriteType = {
        name = "xiaohui_nanite_factory"
        texturefile = "gfx/event_pictures/xiaohui_nanite_factory.png"
        noOfFrames = 1
    }

    spriteType = {
        name = "xiaohui_nanite_power_core"
        texturefile = "gfx/event_pictures/xiaohui_nanite_power_core.png"
        noOfFrames = 1
    }

    spriteType = {
        name = "xiaohui_nanite_reproduction"
        texturefile = "gfx/event_pictures/xiaohui_nanite_reproduction.png"
        noOfFrames = 1
    }

    spriteType = {
        name = "xiaohui_nanite_command"
        texturefile = "gfx/event_pictures/xiaohui_nanite_command.png"
        noOfFrames = 1
    }

    spriteType = {
        name = "xiaohui_nanite_jump"
        texturefile = "gfx/event_pictures/xiaohui_nanite_jump.png"
        noOfFrames = 1
    }

    spriteType = {
        name = "xiaohui_gray_temple"
        texturefile = "gfx/event_pictures/xiaohui_gray_temple.png"
        noOfFrames = 1
    }

    spriteType = {
        name = "xiaohui_nanostorm"
        texturefile = "gfx/event_pictures/xiaohui_nanostorm.png"
        noOfFrames = 1
    }

    spriteType = {
        name = "xiaohui_nanoinvasion"
        texturefile = "gfx/event_pictures/xiaohui_nanoinvasion.png"
        noOfFrames = 1
    }

    spriteType = {
        name = "xiaohui_nanofusion"
        texturefile = "gfx/event_pictures/xiaohui_nanofusion.png"
        noOfFrames = 1
    }

    spriteType = {
        name = "xiaohui_nanoecho"
        texturefile = "gfx/event_pictures/xiaohui_nanoecho.png"
        noOfFrames = 1
    }

    spriteType = {
        name = "xiaohui_starfield"
        texturefile = "gfx/event_pictures/xiaohui_starfield.png"
        noOfFrames = 1
    }
}
```

**保存时注意：文件编码必须是 UTF-8 without BOM**，否则游戏无法正确读取。


## 完整操作流程总结

| 步骤 | 操作 | 数量 | 输出 |
|------|------|------|------|
| ① | 用「灰风真可爱.json」生成 4 张人物类事件图（1024×576） | 4 | PNG |
| ② | 用「风景.json」生成 11 张场景类事件图（1024×576） | 11 | PNG |
| ③ | 用「风景.json」生成 24 张图标图（512×512） | 24 | PNG |
| ④ | 将 15 张事件图裁剪为 450×150 | 15 | PNG |
| ⑤ | 将 24 张图标图用 PngPortrait2DDS 转 DDS（512×512，开启Mipmap） | 24 | DDS |
| ⑥ | 将 15 个 PNG 放入 gfx/event_pictures/ | 15 | PNG |
| ⑦ | 将 7 个建筑 DDS 放入 gfx/interface/icons/buildings/ | 7 | DDS |
| ⑧ | 将 7 个科技 DDS 放入 gfx/interface/icons/technologies/ | 7 | DDS |
| ⑨ | 将 10 个组件 DDS 放入 gfx/interface/icons/ship_parts/ | 10 | DDS |
| ⑩ | 创建 xiaohui_100_eventpictures.gfx 文件，放入 gfx/ | 1 | GFX |

**总计：15个PNG + 24个DDS + 1个GFX = 40个文件**

全部完成后，你的 mod 就拥有完整的美术资源了。