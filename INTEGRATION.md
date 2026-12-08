# ArtMD 外部软件接入与编译器使用指南（Integration Guide）

> 本文档面向需要接入 **ArtMD v1.0 词典与编译器** 的外部软件（Python 后端、Node/TS 服务、前端展示端或其他 AI Agent）。
> 仓库地址：`D:\VibeCoding\02_独立应用与工具\ArtMD` ｜ GitHub：`https://github.com/cjj2915761288-cyber/ArtMD`

---

## 1. 引入方式（零第三方依赖 · Python 3.10+）

### 方式 A：可编辑安装（推荐，同机多软件共享同一份最新代码）
```bash
pip install -e "D:\VibeCoding\02_独立应用与工具\ArtMD"
```

### 方式 B：直接挂载路径（无需安装）
```python
import sys
sys.path.insert(0, r"D:\VibeCoding\02_独立应用与工具\ArtMD")
import artmd
```

### 方式 C：非 Python 软件（Node.js / Go / Electron / C#）
- **读取词典结构**：直接读取静态 JSON 文件，无需运行 Python：
  - 全量 142 键：`schema/prompt_dictionary.v1.json`
  - 按业务剪枝：`schema/branches/{all,product,product_no_person,material,character}.json`
- **调用编译器**：通过子进程调用零依赖 CLI：
  ```bash
  python -m artmd compile input.art.md --mode neutral_subject --product "极简白陶瓷香薰机" --aspect 3:2 --format md
  python -m artmd plain input.art.md --placeholder "{{product}}"
  ```

---

## 2. 核心 API 参数与返回值

### 2.1 生图编译器：`artmd.compile_md_for_image_gen(...)`
把 `.art.md` 操控单确定性编译为可直接送入生图模型（GPT-Image / Seedream / Flux / Nano Banana 等）的干净提示词。

```python
from artmd import compile_md_for_image_gen

prompt: str = compile_md_for_image_gen(
    tpl,                        # str: .art.md 文本（也兼容普通纯文本）
    mode="neutral_subject",     # "scene_only" | "neutral_subject" | "smart_swap" | "cube"
    product_desc_zh="",         # str: 替换 {{product}} 的纯中文商品外观描述（scene_only 时可留空）
    short_ref_zh="该产品",       # str: 正文中替换 [O1] / {{product}} 的简短指代词
    aspect_label="",            # str: 可选画幅覆盖，如 "1:1" / "3:2" / "4:3" / "16:9" / "3:4" / "9:16"
    telemetry=None,             # dict | None: 可选 CV 遥测字典（含 composition.focal_bbox），无则留 None
    subject_scale="auto",       # str: "auto"（自动从文本/遥测推理）或显式百分比如 "18%" / "28%"
    prompt_format="md",         # "md"（保留 ##/###/- **字段**：`值` 结构）或 "plain"（去符号纯自然段）
)
```

#### 四种 `mode` 行为说明
| `mode` | 用途 | 编译器自动执行的动作 |
| :--- | :--- | :--- |
| **`scene_only`** | 生成纯空背景场景 | 自动删掉 `### [O1]` 整个核心主体子块、剔除主体投影行、把残留 `{{product}}` 替换为自然留空描述，100% 保留前景道具、材质、机位与光影 |
| **`neutral_subject`** | 同品类无牌防撞款换品 | 将 `{{product}}` 替换为 `product_desc_zh`，注入“全新原创工业设计、零文字零 Logo”与主体体量比例锁 |
| **`smart_swap`** | 跨品类/场景适配换品 | 将 `{{product}}` 替换为 `product_desc_zh`，注入主体体量比例锁并保持前景/环境/光影不变 |
| **`cube`** | 参考立方体构图验证 | 将 `{{product}}` 替换为参考三维哑光立方体，用于检验场景构图与布光还原度 |

---

### 2.2 普通自然段转换：`artmd.md_to_plain_prompt(...)`
用于前端「复制普通格式」按钮，或对接不支持 Markdown 符号的旧生图模型：
```python
from artmd import md_to_plain_prompt

plain_text = md_to_plain_prompt(art_md_text, placeholder="{{product}}")
```
- 自动剥离 `#` / `##` / `###` / `**` / 反引号，按视觉域合并为多段中文自然句；
- 自动跳过 `防跑偏拦截清单` 与 `平台通用红线`（防止负面词污染正向提示词）；
- 自动把 `[O1]` / `[O2]` / `[P1]` 还原为 `{{product}}` / `承托面与环境` / `人物`。

---

### 2.3 操控单渲染器：`artmd.render_master_md(...)`
把结构化字典 JSON 按 12 域母表顺序渲染成标准 `.art.md`：
```python
from artmd import render_master_md

doc = render_master_md(
    title="电商与产品 · 生图全要素动作操控单",
    rule_quote="",                # 建议留空，避免多余指令块
    data={
        "canvas": {"aspect": "无边框满幅横幅画面，3:2 标准摄影比例"},
        "camera": {"shot_scale": "中景产品场景图", "camera_pitch": "略高机位俯拍 25°"},
        "objects": {
            "subject_placement": "{{product}} 位于画面中景偏左，包围盒约占画宽24%、画高28%",
            "setting": "清晨自然光家居木质餐桌",
        },
        "lighting": {"key_light": "左侧窗户射入的柔和清晨日光"},
    },
    branch="product_no_person",   # "all" | "product" | "product_no_person" | "material" | "character"
    o1_placeholder="{{product}}",
)
```
- 自动按 `branch` 剪掉不适用域和字段；
- 自动剔除空字符串和无效占位词（`无` / `没有` / `不适用` / `未入镜` / `N/A` / `none`）；
- 若某域下所有字段均为空，整段自动隐去。

---

### 2.4 词典导出与 LLM 受控词表注入
```python
from artmd import dictionary_stats, export_dictionary_json, format_compact_vocab_for_ai

stats = dictionary_stats()                             # 12 域 142 键与各分支计数
schema = export_dictionary_json("product")             # 结构化 JSON（123 键）
vocab_prompt = format_compact_vocab_for_ai("product")  # 紧凑词表文本，直接拼进 LLM System Prompt
```

---

## 3. 前端模块化 UI 解析规范（12 域折叠卡片 + 单域复制）

前端若要渲染成「可折叠、可单域复制、带 `{{product}}` 占位芯片」的操控面板，只需按以下极简规则解析 `.art.md`：

1. **按 `^## (.+)$` 切分大域卡片**：每个 `## 1. 画幅与构图锁` 对应一张可折叠卡片，卡片右侧的「复制」按钮直接复制该 `##` 段完整文本（方便跨图拼装）；
2. **按 `^### (.+)$` 切分实体子标题**：如 `### [O1] 核心主体 {{product}}`、`### [O2] 场景道具与背景结构`、`### [P1] 人物主体`、`### [M1] 核心材质本体`；
3. **按 `^- \*\*([^*]+)\*\*[：:]\s*`?(.+?)`?$` 切分原子参数行**：左侧渲染加粗标签，右侧渲染参数值；
4. **占位符高亮**：将值中的 `{{product}}`、`{{subject}}`、`[O1]`、`[O2]`、`[P1]`、`[M1]` 渲染为高亮芯片（Chip）；
5. **顶部双复制按钮**：
   - `复制 MD`：复制原始 `.art.md` 全文；
   - `复制普通`：调用 `md_to_plain_prompt`（或在前端用同等正则去符号、跳过 `防跑偏拦截清单` 和 `平台通用红线`）输出纯自然段。

---

## 4. 接入避坑铁律（必读）

1. **绝不把负面字段送进正向提示词**：`防跑偏拦截清单` 与 `平台通用红线` 仅用于文档审阅或单独传入生图接口的 `negative_prompt` 参数；`compile_md_for_image_gen` 与 `md_to_plain_prompt` 已内置自动剥离。
2. **主体占比优先写线性宽高**：在 `objects.subject_placement` 中尽量写 `包围盒约占画宽X%、画高Y%`；如果写了面积占比（如 `面积约占画面 15%`），编译器会自动按 $\sqrt{\text{area}}$ 换算为等效线性宽高（避免把 15% 面积误缩成 2.25%）。
3. **特写景别无需手动关体量锁**：当 `camera.shot_scale` 包含 `特写 / 紧致特写 / 极近特写 / 微距` 时，编译器在 `subject_scale="auto"` 下会自动禁用小主体缩小锁与禁止裁切语句，避免首句和正文景别打架。
4. **不要把 `{{product}}` 留到生图模型**：发给生图模型前必须经过 `compile_md_for_image_gen` 完成替换或 `scene_only` 剔除，否则部分生图模型会在画面中直接画出 `{{product}}` 字样。
5. **严禁自造字段名**：所有新增/编辑字段必须来自 `schema/prompt_dictionary.v1.json` 定义的 12 域 142 键；未来扩展新行业（如游戏、CG）应以新版本（`v1.1+`）增量追加，保持向后兼容。
