---
name: skill-router
description: 总控路由技能——每次回答用户问题前，先检查此技能目录下是否有能用的子技能。匹配到则优先调用子技能的方法论来完成任务。
---

# 技能总控路由（Master Skill Router）

> **核心规则**：每次回答用户问题前，先扫描下方的"触发词匹配表"，看是否有匹配的 skill。如有，则读取对应 SKILL.md 并按其方法论执行。

---

## 触发词匹配表

### 🎬 视频创作类

| 技能名称 | 触发词 | 路径 |
|----------|--------|------|
| **viral-video-copywriting** | 短视频文案、抖音文案、爆款视频、口播脚本、视频标题 | `viral-video-copywriting/viral-video-copywriting/SKILL.md` |
| **video-creation-suite** | 做视频、视频创作、原创视频、视频二创、视频分析 | `video-creation-suite/video-creation-suite/SKILL.md` |
| **video-creation-pro** | 专业视频、10智能体、商品视频、品牌视频 | `video-creation-pro/video-creation-pro/SKILL.md` |
| **video-creation-collaborator** | 视频协同、11智能体、视频管理、影品智创 | `video-creation-collaborator/video-creation-collaborator/SKILL.md` |
| **product-video-creator** | 商品视频、产品宣传片、电商短视频 | `product-video-creator/product-video-creator/SKILL.md` |
| **pet-commerce-creator** | 萌宠视频、宠物带货、宠物短视频 | `pet-commerce-creator/pet-commerce-creator/SKILL.md` |
| **ecommerce-video-marketing** | 电商视频、营销视频、带货视频脚本 | `ecommerce-video-marketing/ecommerce-video-marketing/SKILL.md` |
| **video-recreation** | 视频二创、二次创作、视频反推、素材生成 | `video-recreation/video-recreation/SKILL.md` |
| **video-frame-extractor** | 视频抽帧、视频分析、画面提取、提示词反推 | `video-frame-extractor/video-frame-extractor/SKILL.md` |
| **video-transcript-downloader** | 下载视频、提取字幕、下载音频、youtube下载 | `video-transcript-downloader/video-transcript-downloader/SKILL.md` |
| **three-body-video-creator** | 三体视频、三体、科幻视频 | `three-body-video-creator/three-body-video-creator/SKILL.md` |
| **historical-science-video-prod** | 历史科普、科学视频、3分钟科普、科普短视频 | `historical-science-video-prod/historical-science-video-prod/SKILL.md` |
| **digital-avatar-shopping-video** | 数字人、带货数字人、导购数字人、小省导购 | `digital-avatar-shopping-video/digital-avatar-shopping-video/SKILL.md` |
| **agentkit-multimedia-shopping** | 多媒体带货、导购员视频、竖屏带货 | `agentkit-multimedia-shopping/agentkit-multimedia-shopping/SKILL.md` |
| **dream-video-prompt-generator** | 视频提示词、即梦提示词、视频生成提示词 | `dream-video-prompt-generator/dream-video-prompt-generator/SKILL.md` |
| **infinitetalk** | 视频配音、唇形同步、数字人配音 | `infinitetalk/infinitetalk/SKILL.md` |
| **infinitetalk-shopping-avatar** | 数字人带货提示词、Image-to-Video | `infinitetalk-shopping-avatar/infinitetalk-shopping-avatar/SKILL.md` |
| **remotion-video-enhancer** | 视频转场、视频动画、Framer Motion | `remotion-video-enhancer/remotion-video-enhancer/SKILL.md` |

### ✍️ 内容创作类

| 技能名称 | 触发词 | 路径 |
|----------|--------|------|
| **content-research-writer** | 写文章、研究写作、内容研究、带引用的文章 | `content-research-writer/SKILL.md` |
| **ecommerce-copywriter** | 电商文案、商品文案、产品图片文案、淘宝文案 | `ecommerce-copywriter/ecommerce-copywriter/SKILL.md` |
| **product-marketing-copywriter** | 营销文案、品牌文案、推广文案、产品推广 | `product-marketing-copywriter/product-marketing-copywriter/SKILL.md` |
| **xiaohongshu-makeup** | 小红书、小红书笔记、美妆内容、护肤笔记 | `xiaohongshu-makeup/xiaohongshu-makeup/SKILL.md` |
| **historical-interview-scripts** | 历史访谈、古人访谈、穿越访谈、搞笑历史 | `historical-interview-scripts/historical-interview-scripts/SKILL.md` |
| **wechat-hotspot-publisher** | 热点发布、热点内容、多平台发布、公众号发布 | `wechat-hotspot-publisher/wechat-hotspot-publisher/SKILL.md` |

### 📊 PPT/演示类

| 技能名称 | 触发词 | 路径 |
|----------|--------|------|
| **ppt-generator** | 做PPT、生成PPT、PPT制作、演示文稿、幻灯片 | `ppt-generator/ppt-generator/SKILL.md` |
| **ppt-roadshow-generator** | 路演视频、PPT视频、演示视频、配音PPT | `ppt-roadshow-generator/ppt-roadshow-generator/SKILL.md` |
| **pptx-generator** | 生成pptx、导出PPT、PPTX文件 | `pptx-generator/pptx-generator/SKILL.md` |
| **nanobanana-ppt-visualizer** | PPT美化、PPT视觉、PPT风格、演示增强 | `nanobanana-ppt-visualizer/nanobanana-ppt-visualizer/SKILL.md` |
| **data-storytelling** | 数据故事、数据报告、数据可视化、数据叙事 | `data-storytelling/data-storytelling/SKILL.md` |

### 📤 内容发布类

| 技能名称 | 触发词 | 路径 |
|----------|--------|------|
| **content-creation-publisher** | 内容发布、采集发布、全流程发布 | `content-creation-publisher/SKILL.md` |
| **baoyu-post-to-wechat** | 发布公众号、发微信、公众号文章、图文发布 | `content-creation-publisher/baoyu-post-to-wechat/SKILL.md` |
| **baoyu-post-to-x** | 发推特、发X、post to X、tweet | `content-creation-publisher/baoyu-post-to-x/SKILL.md` |
| **x-article-publisher** | X文章、发布X Article、长文推特 | `qiaomu-x-article-publisher/SKILL.md` |
| **wechatsync-publisher** | 多平台同步、一键发布、同步到公众号 | `wechatsync-publisher/wechatsync-publisher/SKILL.md` |

### 📥 内容采集/处理类

| 技能名称 | 触发词 | 路径 |
|----------|--------|------|
| **baoyu-url-to-markdown** | 网页转markdown、采集网页、保存网页、URL转文章 | `content-creation-publisher/baoyu-url-to-markdown/SKILL.md` |
| **baoyu-format-markdown** | 格式化markdown、排版优化、文章格式化 | `content-creation-publisher/baoyu-format-markdown/SKILL.md` |
| **article-illustrator** | 文章配图、智能配图、生成插图、配图 | `article-illustrator/article-illustrator/SKILL.md` |
| **paper-analysis-assistant** | 论文分析、arXiv、论文解读、论文PPT | `paper-analysis-assistant/paper-analysis-assistant/SKILL.md` |
| **pdf-processing-pro** | PDF处理、PDF表单、PDF提取、PDF批处理 | `pdf-processing-pro/pdf-processing-pro/SKILL.md` |
| **law-to-markdown** | 法条转markdown、法律文件转换、法规转格式 | `legal-assistant-skills-main/law-to-markdown/SKILL.md` |

### 🎵 音频/语音类

| 技能名称 | 触发词 | 路径 |
|----------|--------|------|
| **tts-voice-synthesis** | 语音合成、文字转语音、配音、TTS | `tts-voice-synthesis/SKILL.md` |
| **qwen3-tts-local** | 本地语音、Edge-TTS、离线语音合成 | `qwen3-tts-local/qwen3-tts-local/SKILL.md` |
| **qwen3-asr-assistant** | 语音转文字、录音转文字、ASR、会议纪要 | `qwen3-asr-assistant/qwen3-asr-assistant/SKILL.md` |
| **poetry-music-visual** | 古诗词配乐、诗词MV、诗词可视化、诗词配图 | `poetry-music-visual/poetry-music-visual/SKILL.md` |

### 🎨 设计/可视化类

| 技能名称 | 触发词 | 路径 |
|----------|--------|------|
| **frontend-design** | 前端设计、网页设计、UI组件、web页面 | `frontend-design/frontend-design/SKILL.md` |
| **web-design-analyzer** | 设计分析、设计系统、UI分析、配色提取 | `web-design-analyzer/web-design-analyzer/SKILL.md` |
| **pop-up-book-illustration** | 3D插图、弹出书、立体书、纸艺风格 | `pop-up-book-illustration/pop-up-book-illustration/SKILL.md` |
| **web-to-app** | 网页转APP、网页打包、桌面应用、Tauri | `web-to-app/web-to-app/SKILL.md` |

### 🛠 开发/工具类

| 技能名称 | 触发词 | 路径 |
|----------|--------|------|
| **chrome-automation** | 浏览器自动化、Chrome控制、CDP、自动操作浏览器 | `chrome-automation/chrome-automation/SKILL.md` |
| **media-processor** | 视频处理、格式转换、FFmpeg、压缩、图像处理 | `media-processor/media-processor/SKILL.md` |
| **agent-team** | 智能体团队、多角色协作、团队会议 | `agent-team/agent-team/SKILL.md` |
| **multi-agent-meeting** | 多智能体会议、AI辩论、多角度决策 | `multi-agent-meeting/multi-agent-meeting/SKILL.md` |
| **intelligent-content-system** | 智能内容系统、自动发布流程 | `intelligent-content-system/SKILL.md` |

### 📈 产品/商业类

| 技能名称 | 触发词 | 路径 |
|----------|--------|------|
| **product-manager-toolkit** | 产品经理、PRD、需求优先级、产品策略、GTM | `product-manager-toolkit/product-manager-toolkit/SKILL.md` |
| **stock-analysis** | 股票分析、个股分析、技术指标、走势预测 | `stock-analysis/stock-analysis/SKILL.md` |
| **contract-review** | 合同审查、法律审核、合同风险、条款审查 | `legal-assistant-skills-main/contract-review/SKILL.md` |
| **tailored-resume-generator** | 简历、定制简历、求职简历、简历优化 | `tailored-resume-generator/tailored-resume-generator/SKILL.md` |

### 📝 知识管理类

| 技能名称 | 触发词 | 路径 |
|----------|--------|------|
| **obsidian-markdown** | Obsidian、wikilinks、callouts、obsidian笔记 | `obsidian-skills-integrated/obsidian-markdown/SKILL.md` |
| **obsidian-bases** | Obsidian数据库、.base文件、表格视图 | `obsidian-skills-integrated/obsidian-bases/SKILL.md` |
| **json-canvas** | Canvas、脑图、流程图、.canvas文件 | `obsidian-skills-integrated/json-canvas/SKILL.md` |

### 🌟 其他

| 技能名称 | 触发词 | 路径 |
|----------|--------|------|
| **bedtime-story** | 睡前故事、儿童故事、讲个故事、成语故事 | `bedtime-story/bedtime-story/SKILL.md` |
| **find-skills** | 找技能、搜索技能、安装技能、有没有XX技能 | `find-skills/SKILL.md` |
| **moltbook** | moltbook、AI社交、发帖、AI社区 | `moltbook/SKILL.md` |

---

## 执行流程

1. **接收用户消息** → 扫描上述触发词表
2. **匹配到技能** → 读取对应 `SKILL.md` 文件，按其方法论执行
3. **未匹配到** → 使用通用能力直接回答
4. **不确定时** → 读取 `CLAUDE_SKILLS_文档.md` 查看完整技能清单

---

> ⚠️ 注意：这些技能以 SKILL.md 文档形式存在，需要通过读取文件并按文档指引执行来使用，而非通过 Skill tool 调用。
