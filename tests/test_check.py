"""scripts/check.py の検査のテスト."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check  # noqa: E402

GOOD = """---
id: {id}
title: テスト
type: 分析手法
stage: [分析]
purpose: [経営戦略]
level: 入門
tags: [可視化]
origin: 誰か（2020）
related: [{related}]
sources:
  - title: 出典
    url: https://example.com/
    accessed: 2026-11-29
verification: 確認済み
status: 現行
next_review: 2027-11-30
updated: 2026-11-29
method:
  questions: [何が多いか]
  input:
    required: [書誌]
  output: [表]
  suitable_for: [全体像]
  unsuitable_for: [権利範囲の判断]
  quality_checks: [抜き取り]
  human_judgment: [軸の選び方]
---

# テスト

本文 [S1]
"""


def write(kb: Path, folder: str, name: str, text: str) -> None:
    """テスト用の項目を書く."""
    (kb / folder).mkdir(parents=True, exist_ok=True)
    (kb / folder / f"{name}.md").write_text(text, encoding="utf-8")


def errors(kb: Path) -> dict[str, list[str]]:
    """項目ごとの問題を返す."""
    return {it.path.stem: it.errors for it in check.load_all(kb)}


def test_good_items_pass(tmp_path: Path) -> None:
    write(tmp_path, "分析手法", "a", GOOD.format(id="a", related="b"))
    write(tmp_path, "分析手法", "b", GOOD.format(id="b", related="a"))
    assert errors(tmp_path) == {"a": [], "b": []}


def test_missing_related_and_bad_cite(tmp_path: Path) -> None:
    text = GOOD.format(id="a", related="nope").replace("[S1]", "[S2]")
    write(tmp_path, "分析手法", "a", text)
    errs = errors(tmp_path)["a"]
    assert any("nope" in e for e in errs)
    assert any("[S2]" in e for e in errs)


def test_type_must_match_folder(tmp_path: Path) -> None:
    write(tmp_path, "事例", "a", GOOD.format(id="a", related=""))
    assert any("type は 事例" in e for e in errors(tmp_path)["a"])


def test_unknown_folder(tmp_path: Path) -> None:
    write(tmp_path, "雑多", "a", GOOD.format(id="a", related=""))
    assert any("SCHEMA.md にありません" in e for e in errors(tmp_path)["a"])


def test_id_must_match_filename(tmp_path: Path) -> None:
    write(tmp_path, "分析手法", "b", GOOD.format(id="a", related=""))
    assert any("ファイル名" in e for e in errors(tmp_path)["b"])


def test_bad_stage_purpose_level(tmp_path: Path) -> None:
    text = (GOOD.format(id="a", related="")
            .replace("[分析]", "[探索]").replace("[経営戦略]", "[趣味]").replace("入門", "初級"))
    write(tmp_path, "分析手法", "a", text)
    errs = errors(tmp_path)["a"]
    assert any("stage" in e for e in errs)
    assert any("purpose" in e for e in errs)
    assert any("level" in e for e in errs)


def test_unverified_needs_partial(tmp_path: Path) -> None:
    text = GOOD.format(id="a", related="").replace("本文 [S1]", "本文 [S1]。数字は不明（未検証）")
    write(tmp_path, "分析手法", "a", text)
    assert any("一部未検証" in e for e in errors(tmp_path)["a"])


def test_private_info_is_rejected(tmp_path: Path) -> None:
    text = GOOD.format(id="a", related="").replace("本文 [S1]", "本文 [S1] /Users/someone/x と a.b@example.com")
    write(tmp_path, "分析手法", "a", text)
    errs = errors(tmp_path)["a"]
    assert any("個人のパス" in e for e in errs)
    assert any("メールアドレス" in e for e in errs)


def test_no_citation_in_body(tmp_path: Path) -> None:
    write(tmp_path, "分析手法", "a", GOOD.format(id="a", related="").replace(" [S1]", ""))
    assert any("出典の参照" in e for e in errors(tmp_path)["a"])


def test_index_lists_items(tmp_path: Path) -> None:
    write(tmp_path, "分析手法", "a", GOOD.format(id="a", related=""))
    out = check.build_index(check.load_all(tmp_path))
    assert "### 分析手法（1 件）" in out
    assert "### 分析（1 件）" in out
    assert "### 経営戦略（1 件）" in out


def test_underscore_folder_is_skipped(tmp_path: Path) -> None:
    write(tmp_path, "分析手法", "a", GOOD.format(id="a", related=""))
    write(tmp_path, "_tool", "x", "メモ")
    assert errors(tmp_path) == {"a": []}


PITFALL = GOOD.replace("type: 分析手法", "type: 落とし穴")


def test_relations_must_be_in_related_and_typed(tmp_path: Path) -> None:
    text = GOOD.format(id="a", related="b").replace(
        "method:", "relations:\n  limited_by: [b]\n  complements: [c]\nmethod:")
    write(tmp_path, "分析手法", "a", text)
    write(tmp_path, "分析手法", "b", GOOD.format(id="b", related=""))
    errs = errors(tmp_path)["a"]
    assert any("c が related にありません" in e for e in errs)
    assert any("limited_by の先に 分析手法 は置けません" in e for e in errs)


def test_unknown_relation_kind(tmp_path: Path) -> None:
    text = GOOD.format(id="a", related="b").replace("method:", "relations:\n  likes: [b]\nmethod:")
    write(tmp_path, "分析手法", "a", text)
    write(tmp_path, "分析手法", "b", GOOD.format(id="b", related=""))
    assert any("使えない種類: likes" in e for e in errors(tmp_path)["a"])


def test_method_required_for_methods_only(tmp_path: Path) -> None:
    no_method = GOOD.split("method:")[0] + "---" + GOOD.split("---", 2)[2]
    write(tmp_path, "分析手法", "a", no_method.format(id="a", related=""))
    write(tmp_path, "落とし穴", "p", no_method.replace("type: 分析手法", "type: 落とし穴").format(id="p", related=""))
    errs = errors(tmp_path)
    assert any("method がありません" in e for e in errs["a"])
    assert errs["p"] == []


def test_method_keys_are_checked(tmp_path: Path) -> None:
    text = GOOD.format(id="a", related="").replace("  human_judgment: [軸の選び方]\n", "  extra: [x]\n")
    write(tmp_path, "分析手法", "a", text)
    errs = errors(tmp_path)["a"]
    assert any("method.human_judgment がありません" in e for e in errs)
    assert any("使えないキー: extra" in e for e in errs)


def test_status_and_next_review(tmp_path: Path) -> None:
    text = GOOD.format(id="a", related="").replace("status: 現行", "status: 休止").replace(
        "next_review: 2027-11-30", "next_review: 来年")
    write(tmp_path, "分析手法", "a", text)
    errs = errors(tmp_path)["a"]
    assert any("status に使えない値" in e for e in errs)
    assert any("next_review は YYYY-MM-DD" in e for e in errs)


def test_index_has_method_table_and_reverse(tmp_path: Path) -> None:
    text = GOOD.format(id="a", related="p").replace("method:", "relations:\n  limited_by: [p]\nmethod:")
    write(tmp_path, "分析手法", "a", text)
    write(tmp_path, "落とし穴", "p", PITFALL.format(id="p", related=""))
    out = check.build_index(check.load_all(tmp_path))
    assert "| 何が多いか | 権利範囲の判断 |" in out
    assert "(kb/落とし穴/p.md) ← [テスト](kb/分析手法/a.md)" in out


FLOW_STEPS = """steps:
  - name: 目的を決める
    stage: 目的設定
    uses: [a]
    output: 1 文
    gate: 書ければ進む
  - name: 分析する
    stage: {stage}
    uses: [{use}]
    output: 表
"""


def flow(stage: str = "分析", use: str = "a") -> str:
    """テスト用の分析ワークフロー."""
    text = GOOD.format(id="w", related="a").replace("type: 分析手法", "type: 分析ワークフロー")
    head, rest = text.split("method:", 1)
    return head + FLOW_STEPS.format(stage=stage, use=use) + "---" + rest.split("---", 1)[1]


def test_workflow_steps_pass_and_index(tmp_path: Path) -> None:
    write(tmp_path, "分析手法", "a", GOOD.format(id="a", related=""))
    write(tmp_path, "分析ワークフロー", "w", flow())
    assert errors(tmp_path) == {"a": [], "w": []}
    out = check.build_index(check.load_all(tmp_path))
    assert "## ワークフローの工程" in out
    assert "   - 進む条件: 書ければ進む" in out
    assert "(kb/分析手法/a.md) ← [テスト](kb/分析ワークフロー/w.md)" in out


def test_workflow_steps_are_checked(tmp_path: Path) -> None:
    write(tmp_path, "分析手法", "a", GOOD.format(id="a", related=""))
    write(tmp_path, "分析ワークフロー", "w", flow(stage="探索", use="nope"))
    errs = errors(tmp_path)["w"]
    assert any("stage に使えない値: 探索" in e for e in errs)
    assert any("uses の nope が見つかりません" in e for e in errs)


def test_workflow_needs_steps(tmp_path: Path) -> None:
    text = GOOD.format(id="w", related="").replace("type: 分析手法", "type: 分析ワークフロー")
    write(tmp_path, "分析ワークフロー", "w", text)
    assert any("steps がありません" in e for e in errors(tmp_path)["w"])


def test_index_lists_failure_cases(tmp_path: Path) -> None:
    text = (GOOD.format(id="a", related="p")
            .replace("tags: [可視化]", "tags: [失敗事例]")
            .replace("method:", "relations:\n  limited_by: [p]\nmethod:"))
    write(tmp_path, "分析手法", "a", text)
    write(tmp_path, "落とし穴", "p", PITFALL.format(id="p", related=""))
    out = check.build_index(check.load_all(tmp_path))
    assert "## 失敗事例" in out
    assert "| [テスト](kb/分析手法/a.md) | [" in out
    assert "(kb/落とし穴/p.md) | 確認済み |" in out
