"""Automated unit tests for ArtMD v1.0 core dictionary and compiler."""

from __future__ import annotations

import json
from pathlib import Path
import unittest

import artmd

ROOT = Path(__file__).resolve().parent.parent


class TestArtMDDictionary(unittest.TestCase):
    def test_master_counts(self) -> None:
        stats = artmd.dictionary_stats()
        self.assertEqual(stats["version"], "1.0")
        self.assertEqual(stats["domains"], 12)
        self.assertEqual(stats["total_keys"], 142)

    def test_unique_ids_and_valid_pruning(self) -> None:
        all_ids: list[str] = []
        all_domains: set[str] = set()
        for dkey, _dtitle, fields in artmd.PROMPT_DICTIONARY:
            all_domains.add(dkey)
            for fkey, _label, _sub, _opts in fields:
                all_ids.append(f"{dkey}.{fkey}")
        self.assertEqual(len(all_ids), len(set(all_ids)), "Duplicate domain.key found")
        id_set = set(all_ids)
        for branch, rules in artmd.BRANCH_PRUNE.items():
            for d in rules["drop_domains"]:
                self.assertIn(d, all_domains, f"Unknown drop_domain '{d}' in branch '{branch}'")
            for k in rules["drop_keys"]:
                self.assertIn(k, id_set, f"Unknown drop_key '{k}' in branch '{branch}'")

    def test_json_schemas_in_sync(self) -> None:
        master_file = ROOT / "schema" / "prompt_dictionary.v1.json"
        self.assertTrue(master_file.exists())
        disk_payload = json.loads(master_file.read_text(encoding="utf-8"))
        self.assertEqual(disk_payload, artmd.export_dictionary_json("all"))
        for branch in artmd.BRANCH_PRUNE:
            b_file = ROOT / "schema" / "branches" / f"{branch}.json"
            self.assertTrue(b_file.exists(), f"Missing schema file for {branch}")
            self.assertEqual(json.loads(b_file.read_text(encoding="utf-8")), artmd.export_dictionary_json(branch))

    def test_render_prunes_empty_and_na(self) -> None:
        md = artmd.render_master_md(
            "测试操控单",
            "",
            {
                "canvas": {"aspect": "无边框满幅横幅画面，3:2 标准摄影比例", "crop_top": "无"},
                "objects": {"subject_placement": "{{product}} 位于画面中央，包围盒约占画宽18%、画高22%"},
                "lighting": {"rim_back": "N/A", "key_light": "柔和左侧窗光"},
            },
            branch="product_no_person",
            o1_placeholder="{{product}}",
        )
        self.assertIn("## 1. 画幅与构图锁", md)
        self.assertNotIn("上边裁切", md)
        self.assertNotIn("轮廓光", md)
        self.assertIn("{{product}}", md)

    def test_compile_modes_and_scale_lock(self) -> None:
        sample = (ROOT / "examples" / "product_scene.art.md").read_text(encoding="utf-8")

        # 1. neutral_subject (plain format)
        p_plain = artmd.compile_md_for_image_gen(
            sample,
            mode="neutral_subject",
            product_desc_zh="一款极简无品牌的哑光白陶瓷香薰瓶",
            aspect_label="3:2",
            prompt_format="plain",
        )
        self.assertNotIn("{{product}}", p_plain)
        self.assertNotIn("防跑偏拦截清单", p_plain)
        self.assertNotIn("平台通用红线", p_plain)
        self.assertIn("24%", p_plain)
        self.assertIn("3:2", p_plain)

        # 2. scene_only strips [O1] and product placeholder
        p_empty = artmd.compile_md_for_image_gen(sample, mode="scene_only", prompt_format="md")
        self.assertNotIn("### [O1]", p_empty)
        self.assertNotIn("{{product}}", p_empty)
        self.assertIn("纯空场景写实摄影", p_empty)
        self.assertIn("亚麻桌布", p_empty)

        # 3. manual scale override syncs body percentages
        p_ov = artmd.compile_md_for_image_gen(
            sample,
            mode="smart_swap",
            product_desc_zh="极简磨砂玻璃杯",
            subject_scale="15%",
            prompt_format="md",
        )
        self.assertIn("包围盒约占画宽15%、画高15%", p_ov)
        self.assertIn("紧凑小主体", p_ov)


if __name__ == "__main__":
    unittest.main()
