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
updated: 2026-11-29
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
