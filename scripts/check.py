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
    "分析ワークフロー": "分析ワークフロー",
}
STAGES = ("目的設定", "母集団作成", "前処理", "分析", "解釈", "報告・活用")
PURPOSES = ("経営戦略", "事業開発", "研究開発", "知財実務", "投資・提携", "政策")
LEVELS = ("入門", "実務", "応用")
VERIFICATION = ("確認済み", "一部未検証", "未検証")
STATUSES = ("現行", "非推奨", "廃止")
REQUIRED = (
    "id", "title", "type", "stage", "purpose", "level", "tags", "origin",
    "related", "sources", "verification", "status", "next_review", "updated",
)
# 手法の仲間（調べる・探す・読み解く・測る）
METHOD_FAMILY = ("調査の種類", "検索技法", "分析手法", "指標")
# 関係の種類と、関係の先に置ける type
RELATION_TARGETS: dict[str, tuple[str, ...]] = {
    "requires": METHOD_FAMILY + ("データソース",),
    "precedes": METHOD_FAMILY,
    "complements": METHOD_FAMILY + ("データソース",),
    "alternative_to": METHOD_FAMILY,
    "limited_by": ("落とし穴",),
    "validated_by": ("文献",),
    "demonstrated_by": ("事例", "分析レポート"),
}
# method 欄を必須にする type と、その欄の必須キー
METHOD_TYPES = ("検索技法", "分析手法", "指標")
STEP_KEYS = ("name", "stage", "uses", "output", "gate")
STEP_REQUIRED = ("name", "stage", "uses", "output")
METHOD_KEYS = ("questions", "input", "output", "suitable_for", "unsuitable_for",
               "quality_checks", "human_judgment")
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
    if m.get("status") and m["status"] not in STATUSES:
        item.errors.append(f"status に使えない値: {m['status']}")
    for key in ("updated", "next_review"):
        if m.get(key) and not DATE_RE.match(str(m[key])):
            item.errors.append(f"{key} は YYYY-MM-DD で書きます")
    check_method(item)
    check_steps_shape(item)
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


def _strings(value: Any) -> bool:
    """空でない文字列のリストかどうか."""
    return isinstance(value, list) and bool(value) and all(
        isinstance(v, str) and v.strip() for v in value)


def check_method(item: Item) -> None:
    """手法の欄（問い・入出力・向き不向き・確かめ方・人の判断）を確かめる."""
    m = item.meta
    method = m.get("method")
    if method is None:
        if m.get("type") in METHOD_TYPES:
            item.errors.append("method がありません（検索技法・分析手法・指標は必須）")
        return
    if not isinstance(method, dict):
        item.errors.append("method は辞書で書きます")
        return
    for key in method:
        if key not in METHOD_KEYS:
            item.errors.append(f"method に使えないキー: {key}")
    for key in METHOD_KEYS:
        if key not in method:
            item.errors.append(f"method.{key} がありません")
        elif key == "input":
            inp = method["input"]
            if not isinstance(inp, dict) or not _strings(inp.get("required")):
                item.errors.append("method.input.required は文字列のリストで書きます")
            elif set(inp) - {"required", "optional"}:
                item.errors.append("method.input に使えるのは required と optional だけです")
            elif "optional" in inp and not _strings(inp["optional"]):
                item.errors.append("method.input.optional は文字列のリストで書きます")
        elif not _strings(method[key]):
            item.errors.append(f"method.{key} は文字列のリストで書きます")


def check_steps_shape(item: Item) -> None:
    """分析ワークフローの steps（工程の並び）の形を確かめる. 使う項目の有無は load_all で見る."""
    m = item.meta
    steps = m.get("steps")
    if steps is None:
        if m.get("type") == "分析ワークフロー":
            item.errors.append("steps がありません（分析ワークフローは必須）")
        return
    if not isinstance(steps, list) or len(steps) < 2:
        item.errors.append("steps は 2 工程以上のリストで書きます")
        return
    for i, st in enumerate(steps, 1):
        if not isinstance(st, dict):
            item.errors.append(f"steps {i} は辞書で書きます")
            continue
        for key in st:
            if key not in STEP_KEYS:
                item.errors.append(f"steps {i} に使えないキー: {key}")
        for key in STEP_REQUIRED:
            if not st.get(key):
                item.errors.append(f"steps {i} に {key} がありません")
        if st.get("stage") and st["stage"] not in STAGES:
            item.errors.append(f"steps {i} の stage に使えない値: {st['stage']}")
        for key in ("name", "output", "gate"):
            if key in st and not isinstance(st[key], str):
                item.errors.append(f"steps {i} の {key} は文字列で書きます")
        if "uses" in st and not _strings(_as_list(st["uses"])):
            item.errors.append(f"steps {i} の uses は id のリストで書きます")


def check_relations(it: Item, by_id: dict[str, Item]) -> None:
    """relations の種類・先・向きを確かめる. 先は related に入っている項目に限る."""
    rel = it.meta.get("relations")
    if rel is None:
        return
    if not isinstance(rel, dict):
        it.errors.append("relations は辞書で書きます")
        return
    related = set(_as_list(it.meta.get("related")))
    seen: dict[str, str] = {}
    for kind, targets in rel.items():
        if kind not in RELATION_TARGETS:
            it.errors.append(f"relations に使えない種類: {kind}")
            continue
        for t in _as_list(targets):
            if t not in related:
                it.errors.append(f"relations.{kind} の {t} が related にありません")
                continue
            if t in seen:
                it.errors.append(f"{t} が relations の {seen[t]} と {kind} の両方にあります")
            seen[t] = kind
            target = by_id.get(t)
            if target and target.meta.get("type") not in RELATION_TARGETS[kind]:
                it.errors.append(
                    f"relations.{kind} の先に {target.meta.get('type')} は置けません（{t}）")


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
    by_id = {it.meta["id"]: it for it in items if it.meta.get("id")}
    for it in items:
        check_relations(it, by_id)
        for i, st in enumerate(_as_list(it.meta.get("steps")), 1):
            if not isinstance(st, dict):
                continue
            for u in _as_list(st.get("uses")):
                if u not in by_id:
                    it.errors.append(f"steps {i} の uses の {u} が見つかりません")
                elif by_id[u].meta.get("type") == "分析ワークフロー":
                    it.errors.append(f"steps {i} の uses に分析ワークフロー（{u}）は置けません")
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
        "- [種類ごと](#種類ごと)", "- [段階ごと](#段階ごと)", "- [目的ごと](#目的ごと)",
        "- [失敗事例](#失敗事例)", "- [ワークフローの工程](#ワークフローの工程)",
        "- [手法の早見表](#手法の早見表)", "- [関係の逆引き](#関係の逆引き)", "",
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
    lines += _failure_cases(items)
    lines += _workflow_steps(items)
    lines += _method_table(items)
    lines += _reverse_relations(items)
    return "\n".join(lines)


def _failure_cases(items: list[Item]) -> list[str]:
    """tags に「失敗事例」を持つ項目を、つながる落とし穴と並べる."""
    by_id = {it.meta.get("id"): it for it in items}
    group = sorted((it for it in items if "失敗事例" in _as_list(it.meta.get("tags"))),
                   key=lambda x: str(x.meta.get("title", "")))
    if not group:
        return []
    lines = ["## 失敗事例", "",
             "特許情報の読み方や使い方を誤った事例。どの落とし穴の実例かを並べる。", "",
             "| 事例 | 実例になる落とし穴 | 確認 |", "|---|---|---|"]
    for it in group:
        rel = it.meta.get("relations") or {}
        pits = [by_id[t] for t in _as_list(rel.get("limited_by")) if t in by_id] \
            if isinstance(rel, dict) else []
        lines.append(f"| {_link(it)} | {'、'.join(_link(p) for p in pits)} "
                     f"| {it.meta.get('verification', '')} |")
    lines.append("")
    return lines


def _workflow_steps(items: list[Item]) -> list[str]:
    """分析ワークフローごとに、工程・使う項目・できあがるもの・進むかの判断を並べる."""
    by_id = {it.meta.get("id"): it for it in items}
    flows = sorted((it for it in items if it.meta.get("type") == "分析ワークフロー"),
                   key=lambda x: str(x.meta.get("title", "")))
    if not flows:
        return []
    lines = ["## ワークフローの工程", "",
             "目的ごとに、どの段階でどの項目を使い、何ができあがれば次へ進むか。", ""]
    for it in flows:
        lines += [f"### {_link(it)}", ""]
        for i, st in enumerate(_as_list(it.meta.get("steps")), 1):
            if not isinstance(st, dict):
                continue
            uses = "、".join(_link(by_id[u]) for u in _as_list(st.get("uses")) if u in by_id)
            lines.append(f"{i}. **{st.get('stage', '')}**: {st.get('name', '')}（使う: {uses}）→ {st.get('output', '')}")
            if st.get("gate"):
                lines.append(f"   - 進む条件: {st['gate']}")
        lines.append("")
    return lines


def _cell(values: Any) -> str:
    """表の升目用に、リストを「／」でつなぐ（| は表を壊すので置き換える）."""
    return "／".join(str(v).replace("|", "｜") for v in _as_list(values))


def _method_table(items: list[Item]) -> list[str]:
    """検索技法・分析手法・指標を、答える問いと向かない用途で引ける表."""
    lines = ["## 手法の早見表", "",
             "検索技法・分析手法・指標が答える問いと、その手法では言えないこと。", ""]
    for typ in METHOD_TYPES:
        group = sorted((it for it in items if it.meta.get("type") == typ
                        and isinstance(it.meta.get("method"), dict)),
                       key=lambda x: str(x.meta.get("title", "")))
        if not group:
            continue
        lines += [f"### {typ}", "", "| 名前 | 答える問い | 言えないこと |", "|---|---|---|"]
        for it in group:
            m = it.meta["method"]
            lines.append(f"| {_link(it)} | {_cell(m.get('questions'))} | {_cell(m.get('unsuitable_for'))} |")
        lines.append("")
    return lines


REVERSE_HEADINGS = (
    ("limited_by", "落とし穴", "この落とし穴に気をつける項目"),
    ("validated_by", "文献", "この文献を根拠にする項目"),
    ("demonstrated_by", "事例・分析レポート", "この事例・レポートで使われている項目"),
    ("alternative_to", "別の手法", "同じ問いに答える別の手法"),
)


def _reverse_relations(items: list[Item]) -> list[str]:
    """relations を先の項目から引けるように並べ直す."""
    by_id = {it.meta.get("id"): it for it in items}
    lines = ["## 関係の逆引き", "",
             "各項目の relations を、関係の先の項目から引けるように並べ直したもの。", ""]
    for kind, _label, heading in REVERSE_HEADINGS:
        back: dict[str, list[Item]] = {}
        for it in items:
            rel = it.meta.get("relations")
            if isinstance(rel, dict):
                for t in _as_list(rel.get(kind)):
                    back.setdefault(t, []).append(it)
        if not back:
            continue
        lines += [f"### {heading}（{kind}）", ""]
        for t in sorted(back, key=lambda x: str(by_id[x].meta.get("title", "")) if x in by_id else x):
            if t not in by_id:
                continue
            srcs = "、".join(_link(s) for s in sorted(back[t], key=lambda x: str(x.meta.get("title", ""))))
            lines.append(f"- {_link(by_id[t])} ← {srcs}")
        lines.append("")
    used: dict[str, list[Item]] = {}
    for it in items:
        if it.meta.get("type") != "分析ワークフロー":
            continue
        for st in _as_list(it.meta.get("steps")):
            if isinstance(st, dict):
                for u in _as_list(st.get("uses")):
                    if it not in used.setdefault(u, []):
                        used[u].append(it)
    if used:
        lines += ["### この項目を使うワークフロー（steps）", ""]
        for u in sorted(used, key=lambda x: str(by_id[x].meta.get("title", "")) if x in by_id else x):
            if u in by_id:
                lines.append(f"- {_link(by_id[u])} ← " + "、".join(_link(w) for w in used[u]))
        lines.append("")
    return lines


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
