#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6", "mcp>=2.3,<3"]
# ///
"""特許情報分析の手法データベース（patent-analysis-kb）の MCP サーバー（stdio）.

Claude Code や Claude Desktop から、手法・指標・落とし穴・事例・文献などの項目を探し、関係をたどる。
サーバーは Claude の側が起動する（登録のしかたは README の「MCP で使う」）。手で確かめるときは:

    .venv/bin/python scripts/mcp_server.py --check

項目のファイルが変わると（git pull や項目の追加）、次の呼び出しで読み直す。
"""
from __future__ import annotations

import argparse
import difflib
import importlib.metadata
import sys
from collections import Counter
from pathlib import Path
from typing import Any
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check  # noqa: E402

ROOT = check.ROOT
NAME = "patent-analysis-kb"
REPO_URL = "https://github.com/muu4649/patent-analysis-kb"
MAX_LIMIT = 100

INSTRUCTIONS = (
    "patent-analysis-kb は、特許情報分析の考え方・調査の種類・検索技法・分析手法・指標・ユースケース・事例・分析レポート・"
    "文献・データソース・落とし穴・分析ワークフローの 12 種の項目を、公開情報だけで整理したデータベースです。"
    "項目には、分析の段階（目的設定・母集団作成・前処理・分析・解釈・報告・活用）、目的、水準（入門・実務・応用）、"
    "ほかの項目との関係（前提・前後・補完・代替・落とし穴・根拠の文献・実例）が付いています。"
    "使い方: pk_overview で全体を見る → pk_search で探す（種類・段階・目的・水準・タグ・語）→ pk_get_item で全文を読む → "
    "pk_relations で前提・落とし穴・実例をたどる。目的に沿った手順は pk_workflow、手法の向き不向きは pk_methods、"
    "特許情報の読み方や使い方を誤った事例は pk_failure_cases。"
    "答えには項目の id と、項目の出典（sources）を付け、確認の状態（確認済み・一部未検証・未検証）も添えてください。"
)

try:  # SDK があれば、入力の誤りを「予想した失敗」として、文言ごと Claude に返す
    from mcp.server.mcpserver.exceptions import ToolError as _ToolError
except ImportError:  # SDK が無くても、道具の関数と --check は動く
    class _ToolError(Exception):  # type: ignore[no-redef]
        pass


class InputError(_ToolError, ValueError):
    """道具に渡された値の誤り. MCP では is_error の結果として、この文言が Claude に届く."""


_STATE: dict[str, Any] = {}


# ---------------------------------------------------------------------------
# 読み込み（ファイルが変わったら読み直す）
# ---------------------------------------------------------------------------
def _kb() -> Path:
    return ROOT / "kb"


def _signature() -> tuple[int, int, int]:
    """項目のファイルの数と更新時刻. 先頭が _ のフォルダ（手元の補助フォルダ）は数えない."""
    times = []
    for p in _kb().glob("*/*.md"):
        if p.parent.name.startswith("_"):
            continue
        try:
            times.append(p.stat().st_mtime_ns)
        except FileNotFoundError:
            continue
    return len(times), max(times, default=0), sum(times)


def _db() -> dict[str, Any]:
    """全項目と id の引き当てを返す. 前に読んだときからファイルが変わっていれば読み直す."""
    sig = _signature()
    if _STATE.get("sig") != sig or _STATE.get("root") != ROOT:
        items = [it for it in check.load_all(_kb()) if it.meta.get("id")]
        _STATE.clear()
        _STATE.update(
            sig=sig,
            root=ROOT,
            items=items,
            by_id={str(it.meta["id"]): it for it in items},
            with_errors=sum(1 for it in items if it.errors),
        )
    return _STATE


def _as_list(value: Any) -> list[Any]:
    return check._as_list(value)


def _limit(value: Any, default: int) -> int:
    try:
        n = int(value)
    except (TypeError, ValueError):
        return default
    return max(1, min(n, MAX_LIMIT))


def _rel_path(it: check.Item) -> str:
    return f"kb/{it.path.parent.name}/{it.path.name}"


def _ref(it: check.Item) -> dict[str, Any]:
    """関係の先に返す短い参照."""
    return {"id": it.meta.get("id"), "title": it.meta.get("title"), "type": it.meta.get("type")}


def _summary(it: check.Item) -> dict[str, Any]:
    """一覧に返す 1 項目の要約. 全文は pk_get_item で読む."""
    m = it.meta
    return {
        "id": m.get("id"),
        "title": m.get("title"),
        "title_en": m.get("title_en"),
        "type": m.get("type"),
        "stage": _as_list(m.get("stage")),
        "purpose": _as_list(m.get("purpose")),
        "level": m.get("level"),
        "tags": _as_list(m.get("tags")),
        "verification": m.get("verification"),
        "status": m.get("status"),
        "url": f"{REPO_URL}/blob/main/{quote(_rel_path(it))}",
    }


def _get(db: dict[str, Any], item_id: str) -> check.Item:
    it = db["by_id"].get(item_id.strip())
    if it is None:
        near = difflib.get_close_matches(item_id.strip(), list(db["by_id"]), n=5, cutoff=0.5)
        hint = f"。近い id: {', '.join(near)}" if near else "。pk_search で探してください"
        raise InputError(f"項目が見つかりません: {item_id}{hint}")
    return it


def _check_choice(name: str, value: str, allowed: tuple[str, ...] | list[str]) -> None:
    if value and value not in allowed:
        raise InputError(f"{name} に使えない値です: {value}（{'・'.join(allowed)}）")


TYPES = tuple(dict.fromkeys(check.FOLDER_TYPE.values()))


# ---------------------------------------------------------------------------
# 道具
# ---------------------------------------------------------------------------
def pk_overview() -> dict[str, Any]:
    """全体の件数（種類・段階・目的・水準・確認の状態）、よく使うタグ、分析ワークフローの一覧、使い方の順番を返す. 最初に呼ぶ."""
    db = _db()
    items = db["items"]

    def count(key: str, order: tuple[str, ...]) -> dict[str, int]:
        cnt = Counter(v for it in items for v in _as_list(it.meta.get(key)))
        return {k: cnt.get(k, 0) for k in order}

    return {
        "items": len(items),
        "items_with_errors": db["with_errors"],
        "types": count("type", TYPES),
        "stages": count("stage", check.STAGES),
        "purposes": count("purpose", check.PURPOSES),
        "levels": count("level", check.LEVELS),
        "verification": count("verification", check.VERIFICATION),
        "top_tags": dict(Counter(t for it in items for t in _as_list(it.meta.get("tags"))).most_common(30)),
        "workflows": [_ref(it) for it in items if it.meta.get("type") == "分析ワークフロー"],
        "failure_cases": sum(1 for it in items if "失敗事例" in _as_list(it.meta.get("tags"))),
        "repository": REPO_URL,
        "next_steps": [
            "pk_search(query=…, item_type=…, stage=…, purpose=…) で項目を探す",
            "pk_get_item(item_id=…) で全文を読む",
            "pk_relations(item_id=…) で、前提・落とし穴・根拠の文献・実例をたどる",
            "pk_workflow(workflow_id=…) で、目的に沿った分析の手順を見る",
            "pk_methods() で、検索技法・分析手法・指標が答える問いと言えないことを比べる",
            "pk_failure_cases() で、特許情報の読み方や使い方を誤った事例を見る",
        ],
    }


def pk_search(query: str = "", item_type: str = "", stage: str = "", purpose: str = "", level: str = "",
              tag: str = "", verification: str = "", limit: int = 20) -> dict[str, Any]:
    """項目を条件で探す. 返すのは要約（題・種類・段階・目的・水準・タグ・確認の状態・URL）だけで、全文は pk_get_item で読む.

    query: 題・英語の題・本文・タグ・由来に、空白で区切った語がすべて含まれるもの（英字の大文字と小文字は区別しない）
    item_type: 考え方・調査の種類・検索技法・分析手法・指標・ユースケース・事例・分析レポート・文献・データソース・落とし穴・分析ワークフロー
    stage: 目的設定・母集団作成・前処理・分析・解釈・報告・活用
    purpose: 経営戦略・事業開発・研究開発・知財実務・投資・提携・政策
    level: 入門・実務・応用
    tag: タグ（例 失敗事例、競合分析、引用、テキスト分析）
    verification: 確認済み・一部未検証・未検証
    結果は種類の順、同じ種類の中は題の順。total は条件に合う件数、shown は返した件数（limit は最大 100）。
    """
    db = _db()
    _check_choice("item_type", item_type, TYPES)
    _check_choice("stage", stage, check.STAGES)
    _check_choice("purpose", purpose, check.PURPOSES)
    _check_choice("level", level, check.LEVELS)
    _check_choice("verification", verification, check.VERIFICATION)
    terms = [t.lower() for t in query.split() if t]
    hits: list[check.Item] = []
    for it in db["items"]:
        m = it.meta
        if item_type and m.get("type") != item_type:
            continue
        if stage and stage not in _as_list(m.get("stage")):
            continue
        if purpose and purpose not in _as_list(m.get("purpose")):
            continue
        if level and m.get("level") != level:
            continue
        if tag and tag not in _as_list(m.get("tags")):
            continue
        if verification and m.get("verification") != verification:
            continue
        if terms:
            hay = " ".join(str(x) for x in (m.get("title"), m.get("title_en"), it.body, " ".join(map(str, _as_list(m.get("tags")))),
                                            m.get("origin"))).lower()
            if not all(t in hay for t in terms):
                continue
        hits.append(it)
    order = {t: i for i, t in enumerate(TYPES)}
    hits.sort(key=lambda it: (order.get(str(it.meta.get("type")), len(order)), str(it.meta.get("title", ""))))
    n = _limit(limit, 20)
    return {"total": len(hits), "shown": min(n, len(hits)), "items": [_summary(it) for it in hits[:n]]}


def pk_get_item(item_id: str) -> str:
    """項目 1 件の全文を返す（front matter と本文。出典は sources、本文の [S1] などがその参照）. 答えに使う前に読む."""
    db = _db()
    it = _get(db, item_id)
    return f"<!-- {_rel_path(it)} -->\n" + it.path.read_text(encoding="utf-8")


def pk_relations(item_id: str) -> dict[str, Any]:
    """項目の関係を両方向で返す.

    outgoing: この項目から先への関係（requires 前提、precedes 次に使う、complements 補い合う、alternative_to 同じ問いに答える別の手法、
    limited_by 気をつける落とし穴、validated_by 根拠の文献、demonstrated_by 使われた事例・分析レポート）
    incoming: ほかの項目からこの項目への関係（例: この落とし穴に気をつける手法、この文献を根拠にする手法）
    related: 関連としてだけ挙げた項目。used_in_workflows: この項目を工程で使う分析ワークフロー
    """
    db = _db()
    it = _get(db, item_id)
    iid = str(it.meta["id"])
    by_id = db["by_id"]
    outgoing: dict[str, list[dict[str, Any]]] = {}
    rel = it.meta.get("relations")
    if isinstance(rel, dict):
        for kind in check.RELATION_TARGETS:
            refs = [_ref(by_id[t]) for t in _as_list(rel.get(kind)) if t in by_id]
            if refs:
                outgoing[kind] = refs
    incoming: dict[str, list[dict[str, Any]]] = {}
    workflows: list[dict[str, Any]] = []
    for other in db["items"]:
        orel = other.meta.get("relations")
        if isinstance(orel, dict):
            for kind in check.RELATION_TARGETS:
                if iid in _as_list(orel.get(kind)):
                    incoming.setdefault(kind, []).append(_ref(other))
        if other.meta.get("type") == "分析ワークフロー":
            for i, st in enumerate(_as_list(other.meta.get("steps")), 1):
                if isinstance(st, dict) and iid in _as_list(st.get("uses")):
                    workflows.append(dict(_ref(other), step=i, step_name=st.get("name"), stage=st.get("stage")))
    in_relations = {r["id"] for refs in outgoing.values() for r in refs} | {r["id"] for refs in incoming.values() for r in refs}
    related = [_ref(by_id[r]) for r in _as_list(it.meta.get("related")) if r in by_id and r not in in_relations]
    return {"item": _summary(it), "outgoing": outgoing, "incoming": incoming, "related": related,
            "used_in_workflows": workflows}


def pk_workflow(workflow_id: str = "") -> dict[str, Any]:
    """分析ワークフロー（目的ごとの分析の手順）を返す. workflow_id を省くと一覧を返す.

    手順の各工程には、段階・やること・使う項目・できあがるもの・次へ進む条件（gate）がある。使う項目は pk_get_item で読める。
    """
    db = _db()
    flows = [it for it in db["items"] if it.meta.get("type") == "分析ワークフロー"]
    if not workflow_id:
        return {"workflows": [dict(_ref(it), purpose=_as_list(it.meta.get("purpose")),
                                   steps=len(_as_list(it.meta.get("steps")))) for it in flows]}
    it = _get(db, workflow_id)
    if it.meta.get("type") != "分析ワークフロー":
        raise InputError(f"{workflow_id} は分析ワークフローではありません（{it.meta.get('type')}）。"
                         f"ワークフローは {', '.join(str(f.meta['id']) for f in flows)}")
    by_id = db["by_id"]
    steps = []
    for i, st in enumerate(_as_list(it.meta.get("steps")), 1):
        if not isinstance(st, dict):
            continue
        steps.append({
            "step": i,
            "stage": st.get("stage"),
            "name": st.get("name"),
            "uses": [_ref(by_id[u]) for u in _as_list(st.get("uses")) if u in by_id],
            "output": st.get("output"),
            "gate": st.get("gate"),
        })
    return {"workflow": _summary(it), "steps": steps}


def pk_methods(item_type: str = "", stage: str = "", purpose: str = "", query: str = "", limit: int = 30) -> dict[str, Any]:
    """検索技法・分析手法・指標の早見表を返す（答える問い・向く用途・言えないこと）.

    item_type は検索技法・分析手法・指標のどれかで絞る。stage・purpose・query は pk_search と同じ。
    結果は種類の順、同じ種類の中は題の順。total は条件に合う件数、shown は返した件数（limit は最大 100）。
    入力・出力・品質の確かめ方・人が決めることまで見るときは pk_get_item で全文を読む。
    """
    db = _db()
    _check_choice("item_type", item_type, check.METHOD_TYPES)
    _check_choice("stage", stage, check.STAGES)
    _check_choice("purpose", purpose, check.PURPOSES)
    terms = [t.lower() for t in query.split() if t]
    rows = []
    for it in db["items"]:
        m = it.meta
        if m.get("type") not in check.METHOD_TYPES or not isinstance(m.get("method"), dict):
            continue
        if item_type and m.get("type") != item_type:
            continue
        if stage and stage not in _as_list(m.get("stage")):
            continue
        if purpose and purpose not in _as_list(m.get("purpose")):
            continue
        method = m["method"]
        if terms:
            hay = " ".join(str(x) for x in (m.get("title"), m.get("title_en"), method, " ".join(map(str, _as_list(m.get("tags")))))).lower()
            if not all(t in hay for t in terms):
                continue
        rows.append({
            "id": m.get("id"),
            "title": m.get("title"),
            "type": m.get("type"),
            "questions": _as_list(method.get("questions")),
            "suitable_for": _as_list(method.get("suitable_for")),
            "unsuitable_for": _as_list(method.get("unsuitable_for")),
            "verification": m.get("verification"),
        })
    order = {t: i for i, t in enumerate(check.METHOD_TYPES)}
    rows.sort(key=lambda r: (order.get(str(r["type"]), 9), str(r["title"])))
    n = _limit(limit, 30)
    return {"total": len(rows), "shown": min(n, len(rows)), "methods": rows[:n]}


def pk_failure_cases() -> dict[str, Any]:
    """特許情報の読み方や使い方を誤った事例（タグ「失敗事例」）を、実例になる落とし穴と並べて返す. 中身は pk_get_item で読む."""
    db = _db()
    by_id = db["by_id"]
    rows = []
    for it in sorted(db["items"], key=lambda x: str(x.meta.get("title", ""))):
        if "失敗事例" not in _as_list(it.meta.get("tags")):
            continue
        rel = it.meta.get("relations") if isinstance(it.meta.get("relations"), dict) else {}
        rows.append(dict(_summary(it), pitfalls=[_ref(by_id[t]) for t in _as_list(rel.get("limited_by")) if t in by_id]))
    return {"total": len(rows), "cases": rows}


TOOLS = (pk_overview, pk_search, pk_get_item, pk_relations, pk_workflow, pk_methods, pk_failure_cases)


# ---------------------------------------------------------------------------
# サーバー
# ---------------------------------------------------------------------------
def build_server() -> Any:
    """MCP サーバーを組み立てる. SDK（mcp 2.x）はここで読み込む（道具の関数とテストは SDK なしでも動く）."""
    from mcp.server.mcpserver import MCPServer
    from mcp.types import ToolAnnotations

    server = MCPServer(NAME, instructions=INSTRUCTIONS, website_url=REPO_URL)
    read_only = ToolAnnotations(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False)
    for fn in TOOLS:
        server.add_tool(fn, annotations=read_only)
    return server


def main() -> int:
    ap = argparse.ArgumentParser(description="patent-analysis-kb の MCP サーバー（stdio）")
    ap.add_argument("--check", action="store_true", help="項目を読んで件数を表示して終わる（サーバーは起動しない）")
    args = ap.parse_args()
    if args.check:
        db = _db()
        print(f"項目 {len(db['items'])} 件、書式に問題のある項目 {db['with_errors']} 件")
        try:
            version = importlib.metadata.version("mcp")
        except importlib.metadata.PackageNotFoundError:
            print("MCP の SDK（mcp）が入っていません。pip install -r requirements.txt を実行してください")
            return 1
        server = build_server()
        print(f"MCP の SDK: mcp {version}。サーバー {NAME} に道具 {len(TOOLS)} 個を登録できました")
        print("Claude に登録すると使えます（README の「MCP で使う」）")
        del server
        return 0
    build_server().run("stdio")
    return 0


if __name__ == "__main__":
    sys.exit(main())
