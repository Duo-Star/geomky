#!/usr/bin/env python3
"""Static syntax/type check for all <gmk3-embed> DSL blocks in wiki-src/entries.

Uses the method registry snapshot in scripts/wiki_methods/meta.json. This catches
unknown methods, output-name count mismatches, argument count/type errors,
undefined names, duplicate names and missing [geometry] sections without
needing a running gmk3 server. Full geometry solving is still exercised by
gmk3's own tests when updating the wiki examples.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENTRIES = ROOT / "wiki-src" / "entries"
META = json.loads((ROOT / "scripts" / "wiki_methods" / "meta.json").read_text(encoding="utf-8"))

CONSTANTS = {"XA": "KL", "YA": "KL", "INF": "KL", "I": "KD", "J": "KD"}
NUM_RE = re.compile(r"^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$")
IDENT_RE = re.compile(r"^[^\W\d]\w*$", re.UNICODE)
ATTR_TOKENS = {
    "atom", "red", "sun", "amber", "ube", "cyan", "forest", "navy", "sky", "witch", "cherry",
    "solid", "dashed", "dotted", "hollow", "visual", "hidden",
    "label_visible", "label_hidden", "draggable", "fixed",
}


def strip_comments(text: str) -> str:
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    out = []
    for line in text.splitlines():
        in_quote = False
        i = 0
        while i < len(line):
            ch = line[i]
            if ch == '"' and (i == 0 or line[i - 1] != "\\"):
                in_quote = not in_quote
            elif not in_quote and ch == "/" and i + 1 < len(line) and line[i + 1] == "/":
                line = line[:i]
                break
            i += 1
        out.append(line)
    return "\n".join(out)


def parse_embed(dsl: str, where: str) -> list[str]:
    errors: list[str] = []
    cleaned = strip_comments(dsl)
    names: dict[str, str] = dict(CONSTANTS)
    section = None
    has_geometry = False
    for lineno, raw in enumerate(cleaned.splitlines(), 1):
        line = raw.strip()
        if not line:
            continue
        if line.startswith("[") and line.endswith("]"):
            inner = line[1:-1].strip().split()
            if not inner:
                errors.append(f"{where}:{lineno}: empty section header")
                continue
            if inner[0] == "geometry":
                has_geometry = True
                section = "geometry"
            else:
                section = inner[0]
            continue
        if section is None:
            errors.append(f"{where}:{lineno}: code outside section: {line}")
            continue
        if section != "geometry":
            continue
        code = line.split("#", 1)[0].strip()
        if not code:
            continue
        if code.startswith("#"):
            continue
        if ":" not in code:
            errors.append(f"{where}:{lineno}: missing ':' in {line}")
            continue
        lhs, rhs = code.split(":", 1)
        outs_names = lhs.split()
        rhs_parts = rhs.split()
        if not rhs_parts:
            errors.append(f"{where}:{lineno}: missing method")
            continue
        method = rhs_parts[0]
        args = rhs_parts[1:]
        meta = META.get(method)
        if meta is None:
            errors.append(f"{where}:{lineno}: unknown method {method}")
            continue
        if len(outs_names) != len(meta["outs"]):
            errors.append(
                f"{where}:{lineno}: {method} expects {len(meta['outs'])} output name(s), got {len(outs_names)}"
            )
            continue
        if len(args) != len(meta["ins"]):
            errors.append(
                f"{where}:{lineno}: {method} expects {len(meta['ins'])} arg(s), got {len(args)}"
            )
            continue
        for arg, kind in zip(args, meta["ins"]):
            if kind == "PLit":
                if not NUM_RE.match(arg):
                    errors.append(f"{where}:{lineno}: {method} needs real literal, got {arg!r}")
            else:
                m = re.match(r"^PRef\((\w+)\)$", kind)
                need = m.group(1) if m else kind
                if arg in names:
                    got = names[arg]
                    if got != need:
                        errors.append(f"{where}:{lineno}: {method} arg {arg!r} must be {need}, got {got}")
                elif NUM_RE.match(arg):
                    errors.append(f"{where}:{lineno}: {method} needs object {need}, got literal {arg!r}")
                else:
                    errors.append(f"{where}:{lineno}: unknown name {arg!r} for {method}")
        for name, kind in zip(outs_names, meta["outs"]):
            if not IDENT_RE.match(name) or name in ATTR_TOKENS or name in CONSTANTS:
                errors.append(f"{where}:{lineno}: illegal/reserved name {name!r}")
            elif name in names:
                errors.append(f"{where}:{lineno}: duplicate name {name!r}")
            else:
                names[name] = kind
        # Validate attribute tokens lightly.
        if "#" in line:
            attr_raw = line.split("#", 1)[1]
            # drop trailing comment already removed
            for tok in attr_raw.split():
                if tok in ATTR_TOKENS or NUM_RE.match(tok):
                    continue
                errors.append(f"{where}:{lineno}: unknown attribute token? {tok!r}")
    if not has_geometry:
        errors.append(f"{where}: missing [geometry] section")
    return errors


def main() -> None:
    all_errors: list[str] = []
    embed_count = 0
    for path in sorted(ENTRIES.glob("*.html")):
        text = path.read_text(encoding="utf-8")
        pos = 0
        idx = 0
        while True:
            start = text.find("<gmk3-embed", pos)
            if start < 0:
                break
            open_end = text.find(">", start)
            close = text.find("</gmk3-embed>", open_end + 1)
            if open_end < 0 or close < 0:
                all_errors.append(f"{path.name}: malformed gmk3-embed")
                break
            dsl = text[open_end + 1 : close].strip("\n")
            embed_count += 1
            idx += 1
            all_errors.extend(parse_embed(dsl, f"{path.name}#{idx}"))
            pos = close + len("</gmk3-embed>")
    if all_errors:
        print("\n".join(all_errors), file=sys.stderr)
        print(f"FAILED: {len(all_errors)} issue(s) across {embed_count} embeds", file=sys.stderr)
        raise SystemExit(1)
    print(f"wiki DSL OK: {embed_count} embeds")


if __name__ == "__main__":
    main()
