"""scripts/mcp_server.py のテスト. 道具の関数は本物の項目で、読み直しは仮のフォルダで確かめる.

SDK（mcp）が入っていれば、サーバーを組み立てて MCP の呼び出しでも確かめる。
"""
from __future__ import annotations

import asyncio
import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import check  # noqa: E402
import mcp_server as ps  # noqa: E402


def _items():
    return [it for it in check.load_all(ROOT / "kb") if it.meta.get("id")]


def test_overview_counts_match_files():
    ov = ps.pk_overview()
    items = _items()
    assert ov["items"] == len(items)
    assert sum(ov["types"].values()) == len(items)
    assert ov["workflows"] and all(w["type"] == "分析ワークフロー" for w in ov["workflows"])
    assert ov["failure_cases"] == sum(1 for it in items if "失敗事例" in check._as_list(it.meta.get("tags")))


def test_search_filters_and_limit():
    res = ps.pk_search(item_type="指標", limit=5)
    assert res["shown"] == min(5, res["total"])
    assert all(i["type"] == "指標" for i in res["items"])
    staged = ps.pk_search(stage="母集団作成", purpose="研究開発", limit=100)
    assert all("母集団作成" in i["stage"] and "研究開発" in i["purpose"] for i in staged["items"])
    tagged = ps.pk_search(tag="失敗事例", limit=100)
    assert tagged["total"] == ps.pk_overview()["failure_cases"]
    assert all(i["url"].startswith(ps.REPO_URL) for i in tagged["items"])


def test_search_query_and_bad_values():
    assert ps.pk_search(query="引用")["total"] > 0
    assert ps.pk_search(query="引用 存在しない語の組み合わせ")["total"] == 0
    with pytest.raises(ValueError, match="item_type に使えない値"):
        ps.pk_search(item_type="手法")
    with pytest.raises(ValueError, match="stage に使えない値"):
        ps.pk_search(stage="分析する")


def test_get_item_and_near_ids():
    text = ps.pk_get_item("applicant-ranking")
    assert "id: applicant-ranking" in text and "# 出願人ランキングとシェア" in text
    with pytest.raises(ValueError, match="近い id: applicant-ranking"):
        ps.pk_get_item("applicant-rankng")


def test_relations_both_directions():
    rel = ps.pk_relations("applicant-ranking")
    pits = {r["id"] for r in rel["outgoing"].get("limited_by", [])}
    assert pits, "出願人ランキングには落とし穴の関係がある"
    pit = sorted(pits)[0]
    back = ps.pk_relations(pit)
    assert "applicant-ranking" in {r["id"] for r in back["incoming"].get("limited_by", [])}
    listed = {r["id"] for refs in rel["outgoing"].values() for r in refs}
    assert not listed & {r["id"] for r in rel["related"]}


def test_workflow_list_and_steps():
    flows = ps.pk_workflow()["workflows"]
    assert flows
    wf = ps.pk_workflow(flows[0]["id"])
    assert wf["steps"] and all(s["name"] and s["stage"] in check.STAGES for s in wf["steps"])
    used = {u["id"] for s in wf["steps"] for u in s["uses"]}
    some = sorted(used)[0]
    assert flows[0]["id"] in {w["id"] for w in ps.pk_relations(some)["used_in_workflows"]}
    with pytest.raises(ValueError, match="分析ワークフローではありません"):
        ps.pk_workflow("applicant-ranking")


def test_methods_and_failure_cases():
    allm = ps.pk_methods(limit=100)
    assert {m["type"] for m in allm["methods"]} <= set(check.METHOD_TYPES)
    assert ps.pk_methods()["shown"] <= 30
    ind = ps.pk_methods(item_type="指標", limit=100)
    assert ind["total"] and all(m["type"] == "指標" for m in ind["methods"])
    with pytest.raises(ValueError):
        ps.pk_methods(item_type="事例")
    cases = ps.pk_failure_cases()
    assert cases["total"] == ps.pk_overview()["failure_cases"]
    assert all(p["type"] == "落とし穴" for c in cases["cases"] for p in c["pitfalls"])


def test_reload_when_files_change(tmp_path, monkeypatch):
    src = sorted(p for p in (ROOT / "kb").glob("*/*.md") if not p.parent.name.startswith("_"))[:3]

    def put(p: Path) -> None:
        dst = tmp_path / "kb" / p.parent.name / p.name
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(p, dst)

    for p in src[:2]:
        put(p)
    (tmp_path / "kb" / "_local").mkdir()
    (tmp_path / "kb" / "_local" / "note.md").write_text("手元のメモ", encoding="utf-8")
    monkeypatch.setattr(ps, "ROOT", tmp_path)
    assert ps.pk_overview()["items"] == 2
    put(src[2])
    assert ps.pk_overview()["items"] == 3


def test_server_over_mcp():
    pytest.importorskip("mcp")
    from mcp import Client

    async def run():
        async with Client(ps.build_server()) as client:
            listed = await client.list_tools()
            names = {t.name for t in listed.tools}
            res = await client.call_tool("pk_search", {"item_type": "落とし穴", "limit": 2})
            bad = await client.call_tool("pk_get_item", {"item_id": "no-such-item"})
            return names, res, bad

    names, res, bad = asyncio.run(run())
    assert {fn.__name__ for fn in ps.TOOLS} <= names
    assert not res.is_error
    assert res.structured_content["shown"] == 2
    assert bad.is_error
