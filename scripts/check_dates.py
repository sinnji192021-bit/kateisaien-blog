"""検索エンジン用の公開日(datePublished)と、画面の日付(<time datetime>)がそろっているかを見る。
使い方: python3 scripts/check_dates.py [--fix]   （--fix は画面の日付に合わせて直す）
2026-12-23: 51本に未来の公開日が入っていたので作った。"""
import re,glob,sys
fix='--fix' in sys.argv; ng=0
for f in sorted(glob.glob('articles/*.html')):
    t=open(f,encoding='utf-8').read(); a=re.search(r'("datePublished"\s*:\s*")([\d-]+)',t); b=re.search(r'<time datetime="([\d-]+)"',t)
    if not a or not b or a[2]==b[1]: continue
    ng+=1
    if fix: open(f,'w',encoding='utf-8').write(t[:a.start(2)]+b[1]+t[a.end(2):])
    else: print('✕',f,'検索用',a[2],'画面',b[1])
print('直した' if fix else '食い違い',ng,'本')
