# 「AKARI ITO」猫入り文字ロゴ 第7案（logo.html）。
# 依頼主がよいと言った参考（Dribbble「cat」＝t の切れ込みに猫の頭／「Kitten」＝K の腕と足の間に猫）と同じやり方：
#   字にもともとある切れ込みへ、背景の側から猫の横顔が食い込む。猫は「抜けている所」で、字の縁がそのまま猫の輪郭になる。
#   猫の背中は、となりの字の縁を少しかすめる（2つの字にまたがる）。
# 猫の形は描かない：パブリックドメインの座った猫の影絵（assets/logo/cats-pd.json の sit）を大きくして、字に重なった所だけ抜く。
import json, sys
sys.path.insert(0, 'tools')
from catlogo5 import contours
from catlogo6 import face, render
CATS = json.load(open('assets/logo/cats-pd.json'))

def catcut(name, x, ybase, h, flip=False):
    c = CATS[name]; k = h / c['h']; w = c['w'] * k
    return f'<path transform="translate({x + (w if flip else 0):.1f},{-(ybase + h):.1f}) scale({-k if flip else k:.4f},{k:.4f})" d="{c["d"]}" fill="#000"/>'

def in_T(f, side, hk, headx, heady, i=7):
    """T の切れ込みに猫の横顔。hk=猫の高さ、headx=鼻先が足に食い込む量、heady=耳の先が横棒に食い込む量（どれも字の高さに対する割合）"""
    def cuts(pos, cap):
        x = pos[i][0]; pts = contours(f, 'T')[0]['pts']
        xs = [p[0] for p in pts if p[1] < cap * .3]; s0, s1 = min(xs), max(xs)
        bar = min(p[1] for p in pts if p[1] > cap * .5); c = CATS['sit']; h = cap * hk; w = c['w'] * h / c['h']; yb = bar + cap * heady - h
        return [catcut('sit', x + s1 - cap * headx, yb, h, flip=True) if side == 'r' else catcut('sit', x + s0 + cap * headx - w, yb, h)]
    return cuts

def in_K(f, hk, dx, dy, i=1):
    """K の右の切れ込み（腕と足の間）に猫の横顔。dx,dy = 猫の左上の位置（K の右端・字の上端からのずれ）"""
    def cuts(pos, cap):
        x, g, _ = pos[i]; h = cap * hk
        return [catcut('sit', x + g['b'][2] + cap * dx, cap * (1 + dy) - h, h, flip=True)]
    return cuts

def zoom(f, text, uid, ls, sp, fn, i):
    """i 番目の字のまわりだけを大きく見せる"""
    import re
    from catlogo6 import layout
    pos, w = layout(f, text, ls, sp); cap = f.g('I')['b'][3]; x = pos[i][0]; b = pos[i][1]['b']; cx = x + (b[0] + b[2]) / 2
    svg = render(f, text, uid, ls, sp, fn)
    return re.sub(r'viewBox="[^"]+"', f'viewBox="{cx - cap * 1.05:.0f} {-cap * 1.08:.0f} {cap * 2.1:.0f} {cap * 1.16:.0f}"', svg, count=1)

if __name__ == '__main__':
    H = face(900, 100); W = face(900, 118); T = 'AKARI ITO'
    L = [('G1', 'T の切れ込みに猫（右）', 'T の横棒の右下に、猫の横顔が食い込む。耳は横棒へ、鼻先は T の足へ。背中が O の左下を少しかすめる。', H, 24, 280, in_T(H, 'r', 1.6, .22, .14), 7),
         ('G2', 'T の切れ込みに猫（左）', 'T の横棒の左下に、右を向いた猫。背中が I の足もとをかすめる。', H, 24, 280, in_T(H, 'l', 1.6, .22, .14), 7),
         ('G3', 'K の腕と足の間に猫', 'K の腕と足が分かれる所に、猫の横顔。背中が次の A の足をかすめる。', H, 24, 280, in_K(H, 1.3, -.42, -.18), 1),
         ('G4', 'T の切れ込みに猫（小さめ）', 'G1 より猫を小さく。T だけに収まり、O には触れない。', H, 24, 280, in_T(H, 'r', 1.35, .2, .12), 7),
         ('G5', 'T の切れ込みに猫（幅広の書体）', 'G1 を幅の広い太字で。', W, 30, 310, in_T(W, 'r', 1.6, .22, .14), 7)]
    cards = ''.join(f'<section class="card"><header><b>{i}</b><h2>{n}</h2><p>{d}</p></header><div class="big">{render(f, T, i.lower() + "a", ls, sp, fn)}</div><div class="row"><div class="small">{render(f, T, i.lower() + "b", ls, sp, fn)}</div><div class="dark">{render(f, T, i.lower() + "c", ls, sp, fn)}</div></div><div class="zoom">{zoom(f, T, i.lower() + "z", ls, sp, fn, zi)}</div></section>' for i, n, d, f, ls, sp, fn, zi in L)
    open('logo.html', 'w').write(f'''<!doctype html>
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
<h1>AKARI ITO 文字ロゴ案（猫入り）第7案</h1>
<p class="lead">よいと言ってもらった2つ（t の切れ込みに猫の頭／K の腕と足の間に猫）と同じやり方です。字にもともとある切れ込みへ、<strong>背景の側から猫の横顔が食い込みます</strong>。猫は抜けている所で、字の縁がそのまま猫の輪郭（耳・額・鼻先・胸）になります。各案の下は、小さく使ったとき・黒地のとき・猫の所を大きくしたものです。</p>
<div class="grid">{cards}</div>
<p class="src">猫の輪郭は描いていません：Wikimedia Commons のパブリックドメインの座った猫の影絵を大きくして、字に重なった所だけ抜いたもの。文字：Archivo（SIL OFL）。前の案（L・N・P・Q・E・F）は取り下げました。</p>
</main></body></html>''')
