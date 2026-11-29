"""kb/ の項目を検査し、一覧 INDEX.md を作る.

使い方:
    .venv/bin/python scripts/check.py           # 検査だけ
    .venv/bin/python scripts/check.py --index   # 検査して INDEX.md を書き出す
"""
from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
KB = ROOT / "kb"

FOLDER_TYPE: dict[str, str] = {
    "考え方": "考え方",
    "調査の種類": "調査の種類",
    "検索技法": "検索技法",
    "分析手法": "分析手法",
    "指標": "指標",
    "ユースケース": "ユースケース",
    "事例": "事例",
    "分析レポート": "分析レポート",
    "文献": "文献",
    "データソース": "データソース",
    "落とし穴": "落とし穴",
}
STAGES = ("目的設定", "母集団作成", "前処理", "分析", "解釈", "報告・活用")
PURPOSES = ("経営戦略", "事業開発", "研究開発", "知財実務", "投資・提携", "政策")
LEVELS = ("入門", "実務", "応用")
VERIFICATION = ("確認済み", "一部未検証", "未検証")
REQUIRED = (
    "id", "title", "type", "stage", "purpose", "level", "tags", "origin",
    "related", "sources", "verification", "updated",
)
ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
CITE_RE = re.compile(r"\[S(\d+)\]")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
URL_RE = re.compile(r"https?://\S+")
PRIVATE_RES = (
    (re.compile(r"/Users/|/home/[a-z]|C:\\Users"), "個人のパス"),
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), "メールアドレス"),
)


@dataclass
class Item:
    """1 項目分の front matter と本文."""

    path: Path
    meta: dict[str, Any]
    body: str
    errors: list[str] = field(default_factory=list)


def parse(path: Path) -> Item:
    """Markdown を front matter と本文に分ける."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return Item(path, {}, text, ["front matter がありません"])
    end = text.find("\n---", 4)
    if end < 0:
        return Item(path, {}, text, ["front matter が閉じていません"])
    try:
        meta = yaml.safe_load(text[4:end]) or {}
    except yaml.YAMLError as e:
        return Item(path, {}, text, [f"YAML が読めません: {e}"])
    if not isinstance(meta, dict):
        return Item(path, {}, text, ["front matter が辞書ではありません"])
    return Item(path, meta, text[end + 4:].lstrip("\n"))


def _as_list(value: Any) -> list[Any]:
    """値をリストにそろえる（1 つだけ書かれた場合に備える）."""
    if value is None:
        return []
    return value if isinstance(value, list) else [value]


def check_item(item: Item) -> None:
    """1 項目の書式を確かめ、問題を item.errors に足す."""
    m = item.meta
    if not m:
        return
    for key in REQUIRED:
        if key not in m or m[key] in (None, ""):
            item.errors.append(f"{key} がありません")
    if m.get("id") and m["id"] != item.path.stem:
        item.errors.append(f"id ({m['id']}) とファイル名 ({item.path.stem}) が違います")
    if m.get("id") and not ID_RE.match(str(m["id"])):
        item.errors.append("id は英小文字・数字・ハイフンだけにします")
    expected = FOLDER_TYPE.get(item.path.parent.name)
    if expected is None:
        item.errors.append(f"フォルダ {item.path.parent.name} は SCHEMA.md にありません")
    elif m.get("type") != expected:
        item.errors.append(f"type は {expected} です（{m.get('type')}）")
    for key, allowed in (("stage", STAGES), ("purpose", PURPOSES)):
        values = _as_list(m.get(key))
        if key in m and not values:
            item.errors.append(f"{key} が空です")
        for v in values:
            if v not in allowed:
                item.errors.append(f"{key} に使えない値: {v}")
    if m.get("level") and m["level"] not in LEVELS:
        item.errors.append(f"level に使えない値: {m['level']}")
    if m.get("verification") and m["verification"] not in VERIFICATION:
        item.errors.append(f"verification に使えない値: {m['verification']}")
    if m.get("updated") and not DATE_RE.match(str(m["updated"])):
        item.errors.append("updated は YYYY-MM-DD で書きます")
    sources = m.get("sources") or []
    if not isinstance(sources, list) or not sources:
        item.errors.append("sources が 1 件もありません")
        sources = []
    for i, s in enumerate(sources, 1):
        if not isinstance(s, dict) or not s.get("url") or not s.get("accessed"):
            item.errors.append(f"sources {i} に url か accessed がありません")
        elif not DATE_RE.match(str(s["accessed"])):
            item.errors.append(f"sources {i} の accessed は YYYY-MM-DD で書きます")
    for n in sorted({int(x) for x in CITE_RE.findall(item.body)}):
        if n < 1 or n > len(sources):
            item.errors.append(f"本文の [S{n}] に当たる出典がありません")
    if sources and not CITE_RE.search(item.body):
        item.errors.append("本文に [S1] などの出典の参照が 1 つもありません")
    if "（未検証）" in item.body and m.get("verification") == "確認済み":
        item.errors.append("本文に（未検証）があるので verification は 一部未検証 にします")
    if not item.body.lstrip().startswith("# "):
        item.errors.append("本文が # タイトル で始まっていません")
    whole = URL_RE.sub("", item.path.read_text(encoding="utf-8"))
    for pattern, label in PRIVATE_RES:
        if pattern.search(whole):
            item.errors.append(f"{label}が含まれています")


def load_all(kb: Path = KB) -> list[Item]:
    """kb/ の全項目を読み、個別の検査と相互参照の検査をする."""
    # 先頭が _ のフォルダ（手元の道具が作る補助フォルダなど）は項目として扱わない
    items = [parse(p) for p in sorted(kb.glob("*/*.md")) if not p.parent.name.startswith("_")]
    for it in items:
        check_item(it)
    ids: dict[str, Path] = {}
    for it in items:
        i = it.meta.get("id")
        if i in ids:
            it.errors.append(f"id が重複しています: {ids[i].relative_to(kb)}")
        elif i:
            ids[i] = it.path
    for it in items:
        for r in _as_list(it.meta.get("related")):
            if r not in ids:
                it.errors.append(f"related の {r} が見つかりません")
            elif r == it.meta.get("id"):
                it.errors.append("related に自分自身が入っています")
    return items


def _link(it: Item) -> str:
    """一覧から項目へのリンク."""
    title = it.meta.get("title", it.path.stem)
    return f"[{title}](kb/{it.path.parent.name}/{it.path.name})"


def build_index(items: list[Item]) -> str:
    """種類ごとの一覧表と、段階・目的ごとの索引を Markdown で返す."""
    lines = [
        "# 一覧", "",
        f"全 {len(items)} 件（{date.today().isoformat()} 生成。`scripts/check.py --index` で作り直す）", "",
        "- [種類ごと](#種類ごと)", "- [段階ごと](#段階ごと)", "- [目的ごと](#目的ごと)", "",
        "## 種類ごと", "",
    ]
    for folder, typ in FOLDER_TYPE.items():
        group = [it for it in items if it.path.parent.name == folder]
        if not group:
            continue
        lines += [
            f"### {typ}（{len(group)} 件）", "",
            "| 名前 | 段階 | 目的 | レベル | 確認 |", "|---|---|---|---|---|",
        ]
        for it in sorted(group, key=lambda x: str(x.meta.get("title", ""))):
            m = it.meta
            lines.append(
                f"| {_link(it)} | {'・'.join(map(str, _as_list(m.get('stage'))))} "
                f"| {'・'.join(map(str, _as_list(m.get('purpose'))))} "
                f"| {m.get('level', '')} | {m.get('verification', '')} |"
            )
        lines.append("")
    for heading, key, values in (("段階ごと", "stage", STAGES), ("目的ごと", "purpose", PURPOSES)):
        lines += [f"## {heading}", ""]
        for v in values:
            group = [it for it in items if v in _as_list(it.meta.get(key))]
            if not group:
                continue
            group.sort(key=lambda x: (list(FOLDER_TYPE).index(x.path.parent.name)
                                      if x.path.parent.name in FOLDER_TYPE else 99,
                                      str(x.meta.get("title", ""))))
            lines += [f"### {v}（{len(group)} 件）", ""]
            lines += [f"- {it.meta.get('type', '')}: {_link(it)}" for it in group]
            lines.append("")
    return "\n".join(lines)


def main() -> int:
    """検査結果を表示し、問題があれば 1 を返す."""
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--index", action="store_true", help="INDEX.md を書き出す")
    args = ap.parse_args()
    items = load_all()
    bad = [it for it in items if it.errors]
    for it in bad:
        print(it.path.relative_to(ROOT))
        for e in it.errors:
            print(f"  - {e}")
    print(f"{len(items)} 件中 {len(bad)} 件に問題")
    if args.index:
        (ROOT / "INDEX.md").write_text(build_index(items) + "\n", encoding="utf-8")
        print("INDEX.md を書き出しました")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
