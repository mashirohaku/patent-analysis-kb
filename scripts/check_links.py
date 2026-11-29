"""kb/ の出典 URL が開けるかを確かめる.

使い方:
    .venv/bin/python scripts/check_links.py            # 全項目
    .venv/bin/python scripts/check_links.py kb/指標     # フォルダや項目を指定

404・410 は「切れ」、403・429 など自動取得を断るものは「拒否」、通信の失敗は「接続失敗」として分けて表示する。
「切れ」が 1 件でもあれば 1 を返す。
"""
from __future__ import annotations

import argparse
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import check  # noqa: E402

UA = "Mozilla/5.0 (compatible; patent-analysis-kb link checker)"
DEAD = {404, 410}


def status(url: str, timeout: float = 20.0) -> int | str:
    """URL の HTTP 状態を返す. HEAD を断られたら GET で試す. 通信の失敗は文字列で返す."""
    url = urllib.parse.quote(url, safe=":/?#[]@!$&'()*+,;=%~")
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, method=method, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as res:
                return res.status
        except urllib.error.HTTPError as e:
            if method == "HEAD" and e.code in (403, 404, 405, 501):
                continue
            return e.code
        except Exception as e:  # noqa: BLE001  通信の失敗はすべて報告に回す
            if method == "HEAD":
                continue
            return type(e).__name__
    return "unknown"


def main() -> int:
    """出典 URL を並行して確かめ、切れ・拒否を表示する."""
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("paths", nargs="*", help="確かめるフォルダや項目（省略で kb/ 全体）")
    args = ap.parse_args()
    items = check.load_all()
    if args.paths:
        targets = [Path(p).resolve() for p in args.paths]
        items = [it for it in items if any(t == it.path or t in it.path.parents for t in targets)]
    pairs = [(it, s["url"]) for it in items for s in (it.meta.get("sources") or [])
             if isinstance(s, dict) and s.get("url")]
    urls = sorted({u for _, u in pairs})
    with ThreadPoolExecutor(max_workers=8) as ex:
        result = dict(zip(urls, ex.map(status, urls)))
    dead = refused = failed = 0
    for it, url in pairs:
        st = result[url]
        if isinstance(st, int) and st < 400:
            continue
        if st in DEAD:
            label, dead = "切れ", dead + 1
        elif isinstance(st, str):
            label, failed = "接続失敗", failed + 1
        else:
            label, refused = "拒否", refused + 1
        print(f"{label} {st} {it.path.relative_to(check.ROOT)} {url}")
    print(f"URL {len(urls)} 件: 切れ {dead}・拒否 {refused}・接続失敗 {failed}（拒否と接続失敗は自動取得の制限や一時的な不調のことが多い）")
    return 1 if dead else 0


if __name__ == "__main__":
    sys.exit(main())
