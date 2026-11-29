# 「AKARI ITO」専用のレタリング（既製の書体をそのまま使わず、字の一部を作り変える）。
# 土台の字の輪郭に、自分で設計した線を足す：長く伸ばした足（払い）、横棒の延長、玉の止め、など。
# 払いは「中心線（3次ベジェ）＋場所ごとの太さ」から輪郭を作る。太さは土台の書体の太い線・細い線に合わせる。
import math, sys
sys.path.insert(0, 'tools')
from catlogo import Face
from catlogo5 import contours

def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return (u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0],
            u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1])

def stroke(segs, width, n=28, ball=0):
    """segs: [(p0,p1,p2,p3), ...] つながった3次ベジェ（y は上向き）。width(s): 全体の 0..1 の位置 s での太さ。ball: 終わりの玉の半径"""
    pts = []
    for k, sg in enumerate(segs):
        for i in range(n + (1 if k == len(segs) - 1 else 0)):
            pts.append(bez(*sg, i / n))
    L, R = [], []; m = len(pts)
    for i, p in enumerate(pts):
        a = pts[max(0, i - 1)]; b = pts[min(m - 1, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1
        nx, ny = -dy / d, dx / d; w = width(i / (m - 1)) / 2
        L.append((p[0] + nx * w, p[1] + ny * w)); R.append((p[0] - nx * w, p[1] - ny * w))
    d = 'M' + 'L'.join(f'{x:.1f},{-y:.1f}' for x, y in L + R[::-1]) + 'Z'
    out = f'<path d="{d}"/>'
    if ball: out += f'<circle cx="{pts[-1][0]:.1f}" cy="{-pts[-1][1]:.1f}" r="{ball:.1f}"/>'
    return out

def layout(f, text, ls, space):
    x = 0; pos = []
    for ch in text:
        if ch == ' ': pos.append(None); x += space; continue
        g = f.g(ch); pos.append((x, g, ch)); x += g['adv'] + ls
    return pos, x - ls

def glyphs(pos, skip=()):
    return ''.join(f'<path transform="translate({p[0]:.1f},0) scale(1,-1)" d="{p[1]["d"]}"/>' for i, p in enumerate(pos) if p and i not in skip)

def svg(inner, w, cap, up=1.25, down=.55, left=.1, right=.1, defs=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-cap * left:.0f} {-cap * up:.0f} {w + cap * (left + right):.0f} {cap * (up + down):.0f}" role="img" aria-label="AKARI ITO"><defs>{defs}</defs><g fill="currentColor">{inner}</g></svg>'

def foot(f, pos, i, cap):
    """i 番目の字（K・R）の右下の足先の位置"""
    x, g, ch = pos[i]; pts = [p for c in contours(f, ch) for p in c['pts'] if p[1] < cap * .12]
    return x + max(p[0] for p in pts), 0

# ------------------------------------------------------------------ 第9案：専用レタリングの案
def weights(f, cap):
    """土台の書体の太い線（I の幅）と細い線（T の横棒の厚み）"""
    from catlogo8 import scan
    s = scan(f, 'I', cap * .5); tk = s[-1] - s[0]
    ys = sorted(set(round(p[1]) for c in contours(f, 'T') for p in c['pts'] if p[1] > cap * .7))
    th = max(cap * .02, (ys[-1] - ys[-2]) if len(ys) > 1 else cap * .04)
    return tk, th

def swell(tk, th, peak=.8):
    """払いの太さ：細く始まり、ふくらんで、細く終わる"""
    return lambda s: th + (tk * peak - th) * (max(0, math.sin(math.pi * min(1, s * 1.25))) ** 1.3 if s < .8 else 0)

def tail_from(f, pos, i, x1, cap, tk, th, depth=.46, lift=.1, peak=.8):
    """i 番目の字（K・R）の足先から、x1 まで下をくぐって、先が上へ巻く払い（猫のしっぽ）"""
    x0, y0 = foot(f, pos, i, cap)
    a = (x0 - tk * .5, y0 + cap * .02); m = (x1 - cap * .15, -cap * depth * .48); e = (x1 - cap * .02, cap * lift)
    segs = [(a, (x0 + cap * .5, -cap * depth * .92), (x1 - cap * 1.0, -cap * depth * 1.08), m),
            (m, (x1 + cap * .1, -cap * depth * .3), (x1 + cap * .14, cap * (lift - .06)), e)]
    return stroke(segs, swell(tk, th, peak), ball=th * 1.9)

def roof(pos, cap, th, i0, i1, over=.3, curl=.2):
    """T の横棒を左右へ伸ばした屋根。右の先は下へ巻いて玉で止まる"""
    xa = pos[i0][0] + pos[i0][1]['b'][0] - cap * .05; xb = pos[i1][0] + pos[i1][1]['b'][2] + cap * over; y = cap - th / 2
    segs = [((xa, y), (xa + cap * .5, y), (xb - cap * .6, y), (xb - cap * .25, y)), ((xb - cap * .25, y), (xb - cap * .05, y), (xb, y - cap * curl * .4), (xb - cap * .03, y - cap * curl))]
    return stroke(segs, lambda s: th, ball=th * 1.9)

def build():
    from catlogo8 import notch
    A = 'assets/fonts/art/'
    abril = Face(A + 'abril-fatface-latin-400-normal.woff2'); play = Face(A + 'playfair-display-latin-900-normal.woff2'); yes = Face(A + 'yeseva-one-latin-400-normal.woff2'); rozha = Face(A + 'rozha-one-latin-400-normal.woff2')
    T = 'AKARI ITO'
    def make(f, ls, sp, fn, **kw):
        def go(uid):
            pos, w = layout(f, T, ls, sp); cap = f.g('I')['b'][3]; tk, th = weights(f, cap)
            extra, cuts, box = fn(f, pos, w, cap, tk, th)
            defs = ''; g = glyphs(pos)
            if cuts:
                defs = f'<mask id="{uid}" maskUnits="userSpaceOnUse" x="-5000" y="-5000" width="30000" height="10000"><rect x="-5000" y="-5000" width="30000" height="10000" fill="#fff"/>{"".join(cuts)}</mask>'
                g = f'<g mask="url(#{uid})">{g}</g>'
            return svg(g + extra, w, cap, defs=defs, **box)
        return go
    def m1(f, pos, w, cap, tk, th): return tail_from(f, pos, 3, w + cap * .08, cap, tk, th), None, dict(right=.3)
    def m2(f, pos, w, cap, tk, th): return tail_from(f, pos, 1, pos[4][0] + pos[4][1]['b'][2] + cap * .12, cap, tk, th, depth=.42), None, {}
    def m3(f, pos, w, cap, tk, th): return roof(pos, cap, th, 6, 8), None, dict(right=.45, down=.12)
    def m4(f, pos, w, cap, tk, th): return tail_from(f, pos, 3, w + cap * .08, cap, tk, th), notch(f, 7, 'r', 1.5, .2, .12)(pos, cap), dict(right=.3)
    def m5(f, pos, w, cap, tk, th): return tail_from(f, pos, 3, w + cap * .08, cap, tk, th, peak=.6) + roof(pos, cap, th, 6, 8, over=.22, curl=.16), None, dict(right=.4)
    def m6(f, pos, w, cap, tk, th): return tail_from(f, pos, 1, w + cap * .08, cap, tk, th, depth=.52, peak=.7), None, dict(right=.3, down=.62)
    return [('M1', 'R の足が、しっぽの払いに', 'R の足を長く伸ばして、ITO の下をくぐらせ、先を玉で巻き上げる。猫は描かず、しっぽだけ。', make(abril, 30, 300, m1)),
            ('M2', 'K の足が払いに', 'K の足が AKARI の下をくぐる、短い払い。', make(abril, 30, 300, m2)),
            ('M3', 'T の横棒が屋根に', 'T の横棒を左右へ伸ばして I と O にかけ、右の先を巻いて玉で止める。音符のような止め。', make(abril, 30, 300, m3)),
            ('M4', 'しっぽ（R の払い）＋ 顔（T の切れ込み）', 'M1 の払いに、T の切れ込みの猫の横顔を合わせた。顔としっぽが離れた所にあり、ITO の後ろに体が隠れている見立て。', make(abril, 30, 300, m4)),
            ('M5', '払い＋屋根', 'R の払いと T の屋根の両方。上下の線で ITO を囲む。', make(play, 26, 300, m5)),
            ('M6', 'K から名前全体をくぐる長い払い', 'K の足から、名前の終わりまで一本でくぐる長い払い。', make(yes, 30, 300, m6))]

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
.row{{display:grid;grid-template-columns:1fr 1fr;gap:8px}}
.small,.dark{{display:flex;align-items:center;justify-content:center;padding:12px;min-height:72px;border:1px solid var(--line)}}
.small svg,.dark svg{{display:block;height:40px;width:auto;max-width:100%}}.dark{{background:#111;color:#f3eee3;border-color:#111}}
.src{{margin-top:32px;font-size:12px;color:var(--mute)}}
</style></head><body><main>
<h1>AKARI ITO 専用レタリング案（第9案）</h1>
<p class="lead">既製の書体をそのまま使うのをやめ、字の一部を作り変えました。土台はディドン（雑誌の題字の書体）で、そこに<strong>この名前だけの線</strong>を足しています：長く伸ばした足の払い、横棒の屋根、玉の止め。払いの太さは、土台の太い線・細い線に合わせてあります。<!--{stamp}--></p>
<div class="grid">{cards}</div>
<p class="src">払い・屋根・玉の止めは、このロゴのために設計した線です。土台の字：Abril Fatface・Playfair Display・Yeseva One（SIL OFL）。M4 の猫の横顔はパブリックドメインの影絵から。前の案：<a href="logo-8.html">第8案（H1〜H10）</a>・<a href="logo-7.html">第7案（G1〜G5）</a>。書体の見本：<a href="fonts.html">28種</a>。</p>
</main></body></html>'''

if __name__ == '__main__':
    import time
    stamp = 'v9-' + time.strftime('%H%M%S')
    cards = ''.join(f'<section class="card"><header><b>{i}</b><h2>{n}</h2><p>{d}</p></header><div class="big">{fn(i.lower() + "a")}</div><div class="row"><div class="small">{fn(i.lower() + "b")}</div><div class="dark">{fn(i.lower() + "c")}</div></div></section>' for i, n, d, fn in build())
    open('logo.html', 'w').write(PAGE.format(cards=cards, stamp=stamp)); print(stamp)
