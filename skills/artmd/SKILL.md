---
name: artmd
description: Use the ArtMD v1.0 visual prompt dictionary (12 domains, 142 atomic keys) to reverse-engineer reference images, write structured image-generation control sheets, prune by branch (`product`, `product_no_person`, `material`, `character`), and compile clean prompts.
---

# ArtMD Visual Prompt Specification Skill (v1.0)

Use this skill whenever the user wants to:
1. Reverse-engineer a reference image into a structured, human-editable Markdown visual control sheet (`.art.md`).
2. Write or refine commercial product photography, PBR material, or character reference prompts with deterministic control over framing, camera pitch, subject scale, lighting, and color grade.
3. Swap `{{product}}` or `{{subject}}` placeholders across scenes without losing composition, lighting, or foreground props.

## Core Principles

1. **Single Master Dictionary (12 Domains · 142 Atomic Keys)**:
   - Follow the exact top-down domain order (`1. 画幅与构图锁` → `12. 媒介质感、滤镜与红线约束锁`).
   - Use one atomic parameter per line: `- **字段名**：\`值\``.
   - Never invent ad-hoc field names or scramble domain order.
2. **Pruning Only (Zero Empty/N/A Pollution)**:
   - Omit inapplicable domains and empty/N/A lines (`无` / `不适用` / `未入镜`).
   - Select the right branch:
     - `product`: E-commerce product scene with human interaction.
     - `product_no_person`: Product-only scene (drops domains 5, 7, 8, 9 and human relation keys).
     - `material`: Macro PBR material card bound to `{{subject}}` (keeps domain 10 `[M1]`).
     - `character`: Full-body/portrait character archive on seamless studio backdrop.
3. **Entity Anchors & Brand Sanitization**:
   - Use `### [O1] 核心主体 \`{{product}}\`` (or `{{subject}}`), `### [O2] 场景道具与背景结构`, `### [P1] 人物主体`, `### [M1] 核心材质本体`.
   - Strip all brand names, logos, model numbers, watermarks, and copyrighted industrial-design contours from `[O1]`; describe only placement, bounding-box ratio (`包围盒约占画宽X%、画高Y%`), pose, and contact shadows.
4. **Compilation Separation**:
   - Keep `防跑偏拦截清单` and `平台通用红线` inside domain 12 for human review, and strip them before sending positive prompts to image-generation models.
   - Use `artmd.compile_md_for_image_gen(...)` or `python -m artmd compile <file.art.md>` to produce clean prompts (`--mode scene_only | neutral_subject | cube | smart_swap`, `--format md | plain`).

## Reference Schema

Read the full 12-domain, 142-key controlled vocabulary in `docs/PROMPT_DICTIONARY.md` or `schema/prompt_dictionary.v1.json` before extracting or authoring an `.art.md` control sheet.
