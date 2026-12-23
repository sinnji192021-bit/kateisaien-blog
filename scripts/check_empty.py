#!/usr/bin/env python3
"""見出しだけで中身が空の章と「未執筆」の文字が無いかを見る。
（2026-10-13〜12-23、15本で「よくある質問・学ぶ・まとめ」が空のまま公開されていた）
使い方: python3 scripts/check_empty.py [slug …]   引数なしなら日英すべて
"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def empty_heads(html):
    bad = ["「未執筆」の文字"] if "未執筆" in html else []
    s = re.sub(r"<!--.*?-->", "", html, flags=re.S)
    s = re.split(r'<div class="aff|<h2>あわせて|<section class="related|<div class="related', s)[0]
    hs = list(re.finditer(r"<h([23])[^>]*>(.*?)</h\1>", s, re.S))
    for i, h in enumerate(hs):
        body = s[h.end():hs[i + 1].start() if i + 1 < len(hs) else len(s)]
        nxt = hs[i + 1].group(1) if i + 1 < len(hs) else "2"
        if not re.sub(r"<[^>]+>", "", body).strip() and "<img" not in body and not (h.group(1) == "2" and nxt == "3"):
            bad.append(re.sub("<[^>]+>", "", h.group(2)))
    return bad


if __name__ == "__main__":
    fs = [f"{ROOT}/articles/{x}.html" for x in sys.argv[1:]] or sorted(
        glob.glob(f"{ROOT}/articles/*.html") + glob.glob(f"{ROOT}/en/articles/*.html"))
    n = 0
    for f in fs:
        b = empty_heads(open(f, encoding="utf-8").read())
        if b:
            n += 1; print("✕", os.path.relpath(f, ROOT), b[:8])
    print(f"空の章がある記事 {n} / {len(fs)} 本"); sys.exit(1 if n else 0)
