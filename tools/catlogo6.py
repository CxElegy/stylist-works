# 「AKARI ITO」猫入り文字ロゴ 第6案。考え方（依頼主に確認済み）：
#   猫は1つの字の中に入れない。となり合う2〜3字に「頭／体／しっぽ」を分けて、それぞれ小さな切り込みだけで作る。
#   白い所（字の中の穴・字と字のすき間）がつながって1匹に見える。
# 切り込みの形は描かない：同じ書体の字の一部を白で抜く（耳 = A の中の三角、しっぽ = 細い太さの J・S・( など）。
import sys, math
sys.path.insert(0, 'tools')
from catlogo import Face
from catlogo5 import contours
F = 'assets/fonts/'
_faces = {}
def face(w, wd=100):
    k = (w, wd)
    if k not in _faces: _faces[k] = Face(F + 'archivo-var-latin.woff2', {'wght': w, 'wdth': wd})
    return _faces[k]

def layout(f, text, ls, space):
    x = 0; pos = []
    for ch in text:
        if ch == ' ': pos.append(None); x += space; continue
        g = f.g(ch); pos.append((x, g, ch)); x += g['adv'] + ls
    return pos, x - ls

def cutpath(d, cx, cy, k, rot=0, flip=False, ox=0, oy=0):
    """字の輪郭 d を、(ox,oy)（字の座標・y上向き）が (cx,cy)（y上向き）に来るように置く。k=拡大、rot=度、flip=左右反転"""
    return f'<path transform="translate({cx:.1f},{-cy:.1f}) rotate({-rot}) scale({-k if flip else k:.4f},{-k:.4f}) translate({-ox:.1f},{-oy:.1f})" d="{d}" fill="#000"/>'

def render(f, text, uid, ls, space, cuts, extra_black=''):
    pos, w = layout(f, text, ls, space); cap = f.g('I')['b'][3]
    body = ''.join(f'<path transform="translate({p[0]:.1f},0) scale(1,-1)" d="{p[1]["d"]}"/>' for p in pos if p)
    m = f'<mask id="{uid}" maskUnits="userSpaceOnUse" x="-5000" y="-5000" width="30000" height="10000"><rect x="-5000" y="-5000" width="30000" height="10000" fill="#fff"/>{"".join(cuts(pos, cap))}</mask>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-cap * .08:.0f} {-cap * 1.12:.0f} {w + cap * .16:.0f} {cap * 1.24:.0f}" role="img" aria-label="AKARI ITO"><defs>{m}</defs><g fill="currentColor" mask="url(#{uid})">{body}{extra_black}</g></svg>'

def ears(f, pos, i, ch, out, hk=.8, sp=.30, rot=14, dip=.12):
    """i 番目の字の穴の上に、耳の切り込みを2つ（同じ書体の A の中の三角を使う）"""
    x, g, _ = pos[i]; cs = contours(f, ch); inn = cs[1]['b']; ob = cs[0]['b']; a = contours(f, 'A')[1]; ab = a['b']; eh = ab[3] - ab[1]
    k = (ob[3] - inn[3]) * hk / eh
    for s in (-1, 1):
        out.append(cutpath(a['d'], x + (inn[0] + inn[2]) / 2 + s * (inn[2] - inn[0]) * sp, inn[3] - eh * k * dip, k, rot=-s * rot, ox=(ab[0] + ab[2]) / 2, oy=ab[1]))

def tailarc(pos, out, cap, i0, i1, thin, y=.2, rot=90, kx=1.0, into=.18):
    """しっぽ：同じ書体の細い「(」を横に寝かせた弧。i0 番目の字の右端から i1 番目の字の中まで渡して、通った所だけ白く切る"""
    x0 = pos[i0][0] + pos[i0][1]['b'][2]; b1 = pos[i1][1]['b']; x1 = pos[i1][0] + b1[0] + (b1[2] - b1[0]) * into
    g = thin.g('('); b = g['b']; k = (x1 - x0) * kx / (b[3] - b[1])
    out.append(cutpath(g['d'], (x0 + x1) / 2, cap * y, k, rot=rot, ox=(b[0] + b[2]) / 2, oy=(b[1] + b[3]) / 2))

_clipn = [0]
def tailring(pos, out, cap, i0, i1, thin, y=.14, rise=.16, a0=.45, a1=.2, thick=None):
    """しっぽ：同じ書体のごく細い「O」（輪）の下の弧だけを使う。太さが一定の、ゆるい弧の切れ目になる。
    i0 番目の字の途中（a0）から i1 番目の字の途中（a1）まで。y = 弧のいちばん低い所、rise = 両端で上がる高さ（どちらも字の高さに対する割合）"""
    b0 = pos[i0][1]['b']; b1 = pos[i1][1]['b']
    xa = pos[i0][0] + b0[0] + (b0[2] - b0[0]) * a0; xb = pos[i1][0] + b1[0] + (b1[2] - b1[0]) * a1
    half = (xb - xa) / 2; h = cap * rise
    R = (half * half + h * h) / (2 * h)                       # 弦の半分 half、矢高 h の円の半径
    cx = (xa + xb) / 2; cy = cap * y + R; sw = cap * (thick or .05)   # 切れ目の太さ = 字と字のすき間くらい
    _clipn[0] += 1; cid = f'tr{_clipn[0]}'
    out.append(f'<clipPath id="{cid}"><rect x="{xa:.1f}" y="{-(cap * (y + rise) + sw):.1f}" width="{xb - xa:.1f}" height="{cap * rise + sw * 3:.1f}"/></clipPath>'
               f'<circle clip-path="url(#{cid})" cx="{cx:.1f}" cy="{-cy:.1f}" r="{R:.1f}" fill="none" stroke="#000" stroke-width="{sw:.1f}"/>')

if __name__ == '__main__':
    H = face(900, 100); W = face(900, 125); N = face(900, 80); TH = face(300, 100); RG = face(100, 125)
    T = 'AKARI ITO'
    def h1(pos, cap): o = []; ears(H, pos, 8, 'O', o); tailring(pos, o, cap, 6, 8, RG, y=.12, rise=.17, a0=.55, a1=.16); return o
    def h2(pos, cap): o = []; ears(W, pos, 8, 'O', o); tailring(pos, o, cap, 6, 8, RG, y=.12, rise=.17, a0=.55, a1=.14); return o
    def h3(pos, cap): o = []; ears(H, pos, 3, 'R', o, sp=.28, rot=12); tailring(pos, o, cap, 1, 3, RG, y=.12, rise=.17, a0=.7, a1=.22); return o
    def h4(pos, cap): o = []; ears(N, pos, 8, 'O', o, sp=.32); tailring(pos, o, cap, 6, 8, RG, y=.12, rise=.17, a0=.55, a1=.18); return o
    def h5(pos, cap): o = []; ears(H, pos, 8, 'O', o); tailring(pos, o, cap, 4, 8, RG, y=.1, rise=.2, a0=.45, a1=.16); return o
    L = [('F1', 'ITO にまたがる猫', 'O の穴に耳の切り込みを2つ入れて頭に。しっぽは O から T の足を横切って I まで、細い弧で1本。3つの字で1匹。', H, 14, 260, h1),
         ('F2', 'ITO にまたがる猫（幅広）', 'F1 を幅の広い太字で。O が丸く、顔らしさが増す。', W, 30, 320, h2),
         ('F3', 'KAR にまたがる猫', 'R の穴が頭（耳2つ）。しっぽは R から A を横切って K まで。名前の前半に猫。', H, 14, 260, h3),
         ('F4', 'ITO にまたがる猫（細長い太字）', 'F1 を幅のせまい太字で。縦長で、ページの上に置きやすい。', N, 16, 220, h4),
         ('F5', '名前全体をしっぽが渡る', '頭は最後の O。しっぽは AKARI の I から ITO まで、語のすき間をまたいで伸びる。', H, 14, 260, h5)]
    cards = ''.join(f'<section class="card"><header><b>{i}</b><h2>{n}</h2><p>{d}</p></header><div class="big">{render(f, T, i.lower() + "a", ls, sp, fn)}</div><div class="row"><div class="small">{render(f, T, i.lower() + "b", ls, sp, fn)}</div><div class="dark">{render(f, T, i.lower() + "c", ls, sp, fn)}</div></div></section>' for i, n, d, f, ls, sp, fn in L)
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
.big{{padding:8px 4px}}.big svg{{display:block;width:100%;height:auto;max-height:220px}}
.row{{display:grid;grid-template-columns:1fr 1fr;gap:8px}}
.small,.dark{{display:flex;align-items:center;justify-content:center;padding:12px;min-height:64px;border:1px solid var(--line)}}
.small svg,.dark svg{{display:block;height:30px;width:auto;max-width:100%}}.dark{{background:#111;color:#f3eee3;border-color:#111}}
.src{{margin-top:32px;font-size:12px;color:var(--mute)}}
</style></head><body><main>
<h1>AKARI ITO 文字ロゴ案（猫入り）第6案</h1>
<p class="lead">猫を1つの字に入れるのをやめました。参考と同じく、<strong>となり合う字に猫を分けて</strong>います：頭は O（または R）の穴に耳の切り込みを2つ、しっぽは細い弧が隣の字を横切る1本の切れ目。字と字の間の白でつながって、1匹に見えます。切り込みの形は描いていません。耳は同じ書体の「A」の中の三角、しっぽは、字と字のすき間と同じ太さの弧の切れ目です。</p>
<div class="grid">{cards}</div>
<p class="src">文字：Archivo（SIL OFL）。前の案（L・N・P・Q・E）は取り下げました。</p>
</main></body></html>''')
