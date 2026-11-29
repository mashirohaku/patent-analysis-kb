"""front matter の title 値に「: 」などが入っていて YAML が読めない項目を、値を引用符で囲んで直す.

使い方:
    .venv/bin/python scripts/fix_yaml.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TITLE_RE = re.compile(r"^(\s*(?:-\s+)?(?:title|title_en|origin):\s)(.+)$")


def quote(value: str) -> str:
    """YAML の単一引用符で囲む. すでに囲んであればそのまま返す."""
    v = value.strip()
    if (v.startswith("'") and v.endswith("'")) or (v.startswith('"') and v.endswith('"')):
        return v
    return "'" + v.replace("'", "''") + "'"


def fix_text(text: str) -> str | None:
    """直した本文を返す. 直す必要が無い・直せないときは None."""
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end < 0:
        return None
    head = text[4:end]
    try:
        yaml.safe_load(head)
        return None
    except yaml.YAMLError:
        pass
    lines = []
    for line in head.splitlines():
        m = TITLE_RE.match(line)
        lines.append(m.group(1) + quote(m.group(2)) if m else line)
    new_head = "\n".join(lines)
    try:
        yaml.safe_load(new_head)
    except yaml.YAMLError:
        return None
    return text[:4] + new_head + text[end:]


def main() -> int:
    """kb/ の全項目を直し、直せなかったものを表示する."""
    fixed, failed = 0, []
    for p in sorted(q for q in (ROOT / "kb").glob("*/*.md") if not q.parent.name.startswith("_")):
        text = p.read_text(encoding="utf-8")
        new = fix_text(text)
        if new is not None:
            p.write_text(new, encoding="utf-8")
            fixed += 1
        elif text.startswith("---\n"):
            end = text.find("\n---", 4)
            try:
                yaml.safe_load(text[4:end])
            except yaml.YAMLError:
                failed.append(p.relative_to(ROOT).as_posix())
    print(f"{fixed} 件を直しました")
    for f in failed:
        print(f"直せなかった: {f}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
