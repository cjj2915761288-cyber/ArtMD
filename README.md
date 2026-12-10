# ArtMD — Visual Prompt Dictionary & Control Specification (v1.0)

> 在线体验与实测模板库：[Art词库 (cgcontrol.cn/prompts)](https://cgcontrol.cn/prompts) · 协议规范：[SPEC.md](SPEC.md) · 外部接入指南：[INTEGRATION.md](INTEGRATION.md)

**ArtMD (Art Markdown)** 是一套面向商业摄影、电商换品、PBR 材质复用与数字人像生成的**结构化视觉提示词词典与编译协议**。

**核心理念**：用一份人类可读、可逐行微调的 **12 视觉域 · 142 原子词条** Markdown 操控单替代杂乱的自然语言长段与深层嵌套 JSON，再通过确定性编译器输出无符号干扰、带主体体量比例锁的高精度生图提示词。

---

## 为什么 ArtMD 的 Markdown 结构最强？（模块化分域操控）

传统提示词是一整段密密麻麻的文字墙，JSON Schema 又是层层花括号；而 **ArtMD 按固定 1→12 视觉域拆分**，天生适合渲染为**可折叠、可单域独立复制、可跨图自由拼装的模块化操控面板**：

| 折叠总览：12 大独立可复制视觉域 | 展开单域：一行一原子参数 + `{{product}}` 占位锚点 |
| :---: | :---: |
| ![ArtMD 模块化 12 视觉域操控面板](assets/showcase/artmd_modular_ui.jpg) | ![ArtMD 展开单域与占位锚点](assets/showcase/artmd_modular_expanded.jpg) |

- **单域独立复用**：只想要图 A 的 **`11. 布光、自发光与色彩影调锁`** + 图 B 的 **`2. 镜头与光学锁`**？直接点击对应域右侧「复制」自由拼装，像搭积木一样组合视觉参数；
- **局部修改零漂移**：想改动作只展开 **`5. 人物全身与手部动作锁`**，想调色只展开 **`12. 媒介质感、滤镜与红线约束锁`**，绝不误伤其他维度；
- **双格式一键切换**：编辑审阅用结构化 `MD`（`复制 MD`），兼容旧工具或纯文本输入框时一键编译为无符号自然段（`复制普通`）。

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

## 为什么做 ArtMD？

当前图像生成工作流普遍面临三个工程痛点：

1. **自然语言流水账难维护**：想单独修改「机位俯仰角」或「右手手势」，往往需要重写整段提示词，容易引发全局风格漂移。
2. **JSON Schema 对人不友好**：多层花括号难以人工审阅与微调，直接喂给生图模型也容易被语法符号干扰。
3. **跨品类换品失真**：替换 `{{product}}` 后，模型常把 15% 占比的小主体放大成微距特写，或把中性白平衡擅自改成暖黄复古滤镜。

**ArtMD 的解法是「单一真源母表 + 只做减法的分支剪枝 + 人类编辑层与生图编译层分离」**：

- **12 大视觉域 · 142 原子键（Single Source of Truth）**：自顶向下固定顺序（画幅构图 → 镜头光学 → 空间景层 → 物品与阵列 → 人物姿态 → 人-物-景交互 → 人物身份 → 服装配饰 → 发型妆容 → 材质微观表面 → 布光与色彩影调 → 媒介质感与红线约束）。
- **只做减法的分支剪枝（Branch Pruning）**：电商有人物、电商无人物、材质复用、人物档案 4 个分支全部从同一份 142 键母表裁剪生成，绝不自造字段或打乱顺序。
- **确定性编译器（Deterministic Compiler）**：
  - 自动剔除空值、无效占位词（`无` / `不适用` / `未入镜` / `N/A`）与纯负向红线行（防止正向提示词被负面词污染）；
  - 自动解析 `画宽X%、画高Y%` 并换算为生图模型可理解的自然体量锚点（如 `紧凑小主体，约六分之一`）；
  - 原生支持 `scene_only`（纯空场景去主体）、`neutral_subject`（无牌防撞款换品）、`smart_swap`（场景适配换品）与 `cube`（参考立方体验证）。

---

## 分支剪枝矩阵（Branch Matrix）

| 分支 (`branch`) | 适用场景 | 保留词条数 | 剪枝规则 | JSON Schema |
| :--- | :--- | :---: | :--- | :--- |
| **`all`** | 全量母表（协议真源） | **142** | 完整 12 大视觉域 | [all.json](schema/branches/all.json) |
| **`product`** | 电商与产品（有人物交互） | **123** | 剪除 `material` 域及人物卡专用键 | [product.json](schema/branches/product.json) |
| **`product_no_person`** | 电商与产品（无人物纯景） | **81** | 剪除 `material` 及全部人物/人机交互键 | [product_no_person.json](schema/branches/product_no_person.json) |
| **`material`** | 微距 PBR 材质复用 | **57** | 保留 `material [M1]` + 载体 `[O1]` + 镜头光影 | [material.json](schema/branches/material.json) |
| **`character`** | 商业人像 / 数字人档案 | **74** | 保留人物姿态/身份/服装/发型 + 棚拍光影 | [character.json](schema/branches/character.json) |

完整词典规范请参阅：[SPEC.md](SPEC.md) · [docs/PROMPT_DICTIONARY.md](docs/PROMPT_DICTIONARY.md)

---

## 快速开始（零第三方依赖 · Python 3.10+）

### 1. 安装 / 本地运行

```bash
pip install -e .
```

或直接通过模块运行（无需安装任何外部依赖）：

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

仓库内置了即插即用的 [skills/artmd/SKILL.md](skills/artmd/SKILL.md)，可直接复制到 Claude Code / Cursor / Antigravity 等支持 `SKILL.md` 的 Agent 目录中，让 AI 严格按 ArtMD 12 域词典进行看图反推与提示词编写。

---

## 目录结构

```text
ArtMD/
├── README.md                        # 项目总览与快速上手
├── SPEC.md                          # ArtMD v1.0 正式协议规范
├── LICENSE                          # MIT 开源协议
├── pyproject.toml                   # Python 零依赖包配置
├── artmd/
│   ├── __init__.py                  # 公共 API 导出
│   ├── dictionary.py                # 12 域 142 键母表真源与分支剪枝引擎
│   ├── compiler.py                  # ArtMD 渲染器与生图编译器
│   ├── cli.py                       # CLI 工具（stats / export / compile / plain）
│   └── __main__.py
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

## 开源协议

本项目基于 [MIT License](LICENSE) 开源。欢迎提出 Issue、补充视觉术语或扩展多语言词表映射。
