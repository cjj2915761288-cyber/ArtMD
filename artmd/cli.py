"""Command-line interface for ArtMD dictionary export and prompt compilation."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .compiler import compile_md_for_image_gen, md_to_plain_prompt
from .dictionary import (
    BRANCH_PRUNE,
    dictionary_stats,
    export_dictionary_json,
    export_dictionary_markdown,
    format_compact_vocab_for_ai,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="artmd",
        description="ArtMD — Structured Visual Prompt Dictionary & Compiler CLI",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("stats", help="Show dictionary domain and branch key counts")

    p_exp = sub.add_parser("export", help="Export the ArtMD dictionary in json, markdown, or vocab format")
    p_exp.add_argument("--branch", default="all", choices=list(BRANCH_PRUNE.keys()), help="Dictionary branch")
    p_exp.add_argument("--format", default="json", choices=["json", "markdown", "vocab"], help="Output format")
    p_exp.add_argument("-o", "--output", default="", help="Optional output file path (defaults to stdout)")

    p_cmp = sub.add_parser("compile", help="Compile an .art.md file into an image-generation prompt")
    p_cmp.add_argument("input", help="Path to .art.md control sheet")
    p_cmp.add_argument(
        "--mode",
        default="neutral_subject",
        choices=["scene_only", "neutral_subject", "cube", "smart_swap"],
        help="Compilation mode",
    )
    p_cmp.add_argument("--format", default="md", choices=["md", "plain"], help="Compiled prompt format")
    p_cmp.add_argument("--product", default="", help="Product description for substitution")
    p_cmp.add_argument("--ref", default="该产品", help="Short Chinese reference name for [O1]")
    p_cmp.add_argument("--aspect", default="", help="Optional target aspect ratio override (e.g. 1:1, 4:3, 16:9)")
    p_cmp.add_argument("--scale", default="auto", help="Subject scale override (auto or percentage like 18%)")
    p_cmp.add_argument("-o", "--output", default="", help="Optional output file path (defaults to stdout)")

    p_plain = sub.add_parser("plain", help="Convert an .art.md file to a plain natural-language prompt")
    p_plain.add_argument("input", help="Path to .art.md control sheet")
    p_plain.add_argument("--placeholder", default="{{product}}", help="Entity placeholder token")
    p_plain.add_argument("-o", "--output", default="", help="Optional output file path")

    return parser


def _write_out(text: str, output: str) -> None:
    if output:
        out_path = Path(output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
        if not text.endswith("\n"):
            sys.stdout.write("\n")


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "stats":
        _write_out(json.dumps(dictionary_stats(), ensure_ascii=False, indent=2), "")
        return 0
    if args.command == "export":
        if args.format == "json":
            text = json.dumps(export_dictionary_json(args.branch), ensure_ascii=False, indent=2) + "\n"
        elif args.format == "markdown":
            text = export_dictionary_markdown(args.branch)
        else:
            text = format_compact_vocab_for_ai(args.branch) + "\n"
        _write_out(text, args.output)
        return 0
    if args.command == "compile":
        raw = Path(args.input).read_text(encoding="utf-8")
        compiled = compile_md_for_image_gen(
            raw,
            mode=args.mode,
            product_desc_zh=args.product,
            short_ref_zh=args.ref,
            aspect_label=args.aspect,
            subject_scale=args.scale,
            prompt_format=args.format,
        )
        _write_out(compiled, args.output)
        return 0
    if args.command == "plain":
        raw = Path(args.input).read_text(encoding="utf-8")
        plain = md_to_plain_prompt(raw, placeholder=args.placeholder)
        _write_out(plain, args.output)
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
