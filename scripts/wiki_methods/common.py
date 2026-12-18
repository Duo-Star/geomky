"""Shared helpers for the generated GMK3 construction-method wiki entries."""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
META = json.loads((HERE / "meta.json").read_text(encoding="utf-8"))

# 14 组同义 / 参数顺序变体：主名 -> 等价写法。
VARIANTS = {
    "l_par_d_l": ["l_par_l_d"],
    "l_perp_d_l": ["l_perp_l_d"],
    "l_polar_d_c": ["l_polar_c_d"],
    "l_conjdiam_c_l": ["l_conjdiam_l_c"],
    "c_ellip_fp_dd_d": ["c_ellip_fp_d_dd"],
    "c_hyper_fp_dd_d": ["c_hyper_fp_d_dd"],
    "c_hyper_ad_x_d": ["c_hyper_ad_d_x"],
    "dd_ins_c_l": ["dd_ins_l_c"],
    "d_d_ins_c_l": ["d_d_ins_l_c"],
    "dd_meet_x_l": ["dd_meet_l_x"],
    "x_tangent_d_c": ["x_tangent_c_d"],
    "x_polar_c_dd": ["x_polar_dd_c"],
    "x_pair_l_l": ["x_l2_l_l"],
    "dx_pair_x_x": ["dx_x2_x_x"],
}
VARIANT_TO_CANON = {v: k for k, vs in VARIANTS.items() for v in vs}
CANONICAL = [m for m in META if m not in VARIANT_TO_CANON]

OUT_KIND = {
    "KD": "点",
    "KL": "直线",
    "KC": "圆锥曲线",
    "KDD": "骈点",
    "KQ": "合点",
    "KXL": "叉线",
    "KDXL": "骈叉线",
    "KTD": "汆点",
    "KTL": "汆线",
    "KTC": "汆圆",
}

TYPE_NAMES = {
    "KD": "点",
    "KL": "直线",
    "KC": "圆锥曲线",
    "KDD": "骈点",
    "KQ": "合点",
    "KXL": "叉线",
    "KDXL": "骈叉线",
    "KTD": "汆点",
    "KTL": "汆线",
    "KTC": "汆圆",
    "PLit": "实数",
}

CATEGORY_BY_CODE = {
    "KD": "构造方法 · 点",
    "KL": "构造方法 · 直线",
    "KC": "构造方法 · 圆锥曲线",
    "KDD": "构造方法 · 骈点与叉线",
    "KXL": "构造方法 · 骈点与叉线",
    "KQ": "构造方法 · 合点与骈叉线",
    "KDXL": "构造方法 · 合点与骈叉线",
    "KTD": "构造方法 · 汆点、汆线与汆圆",
    "KTL": "构造方法 · 汆点、汆线与汆圆",
    "KTC": "构造方法 · 汆点、汆线与汆圆",
}

CONCEPT_BY_CODE = {
    "KD": "composite-objects",
    "KL": "composite-objects",
    "KC": "composite-objects",
    "KDD": "du-dot",
    "KXL": "cross-line",
    "KQ": "qu-dot",
    "KDXL": "du-cross-line",
    "KTD": "tri-dot",
    "KTL": "tri-line",
    "KTC": "tri-circle",
}

GROUP_ORDER = {
    "构造方法 · 点": 2000,
    "构造方法 · 直线": 2100,
    "构造方法 · 圆锥曲线": 2200,
    "构造方法 · 骈点与叉线": 2300,
    "构造方法 · 合点与骈叉线": 2400,
    "构造方法 · 汆点、汆线与汆圆": 2500,
}


def type_label(token: str) -> str:
    token = token.strip()
    if token == "PLit":
        return "实数"
    if token.startswith("PRef(") and token.endswith(")"):
        return TYPE_NAMES.get(token[5:-1], token[5:-1])
    return TYPE_NAMES.get(token, token)


def spec(name: str, title: str, summary: str, math: str, demo, notes=None, related=None, view=None):
    return {
        "name": name,
        "title": title,
        "summary": summary,
        "math": math.strip(),
        "demo": [line for line in (demo if isinstance(demo, list) else demo.strip().splitlines()) if line.strip()],
        "notes": notes or [],
        "related": related or [],
        "view": view,
    }
