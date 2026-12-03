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

# ---- 採点（第20案）。Claude の点：ファッションとしての格。①設計したと分かる ②スタイリストに合う品 ③ひとつの形にまとまる ④小さくても読める
SC = dict(H1=7.5,H2=8,H3=7,H4=7,H5=7.5,H6=6.5,H7=7.5,H8=7, I1=6.5,I2=7,I3=6.5,I4=7.5,I5=7,I6=7.5,I7=6,
  P1=5.5,P2=5,P3=5.5,P4=6,P5=5.5,P6=5,P7=6,P8=6,P9=4.5,P10=5,
  G1=7.5,G2=7,G3=7,G4=6.5,G5=8,G6=6,G7=7,G8=6.5,G9=6,G10=6.5,G11=6.5,G12=5.5,G13=6,G14=5,G15=7.5,G16=6.5,G17=7,G18=6.5,G19=7.5,G20=6.5,G21=6,
  A1=7,A3=5.5, B1=7,B2=6.5, C1=8,C3=6.5, D1=5,D2=5.5, E1=6,E2=5.5,E3=5.5, F1=5, J1=6.5,J2=6,J3=5.5,J4=5, K2=4.5, L1=4.5,L2=4, M1=5,M2=5,M3=4.5,
  N1=9,N2=8, O1=5.5,O2=6, Q1=7,Q2=5.5,Q3=5.5,Q4=6.5, R1=7,R2=6.5, S1=4.5,S2=4.5,S3=5, U1=6,U2=6,U3=6.5,U4=7.5,U5=6.5,U6=5.5,
  V1=6.5,V2=6.5,V3=4.5,V4=6,V5=5.5, W1=7,W3=6.5, X1=6.5,X2=5,X3=5,X4=4.5,X5=6, Y1=4.5,Y2=4.5,Y3=5,Y4=4.5, Z2=5)
# 似たものを消した（残したほう）：A2(A1) C2(C1) W2・W4(W1・W3) F2(M の組) K1・K3(S の組) Z1(E1) Z3(D1) Z4(M1) M4(F1)
DROP = set('A2 C2 W2 W4 F2 K1 K3 Z1 Z3 Z4 M4'.split())

import lettering_glass as GL
PP = lambda: X.FL('poppins', 800)
GLASS = [('T1', 'N1（2行）・透明', lambda: GL.glass(X.locked(), .024)),
         ('T2', 'N1・半透明の青', lambda: GL.glass(X.locked(), .024, 'b')),
         ('T3', 'N1・ふちに虹色', lambda: GL.glass(X.locked(), .024, 'p')),
         ('T4', 'N2（上が細い）', lambda: GL.glass(X.locked(('bodoni-moda', 400), ('bodoni-moda', 900), ls1=-20, ls2=-40), .024)),
         ('T5', 'H1 題字・大文字', lambda: GL.glass(X.mast(BM(700), 'AKARI ITO', -60), .07)),
         ('T6', 'H3 題字・背が高い', lambda: GL.glass(X.mast(BM(900), 'AKARI ITO', -90, sy=1.35), .07)),
         ('T7', 'H4 題字・小文字', lambda: GL.glass(X.mast(BM(700), 'akari ito', -50), .07)),
         ('T8', 'H7 2行・小文字', lambda: GL.glass(X.mast2(BM(900), 'akari', 'ito', -40, lead=.78), .04)),
         ('T9', 'I1 太い小文字', lambda: GL.glass(X.mast(PP(), 'akari ito', -50), .085)),
         ('T10', 'I3 細身の太い大文字', lambda: GL.glass(X.mast(X.FP('anton-latin.woff2'), 'AKARI ITO', 10), .07)),
         ('T11', 'I5 2行・太い小文字', lambda: GL.glass(X.mast2(X.FL('montserrat', 800), 'akari', 'ito', -60, lead=.8), .045)),
         ('T12', 'P1 丸い小文字', lambda: GL.glass(X.mast(X.FL('nunito', 900), 'akari ito', -30), .085)),
         ('T13', 'P3 ふっくら', lambda: GL.glass(X.mast(X.FL('baloo-2', 800), 'akari ito', -30, dot=True), .085)),
         ('T14', 'U1 太い大文字と小文字', lambda: GL.glass(X.plain(PF(900), 'Akari Ito', -10), .075)),
         ('T15', 'G3 面で塗った形', lambda: GL.glass(GEO.grid3('sh', gap=40), .028)),
         ('T16', 'G7 2行・面で塗った形', lambda: GL.glass(GEO.two_rows('sh', gap=22, lead=40), .04)),
         ('T17', 'G11 1行・面で塗った形', lambda: GL.glass(GEO.one_line('sh', gap=26), .09)),
         ('T18', 'W1 ステンシル・とても太い', lambda: GL.glass(M.stencil('AKARI ITO', font='abril-fatface', r=13, ls=50), .07))]
SC.update({f'T{k}': v for k, v in zip(range(1, 19), [8, 7, 6.5, 7.5, 7, 7, 6.5, 7, 6.5, 6.5, 6.5, 6, 5.5, 6, 6.5, 6.5, 6, 6.5])})

FXN = {'transparent': ('Transparent｜透明', '面はほぼ透明、ふちの内側に線で区切った帯、角が光る'), 'translucent': ('Translucent｜半透明', 'うすい色の面が重なって、後ろがやわらかく透ける'),
       'frosted': ('Frosted｜すりガラス', 'ぼかした背景の上の、やわらかい白い字'), 'acrylic': ('Acrylic｜アクリル', '透明な厚みのある板。ふちが光り、横に厚みが見える'),
       'resin': ('Resin｜樹脂', '丸くつやのある字の中に、琥珀色と水色が溶けている'), 'refraction': ('Refraction｜屈折', '黒い字の上に透明な玉。中の字と方眼が曲がって見える'), 'prismatic': ('Prismatic｜プリズム', '字が虹色に分かれた光で塗られている')}
FXD = {'transparent': 'ふちの帯と白い線は出せた。手本は角に強い星形の光があり、面の中に後ろの円がはっきり透ける。こちらは面が白っぽく、光が弱い。',
       'translucent': '色の重なりは近い。手本は字が太い細身のゴシックで、色の面どうしの境がはっきりしている。こちらは境がぼんやり。',
       'frosted': 'いちばん近い。手本は字そのものもふちが少しにじむ。板の表面のざらつきはこちらが弱い。',
       'acrylic': '差が大きい。手本は本物の 3D で、ふちの丸みと中の屈折がある。こちらは線をずらして厚みに見せているだけ。',
       'resin': '差が大きい。手本は字の中で色が液体のように流れ、泡や強いつやがある。こちらはなめらかな色の移り変わりだけ。',
       'refraction': '玉の中で曲がる考え方は同じ。手本は球のふちに向かって強く曲がり、玉に映りこみがある。こちらは曲がり方が不規則で、玉の立体感が弱い。',
       'prismatic': '虹色で塗る点は同じ。手本は色の境が斜めの鋭い帯で、暗い紺がしっかり入る。こちらはなめらかな帯で、後ろの光の筋も単純。'}
FXL = [('N1', lambda: X.locked(), .024), ('I1', lambda: X.mast(PP(), 'akari ito', -50), .08), ('H3', lambda: X.mast(BM(900), 'AKARI ITO', -90, sy=1.35), .07), ('G7', lambda: GEO.two_rows('sh', gap=22, lead=40), .04)]
FXS = dict(transparent=[7.5, 6, 6.5, 6.5], translucent=[6.5, 6.5, 6, 6], frosted=[7.5, 7.5, 7, 7], acrylic=[6, 5.5, 5.5, 5.5], resin=[5.5, 6, 5.5, 5], refraction=[6, 6.5, 5.5, 5.5], prismatic=[5.5, 6, 5.5, 5.5])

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
.sc{display:grid;grid-template-columns:1fr auto;align-items:center;gap:6px 10px;margin-top:8px;padding-top:8px;border-top:1px solid var(--line);font-size:12px;color:var(--mute)}
.sc b{color:var(--ink);font-size:14px}.sc .cl{white-space:nowrap}.sc .df{text-align:right;white-space:nowrap}
.sc .bt{grid-column:1/-1;display:grid;grid-template-columns:repeat(3,1fr);gap:6px}
.sc .bt button{font:inherit;font-size:14px;min-height:44px;border:1px solid var(--ink);background:#fff;color:var(--ink);cursor:pointer;border-radius:0}
.sc .bt button[aria-pressed="true"]{background:var(--ink);color:#fff}
.card.rated .sc .df.same{color:#0a7a3b}.card.rated .sc .df.diff{color:#b3261e}
#bar{position:sticky;top:0;z-index:5;display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center;margin:0 -14px;padding:10px 14px;background:rgba(243,238,227,.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--line);font-size:13px}
#bar select,#bar button{font:inherit;min-height:40px;padding:0 12px;border:1px solid var(--ink);background:#fff;color:var(--ink);border-radius:0}
#bar button.pri{background:var(--ink);color:#fff}#bar .cnt{margin-right:auto}
#flat{display:none}body.flat #flat{display:grid}body.flat .bygroup{display:none}
.card.gl svg{height:170px}
.fxs .orig{margin:0 0 8px;background:#fff;border:1px solid var(--line);padding:10px;max-width:560px}.fxs .orig img{display:block;width:100%;height:auto}.fxs .orig figcaption{margin-top:6px;font-size:12px;color:var(--mute)}.fxs .orig figcaption b{color:var(--ink);margin-right:8px}
.fxs .gap{font-size:13px;margin:0 0 10px;max-width:52em}.fxs .gap b{margin-right:8px}
#tabs{display:flex;gap:0;margin:14px 0 4px;border-bottom:2px solid var(--ink)}
#tabs button{font:inherit;font-size:14px;min-height:44px;padding:0 16px;border:1px solid var(--ink);border-bottom:0;background:#fff;color:var(--ink);cursor:pointer;margin-right:6px}
#tabs button[aria-selected="true"]{background:var(--ink);color:#fff}
#glasswrap{display:none}body.glass #glasswrap{display:block}body.glass .bygroup,body.glass #flat{display:none!important}body.glass #bar label{display:none}
.rub{font-size:13px;color:var(--mute);max-width:52em;margin:0 0 10px}
.todo{margin:8px 0 0;padding-left:1.3em;font-size:13px}.src{margin-top:28px;font-size:12px;color:var(--mute)}
</style></head><body><main>
<h1>AKARI ITO ロゴ案（第23案・質感7種類（手本と見比べ））</h1>
<p class="lead">GN の方向、NUM案。新しい H・I・P の組（雑誌の題字ふう・かわいい丸い字）をいちばん上に置きました。いらない番号を言ってもらえれば消します。気になる番号を教えてください（例：「A1 と C2」）。選んだ方向を作りこみます。<!--STAMP--></p>
<p class="rub">点のつけかた（Claude）：10点満点。「ファッションとしての格」を、①ひと目で設計したと分かる ②スタイリストに合う品がある ③全体がひとつの形にまとまっている ④小さくしても読める、の4つで見ています。各ロゴの下の3つのボタン（いい／ふつう／なし）で選んでください（この端末に保存されます。もう一度押すと取り消し）。Claude の点は 7 以上を「いい」、5.5〜6.5 を「ふつう」、5 以下を「なし」として、あなたの選び方と比べます。終わったら「結果をコピー」で会話に貼ってください。</p>
<div id="bar"><span class="cnt" id="cnt"></span>
<label>並べ方 <select id="sort"><option value="g">方向ごと</option><option value="c">Claude の点が高い順</option><option value="m">あなたが「いい」にした順</option><option value="d">Claude と食い違ったもの</option><option value="u">まだ選んでいないもの</option></select></label>
<button type="button" class="pri" id="copy">結果をコピー</button><button type="button" id="reset">選んだものを消す</button></div>
<p class="rub"><b>新：</b><a href="logo-studio.html">透明ガラスを「スタジオで撮る」方式で作り直した版（光を計算。手本と並べて）を開く →</a></p>
<p class="rub"><b>新：</b><a href="logo-materials.html">質感を手本の細部まで再現（透明・アクリル・プリズム・樹脂。手本／再現／点検表）を開く →</a></p>
<p class="rub"><b>新：</b><a href="logo-frost.html">N1 をすりガラスに（作り直し。後ろがその場でぼける）を開く →</a></p>
<p class="rub"><b>新：</b><a href="logo-breakout.html">写真を字の中に入れて、人が字の外へはみ出すロゴ（手本と並べて）を開く →</a></p>
<p class="rub"><b>新：</b><a href="logo-glass.html">N1 に手本の A の透明ガラス（正面から・手本と並べて見比べ）を開く →</a></p>
<p class="rub"><b>新：</b><a href="logo-3d.html">three.js で本当に立体にしたガラスのロゴ（動く・透ける）を開く →</a></p>
<div id="tabs" role="tablist"><button type="button" role="tab" id="tab-n" aria-selected="true">ロゴ案</button><button type="button" role="tab" id="tab-g" aria-selected="false">質感7種類（太い字）</button></div>
<div id="glasswrap">
<p class="rub">手本の7種類の質感を、太い字のロゴ4つ（N1・I1・H3・G7）につけました。各質感のいちばん上が手本（参考）、その下が、その質感を再現したロゴです。「手本とのちがい」に、並べて見比べて足りない所を書いています。</p>
GLASSBODY
</div>
<div class="bygroup">
BODY
</div>
<div class="grid" id="flat"></div>
<h2>まだ足りないところ</h2><ul class="todo">TODO</ul>
<p class="src">D・E・F は土台の筆記体に、このロゴ用に設計した下線・尾・横棒を足したもの。C は土台の字から細い線を消して作り直したもの。土台の書体（すべて SIL OFL）：Playfair Display・Gloock・Bodoni Moda・Abril Fatface・Italiana・Sacramento・Petit Formal Script・Pinyon Script・Herr Von Muellerhoff・Monsieur La Doulaise・Great Vibes・Mr Dafoe・Playball・Pacifico・Oleo Script・Lily Script One。前の案：<a href="logo-19.html">第19案</a>・<a href="logo-18.html">第18案</a>・<a href="logo-16.html">第16案</a>・<a href="logo-13.html">第13案</a>・<a href="logo-12.html">第12案</a>・<a href="logo-10.html">第10案</a>・<a href="logo-9.html">第9案</a>・<a href="logo-8.html">第8案</a>・<a href="logo-7.html">第7案</a>。</p>
</main>
<script>
(function () {
  var KEY = "akari-logo-pick-v2", st = {}, cards = [].slice.call(document.querySelectorAll("figure.card[data-id]")), NAME = { 3: "いい", 2: "ふつう", 1: "なし" };
  try { st = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { st = {}; }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} }
  function mine(c) { var v = parseFloat(c.dataset.c); return v >= 7 ? 3 : v >= 5.5 ? 2 : 1; }   /* Claude の点を3段に */
  var home = cards.map(function (c) { return [c, c.parentNode]; });
  function paint(c) {
    var v = st[c.dataset.id], df = c.querySelector(".df");
    [].forEach.call(c.querySelectorAll(".bt button"), function (b) { b.setAttribute("aria-pressed", String(v === +b.dataset.v)); });
    if (v == null) { df.textContent = ""; df.className = "df"; c.classList.remove("rated"); return; }
    c.classList.add("rated");
    var m = mine(c); df.textContent = m === v ? "Claude と同じ" : "Claude は「" + NAME[m] + "」"; df.className = "df " + (m === v ? "same" : "diff");
  }
  function count() { var n = cards.filter(function (c) { return st[c.dataset.id] != null; }).length; document.getElementById("cnt").textContent = "選んだ数：" + n + " / " + cards.length; }
  cards.forEach(function (c) {
    paint(c);
    c.querySelector(".bt").addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return; var v = +b.dataset.v, id = c.dataset.id;
      if (st[id] === v) delete st[id]; else st[id] = v;
      save(); paint(c); count();
    });
  });
  count();
  var tn = document.getElementById("tab-n"), tg = document.getElementById("tab-g");
  function tab(g) { document.body.classList.toggle("glass", g); tn.setAttribute("aria-selected", String(!g)); tg.setAttribute("aria-selected", String(g)); try { history.replaceState(null, "", g ? "#glass" : location.pathname + location.search); } catch (e) {} }
  tn.addEventListener("click", function () { tab(false); }); tg.addEventListener("click", function () { tab(true); });
  if (location.hash === "#glass") tab(true);
  var sel = document.getElementById("sort"), flat = document.getElementById("flat");
  function sort() {
    var m = sel.value;
    home.forEach(function (h) { h[1].appendChild(h[0]); });
    if (m === "g") { document.body.classList.remove("flat"); return; }
    var cs = function (c) { return parseFloat(c.dataset.c); }, ms = function (c) { return st[c.dataset.id]; }, list = cards.filter(function (c) { return !c.classList.contains("gl"); });
    if (m === "c") list.sort(function (a, b) { return cs(b) - cs(a); });
    if (m === "m") list = list.filter(function (c) { return ms(c) != null; }).sort(function (a, b) { return ms(b) - ms(a) || cs(b) - cs(a); });
    if (m === "d") list = list.filter(function (c) { return ms(c) != null && ms(c) !== mine(c); }).sort(function (a, b) { return Math.abs(ms(b) - mine(b)) - Math.abs(ms(a) - mine(a)); });
    if (m === "u") list = list.filter(function (c) { return ms(c) == null; });
    list.forEach(function (c) { flat.appendChild(c); }); document.body.classList.add("flat");
  }
  sel.addEventListener("change", sort);
  document.getElementById("copy").addEventListener("click", function () {
    var b = this, n = 0, t = [3, 2, 1].map(function (v) {
      var ids = cards.filter(function (c) { return st[c.dataset.id] === v; }).map(function (c) { return c.dataset.id + "(" + c.dataset.c + ")"; }); n += ids.length;
      return NAME[v] + "（" + ids.length + "）: " + ids.join(" ");
    }).join("\\n");
    t = "ロゴの評価（" + n + " / " + cards.length + "。かっこの中は Claude の点）\\n" + t;
    function ok() { b.textContent = "コピーしました"; setTimeout(function () { b.textContent = "結果をコピー"; }, 1600); }
    function fb() { var ta = document.createElement("textarea"); ta.value = t; document.body.appendChild(ta); ta.select(); try { document.execCommand("copy"); ok(); } catch (e) {} ta.remove(); }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(ok, fb); else fb();
  });
  document.getElementById("reset").addEventListener("click", function () { if (!confirm("選んだものをすべて消します。よろしいですか？")) return; st = {}; save(); cards.forEach(paint); count(); sort(); });
})();
</script>
</body></html>"""

if __name__ == '__main__':
    body = ''; n = 0
    for g, name, ref, items in G:
        body += f'<h2><b>{g}</b>{name}</h2><p class="ref">{ref}</p><div class="grid g-{g}">'
        for i, d, fn in items:
            try: fn()
            except Exception as e: print(i, 'ERR', repr(e)); continue
            if i in DROP: continue
            c = SC.get(i, 5)
            body += (f'<figure class="card" data-id="{i}" data-c="{c}">{fn()}<figcaption><b>{i}</b>{d}</figcaption>'
                     f'<div class="sc"><span class="cl" title="Claude の点">Claude <b>{c:g}</b></span>'
                     f'<span class="df"></span>'
                     f'<span class="bt" role="group" aria-label="{i} の評価"><button type="button" data-v="3" aria-pressed="false">いい</button><button type="button" data-v="2" aria-pressed="false">ふつう</button><button type="button" data-v="1" aria-pressed="false">なし</button></span></div></figure>'); n += 1
        body += '</div>'
    gbody = ''
    for kind in GL.KINDS:
        nm, how = FXN[kind]
        gbody += (f'<section class="fxs"><h2>{nm}</h2><p class="ref">{how}</p>'
                  f'<figure class="orig"><img src="images/ref/glass/{kind}.jpg" alt="手本：{nm}" loading="lazy"><figcaption><b>手本</b>小红书「设计师词典 25｜透明与半透明质感」より</figcaption></figure>'
                  f'<p class="gap"><b>手本とのちがい</b>{FXD[kind]}</p><div class="grid">')
        for j, (lid, fn, bev) in enumerate(FXL):
            i = f'{kind[:3].upper()}-{lid}'; c = FXS[kind][j]
            try: sv = GL.fx(fn(), kind, bev)
            except Exception as e: print(i, 'ERR', repr(e)); continue
            gbody += (f'<figure class="card gl" data-id="{i}" data-c="{c}">{sv}<figcaption><b>{i}</b>{lid} にこの質感</figcaption>'
                      f'<div class="sc"><span class="cl" title="Claude の点">Claude <b>{c:g}</b></span><span class="df"></span>'
                      f'<span class="bt" role="group" aria-label="{i} の評価"><button type="button" data-v="3" aria-pressed="false">いい</button><button type="button" data-v="2" aria-pressed="false">ふつう</button><button type="button" data-v="1" aria-pressed="false">なし</button></span></div></figure>'); n += 1
        gbody += '</div></section>'
    stamp = 'v23-' + time.strftime('%H%M%S')
    open('logo.html', 'w').write(PAGE.replace('STAMP', stamp).replace('NUM', str(n)).replace('GN', str(len(G))).replace('GLASSBODY', gbody).replace('BODY', body).replace('TODO', ''.join(f'<li>{t}</li>' for t in TODO)))
    print(stamp, n)
