# 第14案：まだ作っていなかった9項目。猫（尾が下線になる／I の代わり）、玉の止め、細身＋中の線、飾りの輪、二重線、太く丸い手書き、2行の幅そろえ、全部自分で描いた字。
import sys, math, json
sys.path.insert(0, 'tools')
from catlogo import Face
from catlogo5 import contours
from catlogo8 import scan
from lettering import bez, stroke, layout
import lettering_more as M

A = 'assets/fonts/art/'
def F(n, w=400, st='normal'): return Face(f'{A}{n}-latin-{w}-{st}.woff2')
CATS = json.load(open('assets/logo/cats-pd.json'))
_id = [0]

def P(pts): return '<path d="M' + 'L'.join(f'{x:.1f},{-y:.1f}' for x, y in pts) + 'Z"/>'

def pstroke(pts, wd):
    """点の列に沿った線。wd(s) は 0..1 の位置での太さ"""
    m = len(pts); L = []; R = []
    for i, p in enumerate(pts):
        a = pts[max(0, i - 1)]; b = pts[min(m - 1, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1
        w = wd(i / (m - 1)) / 2; L.append((p[0] - dy / d * w, p[1] + dx / d * w)); R.append((p[0] + dy / d * w, p[1] - dx / d * w))
    return P(L + R[::-1])

def run(f, text, ls=0, sp=None, dx=0, dy=0, k=1.0):
    pos, W = layout(f, text, ls, sp if sp is not None else f.g('i')['adv'])
    bs = [(p[0] + p[1]['b'][0], p[1]['b'][1], p[0] + p[1]['b'][2], p[1]['b'][3]) for p in pos if p]
    box = [dx + min(b[0] for b in bs) * k, dy + min(b[1] for b in bs) * k, dx + max(b[2] for b in bs) * k, dy + max(b[3] for b in bs) * k]
    g = ''.join(f'<path transform="translate({dx + p[0] * k:.1f},{-dy:.1f}) scale({k:.4f},{-k:.4f})" d="{p[1]["d"]}"/>' for p in pos if p)
    return g, box, pos, W

def SVG(inner, box, pad=40, label='Akari Ito', extra=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box[0] - pad:.0f} {-box[3] - pad:.0f} {box[2] - box[0] + 2 * pad:.0f} {box[3] - box[1] + 2 * pad:.0f}" role="img" aria-label="{label}">'
            f'{extra}<g fill="currentColor">{inner}</g></svg>')

def U(a, b): return [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]

# ---------------------------------------------------------------- 猫
def cat(x, base, h, name='sit', tail=False):
    """影絵の猫（パブリックドメイン）。tail=False は体の下の尾を切り落とす（尾は自分で描く）。戻り値：SVG、幅"""
    c = CATS[name]; cut = 1.0 if tail else (.842 if name == 'sit' else .86); k = h / (c['h'] * cut); _id[0] += 1; i = f'c{_id[0]}'
    clip = f'<clipPath id="{i}"><rect x="0" y="0" width="{c["w"]}" height="{c["h"] * cut:.0f}"/></clipPath>'
    return f'{clip}<g transform="translate({x:.1f},{-base - h:.1f}) scale({k:.4f})" clip-path="url(#{i})"><path d="{c["d"]}"/></g>', c['w'] * k

def cat_tail(text_box, x_cat, base, h, t0, drop, curl=1.0, length=1.0):
    """猫の腰から出る尾。長さは本物の猫と同じくらい（体の高さ × length）。基線のすぐ下を左へ流れ、先が少し上がる。
    （2026-11-29 依頼主：語の下を端から端まで伸ばした尾は「太长了不符合科学…不美观」）"""
    L = h * length; s = (x_cat + h * .08, base + h * .09); yu = base - t0 * .75
    m = (x_cat - L * .38, yu)
    e = (x_cat - L * .92, yu + h * .03)
    tip = (e[0] - h * .1 * curl, e[1] + h * .17 * curl)
    a = (s, (s[0] - h * .1, s[1] - h * .09), (m[0] + L * .2, yu), m)
    b = (m, (m[0] - L * .22, yu), (e[0] + L * .16, e[1] - h * .05), e)
    c = (e, (e[0] - h * .09 * curl, e[1] + h * .03), (tip[0] - h * .03, tip[1] - h * .09 * curl), tip)
    wd = lambda q: t0 * (1 - .4 * q)
    return stroke([a, b, c], wd, n=40, ball=t0 * .3), [tip[0] - t0, yu - t0, x_cat, base + h * .2]

def cat_word(f, text, ls=0, sp=None, hk=1.0, name='sit', t0k=.075, dropk=.2, gap=.1, length=1.0):
    g, box, pos, W = run(f, text, ls, sp); asc = box[3]; h = asc * hk
    base = 0; x = box[2] + asc * gap
    cg, cw = cat(x, base, h, name)
    tl, tb = cat_tail(box, x, base, h, h * t0k, 0, length=length)
    return SVG(g + cg + tl, U(U(box, tb), [x, 0, x + cw, h]))

def cat_letter(f, text, idx, ls=0, sp=None, hk=1.12, name='sit', tail=False, line=0):
    """idx 番目の字を猫に置き換える（手本：Clinica Ramita の I が花）"""
    pos, W = layout(f, text, ls, sp if sp is not None else f.g('i')['adv'])
    p = pos[idx]; b = p[1]['b']; h = b[3] * hk; g = ''; box = [1e9, 0, -1e9, h]; cg, cw = cat(0, 0, h, name, tail)
    shift = cw - (b[2] - b[0])
    for i, q in enumerate(pos):
        if not q: continue
        x = q[0] + (shift if i > idx else 0)
        if i == idx:
            cg, cw = cat(x + b[0], 0, h, name, tail)
            g += cg if not line else cg.replace('<path d=', f'<path fill="none" stroke="currentColor" stroke-width="{line / (h / (CATS[name]["h"] * (1 if tail else .842))):.1f}" d=')
            box = U(box, [x + b[0], 0, x + b[0] + cw, h])
        else:
            g += f'<path transform="translate({x:.1f},0) scale(1,-1)" d="{q[1]["d"]}"/>'; box = U(box, [x + q[1]['b'][0], q[1]['b'][1], x + q[1]['b'][2], q[1]['b'][3]])
    return SVG(g, box)

# ---------------------------------------------------------------- 玉の止め
def balls(w=600, ls=20, sp=300):
    import lettering_lc as LC
    f = LC.face(w); xh = f.g('x')['b'][3]; pos, W = layout(f, 'akari ito', ls, sp); g = ''; add = ''
    for i, p in enumerate(pos):
        if not p: continue
        g += f'<path transform="translate({p[0]:.1f},0) scale(1,-1)" d="{p[1]["d"]}"/>'
        ch = p[2]
        if ch == 'i':                                       # 点を大きな玉に
            dot = [q for c in contours(f, 'i') for q in c['pts'] if q[1] > xh * 1.12]
            cx = sum(q[0] for q in dot) / len(dot); cy = sum(q[1] for q in dot) / len(dot)
            add += f'<circle cx="{p[0] + cx:.1f}" cy="{-cy - 14:.1f}" r="{xh * .2:.1f}"/>'
    asc = f.g('k')['b'][3]
    return SVG(g + add, [-20, -20, W + 40, asc + xh * .12])

# ---------------------------------------------------------------- 削る・足す（輪郭を大きく描いて加工し、なぞり直す）
def raster(f, text, ls, sp, scale=.5, sx=1.0, pad=70):
    from PIL import Image, ImageDraw
    import numpy as np
    pos, W = layout(f, text, ls, sp); bs = [p[1]['b'] for p in pos if p]; top = max(b[3] for b in bs); bot = min(b[1] for b in bs)
    w, h = int((W * sx + 2 * pad) * scale), int((top - bot + 2 * pad) * scale); a = np.zeros((h, w), bool)
    for p in pos:
        if not p: continue
        for poly in M.flat(p[1]['d']):
            im = Image.new('1', (w, h), 0); ImageDraw.Draw(im).polygon([(((p[0] + x) * sx + pad) * scale, (top - y + pad) * scale) for x, y in poly], fill=1)
            a ^= np.array(im)
    return a, (W * sx + 2 * pad, top - bot + 2 * pad), scale

def trace(a, size, scale, label='AKARI ITO'):
    import potrace, numpy as np
    from scipy import ndimage as ndi
    a = ndi.gaussian_filter(a.astype(float), .9) > .5; dd = ''
    for c in potrace.Bitmap(~a).trace(turdsize=12, alphamax=1.1, opttolerance=.4):
        s = c.start_point; dd += f'M{s.x / scale:.1f},{s.y / scale:.1f}'
        for sg in c.segments:
            if sg.is_corner: dd += f'L{sg.c.x / scale:.1f},{sg.c.y / scale:.1f}L{sg.end_point.x / scale:.1f},{sg.end_point.y / scale:.1f}'
            else: dd += f'C{sg.c1.x / scale:.1f},{sg.c1.y / scale:.1f} {sg.c2.x / scale:.1f},{sg.c2.y / scale:.1f} {sg.end_point.x / scale:.1f},{sg.end_point.y / scale:.1f}'
        dd += 'Z'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size[0]:.0f} {size[1]:.0f}" role="img" aria-label="{label}"><path fill="currentColor" fill-rule="evenodd" d="{dd}"/></svg>'

def deco(font=None, text='AKARI ITO', ls=30, sp=300, sx=1.0, inline=0, shade=0, gap=7):
    """inline：太い線の真ん中に白い線を通す。shade：右下へずらした影（字との間にすきま）"""
    import numpy as np
    from scipy import ndimage as ndi
    f = font or F('gloock'); a, size, sc = raster(f, text, ls, sp, sx=sx); out = a.copy()
    if inline:
        d = ndi.distance_transform_edt(a); out &= ~(d > inline * sc)
    if shade:
        n = int(shade * sc); sh = np.zeros_like(a)
        for t in range(1, n + 1): sh |= np.roll(np.roll(a, t, 0), t, 1)
        halo = ndi.distance_transform_edt(~a) <= gap * sc
        out |= sh & ~halo
    return trace(out, size, sc)

# ---------------------------------------------------------------- 飾りの輪
def loops(x0, x1, y, r, th, tk, n_loop=1, end=1.0, start=0.0):
    """右から左へ戻る下線。途中でくるっと輪を作り、最後は渦に巻く"""
    pts = []; N = 260; L = x1 - x0
    def sm(t, a, b): 
        u = min(1, max(0, (t - a) / (b - a))); return u * u * (3 - 2 * u)
    for i in range(N + 1):
        t = i / N; x = x1 - L * t; yy = y + math.sin(t * math.pi) * (-r * .25)
        for j in range(n_loop):
            c = (j + 1) / (n_loop + 1); u = sm(t, c - .045, c + .045); rr = r * (1 - .25 * j)
            x += -rr * math.sin(2 * math.pi * u) * 1.0; yy += -rr * (1 - math.cos(2 * math.pi * u))
        if end:
            u = sm(t, .93, 1.0); rr = r * .6 * end * (1 - .45 * u)
            x += -rr * math.sin(2 * math.pi * u * 1.3); yy += rr * (1 - math.cos(2 * math.pi * u * 1.3))
        pts.append((x, yy))
    wd = lambda s: th + (tk - th) * (math.sin(math.pi * s) ** 2) * (.6 + .4 * math.cos(s * math.pi * 6) ** 2)
    ys = [p[1] for p in pts]; xs = [p[0] for p in pts]
    return pstroke(pts, wd), [min(xs) - tk, min(ys) - tk, max(xs) + tk, max(ys) + tk]

def spiral(cx, cy, r, th, turns=1.6, a0=0.0, sign=1):
    pts = [(cx + r * (1 - .55 * t) * math.cos(a0 + sign * 2 * math.pi * turns * t), cy + r * (1 - .55 * t) * math.sin(a0 + sign * 2 * math.pi * turns * t)) for t in [i / 120 for i in range(121)]]
    return pstroke(pts, lambda s: th), [cx - r - th, cy - r - th, cx + r + th, cy + r + th]

def flourish(name, text='Akari Ito', th=12, tk=44, n_loop=1, rk=.3, w=400):
    f = F(name, w); g, box, pos, W = run(f, text); em = f.g('o')['b'][3]
    y = min(box[1], 0) - em * .18; lp, lb = loops(box[0] + em * .3, box[2] + em * .1, y, em * rk, th, tk, n_loop)
    io = pos[-1]; ob = io[1]['b']; s0 = (io[0] + (ob[0] + ob[2]) / 2 + em * .1, ob[1] + th)
    e = (box[2] + em * .1, y)
    link = stroke([(s0, (s0[0] + em * .5, s0[1] - em * .02), (e[0] + em * .45, y + em * .12), e)], lambda s: th, n=30)
    return SVG(g + lp + link, U(U(box, lb), [0, y, box[2] + em * .5, 0]))

def curls(name='sacramento', text='Akari Ito', th=38, double=0, w=400):
    """一本線＋両端の巻き（手本：Royale Montaine）。double：字の外にもう一本の線（二重線）"""
    f = F(name, w); g, box, pos, W = run(f, text); em = f.g('o')['b'][3]
    y = min(box[1], 0) - em * .3; r = em * .36
    pts = []; N = 200; x0 = box[0] + em * .2; x1 = box[2] - em * .1
    for i in range(N + 1):
        t = i / N; x = x0 + (x1 - x0) * t; yy = y - math.sin(t * math.pi) * em * .06
        pts.append((x, yy))
    a = [(x0 - r + r * (1 - .6 * t) * math.cos(-math.pi / 2 + 0 - 2 * math.pi * 1.25 * t) * -1 + 0, y + r - r * .0 + r * (1 - .6 * t) * math.sin(-math.pi / 2 - 2 * math.pi * 1.25 * t) + (0)) for t in [i / 90 for i in range(91)]]
    a = [(x0 - (p[0] - (x0 - r)) + 0 - r, p[1]) if False else p for p in a]
    b = [(x1 + r * (1 - .6 * t) * math.sin(2 * math.pi * 1.25 * t), y + r - r * (1 - .6 * t) * math.cos(2 * math.pi * 1.25 * t)) for t in [i / 90 for i in range(91)]]
    al = [(x0 - r * (1 - .6 * t) * math.sin(2 * math.pi * 1.25 * t), y + r - r * (1 - .6 * t) * math.cos(2 * math.pi * 1.25 * t)) for t in [i / 90 for i in range(91)]]
    line = pstroke(al[::-1] + pts[1:-1] + b, lambda s: th)
    inner = g + line; bb = U(box, [x0 - r * 1.3, y - em * .1, x1 + r * 1.3, y + 2 * r])
    if double:
        _id[0] += 1
        inner = (f'<g stroke="currentColor" stroke-width="{double * 2 + th * .9:.0f}" stroke-linejoin="round">{g}{line}</g>'
                 f'<g fill="#fff" stroke="#fff" stroke-width="{double:.0f}" stroke-linejoin="round">{g}{line}</g>{g}{line}')
        return SVG(inner, bb, pad=60)
    return SVG(inner, bb)

def halo(svg_inner, box, w1, w2, pad=60):
    return SVG(f'<g stroke="currentColor" stroke-width="{w1}" stroke-linejoin="round">{svg_inner}</g><g fill="#fff" stroke="#fff" stroke-width="{w2}" stroke-linejoin="round">{svg_inner}</g>{svg_inner}', box, pad)

def outline(f, text, ls=0, sp=None, sw=14):
    g, box, pos, W = run(f, text, ls, sp)
    return SVG(f'<g fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linejoin="round">{g}</g>', box)

def tailed(name, text='Akari Ito', th=40, tk=120, w=400, rot=0, **kw):
    s = M.script.__wrapped__(name, text, th, tk, w=w, **kw) if hasattr(M.script, '__wrapped__') else None
    return s

# ---------------------------------------------------------------- 2行の幅をそろえる（Miles Davis）
def locked(top=('bodoni-moda', 900), bot=('bodoni-moda', 400), ls1=-40, ls2=-30, gap=.07):
    f1 = F(*top); f2 = F(*bot); cap = f1.g('I')['b'][3]
    p1, w1 = layout(f1, 'AKARI', ls1, 0); p2, w2 = layout(f2, 'ITO', ls2, 0)
    l1 = p1[0][1]['b'][0]; r1 = p1[-1][0] + p1[-1][1]['b'][2]; l2 = p2[0][1]['b'][0]; r2 = p2[-1][0] + p2[-1][1]['b'][2]
    k = (r1 - l1) / (r2 - l2); cap2 = f2.g('I')['b'][3] * k; dy = -(cap2 + cap * gap)
    g1, b1, _, _ = run(f1, 'AKARI', ls1, 0); g2, b2, _, _ = run(f2, 'ITO', ls2, 0, dx=l1 - l2 * k, dy=dy, k=k)
    return SVG(g1 + g2, U(b1, b2), label='AKARI ITO')

# ---------------------------------------------------------------- 全部自分で描いた字（土台の書体なし）
def drawn(TK=120, TH=14, H=700, gapw=260):
    """字の骨格から自分で組む。決まり：太い線・細い線の2つだけ／斜めの太い線はくさび形／足は下りて細くなり、基線で折り返して次の字の線になる／横棒は隣の字まで届く"""
    o = ''; R = lambda x0, y0, x1, y1: P([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    def Aa(x, left=True, w=470, ax=215):
        s = P([(x + ax, H), (x + ax + TH * 1.3, H), (x + w, 0), (x + w - TK * 1.12, 0)])
        if left: s += P([(x, 0), (x + TH * 1.15, 0), (x + ax + TH * 1.3, H), (x + ax, H)])
        return s, w, ax
    def leg(p0, base_x, to, w0=TK):
        """p0 から下り、base_x で基線に触れ、to（次の字の細い線の上の端）へ上がる"""
        b = (base_x, TH * .5)
        s1 = (p0, (p0[0] + (b[0] - p0[0]) * .45, p0[1] - (p0[1]) * .62), (b[0] - (b[0] - p0[0]) * .28, b[1]), b)
        d = (to[0] - b[0], to[1] - b[1]); m = math.hypot(*d)
        s2 = (b, (b[0] + m * .1, b[1]), (to[0] - d[0] * .75, to[1] - d[1] * .75 - m * .02), to)
        def wd(q):
            if q < .5:
                t = q / .5
                return TH + (w0 - TH) * (min(1, t / .1) ** .7 if t < .62 else (.5 + .5 * math.cos(math.pi * (t - .62) / .38)))
            return TH
        return stroke([s1, s2], wd, n=44)
    x = 0
    # A
    a, w, ax = Aa(x); o += a; xa1 = x; o += R(x + ax * .32, 196, x + w + 46, 196 + TH); x += w + 40
    # K：幹・細い腕・足（→ 次の A の左の線になる）
    xk = x; o += R(xk, 0, xk + TK, H); o += P([(xk + TK - 4, 300), (xk + TK - 4, 300 + TH * 1.5), (xk + TK + 300, H), (xk + TK + 300 + TH * 1.4, H)])
    xa2 = xk + TK + 310; ax2 = 215
    o += leg((xk + TK + 60, 372), xa2 - 26, (xa2 + ax2 + TH * .65, H))
    a, w, _ = Aa(xa2, left=False); o += a; o += R(xa2 + ax2 * .42, 196, xa2 + w - TK * .75, 196 + TH); x = xa2 + w + 36
    # R：幹・椀・足（→ I の足もとへ）
    xr = x; o += R(xr, 0, xr + TK, H)
    bw = 250; yb = 340
    bowl = [((xr + TK * .5, H - TH / 2), (xr + TK + bw * .9, H - TH / 2), (xr + TK + bw * .9, yb + TH / 2), (xr + TK * .5, yb + TH / 2))]
    o += stroke(bowl, lambda q: TH + (TK - TH) * math.sin(math.pi * q) ** 1.6, n=50)
    xi = xr + TK + bw + 120
    o += leg((xr + TK + 70, yb + 4), xi - 60, (xi + 2, 150))
    o += R(xi, 0, xi + TK, H); x = xi + TK + gapw
    # I T O：横棒が I の頭から O のてっぺんまで
    xi2 = x; o += R(xi2, 0, xi2 + TK, H); xt = xi2 + TK + 150; o += R(xt, 0, xt + TK, H)
    rx, ry = 285, H / 2 + 8; cx = xt + TK + 70 + rx; cy = H / 2
    N = 90; outer = [(cx + rx * math.cos(2 * math.pi * i / N), cy + ry * math.sin(2 * math.pi * i / N)) for i in range(N)]
    inner = [(cx + (rx - TK) * math.cos(2 * math.pi * i / N), cy + (ry - TH) * math.sin(2 * math.pi * i / N)) for i in range(N)][::-1]
    o += '<path fill-rule="evenodd" d="M' + 'L'.join(f'{px:.1f},{-py:.1f}' for px, py in outer) + 'ZM' + 'L'.join(f'{px:.1f},{-py:.1f}' for px, py in inner) + 'Z"/>'
    o += R(xt - 130, H - TH, cx, H)
    return SVG(o, [0, -8, cx + rx, H + 8], label='AKARI ITO')

# ---------------------------------------------------------------- 第15案の追加
def cat_m(x, base, h, name='sit'):
    """左右を返した猫（左向き）"""
    c = CATS[name]; cut = .842 if name == 'sit' else .86; k = h / (c['h'] * cut); _id[0] += 1; i = f'c{_id[0]}'; cw = c['w'] * k
    clip = f'<clipPath id="{i}"><rect x="0" y="0" width="{c["w"]}" height="{c["h"] * cut:.0f}"/></clipPath>'
    return f'{clip}<g transform="translate({x + cw:.1f},{-base - h:.1f}) scale({-k:.4f},{k:.4f})" clip-path="url(#{i})"><path d="{c["d"]}"/></g>', cw

def tail_right(x_cat_right, x_end, base, h, t0, drop, length=1.0):
    """左向きの猫の腰（右側）から出て、右へ伸びる尾。左右を返した世界で cat_tail を作って戻す"""
    tl, tb = cat_tail([-x_end, 0, 0, 0], -x_cat_right, base, h, t0, drop, length=length)
    return f'<g transform="scale(-1,1)">{tl}</g>', [x_cat_right, tb[1], -tb[0], base]

def cat_word_l(f, text, ls=0, sp=None, hk=1.0, t0k=.085, dropk=.2, gap=.12):
    """猫が語の頭に座って語のほうを… ではなく左を向き、尾が語の下を右へ伸びる"""
    g, box, pos, W = run(f, text, ls, sp); asc = box[3]; h = asc * hk
    c0, cw = cat_m(0, 0, h); x = box[0] - asc * gap - cw; cg, cw = cat_m(x, 0, h)
    tl, tb = tail_right(x + cw, box[2], 0, h, h * t0k, max(-box[1], 0) + asc * dropk)
    return SVG(g + cg + tl, U(U(box, tb), [x, 0, x + cw, h]))

def cat_letter_tail(f, text, idx, ls=0, sp=None, hk=1.12, t0k=.07, dropk=.16):
    """I が左向きの猫。尾は残りの字（TO）の下を右へ伸びて下線になる"""
    pos, W = layout(f, text, ls, sp if sp is not None else f.g('i')['adv'])
    p = pos[idx]; b = p[1]['b']; h = b[3] * hk; g = ''; box = [1e9, 0, -1e9, h]; _, cw = cat_m(0, 0, h); shift = cw - (b[2] - b[0]); xc = 0
    for i, q in enumerate(pos):
        if not q: continue
        x = q[0] + (shift if i > idx else 0)
        if i == idx: cg, cw = cat_m(x + b[0], 0, h); g += cg; xc = x + b[0]; box = U(box, [xc, 0, xc + cw, h])
        else: g += f'<path transform="translate({x:.1f},0) scale(1,-1)" d="{q[1]["d"]}"/>'; box = U(box, [x + q[1]['b'][0], q[1]['b'][1], x + q[1]['b'][2], q[1]['b'][3]])
    tl, tb = tail_right(xc + cw, box[2], 0, h, h * t0k, b[3] * dropk)
    return SVG(g + tl, U(box, tb))

def lockup(script=('pinyon-script', 400), caps=('bodoni-moda', 500), k=.3, ls=520, side='right'):
    """筆記体の Akari と、小さく広く空けた大文字の ITO を組む"""
    f1 = F(*script); g1, b1, _, _ = run(f1, 'Akari'); f2 = F(*caps); em = b1[3]
    p2, w2 = layout(f2, 'ITO', ls, 0); w2 *= k
    dx = b1[2] - w2 if side == 'right' else (b1[0] + b1[2]) / 2 - w2 / 2; dy = min(b1[1], 0) - f2.g('I')['b'][3] * k - em * .16
    g2, b2, _, _ = run(f2, 'ITO', ls, 0, dx=dx, dy=dy, k=k)
    return SVG(g1 + g2, U(b1, b2))

def monogram(kind='caps'):
    import lettering_lc as LC
    f2 = F('bodoni-moda', 500); k2 = .11
    if kind == 'caps':
        f = F('gloock'); g, b, _, _ = run(f, 'AI', -70, 0)
    elif kind == 'cat':
        f = F('gloock'); a = f.g('A'); h = a['b'][3] * 1.0
        g = f'<path transform="scale(1,-1)" d="{a["d"]}"/>'; cg, cw = cat(a['adv'] - 40, 0, h * 1.05); g += cg; b = [a['b'][0], 0, a['adv'] - 40 + cw, h * 1.05]
    else:
        s = LC.word(600, -10, 0, bar=False, text='ai'); f = LC.face(600); g, b, _, _ = run(f, 'ai', -10, 0)
    cx = (b[0] + b[2]) / 2; cy = (b[1] + b[3]) / 2; r = max(b[2] - b[0], b[3] - b[1]) * .78
    ring = f'<circle cx="{cx:.0f}" cy="{-cy:.0f}" r="{r:.0f}" fill="none" stroke="currentColor" stroke-width="10"/>'
    p2, w2 = layout(f2, 'AKARI ITO', 500, 1500); w2 *= k2
    g2, b2, _, _ = run(f2, 'AKARI ITO', 500, 1500, dx=cx - w2 / 2, dy=cy - r - 1500 * k2 - r * .22, k=k2)
    return SVG(g + ring + g2, U([cx - r, cy - r, cx + r, cy + r], b2), label='AKARI ITO')

def flourish2(name, text='Akari Ito', th=10, tk=40, w=400):
    """輪を大きく3つ。語の前にも巻きを足す"""
    f = F(name, w); g, box, pos, W = run(f, text); em = f.g('o')['b'][3]
    y = min(box[1], 0) - em * .1; lp, lb = loops(box[0] - em * .3, box[2] + em * .4, y, em * .62, th, tk, 3, end=1.6)
    sp, sb = spiral(box[2] + em * .75, y + em * .5, em * .5, th, turns=1.4, a0=-math.pi / 2, sign=1)
    return SVG(g + lp + sp, U(U(box, lb), sb))

# ---------------------------------------------------------------- 第16案の追加
def plain(f, text, ls=0, sp=None, rules=0):
    g, box, pos, W = run(f, text, ls, sp)
    if rules:
        cap = box[3]; y1 = box[3] + cap * .32; y0 = min(box[1], 0) - cap * .32
        g += P([(box[0], y1), (box[2], y1), (box[2], y1 + rules), (box[0], y1 + rules)]) + P([(box[0], y0), (box[2], y0), (box[2], y0 - rules), (box[0], y0 - rules)])
        box = [box[0], y0 - rules, box[2], y1 + rules]
    return SVG(g, box)

def arc_text(f, text, R, ls=0, sp=None, k=1.0):
    """円の上側に沿って字を並べる（中心は原点、y は上向き）"""
    pos, W = layout(f, text, ls, sp if sp is not None else f.g('I')['adv']); g = ''; W *= k
    for p in pos:
        if not p: continue
        adv = p[1]['adv'] * k; xm = p[0] * k + adv / 2; th = math.degrees((xm - W / 2) / R)
        g += f'<path transform="rotate({th:.2f}) translate({-adv / 2:.1f},{-R:.1f}) scale({k:.4f},{-k:.4f})" d="{p[1]["d"]}"/>'
    return g, W / R / 2

def badge(f=None, text='AKARI ITO', name='sit', ls=160, k=.5, ring=0):
    f = f or F('bodoni-moda', 500); h = 800; cg, cw = cat(-CATS[name]['w'] * h / CATS[name]['h'] / 2, 0, h, name, tail=True)
    cap = f.g('I')['b'][3] * k; R = h * .92; cy = h * .42
    tg, half = arc_text(f, text, R, ls, 900, k)
    inner = cg + f'<g transform="translate(0,{-cy:.0f})">{tg}</g>'
    if ring: inner += f'<circle cx="0" cy="{-cy:.0f}" r="{R + cap + 90:.0f}" fill="none" stroke="currentColor" stroke-width="{ring}"/>'
    e = R + cap + (100 if ring else 20)
    return SVG(inner, [-e, min(-10, cy - e) if ring else -10, e, cy + e], label='AKARI ITO')

def stack2(script=('pinyon-script', 400), off=.9, lead=.95, tail=False):
    """筆記体を2行に重ねる（手本：Silent Green・Grail Club・Royale Montaine）"""
    f = F(*script); g1, b1, _, _ = run(f, 'Akari'); em = f.g('o')['b'][3]; asc = b1[3]
    g2, b2, _, _ = run(f, 'Ito', dx=em * off, dy=-asc * lead)
    return SVG(g1 + g2, U(b1, b2))

def shaded(f, text='Akari Ito', ls=0, sp=None, shade=40, gap=8, inline=0):
    return deco(f, text, ls, sp if sp is not None else f.g('i')['adv'], inline=inline, shade=shade, gap=gap)

def haloed(f, text='Akari Ito', ls=0, sp=None, w1=70, w2=40):
    g, box, pos, W = run(f, text, ls, sp); return halo(g, box, w1, w2, pad=70)

def lockup_cat(script=('pinyon-script', 400), k=.3, ls=520):
    """筆記体の Akari ＋ 小さな大文字の ITO。ITO の I が猫"""
    f1 = F(*script); g1, b1, _, _ = run(f1, 'Akari'); f2 = F('bodoni-moda', 500); em = b1[3]
    cap = f2.g('I')['b'][3] * k; h = cap * 1.15; _, cw = cat(0, 0, h)
    p2, w2 = layout(f2, 'TO', ls, 0); w2 *= k; tot = cw + ls * k * .6 + w2
    dx = b1[2] - tot; dy = min(b1[1], 0) - cap - em * .16
    cg, cw = cat(dx, dy, h); g2, b2, _, _ = run(f2, 'TO', ls, 0, dx=dx + cw + ls * k * .6, dy=dy, k=k)
    return SVG(g1 + cg + g2, U(U(b1, b2), [dx, dy, dx + cw, dy + h]))

def stack_cat(script=('pinyon-script', 400), off=.9, lead=.95, hk=.62):
    """2行の筆記体。2行目の終わりに猫が座り、尾が o の下へ流れる"""
    f = F(*script); g1, b1, _, _ = run(f, 'Akari'); em = f.g('o')['b'][3]; asc = b1[3]; dy = -asc * lead
    g2, b2, _, _ = run(f, 'Ito', dx=em * off, dy=dy); h = asc * hk; x = b2[2] + asc * .08
    cg, cw = cat(x, dy, h); tl, tb = cat_tail(b2, x, dy, h, h * .075, 0)
    return SVG(g1 + g2 + cg + tl, U(U(U(b1, b2), tb), [x, dy, x + cw, dy + h]))

# ---------------------------------------------------------------- 第19案：雑誌の題字ふう・かわいい丸い字
L = 'assets/fonts/logo/'
def FL(n, w): return Face(f'{L}{n}-latin-{w}-normal.woff2')
def FP(p): return Face('assets/fonts/' + p)
JPF = 'Hiragino Kaku Gothic ProN,Hiragino Sans,Yu Gothic,Noto Sans JP,Meiryo,sans-serif'

def mast(f, text='AKARI ITO', ls=0, sp=None, sy=1.0, rules=0, jp=False, box=0, radius=0, bounce=None, dot=False):
    """題字。sy：縦に伸ばす（細身の題字）／rules：上下の細い線／jp：下に日本語の名前／box：黒い箱に白抜き（余白の割合）／bounce：字ごとの上下と傾き／dot：語の間に丸"""
    pos, W = layout(f, text, ls, sp if sp is not None else f.g('i' if text.islower() else 'I')['adv'] * (1.0 if text.islower() else 1.6))
    g = ''; top = -1e9; bot = 1e9; k = 0
    for i, p in enumerate(pos):
        if not p: continue
        dy, rot = (bounce[k % len(bounce)] if bounce else (0, 0)); k += 1
        b = p[1]['b']; cx = p[0] + (b[0] + b[2]) / 2
        g += f'<path transform="translate({p[0]:.1f},{-dy:.1f}) rotate({rot} {(b[0] + b[2]) / 2:.0f} 0) scale(1,{-sy:.3f})" d="{p[1]["d"]}"/>'
        top = max(top, b[3] * sy + dy); bot = min(bot, b[1] * sy + dy)
    box_ = [0, bot, W, top]; H = top - bot; extra = ''
    if dot:
        i = text.index(' '); x = (pos[i - 1][0] + pos[i - 1][1]['adv'] + pos[i + 1][0]) / 2; r = H * .07
        g += f'<circle cx="{x:.0f}" cy="{-(bot + H * .42):.0f}" r="{r:.0f}"/>'
    if rules:
        y1 = top + H * .22; y0 = bot - H * .22
        g += P([(0, y1), (W, y1), (W, y1 + rules), (0, y1 + rules)]) + P([(0, y0), (W, y0), (W, y0 - rules), (0, y0 - rules)]); box_ = [0, y0 - rules, W, y1 + rules]
    if jp:
        fs = H * .2; y = box_[1] - fs * 2.3
        extra = f'<text x="{W / 2:.0f}" y="{-y:.0f}" text-anchor="middle" font-size="{fs:.0f}" letter-spacing="{fs * .6:.0f}" fill="currentColor" font-family="{JPF}">伊藤 あかり</text>'; box_[1] = y - fs * .4
    if box:
        m = H * box; x0, y0, x1, y1 = box_[0] - m * 1.3, box_[1] - m, box_[2] + m * 1.3, box_[3] + m
        rect = f'<rect x="{x0:.0f}" y="{-y1:.0f}" width="{x1 - x0:.0f}" height="{y1 - y0:.0f}" rx="{radius * (y1 - y0):.0f}" fill="currentColor"/>'
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0 - 30:.0f} {-y1 - 30:.0f} {x1 - x0 + 60:.0f} {y1 - y0 + 60:.0f}" role="img" aria-label="Akari Ito">{rect}<g fill="#fff">{g}</g>'
                + extra.replace('fill="currentColor"', 'fill="#fff"') + '</svg>')
    return SVG(g, box_, label='Akari Ito').replace('</svg>', extra + '</svg>') if extra else SVG(g, box_, label='Akari Ito')

def mast2(f, a='akari', b='ito', ls=0, lead=.86, box=0, radius=0, align='left'):
    """2行に積んだ題字"""
    g1, b1, _, w1 = run(f, a, ls, 0); h = b1[3]
    w2 = layout(f, b, ls, 0)[1]
    g2, b2, _, _ = run(f, b, ls, 0, dx=(0 if align == 'left' else (w1 - w2) / 2), dy=-h * lead)
    bb = U(b1, b2)
    if box:
        m = h * box; x0, y0, x1, y1 = bb[0] - m, bb[1] - m, bb[2] + m, bb[3] + m
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0 - 30:.0f} {-y1 - 30:.0f} {x1 - x0 + 60:.0f} {y1 - y0 + 60:.0f}" role="img" aria-label="Akari Ito">'
                f'<rect x="{x0:.0f}" y="{-y1:.0f}" width="{x1 - x0:.0f}" height="{y1 - y0:.0f}" rx="{radius * (y1 - y0):.0f}" fill="currentColor"/><g fill="#fff">{g1}{g2}</g></svg>')
    return SVG(g1 + g2, bb, label='Akari Ito')

BOUNCE = [(0, -4), (26, 3), (-10, -2), (18, 4), (0, -3), (22, 2), (-8, -4), (14, 3)]
