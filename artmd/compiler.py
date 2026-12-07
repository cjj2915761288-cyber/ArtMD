"""ArtMD Renderer & Deterministic Prompt Compiler (v1.0).

Converts structured dictionary values into human-editable ArtMD Markdown control sheets,
and compiles ArtMD documents into clean, model-ready prompts (preserving Markdown structure
or flattening to pure-Chinese natural paragraphs) with automatic subject-scale inference.
"""

from __future__ import annotations

import math
import re
from typing import Any

from . import dictionary as pdict

SPEC_VERSION = pdict.DICT_VERSION

_EMPTY_NA_RE = re.compile(
    r"^(?:"
    r"无|没有|暂无|无此项|无相关|无特殊|不适用|不涉及|未出现|未入镜|不可见|无法判断|无法判定|无法确定|无法确认|看不清|"
    r"画面中?(?:没|没有|无)人物.*|无人物.*|不适用[，,：:\s].*|未入镜[，,：:\s].*|无(?:自发光|轮廓光|逆光|实景光源|配饰|特效|交互|前景遮挡|光斑|动态模糊).*|"
    r".*(?:完全不可见|完全未入镜|无可见发型|无法判定表情|无法判断|无法确认|面部未入镜|头面部未入镜).*|"
    r"none|n/?a|null|not\s+applicable|no\s+(?:person|people|human|subject|rim\s*light|practical|emissive|glow|accessories).*|-"
    r")$",
    re.I,
)

_SKIP_POSITIVE_FIELDS = {"防跑偏拦截清单", "平台通用红线"}

_EMPTY_PRODUCT_PATTERNS: list[tuple[str, str]] = [
    (r"近处的\s*\{\{\s*product\s*\}\}\s*完整可见[，,、]?\s*同时", "同时"),
    (r"朝\s*\{\{\s*product\s*\}\}\s*的俯视角", "俯视角"),
    (r"朝\s*\{\{\s*product\s*\}\}\s*的", ""),
    (r"\{\{\s*product\s*\}\}\s*仍清晰", "中景承托面清晰"),
    (r"承托\s*\{\{\s*product\s*\}\}", "承托面自然留空"),
    (r"\{\{\s*product\s*\}\}\s*四周", "中景中央四周"),
    (r"汇向\s*\{\{\s*product\s*\}\}", "汇向中景中央空位"),
    (r"置于[^，。,；;]*?上的\s*\{\{\s*product\s*\}\}", "自然留空的中景承托面"),
    (r"与\s*\{\{\s*product\s*\}\}", ""),
    (r"\{\{\s*product\s*\}\}", "中景留空位置"),
]

_ASPECT_ORIENT_ZH: dict[str, str] = {
    "1:1": "正方形方图",
    "4:3": "横幅",
    "3:2": "横幅",
    "16:9": "宽屏横幅",
    "21:9": "超宽横幅",
    "3:4": "竖幅",
    "2:3": "竖幅",
    "9:16": "竖屏",
}


def _clean(val: Any) -> str:
    s = str(val or "").replace("`", "'").replace("\r\n", " ").replace("\n", " ").strip(" ，,；;。")
    if not s or _EMPTY_NA_RE.match(s):
        return ""
    return s


def render_master_md(
    title: str,
    rule_quote: str,
    data: dict[str, dict[str, Any]],
    *,
    branch: str = "product",
    o1_placeholder: str = "",
) -> str:
    """Render any branch's atomic multi-line ArtMD document strictly from PROMPT_DICTIONARY + BRANCH_PRUNE."""
    if branch not in pdict.BRANCH_PRUNE:
        raise ValueError(f"Unknown branch '{branch}'. Expected one of: {', '.join(pdict.BRANCH_PRUNE)}")
    prune = pdict.BRANCH_PRUNE[branch]
    drop_doms = prune["drop_domains"]
    drop_keys = prune["drop_keys"]

    lines: list[str] = [f"# {title}"]
    if _clean(rule_quote):
        lines += ["", f"> **执行规则**：{rule_quote}"]
    for dkey, dtitle, fields in pdict.PROMPT_DICTIONARY:
        if dkey in drop_doms:
            continue
        sec_data = data.get(dkey) or {}
        sec_rows: list[str] = []
        last_sub: str | None = None
        for fkey, flabel, sub, _opts in fields:
            if f"{dkey}.{fkey}" in drop_keys:
                continue
            val = _clean(sec_data.get(fkey))
            if not val:
                continue
            if sub and sub != last_sub:
                sub_title = f"{sub} `{o1_placeholder}`" if (sub == "[O1] 核心主体" and o1_placeholder) else sub
                sec_rows.append(f"### {sub_title}")
                last_sub = sub
            elif not sub:
                last_sub = None
            sec_rows.append(f"- **{flabel}**：`{val}`")
        if sec_rows:
            lines += ["", f"## {dtitle}", *sec_rows]

    md = "\n".join(lines).strip()
    if o1_placeholder and o1_placeholder not in md:
        md += f"\n- **主体占位**：`{o1_placeholder}`"
    return md


def _pct_to_fraction_zh(pct: int) -> str:
    if pct <= 11:
        return "约九分之一"
    if pct <= 13:
        return "约八分之一"
    if pct <= 15:
        return "约七分之一"
    if pct <= 18:
        return "约六分之一"
    if pct <= 22:
        return "约五分之一"
    if pct <= 28:
        return "约四分之一"
    if pct <= 37:
        return "约三分之一"
    if pct <= 55:
        return "约二分之一"
    return "超过一半"


def infer_subject_scale(
    tpl: str,
    telemetry: dict[str, Any] | None = None,
    override: str = "",
) -> tuple[int, int, str]:
    """Infer subject width/height percentage of frame and return a natural Chinese scale constraint phrase.

    Priority: explicit override -> percentage written in template -> CV telemetry focal_bbox -> (0, 0, "").
    """
    ov = str(override or "").strip().lower()
    if ov and ov != "auto":
        m_ov = re.search(r"(\d{1,2})", ov)
        if m_ov:
            p = max(8, min(80, int(m_ov.group(1))))
            w_pct, h_pct = p, p
        else:
            w_pct, h_pct = 0, 0
    else:
        w_pct, h_pct = 0, 0
        txt = str(tpl or "")
        mw = re.search(r"画宽\s*(\d{1,2}(?:\.\d+)?)\s*%", txt)
        mh = re.search(r"画高\s*(\d{1,2}(?:\.\d+)?)\s*%", txt)
        if mw and mh:
            w_pct = max(6, min(85, int(round(float(mw.group(1))))))
            h_pct = max(6, min(85, int(round(float(mh.group(1))))))
        else:
            m_area = re.search(r"(?:面积\s*(?:约\s*)?占画[面框]|占画面)\s*约?\s*(\d{1,2}(?:\.\d+)?)\s*%", txt)
            m_width = re.search(r"占画宽\s*约?\s*(\d{1,2}(?:\.\d+)?)\s*%", txt)
            if m_width:
                w_pct = h_pct = max(6, min(85, int(round(float(m_width.group(1))))))
            elif m_area:
                area_val = max(1.0, min(90.0, float(m_area.group(1))))
                side = int(round(math.sqrt(area_val / 100.0) * 100.0))
                w_pct = h_pct = max(10, min(85, side))
        if not w_pct and isinstance(telemetry, dict) and telemetry.get("ok"):
            fb = (telemetry.get("composition") or {}).get("focal_bbox") or {}
            if fb.get("w") and fb.get("h"):
                w_pct = max(6, min(85, int(round(float(fb["w"]) * 100))))
                h_pct = max(6, min(85, int(round(float(fb["h"]) * 100))))

    if not w_pct:
        return 0, 0, ""

    ref_p = max(w_pct, h_pct)
    if (not ov or ov == "auto") and ref_p <= 40:
        if re.search(r"景别\*\*[:：]\s*`?[^`\n]*(?:特写|微距|近距)", str(tpl or "")):
            return 0, 0, ""
    frac = _pct_to_fraction_zh(ref_p)
    if ref_p <= 14:
        phrase = f"微缩小巧主体（宽仅约占整张画面的{w_pct}%、高约{h_pct}%，{frac}，体量极小、四周保留大片空旷环境留白，严禁放大主体或拉近镜头）"
    elif ref_p <= 22:
        phrase = f"紧凑小主体（宽仅约占整张画面的{w_pct}%、高约{h_pct}%，{frac}，体量克制紧凑、四周保留宽阔环境留白，严禁将主体放大成近景特写或拉近镜头）"
    elif ref_p <= 36:
        phrase = f"适中主体（宽约占整张画面的{w_pct}%、高约{h_pct}%，{frac}，主体与周围环境均衡共存）"
    elif ref_p <= 55:
        phrase = f"突出大主体（宽约占整张画面的{w_pct}%、高约{h_pct}%，{frac}，作为清晰视觉核心居中或按落位呈现）"
    else:
        phrase = f"饱满特写主体（宽约占整张画面的{w_pct}%、高约{h_pct}%，{frac}，占据画面主要区域）"
    return w_pct, h_pct, phrase


def md_to_plain_prompt(tpl: str, *, placeholder: str = "{{product}}") -> str:
    """Convert an ArtMD control spec into a clean, natural-language plain Chinese prompt."""
    raw = str(tpl or "").strip()
    if not raw:
        return ""
    is_md = any(ln.lstrip().startswith("## ") for ln in raw.splitlines())
    if not is_md:
        return raw

    paragraphs: list[str] = []
    cur_sec_lines: list[str] = []

    def flush_sec() -> None:
        if cur_sec_lines:
            paragraphs.append("。".join(cur_sec_lines) + "。")
            cur_sec_lines.clear()

    for line in raw.splitlines():
        s = line.strip()
        if not s or s.startswith("# ") or s.startswith(">"):
            continue
        if s.startswith("## "):
            flush_sec()
            continue
        if s.startswith("### "):
            continue
        m = re.match(r"^-\s*\*\*([^*]+)\*\*\s*[：:]\s*(.+)$", s)
        if m:
            label = m.group(1).strip()
            val = m.group(2).strip().strip("`").strip()
            if label in _SKIP_POSITIVE_FIELDS or not val:
                continue
            val = val.replace("[O1]", placeholder)
            val = val.replace("[O2]", "承托面与环境")
            val = val.replace("[P1]", "人物")
            if label in ("暗部偏色", "高光偏色", "白平衡色偏", "黑位与灰阶曲线"):
                val = f"{label}{val}"
            clean_val = val.rstrip("。")
            if clean_val and clean_val not in cur_sec_lines:
                cur_sec_lines.append(clean_val)
        else:
            clean_s = s.strip("`").strip()
            if clean_s:
                cur_sec_lines.append(clean_s.rstrip("。"))
    flush_sec()
    out = "\n".join(paragraphs).strip()
    if placeholder and placeholder not in out and "{{subject}}" not in out:
        out = f"{placeholder}，{out}" if out else placeholder
    return out


def _format_aspect_field_value(aspect_label: str) -> str:
    ar = str(aspect_label or "").strip()
    orient = _ASPECT_ORIENT_ZH.get(ar, "摄影")
    return f"无边框满幅{orient}画面，{ar} 标准摄影比例"


def _rewrite_body_aspect_ratio(body: str, aspect_label: str) -> str:
    """Rewrite conflicting aspect ratio / orientation phrases in template body to match target aspect_label."""
    ar = str(aspect_label or "").strip()
    if not ar or not body:
        return body
    orient = _ASPECT_ORIENT_ZH.get(ar, "摄影")
    body = re.sub(
        r"无边框满幅(?:超宽横幅|宽屏横幅|横幅|竖屏|竖幅|正方形方图|方图|横屏)画面",
        f"无边框满幅{orient}画面",
        body,
    )
    body = re.sub(
        r"画幅(?:比例)?(?:约|为)?\s*\d+(?:\.\d+)?\s*:\s*\d+(?:\.\d+)?",
        f"{ar} 标准摄影比例",
        body,
    )
    body = re.sub(
        r"(?:标准\s*)?(?<![\d.])(?:21:9|16:9|4:3|3:2|3:4|2:3|9:16|1:1)(?![\d.])\s*(?:标准摄影比例|标准比例)",
        f"{ar} 标准摄影比例",
        body,
    )
    body = re.sub(
        r"(?:标准\s*)?(?<![\d.])(?:21:9|16:9|4:3|3:2|3:4|2:3|9:16|1:1)(?![\d.])(?!\s*标准(?:摄影)?比例)\s*(?:超宽横幅|宽屏横幅|横幅|竖屏|竖幅|正方形方图|方图|横屏)?",
        f"{ar} {orient}",
        body,
    )
    body = re.sub(
        r"(?:超宽横幅画面|超宽横幅|宽屏横幅|横幅画面|竖屏画面|竖幅画面|横屏画面)",
        orient,
        body,
    )
    body = re.sub(
        r"(?:标准摄影比例|标准比例)\s*[，,]\s*" + re.escape(ar) + r"\s*标准摄影比例",
        f"{ar} 标准摄影比例",
        body,
    )
    body = re.sub(
        re.escape(f"{ar} {orient}") + r"\s*" + re.escape(orient),
        f"{ar} {orient}",
        body,
    )
    return body


def compile_md_for_image_gen(
    tpl: str,
    *,
    mode: str = "scene_only",
    product_desc_zh: str = "",
    short_ref_zh: str = "该产品",
    aspect_label: str = "",
    telemetry: dict[str, Any] | None = None,
    subject_scale: str = "auto",
    prompt_format: str = "md",
) -> str:
    r"""Compile an ArtMD control spec into a model-ready Chinese prompt.

    Modes:
      - `scene_only`: Removes `[O1]` core subject & subject shadows while preserving 100% of environment/lighting.
      - `neutral_subject`: Replaces `{{product}}` with an original, brand-free product description.
      - `cube`: Replaces `{{product}}` with a reference 3D matte cube for composition/lighting verification.
      - `smart_swap` / `custom`: Replaces `{{product}}` with `product_desc_zh`.
    Formats:
      - `md`: Preserves structured Markdown (`##` / `###` / `- **Field**：\`Value\``) while pruning negative-only lines.
      - `plain`: Flattens into clean natural-language Chinese paragraphs without Markdown symbols.
    """
    raw = str(tpl or "").strip()
    if not raw:
        return ""

    is_md = any(ln.lstrip().startswith("## ") for ln in raw.splitlines())
    pfmt = str(prompt_format or "plain").strip().lower()
    paragraphs: list[str] = []

    if pfmt == "md" and is_md:
        md_lines: list[str] = []
        in_o1 = False
        for line in raw.splitlines():
            s = line.strip()
            if not s:
                md_lines.append("")
                continue
            if s.startswith("## "):
                in_o1 = False
                md_lines.append(s)
                continue
            if s.startswith("### "):
                in_o1 = ("[O1]" in s) or ("核心主体" in s)
                if mode == "scene_only" and in_o1:
                    continue
                md_lines.append(s)
                continue
            if mode == "scene_only" and in_o1:
                continue
            m = re.match(r"^-\s*\*\*([^*]+)\*\*\s*[：:]\s*(.+)$", s)
            if m:
                label = m.group(1).strip()
                val = m.group(2).strip().strip("`").strip()
                if label in _SKIP_POSITIVE_FIELDS or not val:
                    continue
                if mode == "scene_only" and (
                    label in ("载体接触阴影与倒影", "落位与占比", "摆放与朝向", "承托与接触面")
                    or (label == "阴影方向与软硬" and "主体" in val)
                ):
                    continue
                if aspect_label and label == "画幅比例":
                    val = _format_aspect_field_value(aspect_label)
                val = val.replace("[O1]", short_ref_zh if mode != "scene_only" else "中景空位")
                md_lines.append(f"- **{label}**：`{val}`")
            else:
                md_lines.append(s)
        body = re.sub(r"\n{3,}", "\n\n", "\n".join(md_lines)).strip()
    elif is_md:
        cur_sec_lines: list[str] = []
        in_o1 = False

        def flush_sec() -> None:
            if cur_sec_lines:
                paragraphs.append("。".join(cur_sec_lines) + "。")
                cur_sec_lines.clear()

        for line in raw.splitlines():
            s = line.strip()
            if not s or s.startswith("# ") or s.startswith(">"):
                continue
            if s.startswith("## "):
                flush_sec()
                in_o1 = False
                continue
            if s.startswith("### "):
                in_o1 = ("[O1]" in s) or ("核心主体" in s)
                continue
            if mode == "scene_only" and in_o1:
                continue

            m = re.match(r"^-\s*\*\*([^*]+)\*\*\s*[：:]\s*(.+)$", s)
            if m:
                label = m.group(1).strip()
                val = m.group(2).strip().strip("`").strip()
                if label in _SKIP_POSITIVE_FIELDS:
                    continue
                if mode == "scene_only" and (
                    label in ("载体接触阴影与倒影", "落位与占比", "摆放与朝向", "承托与接触面")
                    or (label == "阴影方向与软硬" and "主体" in val)
                ):
                    continue
                if not val:
                    continue
                if aspect_label and label == "画幅比例":
                    val = _format_aspect_field_value(aspect_label)
                val = val.replace("[O1]", short_ref_zh if mode != "scene_only" else "中景空位")
                val = val.replace("[O2]", "承托面与环境")
                val = val.replace("[P1]", "人物")
                if label in ("暗部偏色", "高光偏色", "白平衡色偏", "黑位与灰阶曲线"):
                    val = f"{label}{val}"
                clean_val = val.rstrip("。")
                if clean_val not in cur_sec_lines:
                    cur_sec_lines.append(clean_val)
            else:
                clean_s = s.strip("`").strip()
                if clean_s:
                    cur_sec_lines.append(clean_s.rstrip("。"))
        flush_sec()
        body = "\n".join(paragraphs)
    else:
        body = raw

    if mode == "scene_only":
        for pat, repl in _EMPTY_PRODUCT_PATTERNS:
            body = re.sub(pat, repl, body, flags=re.I)
        body = re.sub(r"[，,]\s*[，,]", "，", body)
        body = re.sub(r"。\s*。", "。", body)
        header = "纯空场景写实摄影：画面中不放置任何产品主体或孤立摆件，中景承托位置保持完全自然留空；严格保持下方原场景的构图、机位视角、前景道具、材质细节、光影与冷暖影调。"
    else:
        is_collage = any(k in raw for k in ("多格", "分步流程", "分格卡片", "拼图版式", "圆角白边卡片", "step_collage"))
        if is_collage:
            scale_clause = ""
        else:
            sw, sh, scale_phrase = infer_subject_scale(raw, telemetry=telemetry, override=subject_scale)
            scale_clause = f"严格控制{short_ref_zh or '该产品'}为{scale_phrase}；" if scale_phrase else ""
            if sw and str(subject_scale or "").strip().lower() not in ("", "auto"):
                body = re.sub(
                    r"包围盒约占画宽\s*\d+(?:\.\d+)?%\s*[、，,]\s*画高\s*\d+(?:\.\d+)?%",
                    f"包围盒约占画宽{sw}%、画高{sh}%",
                    body,
                )
        if mode == "cube":
            body = re.sub(r"\{\{\s*product\s*\}\}", short_ref_zh or "该立方体", body, flags=re.I)
            header = f"仅将画面核心主体替换为参考图中的哑光三维参考立方体，不套用参考图的构图、大小、视角、背景或灯光；{scale_clause}其余构图、机位、景别、色彩、前景道具与光影完全按下方描述执行。"
        elif mode == "neutral_subject":
            desc = str(product_desc_zh or "").strip() or "一款极简无品牌的原创几何造型产品，外观轮廓与材质细节均为全新独立设计，表面干净无任何文字、数字或商标"
            body = re.sub(r"\{\{\s*product\s*\}\}", short_ref_zh or "该产品", body, flags=re.I)
            header = f"画面核心产品：{desc}（全新原创工业设计，避免与任何已知品牌商品撞款，零文字零Logo）。{scale_clause}严格按照下方机位、景别、落位与光影自然融入场景，保持所有前景、道具与材质完全一致。"
        else:
            desc = str(product_desc_zh or "").strip() or "一款极简无品牌的哑光陶瓷香薰瓶，无任何文字或商标"
            body = re.sub(r"\{\{\s*product\s*\}\}", short_ref_zh or "该产品", body, flags=re.I)
            header = f"画面核心产品：{desc}（无任何文字、数字或商标）。{scale_clause}严格按照下方机位、景别、落位与光影自然融入场景，保持所有前景、道具与材质完全一致。"

    body = re.sub(r"[，,、\s]*\b\d{3,4}\s*[×xX]\s*\d{3,4}\s*(?:横幅|竖幅|方图|横屏|竖屏|画幅|像素)?", "", body)
    body = re.sub(r"[，,、\s]*(?:宽[高]?比|长宽比|aspect\s*ratio)\s*(?:约\s*)?\d+(?:\.\d+)?(?::1)?", "", body, flags=re.I)
    if aspect_label:
        body = _rewrite_body_aspect_ratio(body, aspect_label)

    parts: list[str] = []
    if aspect_label:
        _ar_orient = _ASPECT_ORIENT_ZH.get(str(aspect_label).strip(), "")
        _ar_desc = f"{aspect_label} {_ar_orient}".strip()
        _intentional_crop = bool(re.search(r"(?:紧致特写|极近特写|微距|延伸(?:部分)?出画|切断主体|裁切主体)", raw))
        if _intentional_crop:
            parts.append(f"画幅比例严格按 {_ar_desc}标准摄影构图输出（严禁输出其他长宽比），严格遵循下方特写景别与四边裁切关系。")
        else:
            parts.append(f"画幅比例严格按 {_ar_desc}标准摄影构图输出（严禁输出其他长宽比），保持人物头部与核心主体完整入画、边缘自然留有呼吸空间，禁止生硬裁切主体。")
    parts.append(header)
    if body.strip():
        parts.append(body.strip())
    return "\n\n".join(parts)
