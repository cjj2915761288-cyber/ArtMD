# ArtMD — 12-Dimension Structured AI Image Prompt Standard & Visual Dictionary (v1.0)

<p align="center">
  <strong>中文 / English</strong> · Official Open Standard by <a href="https://cgcontrol.cn/"><strong>CGControl · Art词库（Art Control）</strong></a>
</p>

<p align="center">
  <a href="https://cgcontrol.cn/"><strong>免费 AI 生图提示词网站（2,600+ 实测库）</strong></a> ·
  <a href="https://cgcontrol.cn/prompts"><strong>在线浏览全部 ArtMD 控图模板</strong></a> ·
  <a href="https://cgcontrol.cn/matrix"><strong>7 大主流 AI 生图模型实测评测矩阵</strong></a>
</p>

> **ArtMD (Art Markdown)** 是由 **[CGControl · Art词库 (cgcontrol.cn)](https://cgcontrol.cn/)** 推出的开源**结构化 AI 视觉提示词词典与确定性生图编译协议**（12 大视觉域 · 142 个原子操控词条），面向商业摄影、电商换品、PBR 材质复用、数字人像与 AI Agent 工作流。
>
> *ArtMD is an open-source structured Markdown visual prompt specification (12 canonical domains, 142 atomic keys) and zero-dependency compiler for commercial product photography, e-commerce product swap (`{{product}}`), PBR materials, and AI agent skills.*

---

## 为什么 ArtMD 的 Markdown 结构最强？（模块化分域操控）

传统散文式提示词改一个字整张图就容易“抽盲盒”跑偏，JSON Schema 又是层层花括号难以人工微调；而 **ArtMD 按固定 1→12 视觉域拆分**，天生适合渲染为**可折叠、可单域独立复制、可跨图自由拼装的模块化操控面板**：

| 折叠总览：12 大独立可复制视觉域 | 展开单域：一行一原子参数 + `{{product}}` 占位锚点 |
| :---: | :---: |
| ![ArtMD 模块化 12 视觉域操控面板](assets/showcase/artmd_modular_ui.jpg) | ![ArtMD 展开单域与占位锚点](assets/showcase/artmd_modular_expanded.jpg) |

- **模块级跨图互换**：只想要图 A 的 **`11. 布光、自发光与色彩影调锁`** + 图 B 的 **`2. 镜头与光学锁`**？直接点击对应域右侧「复制」像搭积木一样自由拼装，其余维度稳定不崩；
- **一键替换主体 `{{product}}`**：把任意电商商拍大片的镜头、前景道具与布光直接套用到你的产品上，自动锁定主体画面占比；
- **普通提示词 + ArtMD 双格式一键切换**：兼容 **GPT Image 2.5 / 2.6、Nano Banana 2.1、即梦 Seedream 5.0 / 5.5、Qwen-Image-3-Pro、混元 Hy Image 3.5、Midjourney V8.2** 等主流生图模型；
- **全站免费免登录体验**：在线浏览 **2,600+ 实测配图与完整参数操控单** — **[https://cgcontrol.cn/prompts](https://cgcontrol.cn/prompts)**

---

## 实测效果对比（Showcase）

> 以下展示图**全部由同一份 `.art.md` 操控单经 `artmd.compiler` 纯代码编译后直接生成**——只切换编译模式（`scene_only` / `smart_swap`）或替换 `{{product}}`，构图、机位、前景道具、光影色温与主体体量比例保持高度锁定。

### 1. 现代音乐书桌横幅：纯空场景 vs 跨品类换品（同规格 3 连出图）

| `mode="scene_only"`（自动摘除 `[O1]`） | `smart_swap` → 陶木桌面花器 | `smart_swap` → 木拱桌面沙漏 |
| :---: | :---: | :---: |
| ![纯空场景](assets/showcase/desk_01_scene_only.jpg) | ![陶木桌面花器](assets/showcase/desk_02_ceramic_vase.jpg) | ![木拱桌面沙漏](assets/showcase/desk_03_hourglass.jpg) |

### 2. 复古暖光书桌：微缩小主体占比锁（约 12%，严防模型擅自放大成特写）

| `smart_swap` → 复古黄铜桌面时钟 | `smart_swap` → 复古陶瓷桌面扩香器 |
| :---: | :---: |
| ![复古黄铜桌面时钟](assets/showcase/study_01_brass_clock.jpg) | ![复古陶瓷桌面扩香器](assets/showcase/study_02_ceramic_diffuser.jpg) |

---

## ArtMD 12 维全要素动作操控单结构（12 Domains · 142 Atomic Keys）

| 编号 | 模块名称 | 核心控制要素 | 典型应用场景 |
| :---: | :--- | :--- | :--- |
| `## 1` | **画幅与构图锁** (`canvas`) | 画幅比例、三分法/留白区域、四边裁切边界 | 电商主图、详情页横幅、社媒竖版 |
| `## 2` | **镜头与光学锁** (`camera`) | 景别、机位俯仰角（平视 / 50° 俯拍 / 90° 顶拍）、等效焦段、景深 | 统一店铺视觉视角 |
| `## 3` | **空间与景层分布** (`spatial`) | 前景 / 中景 / 后景层次、主导视觉动线、实景留白疏密 | 场景图跨环境迁移 |
| `## 4` | **物品本体与场景阵列锁** (`objects`) | 核心主体 `{{product}}` 落位占比与姿态、道具与结构阵列 | 电商产品无损替换 |
| `## 5` | **人物全身与手部动作锁** (`person_pose`) | 模特站姿/坐姿、手部握持与指节动作 | 模特展示、手模持物 |
| `## 6` | **人-物-景交互与物理关系锁** (`relations`) | 接触点、接触阴影、物理支撑、遮挡关系 | 消除悬浮穿模 |
| `## 7` | **人物身份与脸部锁** (`person_id`) | 族群特征、年龄、肤质、表情、视线方向 | 亚洲/欧美男女模控图 |
| `## 8` | **人物服装与配饰锁** (`person_outfit`) | 穿搭材质、版型领口、配色与配饰禁用限制 | 服装与生活方式场景 |
| `## 9` | **人物发型与妆容锁** (`person_hair`) | 发型轮廓、发丝光感、妆容克制度 | 高清人像商业棚拍 |
| `## 10` | **材质本体与微观表面锁** (`material`) | 粗糙度、金属度、各向异性拉丝、透光折射、倒角工艺 | PBR 材质精修复用 |
| `## 11` | **布光、自发光与色彩影调锁** (`lighting`) | 主光方向与软硬、辅光光比、轮廓光、色温、色板比例 | 明暗影调跨图迁移 |
| `## 12` | **媒介质感、滤镜与红线约束锁** (`finish`) | 商业棚拍/胶片质感、白平衡/暗部偏色、防跑偏拦截清单 | 风格统一与防畸形 |

---

## 分支剪枝矩阵（Branch Pruning Matrix）

全协议只维护一份 142 键母表，各业务分支**只做减法剪枝**，绝不自造字段名或打乱顺序：

| 分支 (`branch`) | 适用场景 | 保留词条数 | 剪枝规则 | JSON Schema |
| :--- | :--- | :---: | :--- | :--- |
| **`all`** | 全量母表（协议真源） | **142** | 完整 12 大视觉域 | [all.json](schema/branches/all.json) |
| **`product`** | 电商与产品（有人物交互） | **123** | 剪除 `material` 域及人物卡专用键 | [product.json](schema/branches/product.json) |
| **`product_no_person`** | 电商与产品（无人物纯景） | **81** | 剪除 `material` 及全部人物/人机交互键 | [product_no_person.json](schema/branches/product_no_person.json) |
| **`material`** | 微距 PBR 材质复用 | **57** | 保留 `material [M1]` + 载体 `[O1]` + 镜头光影 | [material.json](schema/branches/material.json) |
| **`character`** | 商业人像 / 数字人档案 | **74** | 保留人物姿态/身份/服装/发型 + 棚拍光影 | [character.json](schema/branches/character.json) |

完整协议规范与全量词典请参阅：[SPEC.md](SPEC.md) · [docs/PROMPT_DICTIONARY.md](docs/PROMPT_DICTIONARY.md)

---

## 主流 AI 生图模型 6 维实测评测矩阵（Benchmark）

完整高清实测样图与双模型并排放大对照，请访问 **[CGControl 模型评测矩阵 (https://cgcontrol.cn/matrix)](https://cgcontrol.cn/matrix)**：

| 模型（Model） | 还原和合成 | 人物视觉 | 文字准确 | 长提示词精准 | UI 设计 | 三维空间 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **GPT Image 2.5 Sunburst** | 93 | **98** | 93 | **93** | 93 | 90 |
| **Nano Banana 2.1** | 92 | 77 | 90 | 81 | **95** | **93** |
| **Seedream 5.5** | 90 | 86 | **95** | — | 93 | **93** |
| **SeeDream V5.0 Pro** | **93** | 88 | 93 | 80 | 93 | 86 |
| **Qwen-Image-3-Pro** | **93** | 72 | 90 | 76 | **95** | 90 |
| **Hy Image 3.5 preview** | 90 | 81 | 78 | 72 | 84 | 86 |
| **Midjourney V8.2** | 50 | 79 | 40 | — | 49 | 40 |

---

## 快速开始（零第三方依赖 · Python 3.10+）

### 1. 安装 / CLI 运行

```bash
pip install -e .
```

或直接运行模块（无需安装任何外部依赖）：

```bash
# 查看词典统计与各分支词条数
python -m artmd stats

# 导出指定分支的 JSON / Markdown / LLM 紧凑词表
python -m artmd export --branch product_no_person --format json
python -m artmd export --branch all --format markdown
python -m artmd export --branch product --format vocab

# 编译 .art.md 操控单为生图提示词（换品 / 纯空场景 / 纯自然段）
python -m artmd compile examples/product_scene.art.md \
  --mode neutral_subject \
  --product "一款极简无品牌的哑光白陶瓷香薰机" \
  --aspect 3:2 \
  --format md

# 编译为纯空场景（自动移除 [O1] 核心主体与主体投影，完整保留前景道具与光影）
python -m artmd compile examples/product_scene.art.md --mode scene_only --format plain
```

### 2. Python SDK

```python
from artmd import (
    export_dictionary_json,
    render_master_md,
    compile_md_for_image_gen,
)

# 1) 读取某分支标准词典 Schema
schema = export_dictionary_json("product_no_person")
print(schema["domain_count"], schema["field_count"])  # 7 81

# 2) 按母表渲染一份 ArtMD 操控单（自动裁剪空值与不适用项）
doc = render_master_md(
    "电商与产品 · 操控单",
    "",
    {
        "canvas": {"aspect": "无边框满幅横幅画面，3:2 标准摄影比例"},
        "objects": {
            "subject_placement": "{{product}} 位于画面中景偏左，包围盒约占画宽22%、画高26%",
            "setting": "清晨自然光家居木质餐桌",
        },
        "lighting": {"key_light": "左侧窗户射入的柔和清晨日光"},
    },
    branch="product_no_person",
    o1_placeholder="{{product}}",
)

# 3) 编译为可直接送入生图模型的提示词
prompt = compile_md_for_image_gen(
    doc,
    mode="neutral_subject",
    product_desc_zh="一款极简无品牌的哑光白陶瓷扩香石",
    aspect_label="3:2",
    prompt_format="plain",
)
print(prompt)
```

### 3. 作为 Agent Skill 使用

仓库内置即插即用的 [skills/artmd/SKILL.md](skills/artmd/SKILL.md)，可直接复制到 Claude Code / Cursor / Antigravity 等支持 `SKILL.md` 的 Agent 目录中，让 AI 严格按 ArtMD 12 域词典编写与编译生图提示词。

---

## 目录结构

```text
ArtMD/
├── README.md                        # 项目总览、实测展示与快速上手
├── SPEC.md                          # ArtMD v1.0 正式协议规范
├── LICENSE                          # MIT 开源协议
├── pyproject.toml                   # Python 零依赖包配置
├── artmd/
│   ├── __init__.py                  # 公共 API 导出
│   ├── dictionary.py                # 12 域 142 键母表真源与分支剪枝引擎
│   ├── compiler.py                  # ArtMD 渲染器与确定性生图编译器
│   ├── cli.py                       # CLI 工具（stats / export / compile / plain）
│   └── __main__.py
├── assets/showcase/                 # 模块化 UI 展示与同规格实测对比图
├── docs/
│   └── PROMPT_DICTIONARY.md         # 自动生成的 142 键全量 Markdown 词典
├── schema/
│   ├── prompt_dictionary.v1.json    # 全量机器可读 JSON Schema
│   └── branches/                    # 5 个分支的剪枝 JSON Schema
├── examples/                        # 4 类场景标准 .art.md 示例
├── skills/
│   └── artmd/SKILL.md               # 即插即用 Agent Skill
└── tests/
    └── test_artmd.py                # 自动化单元测试
```

---

## 相关链接（Official Links）

- 官方网站（免费 AI 生图提示词网站）：[CGControl · Art词库 (https://cgcontrol.cn/)](https://cgcontrol.cn/)
- 提示词灵感广场（2,600+ ArtMD 实测模板）：[https://cgcontrol.cn/prompts](https://cgcontrol.cn/prompts)
- 7 大主流 AI 生图模型实测评测矩阵：[https://cgcontrol.cn/matrix](https://cgcontrol.cn/matrix)

## 开源协议（License）

本项目基于 [MIT License](LICENSE) 开源。欢迎社区采用与扩展，引用规范时欢迎注明出处 **[CGControl · Art词库 (https://cgcontrol.cn/)](https://cgcontrol.cn/)**。
