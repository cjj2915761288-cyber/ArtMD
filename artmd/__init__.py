"""ArtMD — Structured Visual Prompt Dictionary & Compilation Specification (v1.0).

Single Source of Truth:
  - 12 canonical visual domains, 142 atomic keys (`domain.key`)
  - Lossless branch pruning (`all`, `product`, `product_no_person`, `material`, `character`)
  - Deterministic Markdown-to-prompt compiler with subject-scale lock & placeholder substitution
"""

from .dictionary import (
    BRANCH_PRUNE,
    DICT_VERSION,
    PROMPT_DICTIONARY,
    dictionary_stats,
    export_dictionary_json,
    export_dictionary_markdown,
    format_compact_vocab_for_ai,
)
from .compiler import (
    SPEC_VERSION,
    compile_md_for_image_gen,
    infer_subject_scale,
    md_to_plain_prompt,
    render_master_md,
)

__version__ = "1.0.0"

__all__ = [
    "__version__",
    "DICT_VERSION",
    "SPEC_VERSION",
    "PROMPT_DICTIONARY",
    "BRANCH_PRUNE",
    "dictionary_stats",
    "export_dictionary_json",
    "export_dictionary_markdown",
    "format_compact_vocab_for_ai",
    "render_master_md",
    "infer_subject_scale",
    "md_to_plain_prompt",
    "compile_md_for_image_gen",
]
