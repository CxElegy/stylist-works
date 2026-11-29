# 第12案：小文字。斜体の字はもともと「出の細い線」（右下）と「入りの細い線」（左上）を持っている。
# それを次の字まで延ばして、字から字へ1本の線で書いたようにつなぐ（手本：Pentagram「serif」の s→e→r、ROYCE の R→O）。
import sys, math
sys.path.insert(0, 'tools')
from catlogo import Face
from catlogo5 import contours
from catlogo8 import scan
from lettering import bez, layout

def face(w): return Face(f'assets/fonts/art/playfair-display-latin-{w}-italic.woff2')

def P(pts): return '<path d="M' + 'L'.join(f'{x:.1f},{-y:.1f}' for x, y in pts) + 'Z"/>'

def hair(p0, d0, p3, d3, th, k0=.38, k1=.38, n=36):
    """太さ th の細い線。p0 を向き d0 で出て、p3 に向き d3 で入る"""
    d = math.hypot(p3[0] - p0[0], p3[1] - p0[1])
    c1 = (p0[0] + d0[0] * d * k0, p0[1] + d0[1] * d * k0); c2 = (p3[0] - d3[0] * d * k1, p3[1] - d3[1] * d * k1)
    pts = [bez(p0, c1, c2, p3, i / n) for i in range(n + 1)]; L = []; R = []
    for i, p in enumerate(pts):
        a = pts[max(0, i - 1)]; b = pts[min(n, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; m = math.hypot(dx, dy) or 1
        L.append((p[0] - dy / m * th / 2, p[1] + dx / m * th / 2)); R.append((p[0] + dy / m * th / 2, p[1] - dx / m * th / 2))
    return P(L + R[::-1])

def exit_tip(f, ch, xh):
    pts = [p for c in contours(f, ch) for p in c['pts'] if p[1] < xh * .6]
    t = max(pts, key=lambda p: p[0]); return (t[0] - 9.5, t[1])

def entry(f, ch, xh):
    """次の字の入り口：i・r は左上の細い旗の先。ほかは字の左のふち（高さ 0.56xh）"""
    if ch in 'ir':
        pts = [p for c in contours(f, ch) for p in c['pts'] if xh * .5 < p[1] < xh * .8]
        y = min(p[1] for p in pts if p[0] < f.g(ch)['b'][0] + 40); xs = [p[0] for p in pts if abs(p[1] - y) < 1]
        return (sum(xs) / len(xs), y), (0.33, 0.94), True
    y = xh * .56; return (scan(f, ch, y)[0] + 5, y), (0.62, 0.78), False

def word(w=600, ls=-36, sp=250, bar=True, text='akari ito', body=True):
    f = face(w); xh = f.g('x')['b'][3]; asc = f.g('k')['b'][3]; th = 19.0
    pos, W = layout(f, text, ls, sp); add = ''; e0 = (0.34, 0.94)
    idx = [i for i, p in enumerate(pos) if p]
    for a, b in zip(idx, idx[1:]):
        ca, cb = pos[a][2], pos[b][2]
        if b - a > 1: continue                       # 語の間はつながない（小さいとハイフンに見えた）
        if ca in 'ro': continue                      # r・o は出の線を持たない
        if ca == 't' and bar: continue               # t→o は横棒でつなぐ
        t = exit_tip(f, ca, xh); p0 = (pos[a][0] + t[0] - e0[0] * 6, t[1] - e0[1] * 6)
        (ex, ey), d3, flag = entry(f, cb, xh); p3 = (pos[b][0] + ex + (d3[0] * 6 if flag else 0), ey + (d3[1] * 6 if flag else 0))
        if not flag and not body: continue           # 詰めた版：字の胴へのつなぎは幹と二重に見えるので、入りの旗がある字（r・i）だけ
        far = (p3[0] - p0[0]) > 200
        add += hair(p0, e0, p3, d3, th, .30 if far else .36, .30 if far else .36)
    if bar and 't' in text:
        it = text.index('t'); xt = pos[it][0]; y0, y1 = 494 + (2 if w == 600 else 0), 514 + (2 if w == 600 else 0)
        io = it + 1; xr = pos[io][0] + scan(f, 'o', (y0 + y1) / 2)[0] + 12
        add += P([(xt + 300, y0), (xr, y0), (xr + 4, y1), (xt + 300, y1)])
    gl = ''.join(f'<path transform="translate({p[0]:.1f},0) scale(1,-1)" d="{p[1]["d"]}"/>' for p in pos if p)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-60:.0f} {-asc * 1.08:.0f} {W + 120:.0f} {asc * 1.08 + 70:.0f}" role="img" aria-label="akari ito">'
            f'<g fill="currentColor">{gl}{add}</g></svg>')

if __name__ == '__main__':
    S = '/tmp/claude-0/-home-user/8e9b0926-5715-5300-8555-ac6cfd5ef825/scratchpad/'
    v = [word(400, 70, 420), word(600, -36, 250, body=False)]
    open(S + 'lc2.html', 'w').write('<body style="background:#fff;color:#111">' + ''.join(f'<div style="width:1300px;margin:20px">{s}</div>' for s in v) + ''.join(f'<div style="height:40px;margin:20px">{s.replace("<svg ", "<svg height=40 ")}</div>' for s in v))
