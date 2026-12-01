# ロゴ案の一覧ページ（第13案）：方向ごとに小さく並べて選ぶ。python3 tools/logo_page.py → logo.html
import sys, time
sys.path.insert(0, 'tools')
import lettering_rea as Q, lettering_lc as LC, lettering_more as M

G = [('A', '小文字・斜体を1本の線でつなぐ', '手本：Pentagram「serif」・chavín', [
        ('A1', '細く、広く空ける', lambda: LC.word(400, 70, 420)),
        ('A2', '細く、詰める', lambda: LC.word(400, -30, 240)),
        ('A3', '太く、詰める', lambda: LC.word(600, -36, 250, body=False))]),
     ('B', '大文字・字の一部が次の字になる', '手本：ROYCE・Miles Davis', [
        ('B1', '1行', Q.q1), ('B2', '2行', Q.q3)]),
     ('C', 'ステンシル（細い線を消して太い所だけ残す）', '手本：Meredith Liberty', [
        ('C1', '大文字', lambda: M.stencil()),
        ('C2', '大文字・広く空ける', lambda: M.stencil('AKARI ITO', r=8, ls=120, sp=460)),
        ('C3', '小文字', lambda: M.stencil('akari ito', ls=30, sp=300))]),
     ('D', '一本線の筆記体', '手本：Claudette・MailChimp・classic・Senhar', [
        ('D1', '丸い一本線＋ o から戻る下線', lambda: M.script('sacramento', 'Akari Ito', th=38, taper=False)),
        ('D2', '細い一本線＋下線', lambda: M.script('petit-formal-script', 'Akari Ito', th=16, tk=16, taper=False))]),
     ('E', '銅版の筆記体（太い・細いの差が大きい）', '手本：Piccola Noce・Chevalier・Hudnotts', [
        ('E1', 'o から戻る、ふくらむ下線', lambda: M.script('pinyon-script', 'Akari Ito', th=14, tk=70)),
        ('E2', '大きな頭文字＋下線', lambda: M.script('herr-von-muellerhoff', 'Akari Ito', th=12, tk=60)),
        ('E3', '小文字、t の横棒を長く', lambda: M.script('pinyon-script', 'akari ito', th=14, mode='bar', left=1.6, right=1.4))]),
     ('F', '筆の太い筆記体＋尾', '手本：Roam・Neil’s・Criterion・Bravory', [
        ('F1', '太い筆', lambda: M.script('mr-dafoe', 'Akari Ito', th=50, tk=130)),
        ('F2', 'やや細い筆', lambda: M.script('playball', 'Akari Ito', th=30, tk=110))])]

import lettering_x as X
G += [
     ('J', '背の高い細身の大文字・字の中の線・影', '手本：Wonsowo・Genco', [
        ('J1', '細身', lambda: X.deco(sx=.62, ls=40, sp=420)),
        ('J2', '細身＋中の線', lambda: X.deco(sx=.62, ls=40, sp=420, inline=40)),
        ('J3', '太い字＋中の線', lambda: X.deco(X.F('abril-fatface'), inline=62, ls=30)),
        ('J4', '中の線＋影', lambda: X.deco(X.F('gloock'), inline=44, shade=46, ls=70, sp=380))]),
     ('K', '飾りの輪', '手本：Thud・Fly on the Wall・Bella Figura', [
        ('K1', '輪ひとつの下線', lambda: X.flourish('pinyon-script')),
        ('K2', '飾りの多い頭文字＋輪ふたつ', lambda: X.flourish('monsieur-la-doulaise', n_loop=2, rk=.5, th=8, tk=26)),
        ('K3', '輪ふたつ', lambda: X.flourish('great-vibes', n_loop=2))]),
     ('L', '一本線＋巻き・二重線', '手本：Royale Montaine', [
        ('L1', '両端が巻く下線', X.curls),
        ('L2', '二重線', lambda: X.curls(double=26))]),
     ('M', '太く丸い手書き', '手本：Bylines・Grail Club', [
        ('M1', '丸い', lambda: M.script('pacifico', 'Akari Ito', th=60, tk=120)),
        ('M2', '太い', lambda: M.script('oleo-script', 'Akari Ito', th=40, tk=110, w=700)),
        ('M3', 'やわらかい', lambda: M.script('lily-script-one', 'Akari Ito', th=50, tk=120)),
        ('M4', '右上がりに傾ける（Criterion・Roam）', lambda: M.script('mr-dafoe', 'Akari Ito', th=50, tk=130, rot=7))]),
     ('N', '2行の幅をぴったりそろえる', '手本：Miles Davis。上下で字の大きさを変え、線の太さがそろう太さの書体を選ぶ', [
        ('N1', '上が小さく太い', lambda: X.locked()),
        ('N2', '上が細い', lambda: X.locked(('bodoni-moda', 400), ('bodoni-moda', 900), ls1=-20, ls2=-40))]),
     ('O', '全部自分で描いた字（土台の書体なし）', '太い線・細い線の2つだけ。斜めの太い線はくさび形。K・R の足は基線で折り返して次の字へ。横棒は隣の字まで', [
        ('O1', '太い', X.drawn),
        ('O2', '細い', lambda: X.drawn(TK=70, TH=10))])]

G += [
     ('Q', '筆記体の名前＋小さな大文字', 'Akari を大きく筆記体で、ITO を小さく広く', [
        ('Q1', '銅版＋右下', lambda: X.lockup()),
        ('Q2', '太い筆＋中央', lambda: X.lockup(('mr-dafoe', 400), k=.26, side='center')),
        ('Q3', '一本線＋右下', lambda: X.lockup(('sacramento', 400), k=.26)),
        ('Q4', '流れる筆記体＋中央', lambda: X.lockup(('great-vibes', 400), side='center'))]),
     ('R', '頭文字の印（AI）＋名前', '丸の中に A と I。下に小さく名前', [
        ('R1', '大文字', lambda: X.monogram('caps')),
        ('R2', '小文字の斜体', lambda: X.monogram('lc'))]),
     ('S', '飾りの輪（大きく）', '手本：Thud・Fly on the Wall', [
        ('S1', '輪3つ＋巻き', lambda: X.flourish2('pinyon-script')),
        ('S2', '流れる筆記体', lambda: X.flourish2('great-vibes')),
        ('S3', '細い線', lambda: X.flourish2('herr-von-muellerhoff', th=8, tk=30))])]

PF = lambda w, st='normal': X.F('playfair-display', w, st)
G += [
     ('U', '活字の組み方いろいろ', '筆記体ではない、太い・細いの差が大きい書体', [
        ('U1', '大文字と小文字・太い', lambda: X.plain(PF(900), 'Akari Ito', -10)),
        ('U2', '小文字・太い', lambda: X.plain(X.F('gloock'), 'akari ito', -14)),
        ('U3', '斜体の大文字・広く', lambda: X.plain(PF(400, 'italic'), 'AKARI ITO', 160, 520)),
        ('U4', '細い大文字・とても広く・上下に線', lambda: X.plain(X.F('bodoni-moda', 400), 'AKARI ITO', 620, 1500, rules=14)),
        ('U5', '細い大文字と小文字', lambda: X.plain(X.F('italiana'), 'Akari Ito', 40)),
        ('U6', '斜体の大文字と小文字・太い', lambda: X.plain(PF(900, 'italic'), 'Akari Ito', 0))]),
     ('V', 'アール・デコ風', '1920〜30年代のポスターの字', [
        ('V1', '細い線・広く', lambda: X.plain(X.F('poiret-one'), 'AKARI ITO', 120, 420)),
        ('V2', '太い・細いが極端', lambda: X.plain(X.F('limelight'), 'AKARI ITO', 30)),
        ('V3', '何本もの線', lambda: X.plain(X.F('monoton'), 'AKARI ITO', 20)),
        ('V4', '碑文の大文字', lambda: X.plain(X.F('cinzel', 900), 'AKARI ITO', 60)),
        ('V5', 'やわらかい太い字', lambda: X.plain(X.F('kalnia', 700), 'Akari Ito', 0))]),
     ('W', 'ステンシル（ほかの字で）', '手本：Meredith Liberty', [
        ('W1', 'とても太い', lambda: M.stencil('AKARI ITO', font='abril-fatface', r=13, ls=50)),
        ('W2', '大文字と小文字', lambda: M.stencil('Akari Ito', font='gloock', r=11, ls=30, sp=300)),
        ('W3', 'インド風の太い字', lambda: M.stencil('AKARI ITO', font='rozha-one', r=9, ls=50, sp=300)),
        ('W4', 'やわらかい字', lambda: M.stencil('AKARI ITO', font='yeseva-one', r=11, ls=50, sp=320))]),
     ('X', '筆記体を2行に重ねる', '手本：Silent Green・Grail Club・Royale Montaine', [
        ('X1', '銅版', lambda: X.stack2()),
        ('X2', '太い筆', lambda: X.stack2(('mr-dafoe', 400), off=.7, lead=.9)),
        ('X3', '一本線', lambda: X.stack2(('sacramento', 400), off=1.2, lead=.8)),
        ('X4', '太く丸い', lambda: X.stack2(('pacifico', 400), off=.6, lead=.92)),
        ('X5', '流れる筆記体', lambda: X.stack2(('great-vibes', 400), off=1.0, lead=.85))]),
     ('Y', '影つき・二重線', '手本：Ultimate・Royale Montaine・Genco', [
        ('Y1', '太い筆＋影', lambda: X.shaded(X.F('mr-dafoe'), shade=44)),
        ('Y2', '太く丸い＋二重線', lambda: X.haloed(X.F('pacifico'))),
        ('Y3', '大文字＋影', lambda: X.shaded(X.F('gloock'), 'AKARI ITO', 60, 380, shade=46)),
        ('Y4', '太い斜体＋二重線', lambda: X.haloed(PF(900, 'italic'), 'Akari Ito', 0, None, 60, 34))]),
     ('Z', '右上がりに傾ける', '手本：Criterion・Piccola Noce・Curvature', [
        ('Z1', '銅版＋尾', lambda: M.script('pinyon-script', 'Akari Ito', th=14, tk=70, rot=8)),
        ('Z2', '大きな頭文字＋尾', lambda: M.script('herr-von-muellerhoff', 'Akari Ito', th=12, tk=60, rot=8)),
        ('Z3', '一本線', lambda: M.script('sacramento', 'Akari Ito', th=38, taper=False, rot=7)),
        ('Z4', '太く丸い', lambda: M.script('pacifico', 'Akari Ito', th=60, tk=120, rot=7))])]

def _r8():
    """第8案（字の切れこみ・分かれ目に猫の横顔がはまる）を、そのまま取りこむ"""
    import re
    out = []
    for c in re.findall(r'<section class="card">(.*?)</section>', open('logo-8.html').read(), flags=re.S):
        h = re.search(r'<b>(.*?)</b><h2>(.*?)</h2>', c); sv = re.search(r'<svg.*?</svg>', c, flags=re.S).group(0)
        out.append(('AA' + h.group(1)[1:], h.group(2), (lambda s: (lambda: s))(sv)))
    return out
# 猫の案（G・H・P・T・AA・R3）は依頼主の指示で一覧から外した（2026-11-29「ねこ系は消して！」）

import lettering_geo as GEO
G.insert(0, ('G', '【新】ロゴ全体でひとつの形（四角・同じ太さの線）', '手本：小红书「策界LOGO设计」の投稿5本。書体は使わず、字の作り方を6種類に分けて組んだ（直線と円／四角だけ／面で塗った形／小文字の丸と棒／丸い太線／切れ目のある太線）', [(i, d, fn) for i, d, fn in GEO.ALL]))

BM = lambda w: X.F('bodoni-moda', w)
MAG = [('H', '【新】雑誌の題字ふう：太い・細いの差が大きい字', 'ファッション誌の題字のつくり：背が高い・字の間を詰める・細い線と太い線の差。上下の細い線や日本語の名前を添えたもの', [
        ('H1', '大文字・詰める', lambda: X.mast(BM(700), 'AKARI ITO', -60)),
        ('H2', '大文字・背を高く・細い', lambda: X.mast(BM(400), 'AKARI ITO', -40, sy=1.5)),
        ('H3', '大文字・背を高く・太い', lambda: X.mast(BM(900), 'AKARI ITO', -90, sy=1.35)),
        ('H4', '小文字・詰める', lambda: X.mast(BM(700), 'akari ito', -50)),
        ('H5', '上下に細い線＋日本語', lambda: X.mast(X.F('gloock'), 'AKARI ITO', -10, rules=10, jp=True)),
        ('H6', '斜体の小文字', lambda: X.mast(X.FP('instrument-serif-italic-latin.woff2'), 'akari ito', -6)),
        ('H7', '2行・小文字', lambda: X.mast2(BM(900), 'akari', 'ito', -40, lead=.78)),
        ('H8', '細い大文字・広く＋日本語', lambda: X.mast(X.F('italiana'), 'AKARI ITO', 220, 620, jp=True))]),
     ('I', '【新】雑誌の題字ふう：太い小文字・黒い箱', '太いゴシックを詰めた題字、黒い箱に白抜きの題字', [
        ('I1', '太い小文字・詰める', lambda: X.mast(X.FL('poppins', 800), 'akari ito', -50)),
        ('I2', '黒い箱に白抜き', lambda: X.mast(X.FL('poppins', 800), 'akari ito', -50, box=.3)),
        ('I3', '細身の太い大文字', lambda: X.mast(X.FP('anton-latin.woff2'), 'AKARI ITO', 10)),
        ('I4', '細身の大文字・黒い箱', lambda: X.mast(X.FP('anton-latin.woff2'), 'AKARI ITO', 10, box=.26)),
        ('I5', '2行・左そろえ', lambda: X.mast2(X.FL('montserrat', 800), 'akari', 'ito', -60, lead=.8)),
        ('I6', '2行・黒い箱', lambda: X.mast2(X.FL('poppins', 800), 'akari', 'ito', -50, lead=.82, box=.22)),
        ('I7', '大文字・詰める＋日本語', lambda: X.mast(X.FL('montserrat', 800), 'AKARI ITO', -70, jp=True))]),
     ('P', '【新】かわいい丸い字', '丸い太い字。弾むように上下させたもの、丸い箱、語の間の丸', [
        ('P1', '丸い小文字', lambda: X.mast(X.FL('nunito', 900), 'akari ito', -30)),
        ('P2', '弾む小文字', lambda: X.mast(X.FL('fredoka', 700), 'akari ito', -20, bounce=X.BOUNCE)),
        ('P3', 'ふっくら・語の間に丸', lambda: X.mast(X.FL('baloo-2', 800), 'akari ito', -30, dot=True)),
        ('P4', '細めの丸い字・広く', lambda: X.mast(X.FL('quicksand', 700), 'akari ito', 60)),
        ('P5', 'まるい字', lambda: X.mast(X.FL('comfortaa', 700), 'akari ito', 10)),
        ('P6', '丸ゴシックの大文字＋日本語', lambda: X.mast(X.FL('m-plus-rounded-1c', 900), 'AKARI ITO', -20, jp=True)),
        ('P7', '丸い箱に白抜き', lambda: X.mast(X.FL('nunito', 900), 'akari ito', -30, box=.34, radius=.5)),
        ('P8', '2行・丸い箱', lambda: X.mast2(X.FL('fredoka', 700), 'akari', 'ito', -20, lead=.8, box=.24, radius=.18, align='center')),
        ('P9', '弾む大文字', lambda: X.mast(X.FL('zen-maru-gothic', 900), 'AKARI ITO', -10, bounce=X.BOUNCE)),
        ('P10', '2行・弾む', lambda: X.mast2(X.FL('baloo-2', 800), 'akari', 'ito', -30, lead=.74, align='center'))])]
for _g in reversed(MAG): G.insert(0, _g)

TODO = ['D〜F・K〜M は土台の筆記体の形がほぼそのまま（足したのは下線・尾・輪）。選ばれたら字そのものを描き直す',
        'O（全部自分で描いた字）はまだ粗い：足の太さの移り変わり、字の間、O の形']

PAGE = """<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>AKARI ITO ロゴ案</title>
<style>
:root{--bg:#f3eee3;--ink:#111;--mute:#5b5750;--line:#d8d0c2}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:14px/1.7 "Hiragino Kaku Gothic ProN","Hiragino Sans","Yu Gothic","Noto Sans JP",Meiryo,sans-serif}
main{max-width:1180px;margin:0 auto;padding:28px 14px 72px}h1{font-size:24px;line-height:1.3;margin:0 0 6px}.lead{color:var(--mute);margin:0 0 8px;max-width:48em}
h2{font-size:16px;margin:32px 0 2px;padding-top:12px;border-top:2px solid var(--ink)}h2 b{font-size:20px;margin-right:8px}.ref{font-size:12px;color:var(--mute);margin:0 0 10px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,270px),1fr));gap:10px}
.card{background:#fff;border:1px solid var(--line);padding:10px;margin:0}
.card svg{display:block;width:100%;height:96px}
.g-G .card svg{height:150px}
.g-H .card svg,.g-I .card svg,.g-P .card svg{height:120px}
.card figcaption{margin-top:6px;font-size:12px;color:var(--mute)}.card figcaption b{color:var(--ink);font-size:14px;margin-right:6px}
.todo{margin:8px 0 0;padding-left:1.3em;font-size:13px}.src{margin-top:28px;font-size:12px;color:var(--mute)}
</style></head><body><main>
<h1>AKARI ITO ロゴ案（第19案・方向ごと）</h1>
<p class="lead">GN の方向、NUM案。新しい H・I・P の組（雑誌の題字ふう・かわいい丸い字）をいちばん上に置きました。いらない番号を言ってもらえれば消します。気になる番号を教えてください（例：「A1 と C2」）。選んだ方向を作りこみます。<!--STAMP--></p>
BODY
<h2>まだ足りないところ</h2><ul class="todo">TODO</ul>
<p class="src">D・E・F は土台の筆記体に、このロゴ用に設計した下線・尾・横棒を足したもの。C は土台の字から細い線を消して作り直したもの。土台の書体（すべて SIL OFL）：Playfair Display・Gloock・Bodoni Moda・Abril Fatface・Italiana・Sacramento・Petit Formal Script・Pinyon Script・Herr Von Muellerhoff・Monsieur La Doulaise・Great Vibes・Mr Dafoe・Playball・Pacifico・Oleo Script・Lily Script One。前の案：<a href="logo-18.html">第18案</a>・<a href="logo-16.html">第16案</a>・<a href="logo-13.html">第13案</a>・<a href="logo-12.html">第12案</a>・<a href="logo-10.html">第10案</a>・<a href="logo-9.html">第9案</a>・<a href="logo-8.html">第8案</a>・<a href="logo-7.html">第7案</a>。</p>
</main></body></html>"""

if __name__ == '__main__':
    body = ''; n = 0
    for g, name, ref, items in G:
        body += f'<h2><b>{g}</b>{name}</h2><p class="ref">{ref}</p><div class="grid g-{g}">'
        for i, d, fn in items:
            try: fn()
            except Exception as e: print(i, 'ERR', repr(e)); continue
            body += f'<figure class="card">{fn()}<figcaption><b>{i}</b>{d}</figcaption></figure>'; n += 1
        body += '</div>'
    stamp = 'v19-' + time.strftime('%H%M%S')
    open('logo.html', 'w').write(PAGE.replace('STAMP', stamp).replace('NUM', str(n)).replace('GN', str(len(G))).replace('BODY', body).replace('TODO', ''.join(f'<li>{t}</li>' for t in TODO)))
    print(stamp, n)
