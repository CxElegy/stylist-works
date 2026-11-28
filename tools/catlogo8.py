# 「AKARI ITO」猫入り文字ロゴ 第8案（logo.html）：書体 × 入れる場所の組み合わせ 10 点。
# やり方は第7案と同じ（字の切れ込みへ、背景の側から猫の横顔が食い込む）。書体を、参考で使われていた丸い太字・小文字にも広げた。
# 猫の輪郭は描かない：パブリックドメインの座った猫の影絵（assets/logo/cats-pd.json の sit）。
import json, re, sys
sys.path.insert(0, 'tools')
from catlogo import Face
from catlogo5 import contours
from catlogo6 import render, layout
from catlogo7 import catcut, CATS, in_K
FL = 'assets/fonts/logo/'; FJ = 'assets/fonts/jp/'; FA = 'assets/fonts/'

def scan(f, ch, y):
    """高さ y の水平線が字の輪郭と交わる x を返す（曲線は細かい折れ線にして数える）"""
    from fontTools.pens.basePen import BasePen
    class Flat(BasePen):
        def __init__(s, gs): super().__init__(gs); s.segs = []; s.cur = None; s.start = None
        def _moveTo(s, p): s.cur = s.start = p
        def _lineTo(s, p): s.segs.append((s.cur, p)); s.cur = p
        def _curveToOne(s, a, b, c):
            p0 = s.cur
            for k in range(1, 17):
                t = k / 16; u = 1 - t
                q = (u**3 * p0[0] + 3 * u * u * t * a[0] + 3 * u * t * t * b[0] + t**3 * c[0], u**3 * p0[1] + 3 * u * u * t * a[1] + 3 * u * t * t * b[1] + t**3 * c[1])
                s.segs.append((s.cur, q)); s.cur = q
        def _closePath(s):
            if s.cur != s.start: s.segs.append((s.cur, s.start))
    fl = Flat(f.gs); f.gs[f.cm[ord(ch)]].draw(fl); xs = []
    for (x0, y0), (x1, y1) in fl.segs:
        if (y0 - y) * (y1 - y) < 0: xs.append(x0 + (x1 - x0) * (y - y0) / (y1 - y0))
    return sorted(xs)

def notch(f, i, side='r', hk=1.6, bx=.22, by=.14, name='sit'):
    """T・t の横棒の下の切れ込みに猫の横顔。hk=猫の高さ、bx=鼻先が縦棒に食い込む量、by=耳が横棒に食い込む量（その字の高さに対する割合）"""
    def cuts(pos, cap):
        x, g, ch = pos[i]; pts = [p for c in contours(f, ch) for p in c['pts']]; b = g['b']; W = b[2] - b[0]; Hg = b[3] - b[1]
        mx = (b[0] + b[2]) / 2
        arm = [p for p in pts if (p[0] > mx + .18 * W if side == 'r' else p[0] < mx - .18 * W) and p[1] > b[1] + .45 * Hg]
        bar = min(p[1] for p in arm)
        band = scan(f, ch, b[1] + (bar - b[1]) * .7)            # 横棒より下、縦棒の左右の端
        c = CATS[name]; h = Hg * hk; w = c['w'] * h / c['h']; yb = bar + Hg * by - h
        return [catcut(name, x + max(band) - Hg * bx, yb, h, flip=True) if side == 'r' else catcut(name, x + min(band) + Hg * bx - w, yb, h)]
    return cuts

def fork(f, i, hk=.9, bx=.05, nose=.2, name='sit'):
    """K・k の腕と足が分かれる所（右の輪郭がいちばん深く入り込んだ点）に、猫の鼻先を合わせる（左向き）。
    hk=猫の高さ、bx=鼻先が分かれ目より左へ入る量（その字の高さに対する割合）、nose=猫の上端から鼻先までの割合"""
    def cuts(pos, cap):
        x, g, ch = pos[i]; b = g['b']; Hg = b[3] - b[1]; best = None
        for k in range(25, 76, 2):
            y = b[1] + Hg * k / 100; xs = scan(f, ch, y)
            if xs and (best is None or max(xs) < best[0]): best = (max(xs), y)
        jx, jy = best; h = Hg * hk
        return [catcut(name, x + jx - Hg * bx, jy + h * nose - h, h, flip=True)]
    return cuts

def zoom(f, text, uid, ls, sp, fn, i):
    pos, w = layout(f, text, ls, sp); cap = f.g('I')['b'][3]; x = pos[i][0]; b = pos[i][1]['b']; cx = x + (b[0] + b[2]) / 2
    return re.sub(r'viewBox="[^"]+"', f'viewBox="{cx - cap * 1.05:.0f} {-cap * 1.12:.0f} {cap * 2.1:.0f} {cap * 1.3:.0f}"', render(f, text, uid, ls, sp, fn), count=1)

def build():
    mont = Face(FL + 'montserrat-latin-800-normal.woff2'); nun = Face(FL + 'nunito-latin-900-normal.woff2'); fred = Face(FL + 'fredoka-latin-700-normal.woff2')
    baloo = Face(FL + 'baloo-2-latin-800-normal.woff2'); pop = Face(FL + 'poppins-latin-800-normal.woff2'); quick = Face(FL + 'quicksand-latin-700-normal.woff2')
    mplus = Face(FL + 'm-plus-rounded-1c-latin-900-normal.woff2'); zen = Face(FL + 'zen-maru-gothic-latin-900-normal.woff2'); dela = Face(FJ + 'dela-gothic-one-latin-400-normal.woff2')
    arch = Face(FA + 'archivo-var-latin.woff2', {'wght': 900, 'wdth': 100})
    lo = 'akari ito'; up = 'AKARI ITO'; mix = 'Akari Ito'
    comf = Face(FL + 'comfortaa-latin-700-normal.woff2')
    return [
      ('H1', '幾何学の太字・小文字', 't の切れ込みに猫', mont, lo, 10, 300, notch(mont, 7, 'r', 1.0, .13, .1), 7),
      ('H2', '丸い太字・小文字', 't の切れ込みに猫', nun, lo, 16, 300, notch(nun, 7, 'r', 1.0, .13, .1), 7),
      ('H3', 'ころんとした太字・小文字', 't の切れ込みに猫', fred, lo, 14, 290, notch(fred, 7, 'r', 1.0, .13, .1), 7),
      ('H4', 'ふっくらした太字・小文字', 't の切れ込みに猫', baloo, lo, 10, 280, notch(baloo, 7, 'r', 1.0, .13, .1), 7),
      ('H5', 'まるい細めの字・小文字', 't の切れ込みに猫', quick, lo, 20, 300, notch(quick, 7, 'r', 1.0, .1, .08), 7),
      ('H6', '太い幾何学・頭だけ大文字', 't の切れ込みに猫', pop, mix, 10, 300, notch(pop, 7, 'r', 1.0, .13, .1), 7),
      ('H7', '丸ゴシック・大文字', 'T の切れ込みに猫（右）', mplus, up, 30, 320, notch(mplus, 7, 'r', 1.6, .22, .14), 7),
      ('H8', '丸ゴシック・大文字', 'T の切れ込みに猫（左）。I と T の間に座る', zen, up, 40, 320, notch(zen, 7, 'l', 1.6, .22, .14), 7),
      ('H9', '極太ゴシック・大文字', 'T の切れ込みに猫（左）', dela, up, 30, 340, notch(dela, 7, 'l', 1.6, .2, .14), 7),
      ('H10', '丸ゴシック・大文字', 'K の腕と足の間に猫', mplus, up, 30, 320, in_K(mplus, 1.3, -.42, -.18), 1),
    ]

PAGE = '''<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>AKARI ITO ロゴ案</title>
<style>
:root{{--bg:#f3eee3;--ink:#111;--mute:#5b5750;--line:#d8d0c2}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.7 "Hiragino Kaku Gothic ProN","Hiragino Sans","Yu Gothic","Noto Sans JP",Meiryo,sans-serif}}
main{{max-width:1080px;margin:0 auto;padding:32px 16px 80px}}h1{{font-size:26px;line-height:1.3;margin:0 0 8px}}.lead{{color:var(--mute);margin:0 0 24px;max-width:46em}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,440px),1fr));gap:16px}}
.card{{background:#fff;border:1px solid var(--line);padding:16px;display:grid;gap:12px;align-content:start}}
.card header{{display:grid;grid-template-columns:auto 1fr;column-gap:12px;align-items:baseline}}.card b{{font-size:20px}}.card h2{{font-size:16px;margin:0}}.card p{{grid-column:1/-1;margin:4px 0 0;font-size:13px;color:var(--mute)}}
.big{{padding:8px 4px}}.big svg{{display:block;width:100%;height:auto}}
.zoom{{border:1px solid var(--line);padding:8px}}.zoom svg{{display:block;width:100%;height:auto}}
.row{{display:grid;grid-template-columns:1fr 1fr;gap:8px}}
.small,.dark{{display:flex;align-items:center;justify-content:center;padding:12px;min-height:64px;border:1px solid var(--line)}}
.small svg,.dark svg{{display:block;height:30px;width:auto;max-width:100%}}.dark{{background:#111;color:#f3eee3;border-color:#111}}
.src{{margin-top:32px;font-size:12px;color:var(--mute)}}
</style></head><body><main>
<h1>AKARI ITO 文字ロゴ案（猫入り）第8案 — 10点</h1>
<p class="lead">書体と、猫を入れる場所の組み合わせを10点。やり方は同じです：字にもともとある切れ込み（t・T の横棒の下、k・K の腕と足の分かれ目）へ、背景の側から猫の横顔が食い込みます。各案の下は、小さく使ったとき・黒地のとき・猫の所を大きくしたものです。<!--{stamp}--></p>
<div class="grid">{cards}</div>
<p class="src">猫の輪郭は描いていません：Wikimedia Commons のパブリックドメインの座った猫の影絵を大きくして、字に重なった所だけ抜いたもの。文字：Montserrat・Nunito・Fredoka・Baloo 2・M PLUS Rounded 1c・Zen Maru Gothic・Dela Gothic One・Quicksand（どれも SIL OFL）。第7案（G1〜G5）は <a href="logo-7.html">こちら</a>。</p>
</main></body></html>'''

if __name__ == '__main__':
    import time
    L = build(); stamp = 'v8-' + time.strftime('%H%M%S')
    cards = ''.join(f'<section class="card"><header><b>{i}</b><h2>{n}</h2><p>{d}</p></header><div class="big">{render(f, t, i.lower() + "a", ls, sp, fn)}</div><div class="row"><div class="small">{render(f, t, i.lower() + "b", ls, sp, fn)}</div><div class="dark">{render(f, t, i.lower() + "c", ls, sp, fn)}</div></div><div class="zoom">{zoom(f, t, i.lower() + "z", ls, sp, fn, zi)}</div></section>' for i, n, d, f, t, ls, sp, fn, zi in L)
    open('logo.html', 'w').write(PAGE.format(cards=cards, stamp=stamp)); print(stamp)
