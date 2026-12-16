#!/usr/bin/env python3
"""畑の写真を記事に入れる（2026-12-16）。記事設定/_畑の写真.json を正とする。

 ・予約公開.py と 本文だけ差し替える.py の途中で呼ばれるので、公開前の記事にも先に登録でき、差し替えでも写真が消えない
 ・すでに入っている写真は飛ばす（何回流しても同じ結果）
 ・before ＝ この見出し（h2/h3 の文の一部）の直前に入れる。見出しが無ければ入れずに ★ を出す（公開は止めない）
使い方: python3 scripts/add_photos.py [slug ...]   （無指定は全部）
"""
import html, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def add(slug, photos):
    p = f"{ROOT}/articles/{slug}.html"
    if not os.path.exists(p):
        return f"・{slug}: まだ公開前（{len(photos)}枚が待機）"
    s = open(p, encoding="utf-8").read()
    n, msg = 0, []
    for x in photos:
        if f"images/photo/{x['file']}" in s:
            continue
        if not os.path.exists(f"{ROOT}/images/photo/{x['file']}"):
            msg.append(f"★写真ファイルが無い {x['file']}"); continue
        body = s.find("<article")
        pos = next((m.start() for m in re.finditer(r"<h[23][^>]*>(.*?)</h[23]>", s)
                    if m.start() > body and x["before"] in html.unescape(re.sub(r"<[^>]+>", "", m.group(1)))), -1)
        if pos < 0:
            msg.append(f"★見出しが無い「{x['before']}」"); continue
        fig = ('<figure style="max-width:420px;margin:22px auto">'
               f'<img src="../images/photo/{x["file"]}" alt="{html.escape(x["alt"])}" width="{x["w"]}" height="{x["h"]}" '
               'loading="lazy" style="margin:0 auto;border-radius:14px">'
               '<figcaption style="font-size:.88em;color:#666;text-align:center;margin-top:8px">'
               f'📷 {html.escape(x["caption"])}</figcaption></figure>\n  ')
        s = s[:pos] + fig + s[pos:]
        n += 1
    if n:
        open(p, "w", encoding="utf-8").write(s)
    return f"{'◎' if n else '・'}{slug}: {n}枚を追加 " + " ".join(msg)


def main(slugs):
    d = json.load(open(f"{ROOT}/記事設定/_畑の写真.json", encoding="utf-8"))
    for k in (slugs or d):
        if k in d:
            print(add(k, d[k]))


if __name__ == "__main__":
    main(sys.argv[1:])
