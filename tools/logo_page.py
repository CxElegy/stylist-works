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
G += [('G', '猫：語の終わりに座る。尾が最後の字の下へ流れる', '尾は本物の猫と同じくらいの長さ。基線のすぐ下を流れて、先が少し上がる（尾は自分で描いた線。体はパブリックドメインの影絵）', [
        ('G1', '銅版の筆記体', lambda: X.cat_word(X.F('pinyon-script'), 'Akari Ito', hk=.95)),
        ('G2', '太い筆', lambda: X.cat_word(X.F('mr-dafoe'), 'Akari Ito', hk=.95)),
        ('G3', '小文字の斜体', lambda: X.cat_word(LC.face(400), 'akari ito', ls=10, sp=300, hk=1.0)),
        ('G4', '太く丸い手書き', lambda: X.cat_word(X.F('pacifico'), 'Akari Ito', hk=.9)),
        ('G5', '振り向く猫', lambda: X.cat_word(X.F('great-vibes'), 'Akari Ito', hk=.8, name='look')),
        ('G6', '大文字', lambda: X.cat_word(X.F('gloock'), 'AKARI ITO', ls=10, sp=330, hk=1.1, dropk=.16))]),
     ('H', '猫：字のひとつが猫になる', '手本：Clinica Ramita（I が花）・Amora（o が花）。ITO の I を座る猫に', [
        ('H1', '細い大文字・広く', lambda: X.cat_letter(X.F('bodoni-moda', 500), 'AKARI ITO', 6, ls=260, sp=900)),
        ('H2', '太い大文字', lambda: X.cat_letter(X.F('gloock'), 'AKARI ITO', 6, ls=20, sp=330)),
        ('H3', '細い線の猫', lambda: X.cat_letter(X.F('italiana'), 'AKARI ITO', 6, ls=120, sp=500, line=14)),
        ('H4', '小文字の斜体', lambda: X.cat_letter(LC.face(600), 'akari ito', 6, ls=10, sp=280, hk=1.0))]),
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

G += [('P', '猫：左を向いて座り、尾が右へ流れる', '猫が語の頭に。または I が猫で、尾が T の下へ流れる', [
        ('P1', '銅版の筆記体', lambda: X.cat_word_l(X.F('pinyon-script'), 'Akari Ito', hk=.95)),
        ('P2', '小文字の斜体', lambda: X.cat_word_l(LC.face(400), 'akari ito', ls=10, sp=300)),
        ('P3', 'I が猫、尾が T の下へ（太い大文字）', lambda: X.cat_letter_tail(X.F('gloock'), 'AKARI ITO', 6, ls=20, sp=330)),
        ('P4', 'I が猫、尾が T の下へ（細い大文字）', lambda: X.cat_letter_tail(X.F('bodoni-moda', 500), 'AKARI ITO', 6, ls=220, sp=800)),
        ('P5', '太い大文字＋猫（右向き）', lambda: X.cat_word(X.F('abril-fatface'), 'AKARI ITO', ls=20, sp=300, hk=1.1, dropk=.16))]),
     ('Q', '筆記体の名前＋小さな大文字', 'Akari を大きく筆記体で、ITO を小さく広く', [
        ('Q1', '銅版＋右下', lambda: X.lockup()),
        ('Q2', '太い筆＋中央', lambda: X.lockup(('mr-dafoe', 400), k=.26, side='center')),
        ('Q3', '一本線＋右下', lambda: X.lockup(('sacramento', 400), k=.26)),
        ('Q4', '流れる筆記体＋中央', lambda: X.lockup(('great-vibes', 400), side='center'))]),
     ('R', '頭文字の印（AI）＋名前', '丸の中に A と I。下に小さく名前', [
        ('R1', '大文字', lambda: X.monogram('caps')),
        ('R2', '小文字の斜体', lambda: X.monogram('lc')),
        ('R3', 'I が猫', lambda: X.monogram('cat'))]),
     ('S', '飾りの輪（大きく）', '手本：Thud・Fly on the Wall', [
        ('S1', '輪3つ＋巻き', lambda: X.flourish2('pinyon-script')),
        ('S2', '流れる筆記体', lambda: X.flourish2('great-vibes')),
        ('S3', '細い線', lambda: X.flourish2('herr-von-muellerhoff', th=8, tk=30))])]

PF = lambda w, st='normal': X.F('playfair-display', w, st)
G += [('T', '猫：ほかの組み方', '紋章（名前が弧になり、猫が真ん中）／2行の筆記体の終わりに猫／小さな ITO の I が猫', [
        ('T1', '紋章', lambda: X.badge()),
        ('T2', '紋章・輪つき', lambda: X.badge(ring=10)),
        ('T3', '紋章・振り向く猫', lambda: X.badge(name='look', ring=10)),
        ('T4', '2行の筆記体＋猫', lambda: X.stack_cat()),
        ('T5', '2行の太い筆＋猫', lambda: X.stack_cat(('mr-dafoe', 400), off=.7, lead=.9)),
        ('T6', '筆記体＋小さな ITO の I が猫', lambda: X.lockup_cat()),
        ('T7', '流れる筆記体＋小さな ITO の I が猫', lambda: X.lockup_cat(('great-vibes', 400)))]),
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
G += [('AA', '猫：字の切れこみに猫の横顔がはまる', '第8案から。t の切れこみ・K の分かれ目に猫の頭（手本：Dribbble の猫ロゴ）', _r8())]

TODO = ['G・H の猫は影絵をそのまま使っている。方向が決まったら、その字の線に合わせて猫を描き直す',
        'D〜G・K〜M は土台の筆記体の形がほぼそのまま（足したのは下線・尾・輪）。選ばれたら字そのものを描き直す',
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
.card figcaption{margin-top:6px;font-size:12px;color:var(--mute)}.card figcaption b{color:var(--ink);font-size:14px;margin-right:6px}
.todo{margin:8px 0 0;padding-left:1.3em;font-size:13px}.src{margin-top:28px;font-size:12px;color:var(--mute)}
</style></head><body><main>
<h1>AKARI ITO ロゴ案（第16案・方向ごと）</h1>
<p class="lead">26の方向、NUM案。いらない番号を言ってもらえれば消します。気になる番号を教えてください（例：「A1 と C2」）。選んだ方向を作りこみます。<!--STAMP--></p>
BODY
<h2>まだ足りないところ</h2><ul class="todo">TODO</ul>
<p class="src">D・E・F は土台の筆記体に、このロゴ用に設計した下線・尾・横棒を足したもの。C は土台の字から細い線を消して作り直したもの。土台の書体（すべて SIL OFL）：Playfair Display・Gloock・Bodoni Moda・Abril Fatface・Italiana・Sacramento・Petit Formal Script・Pinyon Script・Herr Von Muellerhoff・Monsieur La Doulaise・Great Vibes・Mr Dafoe・Playball・Pacifico・Oleo Script・Lily Script One。猫の体：パブリックドメインの影絵。前の案：<a href="logo-13.html">第13案</a>・<a href="logo-12.html">第12案</a>・<a href="logo-10.html">第10案</a>・<a href="logo-9.html">第9案</a>・<a href="logo-8.html">第8案</a>・<a href="logo-7.html">第7案</a>。</p>
</main></body></html>"""

if __name__ == '__main__':
    body = ''; n = 0
    for g, name, ref, items in G:
        body += f'<h2><b>{g}</b>{name}</h2><p class="ref">{ref}</p><div class="grid">'
        for i, d, fn in items:
            try: fn()
            except Exception as e: print(i, 'ERR', repr(e)); continue
            body += f'<figure class="card">{fn()}<figcaption><b>{i}</b>{d}</figcaption></figure>'; n += 1
        body += '</div>'
    stamp = 'v16-' + time.strftime('%H%M%S')
    open('logo.html', 'w').write(PAGE.replace('STAMP', stamp).replace('NUM', str(n)).replace('BODY', body).replace('TODO', ''.join(f'<li>{t}</li>' for t in TODO)))
    print(stamp, n)
