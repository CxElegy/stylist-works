# 第13案：方向を増やす。筆記体（一本線・銅版・筆）と、ステンシル。
# 筆記体は土台の字に、t の横棒を「長い一筆の飾り」に作り変えて足す（横棒そのものが伸びて、語の下へ回りこむ）。
import sys, math
sys.path.insert(0, 'tools')
from catlogo import Face
from catlogo5 import contours
from catlogo8 import scan
from lettering import stroke, layout

A = 'assets/fonts/art/'
def face(n, w=400): return Face(f'{A}{n}-latin-{w}-normal.woff2')

def tbar(f, pos, text):
    """t の横棒の左右の端（全体の座標）"""
    i = text.index('t'); x = pos[i][0]; b = pos[i][1]['b']
    pts = [p for c in contours(f, 't') for p in c['pts'] if p[1] > b[1] + (b[3] - b[1]) * .45]
    l = min(pts, key=lambda p: p[0]); r = max(pts, key=lambda p: p[0])
    ly = [p[1] for p in pts if p[0] < l[0] + 40]; ry = [p[1] for p in pts if p[0] > r[0] - 40]
    return (x + l[0], (max(ly) + min(ly)) / 2), (x + r[0], (max(ry) + min(ry)) / 2)

def script(name, text='Akari Ito', th=30, tk=None, sp=1.0, mode='under', left=.9, right=.7, drop=.34, taper=True, w=400, rot=0):
    f = face(name, w); em = f.g('o')['b'][3] - f.g('o')['b'][1]         # 小文字の高さを物差しにする
    pos, W = layout(f, text, 0, f.g('i')['adv'] * sp)
    bs = [p[1]['b'] for p in pos if p]; top = max(b[3] for b in bs); bot = min(b[1] for b in bs)
    l, r = tbar(f, pos, text); tk = tk or th
    dx, dy = r[0] - l[0], r[1] - l[1]; m = math.hypot(dx, dy); u = (dx / m, dy / m)
    yc = (l[1] + r[1]) / 2 - th * .5 if False else None
    # 横棒の中心線：端の点は棒の上か下のふちなので、太さの半分だけ内側へ
    mid = lambda p: (p[0], p[1])
    a0 = (l[0] - u[0] * em * left, l[1] - u[1] * em * left - 0); a1 = (r[0] + u[0] * em * right, r[1] + u[1] * em * right)
    segs = [(a0, (a0[0] + u[0] * 100, a0[1] + u[1] * 100), (a1[0] - u[0] * 100, a1[1] - u[1] * 100), a1)]
    add = ''; ymin = bot
    if mode == 'bar':
        wd = lambda s: th * (0.25 + 0.75 * math.sin(math.pi * s) ** .5) if taper else th
        add = stroke(segs, wd, n=40)
    else:
        # 最後の o の底から出て、右下で折り返し、語の下を左へ戻る尾（手本：Neil's・Roam・Piccola Noce）
        io = len(text) - 1; ob = pos[io][1]['b']; s0 = (pos[io][0] + (ob[0] + ob[2]) / 2 + em * .05, ob[1] + th * .6)
        yu = min(bot, 0) - em * drop
        c = (W + em * .28, (s0[1] + yu) / 2)
        e = (pos[0][0] + em * .5, yu - em * .02)
        segs = [(s0, (s0[0] + em * .22, s0[1] - em * .04), (c[0], c[1] + em * .16), c),
                (c, (c[0], c[1] - em * .22), (W - em * .3, yu + em * .04), (W - em * .9, yu + em * .03)),
                ((W - em * .9, yu + em * .03), (W - em * 1.8, yu + em * .02), (e[0] + em * 1.2, e[1] + em * .12), e)]
        def wd(s):
            if not taper: return th
            if s < .3: return th
            t = (s - .3) / .7; return max(th * .35, th + (tk - th) * math.sin(math.pi * t) ** 1.1 - th * .65 * t ** 4)
        add = stroke(segs, wd, n=40); ymin = min(bot, yu - em * .15); a1 = (W + em * .3, 0); a0 = (pos[0][0], 0)
    gl = ''.join(f'<path transform="translate({p[0]:.1f},0) scale(1,-1)" d="{p[1]["d"]}"/>' for p in pos if p)
    x0 = min(a0[0], pos[0][0] + bs[0][0]) - em * .15; x1 = max(W, a1[0]) + em * .15
    vw = x1 - x0; vh = top - ymin + em * .3; ex = abs(math.sin(math.radians(rot))) * vw * .5
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.0f} {-top - em * .15 - ex:.0f} {vw:.0f} {vh + 2 * ex:.0f}" role="img" aria-label="Akari Ito">'
            f'<g fill="currentColor" transform="rotate({-rot} {x0 + vw / 2:.0f} {-top + vh / 2:.0f})">{gl}{add}</g></svg>')

INV = True
def flat(d, n=10):
    """字の輪郭（SVG の d）を、細かい折れ線の輪に直す"""
    from fontTools.svgLib.path import parse_path
    from fontTools.pens.recordingPen import RecordingPen
    from fontTools.pens.basePen import decomposeQuadraticSegment
    from lettering import bez
    rp = RecordingPen(); parse_path(d, rp); out = []; cur = []
    for op, a in rp.value:
        if op == 'moveTo': cur = [a[0]]
        elif op == 'lineTo': cur.append(a[0])
        elif op == 'curveTo': p0 = cur[-1]; cur += [bez(p0, a[0], a[1], a[2], i / n) for i in range(1, n + 1)]
        elif op == 'qCurveTo':
            for c1, p1 in decomposeQuadraticSegment(a):
                p0 = cur[-1]; cur += [((1 - t) ** 2 * p0[0] + 2 * t * (1 - t) * c1[0] + t * t * p1[0], (1 - t) ** 2 * p0[1] + 2 * t * (1 - t) * c1[1] + t * t * p1[1]) for t in [i / n for i in range(1, n + 1)]]
        elif op in ('closePath', 'endPath'):
            if len(cur) > 2: out.append(cur)
            cur = []
    return out

def stencil(text='AKARI ITO', font='gloock', r=11, ls=60, sp=380, scale=.5, w=400):
    """ステンシル（手本：Meredith Liberty）：細い線を全部消して、太い所だけを残す。字を大きく描いて「細い所が消えるまで削って戻す」→ 輪郭に戻す"""
    from PIL import Image, ImageDraw, ImageFilter
    import numpy as np, potrace
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    f = face(font); pos, W = layout(f, text, ls, sp); bs = [p[1]['b'] for p in pos if p]; top = max(b[3] for b in bs); bot = min(b[1] for b in bs)
    pad = 40; w, h = int((W + 2 * pad) * scale), int((top - bot + 2 * pad) * scale)
    im = Image.new('L', (w, h), 0); d = ImageDraw.Draw(im)
    from lettering import bez
    for p in pos:
        if not p: continue
        for poly in flat(p[1]['d']):
            layer = Image.new('L', (w, h), 0); ld = ImageDraw.Draw(layer)
            ld.polygon([((p[0] + x + pad) * scale, (top - y + pad) * scale) for x, y in poly], fill=255)
            im = Image.fromarray(np.bitwise_xor(np.array(im), np.array(layer)))
    from scipy import ndimage as ndi
    a = np.array(im) > 127; rr = r * scale
    er = ndi.distance_transform_edt(a) > rr; op = ndi.distance_transform_edt(~er) <= rr
    op = ndi.gaussian_filter(op.astype(float), 1.0) > .5
    bm = potrace.Bitmap(~op if INV else op); pl = bm.trace(turdsize=20, alphamax=1.1, opttolerance=.4); dd = ''
    for c in pl:
        s = c.start_point; dd += f'M{s.x / scale:.1f},{s.y / scale:.1f}'
        for sg in c.segments:
            if sg.is_corner: dd += f'L{sg.c.x / scale:.1f},{sg.c.y / scale:.1f}L{sg.end_point.x / scale:.1f},{sg.end_point.y / scale:.1f}'
            else: dd += f'C{sg.c1.x / scale:.1f},{sg.c1.y / scale:.1f} {sg.c2.x / scale:.1f},{sg.c2.y / scale:.1f} {sg.end_point.x / scale:.1f},{sg.end_point.y / scale:.1f}'
        dd += 'Z'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W + 2 * pad:.0f} {top - bot + 2 * pad:.0f}" role="img" aria-label="AKARI ITO"><path fill="currentColor" fill-rule="evenodd" d="{dd}"/></svg>'

V = [('M1', lambda: script('sacramento', 'Akari Ito', th=38, taper=False)),
     ('M2', lambda: script('sacramento', 'akari ito', th=38, taper=False, mode='bar', left=1.3, right=1.1)),
     ('M3', lambda: script('petit-formal-script', 'Akari Ito', th=16, tk=16, taper=False)),
     ('C1', lambda: script('pinyon-script', 'Akari Ito', th=14, tk=70)),
     ('C2', lambda: script('herr-von-muellerhoff', 'Akari Ito', th=12, tk=60)),
     ('C3', lambda: script('pinyon-script', 'akari ito', th=14, mode='bar', left=1.6, right=1.4)),
     ('B1', lambda: script('mr-dafoe', 'Akari Ito', th=50, tk=130)),
     ('B2', lambda: script('playball', 'Akari Ito', th=30, tk=110)),
     ('S1', lambda: stencil()),
     ('S2', lambda: stencil('akari ito', ls=30, sp=300)),
     ('S3', lambda: stencil('AKARI ITO', r=8, ls=120, sp=460))]
if __name__ == '__main__':
    S = '/tmp/claude-0/-home-user/8e9b0926-5715-5300-8555-ac6cfd5ef825/scratchpad/'; h = ''
    for n, fn in V:
        try: h += f'<div style="display:inline-block;width:470px;margin:8px;font:12px sans-serif;vertical-align:top">{n}<div style="height:200px">{fn().replace("<svg ", "<svg style=\'width:100%;height:100%\' ")}</div></div>'
        except Exception as e: print(n, 'ERR', repr(e))
    open(S + 'more.html', 'w').write('<body style="background:#fff;color:#111">' + h)
