# 透明ガラス（平面・正面）第4版：手本の A を拡大して見た「ふちの構造」と「白い区画」を作る。
# 手本で見たこと：
#  1. ガラスは厚みのある板で、ふちに「側面の帯」が見える。帯は 外の白い線／帯の面／内の白い線 の3つでできている。
#  2. 帯の色は辺ごとに違い、同じ辺の中でも区切れて変わる：不透明な白／透ける白／暗い鋼色（まわりの光が映る）。
#  3. 面の上に、まっすぐな境目を持つ白い区画（光の板）が何枚も斜めにかかる。濃い白・うすい白・何もない所がはっきり分かれる。
#  4. 角に、横に長くのびる光。 5. 下にやわらかい影。
# 作り：字の輪郭を折れ線にし、奥の面＝消失点へ向けて少し縮めた同じ形。辺ごとに「側面の四角」を作り、辺の向きで色を決める。
import sys, re, math, random, json
sys.path.insert(0, 'tools')
import lettering_x as X, lettering_more as M

def polys(svg):
    """SVG（path transform="translate(a,b) scale(c,d)"）→ 輪郭の折れ線（y 下向き）と viewBox"""
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', svg).group(1).split()]; out = []
    for m in re.finditer(r'<path transform="translate\(([-\d.]+),([-\d.]+)\)(?: rotate\([^)]*\))? scale\(([-\d.]+),([-\d.]+)\)" d="([^"]+)"', svg):
        tx, ty, sx, sy = map(float, m.groups()[:4])
        for pl in M.flat(m.group(5), n=6):
            pts = [(tx + x * sx, ty + y * sy) for x, y in pl]
            q = [pts[0]]
            for p in pts[1:]:
                if math.hypot(p[0] - q[-1][0], p[1] - q[-1][1]) > .5: q.append(p)
            if math.hypot(q[0][0] - q[-1][0], q[0][1] - q[-1][1]) < .5: q.pop()
            out.append(q)
    return vb, out

def area(p): return sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p))) / 2
def D(p): return 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in p) + 'Z'

def glass(svg=None, depth=.02, seed=7, uid='g'):
    svg = svg or X.locked(); vb, P = polys(svg); rnd = random.Random(seed)
    x0, y0, W, H = vb; cx, cy = x0 + W / 2, y0 + H / 2
    ex, ey = H * depth * .8, -H * depth                              # 奥の面：少し右上へずらした同じ形（横の辺の帯が太く、縦の辺の帯は細い）
    back = lambda p: (p[0] + ex, p[1] + ey)
    hair = H * .0016; front = ''.join(D(p) for p in P); backd = ''.join(D([back(q) for q in p]) for p in P)
    # --- 側面の帯：辺ごとに四角。向き（外向きの法線）で色を決め、長い辺は途中で区切る
    walls = {'white': '', 'clear': '', 'steel': '', 'dark': ''}; lines = ''; gw = ''; gdefs = ''; COL = {'white': ('#ffffff', .96), 'clear': ('#ffffff', .3), 'steel': ('#5f8aa8', .85), 'dark': ('#3d5a86', .8)}
    for p in P:
        s = 1 if area(p) > 0 else -1; n = len(p); i = 0
        while i < n:
            a, b = p[i], p[(i + 1) % n]; dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy)
            if L < 1e-6: i += 1; continue
            nx, ny = s * dy / L, -s * dx / L                              # 外向きの法線（y 下向き）
            ang = math.degrees(math.atan2(-ny, nx)) % 360                 # 0=右, 90=上, 180=左, 270=下
            # まわりの光：左上に大きな白い板、右に暗い壁、下は床（中くらい）
            if 100 <= ang <= 200: base = 'white'
            elif 200 < ang <= 250 or 60 <= ang < 100: base = 'clear'
            elif 250 < ang <= 300: base = 'steel'
            elif ang < 25 or ang > 335: base = 'dark'
            else: base = 'steel' if 25 <= ang < 45 else 'clear'
            cuts = [0, 1]
            if L > H * .1:                                               # 長い辺は 2〜3 に区切り、色を入れ替える（映りこみの切れ目）
                cuts = [0, rnd.uniform(.3, .7), 1]
            for j in range(len(cuts) - 1):
                t0, t1 = cuts[j], cuts[j + 1]; p0 = (a[0] + dx * t0, a[1] + dy * t0); p1 = (a[0] + dx * t1, a[1] + dy * t1)
                tone = base if j % 2 == 0 else {'white': 'clear', 'clear': 'white', 'steel': 'white', 'dark': 'steel'}[base]
                if L * (t1 - t0) > H * .05:          # 長い帯は、端から端へ色が移る（白 → 鋼色 など）。手本の帯は平らな1色ではない
                    other = {'white': 'steel', 'clear': 'white', 'steel': 'white', 'dark': 'clear'}[tone]; gid = f'{uid}w{len(gdefs)}'
                    (c0, o0), (c1, o1) = COL[tone], COL[other]; mid = rnd.uniform(.35, .7)
                    gdefs += f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{p0[0]:.0f}" y1="{p0[1]:.0f}" x2="{p1[0]:.0f}" y2="{p1[1]:.0f}"><stop offset="0" stop-color="{c0}" stop-opacity="{o0}"/><stop offset="{mid:.2f}" stop-color="{c0}" stop-opacity="{o0}"/><stop offset="{min(.98, mid + .12):.2f}" stop-color="{c1}" stop-opacity="{o1}"/><stop offset="1" stop-color="{c1}" stop-opacity="{o1}"/></linearGradient>'
                    gw += f'<path d="{D([p0, p1, back(p1), back(p0)])}" fill="url(#{gid})"/>'
                else: walls[tone] += D([p0, p1, back(p1), back(p0)])
            i += 1
    # --- 面の上の白い区画：まっすぐな境目の斜めの板。濃さを変える
    panes = ''; diag = math.hypot(W, H)
    for (pos, wd, ang, op, grad) in [(.1, .22, -62, .6, 1), (.4, .09, -62, .34, 0), (.56, .26, -60, .52, 1), (.9, .16, -63, .58, 1), (.2, .3, -22, .22, 1), (.7, .2, -20, .16, 0)]:
        a = math.radians(ang); ux, uy = math.cos(a), math.sin(a); vx, vy = -uy, ux
        ox, oy = x0 + W * pos - vx * 0, y0 + H * .5; c0 = (ox - ux * diag, oy - uy * diag); c1 = (ox + ux * diag, oy + uy * diag); w = W * wd
        quad = [c0, c1, (c1[0] + vx * w, c1[1] + vy * w), (c0[0] + vx * w, c0[1] + vy * w)]; gid = f'{uid}p{len(panes)}'
        if grad:
            panes += (f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{c0[0]:.0f}" y1="{c0[1]:.0f}" x2="{c0[0] + vx * w:.0f}" y2="{c0[1] + vy * w:.0f}"><stop offset="0" stop-color="#fff" stop-opacity="{op}"/><stop offset="1" stop-color="#fff" stop-opacity="{op * .25:.2f}"/></linearGradient>'
                      f'<path d="{D(quad)}" fill="url(#{gid})"/>')
        else: panes += f'<path d="{D(quad)}" fill="#fff" fill-opacity="{op}"/>'
        panes += f'<path d="M{c0[0]:.0f},{c0[1]:.0f}L{c1[0]:.0f},{c1[1]:.0f}" stroke="#fff" stroke-opacity=".7" stroke-width="{hair * .8:.1f}"/>'
    # --- 角の光：左上を向いた出っぱった角
    cand = []
    for p in P:
        s = 1 if area(p) > 0 else -1; n = len(p)
        for i in range(n):
            a, b, c = p[i - 1], p[i], p[(i + 1) % n]; v1 = (b[0] - a[0], b[1] - a[1]); v2 = (c[0] - b[0], c[1] - b[1]); l1, l2 = math.hypot(*v1), math.hypot(*v2)
            if l1 < H * .012 or l2 < H * .012: continue
            turn = math.atan2(v1[0] * v2[1] - v1[1] * v2[0], v1[0] * v2[0] + v1[1] * v2[1]) * s
            if turn > .9: cand.append((-(b[0] - x0) / W * .5 - (b[1] - y0) / H + rnd.random() * .2, b))
    cand.sort(reverse=True); picks = []
    for sc, b in cand:
        if len(picks) < 4 and all(math.hypot(b[0] - q[0], b[1] - q[1]) > H * .2 for q in picks): picks.append(b)
    gl = ''
    for j, (gx, gy) in enumerate(picks):
        r = H * (.09 if j < 2 else .055); L = H * (.42 if j < 2 else .24)
        gl += (f'<ellipse cx="{gx:.0f}" cy="{gy:.0f}" rx="{L:.0f}" ry="{hair * 2.2:.1f}" fill="url(#{uid}st)"/><ellipse cx="{gx:.0f}" cy="{gy:.0f}" rx="{hair * 1.8:.1f}" ry="{L * .32:.0f}" fill="url(#{uid}st)"/>'
               f'<circle cx="{gx:.0f}" cy="{gy:.0f}" r="{r:.0f}" fill="url(#{uid}co)"/>')
    d = H * .02; pad = H * .1
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0 - pad:.0f} {y0 - pad:.0f} {W + 2 * pad:.0f} {H + 2 * pad:.0f}" role="img" aria-label="AKARI ITO"><defs>'
            f'<clipPath id="{uid}c"><path d="{front}"/></clipPath><clipPath id="{uid}all"><path d="{front}{backd}{"".join(walls.values())}" clip-rule="nonzero"/></clipPath>'
            f'<radialGradient id="{uid}co"><stop offset="0" stop-color="#fff"/><stop offset=".12" stop-color="#fff" stop-opacity=".85"/><stop offset=".4" stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="{uid}st"><stop offset="0" stop-color="#fff"/><stop offset=".25" stop-color="#fff" stop-opacity=".7"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="{uid}sg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8fb0c8"/><stop offset=".5" stop-color="#3f6f8f"/><stop offset="1" stop-color="#a9c4dc"/></linearGradient>'
            f'<linearGradient id="{uid}body" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6f9ff" stop-opacity=".5"/><stop offset=".55" stop-color="#e3ecf8" stop-opacity=".3"/><stop offset="1" stop-color="#f6f9ff" stop-opacity=".42"/></linearGradient>'
            f'<filter id="{uid}gl" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="{hair * 2.2:.1f}"/></filter><filter id="{uid}is" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="{H * .008:.1f}"/></filter>{gdefs}'
            f'<filter id="{uid}sh" x="-20%" y="-20%" width="140%" height="160%"><feGaussianBlur stdDeviation="{d * .9:.1f}"/></filter>{"".join(re.findall(r"<linearGradient id=.g?p.*?</linearGradient>", ""))}</defs>'
            f'<path d="{front}" fill="#31457e" fill-opacity=".3" transform="translate({d * .4:.1f},{d * 2.2:.1f})" filter="url(#{uid}sh)"/>'
            f'<path d="{backd}" fill="#fff" fill-opacity=".1"/>'
            f'<path d="{walls["dark"]}" fill="#4a6690" fill-opacity=".7"/><path d="{walls["steel"]}" fill="url(#{uid}sg)" fill-opacity=".8"/>'
            f'<path d="{walls["clear"]}" fill="#fff" fill-opacity=".34"/><path d="{walls["white"]}" fill="#fff" fill-opacity=".94"/>{gw}'
            f'<path d="{backd}" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="{hair:.1f}" stroke-linejoin="round"/>'
            # 面：後ろより白く冷たい「氷のような」体（手本の面ははっきり明るい）。右下の内側に、うすい青い影（厚み）
            f'<path d="{front}" fill="url(#{uid}body)"/>'
            f'<g clip-path="url(#{uid}c)"><g filter="url(#{uid}is)" transform="translate({-H * .006:.1f},{-H * .008:.1f})"><path d="{front}" fill="none" stroke="#3c5c94" stroke-opacity=".3" stroke-width="{H * .022:.1f}"/></g>{panes}</g>'
            f'<path d="{front}" fill="none" stroke="#33507e" stroke-opacity=".35" stroke-width="{hair * 2.6:.1f}" stroke-linejoin="round"/>'
            f'<path d="{front}" fill="none" stroke="#fff" stroke-opacity=".8" stroke-width="{hair * 5:.1f}" stroke-linejoin="round" filter="url(#{uid}gl)"/>'      # ふちの白い線のにじむ光
            f'<path d="{front}" fill="none" stroke="#fff" stroke-width="{hair * 2.2:.1f}" stroke-linejoin="round"/>{gl}</svg>')

if __name__ == '__main__':
    s = glass(); open(sys.argv[1] if len(sys.argv) > 1 else 'assets/logo/n1-glass.svg', 'w').write(s); print(len(s))

# ================= ほかの質感（第30案）：手本を拡大して部品を数えてから作る =================
def _base(svg):
    vb, P = polys(svg); x0, y0, W, H = vb; return vb, P, ''.join(D(p) for p in P)

def _wrap(vb, defs, body, pad=.1):
    x0, y0, W, H = vb; p = H * pad
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0 - p:.0f} {y0 - p:.0f} {W + 2 * p:.0f} {H + 2 * p:.0f}" role="img" aria-label="AKARI ITO"><defs>{defs}</defs>{body}</svg>'

def acrylic(svg=None, uid='ac', band=.009):
    """手本 Acrylic：角の丸い透明な板。①外の白いふち線 ②内側にもう1本の白い線（ふちの丸みの内がわ）③その間の帯は少し白い
    ④ふちに沿って、とぎれとぎれの強い光（点線のように）⑤面はほぼ透明で、上から下へうすい白 ⑥下に青い影と映りこみ"""
    svg = svg or X.locked(); vb, P, d = _base(svg); x0, y0, W, H = vb; w = H * band; hair = H * .0018; sh = H * .02
    defs = (f'<clipPath id="{uid}c"><path d="{d}"/></clipPath>'
            f'<linearGradient id="{uid}f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".45" stop-color="#fff" stop-opacity=".04"/><stop offset="1" stop-color="#fff" stop-opacity=".16"/></linearGradient>'
            f'<filter id="{uid}b" x="-20%" y="-20%" width="140%" height="160%"><feGaussianBlur stdDeviation="{sh * .8:.1f}"/></filter><filter id="{uid}g" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="{hair * 1.6:.1f}"/></filter>')
    dash1 = f'{H * .05:.0f} {H * .035:.0f} {H * .012:.0f} {H * .06:.0f} {H * .09:.0f} {H * .04:.0f}'; dash2 = f'{H * .006:.0f} {H * .022:.0f}'
    body = (f'<path d="{d}" fill="#2a56a8" fill-opacity=".35" transform="translate(0,{sh * 1.8:.0f})" filter="url(#{uid}b)"/>'
            f'<path d="{d}" fill="url(#{uid}f)"/>'
            f'<g clip-path="url(#{uid}c)" fill="none" stroke-linejoin="round">'
            f'<path d="{d}" stroke="#fff" stroke-opacity=".9" stroke-width="{2 * (w + hair * .9):.1f}"/>'                      # ② 内の線
            f'<path d="{d}" stroke="#3f6fc0" stroke-opacity=".5" stroke-width="{2 * w:.1f}"/>'
            f'<path d="{d}" stroke="#eaf2ff" stroke-opacity=".5" stroke-width="{2 * w * .5:.1f}"/></g>'                         # ③ 帯（外がわは少し青い＝厚みの色）
            f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{hair * 2:.1f}" stroke-linejoin="round"/>'                     # ① 外の線
            f'<g clip-path="url(#{uid}c)" fill="none" stroke="#fff" stroke-linecap="round" filter="url(#{uid}g)">'
            f'<path d="{d}" stroke-width="{w * 1.1:.1f}" stroke-dasharray="{dash1}" stroke-opacity=".95"/>'                       # ④ とぎれる光
            f'<path d="{d}" stroke-width="{w * .9:.1f}" stroke-dasharray="{dash2}" stroke-dashoffset="{H * .03:.0f}" stroke-opacity=".8"/></g>')
    return _wrap(vb, defs, body)

def prismatic(svg=None, uid='pr', seed=3):
    """手本 Prismatic：①字は不透明で、濃い紺が土台 ②そこへ虹の帯が、鋭い境目の「扇」になって何本も差す（赤→橙→黄→緑→青）
    ③扇は向きがばらばらで、白く飛んだ芯がある ④紺の所と虹の所がはっきり分かれる ⑤細い白いふち"""
    svg = svg or X.locked(); vb, P, d = _base(svg); x0, y0, W, H = vb; rnd = random.Random(seed); hair = H * .0018
    spec = ['#e8338f', '#ff5a36', '#ffb62a', '#f4ee4a', '#4fe08a', '#19c6d8', '#3a6cf0']
    defs = f'<clipPath id="{uid}c"><path d="{d}"/></clipPath><filter id="{uid}s" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="{H * .004:.1f}"/></filter>'
    defs += f'<linearGradient id="{uid}n" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#232a78"/><stop offset=".5" stop-color="#3449b8"/><stop offset="1" stop-color="#1c2466"/></linearGradient>'
    fans = ''
    for k in range(7):
        ox = x0 + W * rnd.uniform(-.1, 1.1); oy = y0 + H * (rnd.choice([-.5, 1.5])); a0 = math.atan2(y0 + H * .5 - oy, x0 + W * rnd.uniform(.05, .95) - ox); spread = rnd.uniform(.05, .11); R = H * 3
        order = spec if rnd.random() < .5 else spec[::-1]; n = len(order)
        for j, c in enumerate(order):
            a1 = a0 + spread * (j / n - .5) * 2; a2 = a0 + spread * ((j + 1) / n - .5) * 2
            fans += f'<path d="M{ox:.0f},{oy:.0f}L{ox + R * math.cos(a1):.0f},{oy + R * math.sin(a1):.0f}L{ox + R * math.cos(a2):.0f},{oy + R * math.sin(a2):.0f}Z" fill="{c}" fill-opacity="{.92 if k % 3 else .7}"/>'
        am = a0 + spread * rnd.uniform(-.2, .2)
        fans += f'<path d="M{ox:.0f},{oy:.0f}L{ox + R * math.cos(am - .006):.0f},{oy + R * math.sin(am - .006):.0f}L{ox + R * math.cos(am + .006):.0f},{oy + R * math.sin(am + .006):.0f}Z" fill="#fff" fill-opacity=".85"/>'
    body = (f'<path d="{d}" fill="#3b2f9a" fill-opacity=".28" transform="translate({H * .006:.0f},{H * .02:.0f})" filter="url(#{uid}s)"/>'
            f'<path d="{d}" fill="url(#{uid}n)"/><g clip-path="url(#{uid}c)"><g filter="url(#{uid}s)">{fans}</g></g>'
            f'<path d="{d}" fill="none" stroke="#fff" stroke-opacity=".85" stroke-width="{hair * 1.3:.1f}" stroke-linejoin="round"/>')
    return _wrap(vb, defs, body)

def resin(svg=None, uid='re', seed=5):
    """手本 Resin：①ぷっくり丸い（ふちへ向かって暗く、内側に白い光の輪）②中に琥珀色と水色の液体が、はっきりした渦の形で入っている（透明な所も残る）
    ③小さな泡 ④大きな白いつやの点 ⑤細い外の線は暖かい色 ⑥下にやわらかい影"""
    svg = svg or X.mast(X.FL('nunito', 900), 'akari ito', -30); vb, P, d = _base(svg); x0, y0, W, H = vb; rnd = random.Random(seed); hair = H * .004; r = H * .05
    bf = 1.1 / H
    defs = (f'<clipPath id="{uid}c"><path d="{d}"/></clipPath>'
            # ② 渦：ノイズを 3 色（琥珀・透明・水色）に段で分ける
            f'<filter id="{uid}sw" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency="{bf:.5f} {bf * 1.7:.5f}" numOctaves="2" seed="{seed}" result="n"/>'
            f'<feColorMatrix in="n" type="matrix" values="3.4 0 0 0 -1.2  3.4 0 0 0 -1.2  3.4 0 0 0 -1.2  0 0 0 0 1"/>'
            f'<feComponentTransfer><feFuncR type="discrete" tableValues=".96 .99 1 .98 .62 .36"/><feFuncG type="discrete" tableValues=".60 .78 .97 .96 .80 .66"/><feFuncB type="discrete" tableValues=".10 .36 .90 .97 .95 .90"/><feFuncA type="discrete" tableValues="1"/></feComponentTransfer><feGaussianBlur stdDeviation="{H * .006:.1f}"/></filter>'
            # ① ぷっくり：ぼかした字の形に光を当てる
            f'<filter id="{uid}pf" x="-10%" y="-20%" width="120%" height="140%" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="{r * .5:.1f}" result="b"/>'
            f'<feSpecularLighting in="b" surfaceScale="{r * .9:.1f}" specularConstant="1.6" specularExponent="22" lighting-color="#fff" result="s"><feDistantLight azimuth="235" elevation="52"/></feSpecularLighting><feComposite in="s" in2="SourceAlpha" operator="in"/></filter>'
            f'<filter id="{uid}in" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="{r * .22:.1f}"/></filter><filter id="{uid}sh" x="-20%" y="-20%" width="140%" height="160%"><feGaussianBlur stdDeviation="{r * .5:.1f}"/></filter>')
    bub = ''
    for _ in range(26):
        bx = x0 + W * rnd.random(); by = y0 + H * rnd.random(); br = H * rnd.uniform(.008, .028)
        bub += f'<circle cx="{bx:.0f}" cy="{by:.0f}" r="{br:.0f}" fill="#fff" fill-opacity=".22" stroke="#fff" stroke-opacity=".8" stroke-width="{hair * .5:.1f}"/><circle cx="{bx - br * .3:.0f}" cy="{by - br * .35:.0f}" r="{br * .25:.0f}" fill="#fff"/>'
    body = (f'<path d="{d}" fill="#b4691c" fill-opacity=".32" transform="translate({r * .15:.0f},{r * .7:.0f})" filter="url(#{uid}sh)"/>'
            f'<g clip-path="url(#{uid}c)"><rect x="{x0:.0f}" y="{y0:.0f}" width="{W:.0f}" height="{H:.0f}" filter="url(#{uid}sw)"/>{bub}'
            f'<g fill="none" filter="url(#{uid}in)"><path d="{d}" stroke="#8a4a10" stroke-opacity=".5" stroke-width="{r * 1.1:.1f}"/></g>'            # ふちへ向かって暗く
            f'<g fill="none" filter="url(#{uid}in)" transform="translate({-r * .12:.1f},{-r * .16:.1f})"><path d="{d}" stroke="#fff" stroke-opacity=".9" stroke-width="{r * .34:.1f}" stroke-dasharray="{H * .5:.0f} {H * .12:.0f} {H * .2:.0f} {H * .3:.0f}"/></g></g>'   # 内側の白い光の輪（とぎれる）
            f'<path d="{d}" filter="url(#{uid}pf)"/>'
            f'<path d="{d}" fill="none" stroke="#c98a45" stroke-opacity=".75" stroke-width="{hair:.1f}" stroke-linejoin="round"/>')
    return _wrap(vb, defs, body)

# ================= 透明ガラス 第6版：立体字（片側へ押し出し）ではなく、ぐるり一周の面取り =================
def glass_inset(svg=None, band=.013, seed=7, uid='g'):
    """依頼主（2026-12-03）：「不是像立体字一样的特效…只有右边有特效」。第4・5版は奥の面を右上へずらしたので、帯が片側にしか出ず、押し出した立体字に見えた。
    手本の A は、正面から見た板の**全部の辺の内側**に面取りの帯がある（左も右も上も下も、中の三角の3辺も）。帯は辺の向きで明るさが違い、角には斜めの継ぎ目の線がある。"""
    svg = svg or X.locked(); vb, P = polys(svg); rnd = random.Random(seed); x0, y0, W, H = vb; w = H * band; hair = H * .0016
    front = ''.join(D(p) for p in P); COL = {'white': ('#ffffff', .97), 'clear': ('#ffffff', .34), 'steel': ('#6f97b4', .85), 'dark': ('#45638f', .82)}
    quads = {k: '' for k in COL}; gw = ''; gdefs = ''; inner = ''; miters = ''
    for p in P:
        s = 1 if area(p) > 0 else -1; n = len(p); nin = []
        for i in range(n):
            a, b = p[i], p[(i + 1) % n]; dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1; nin.append((-s * dy / L, s * dx / L))   # 内向きの法線
        m = []
        for i in range(n):
            n1, n2 = nin[i - 1], nin[i]; bx, by = n1[0] + n2[0], n1[1] + n2[1]; bl = math.hypot(bx, by)
            if bl < 1e-6: bx, by, bl = n2[0], n2[1], 1
            bx, by = bx / bl, by / bl; c = max(.42, bx * n2[0] + by * n2[1]); m.append((p[i][0] + bx * w / c, p[i][1] + by * w / c))
            v1 = (p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]); v2 = (p[(i + 1) % n][0] - p[i][0], p[(i + 1) % n][1] - p[i][1])
            if abs(math.atan2(v1[0] * v2[1] - v1[1] * v2[0], v1[0] * v2[0] + v1[1] * v2[1])) > .5: miters += f'M{p[i][0]:.1f},{p[i][1]:.1f}L{m[i][0]:.1f},{m[i][1]:.1f}'
        inner += D(m)
        for i in range(n):
            a, b = p[i], p[(i + 1) % n]; ma, mb = m[i], m[(i + 1) % n]; L = math.hypot(b[0] - a[0], b[1] - a[1])
            if L < 1e-6: continue
            ox, oy = -nin[i][0], -nin[i][1]; ang = math.degrees(math.atan2(-oy, ox)) % 360          # 外向き：0=右 90=上 180=左 270=下
            # 明るさは辺の向きでなめらかに変わる（左上＝光のほうが 1、右下が 0）。色は 白 ↔ 灰青（手本から量った #8ea0bd〜#c9d3e6）の間
            br = .5 + .5 * math.cos(math.radians(ang - 140)); br = br * br * (3 - 2 * br); br = .08 + .92 * br
            def tone_c(b):
                b = max(0., min(1., b)); r_, g_, b_ = (int(0x62 + (0xff - 0x62) * b), int(0x84 + (0xff - 0x84) * b), int(0xa8 + (0xff - 0xa8) * b)); return f'#{r_:02x}{g_:02x}{b_:02x}', .82 + .16 * b
            q = [a, b, mb, ma]
            if L > H * .05:                          # 長い辺：端から端へ、ゆっくり明るさが移る（3〜4 段、境目はぼかす）
                gid = f'{uid}w{len(gdefs)}'; k1, k2 = rnd.uniform(.2, .45), rnd.uniform(.55, .8); v = [br + rnd.uniform(-.1, .1), br + rnd.uniform(.35, .6) * (1 if br < .5 else -1), br + rnd.uniform(-.25, .25), br + rnd.uniform(-.1, .1)]
                stops = ''.join(f'<stop offset="{o:.2f}" stop-color="{tone_c(x)[0]}" stop-opacity="{tone_c(x)[1]:.2f}"/>' for o, x in zip((0, k1, k2, 1), v))
                gdefs += f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{b[0]:.0f}" y2="{b[1]:.0f}">{stops}</linearGradient>'; gw += f'<path d="{D(q)}" fill="url(#{gid})"/>'
            else:
                c_, o_ = tone_c(br); gw += f'<path d="{D(q)}" fill="{c_}" fill-opacity="{o_:.2f}"/>'
            cuts = []
            for j in range(len(cuts) - 1):
                t0, t1 = cuts[j], cuts[j + 1]; lerp = lambda u, v, t: (u[0] + (v[0] - u[0]) * t, u[1] + (v[1] - u[1]) * t)
                q = [lerp(a, b, t0), lerp(a, b, t1), lerp(ma, mb, t1), lerp(ma, mb, t0)]
                tone = base if j == 0 else {'white': 'clear', 'clear': 'white', 'steel': 'white', 'dark': 'steel'}[base]
                if L * (t1 - t0) > H * .06:
                    other = {'white': 'steel', 'clear': 'white', 'steel': 'white', 'dark': 'clear'}[tone]; gid = f'{uid}w{len(gdefs)}'; (c0, o0), (c1, o1) = COL[tone], COL[other]; mid = rnd.uniform(.4, .75)
                    gdefs += f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{q[0][0]:.0f}" y1="{q[0][1]:.0f}" x2="{q[1][0]:.0f}" y2="{q[1][1]:.0f}"><stop offset="{mid:.2f}" stop-color="{c0}" stop-opacity="{o0}"/><stop offset="{min(.99, mid + .1):.2f}" stop-color="{c1}" stop-opacity="{o1}"/></linearGradient>'
                    gw += f'<path d="{D(q)}" fill="url(#{gid})"/>'
                else: quads[tone] += D(q)
    diag = math.hypot(W, H); panes = ''
    for k, (pos, wd, ang, op, grad) in enumerate([(.02, .34, -64, .62, 1), (.5, .3, -60, .46, 1), (.86, .22, -66, .54, 1)]):
        a = math.radians(ang); ux, uy = math.cos(a), math.sin(a); vx, vy = -uy, ux; ox, oy = x0 + W * pos, y0 + H * .5
        c0 = (ox - ux * diag, oy - uy * diag); c1 = (ox + ux * diag, oy + uy * diag); ww = W * wd; quad = [c0, c1, (c1[0] + vx * ww, c1[1] + vy * ww), (c0[0] + vx * ww, c0[1] + vy * ww)]
        if grad:
            gdefs += f'<linearGradient id="{uid}p{k}" gradientUnits="userSpaceOnUse" x1="{c0[0]:.0f}" y1="{c0[1]:.0f}" x2="{c0[0] + vx * ww:.0f}" y2="{c0[1] + vy * ww:.0f}"><stop offset="0" stop-color="#fff" stop-opacity="{op}"/><stop offset="1" stop-color="#fff" stop-opacity="{op * .2:.2f}"/></linearGradient>'
            panes += f'<path d="{D(quad)}" fill="url(#{uid}p{k})"/>'
        else: panes += f'<path d="{D(quad)}" fill="#fff" fill-opacity="{op}"/>'
        panes += f'<path d="M{c0[0]:.0f},{c0[1]:.0f}L{c1[0]:.0f},{c1[1]:.0f}" stroke="#fff" stroke-opacity=".45" stroke-width="{hair * .8:.1f}"/>'
    cand = []
    for p in P:
        s = 1 if area(p) > 0 else -1; n = len(p)
        for i in range(n):
            a, b, c = p[i - 1], p[i], p[(i + 1) % n]; v1 = (b[0] - a[0], b[1] - a[1]); v2 = (c[0] - b[0], c[1] - b[1])
            if math.hypot(*v1) < H * .012 or math.hypot(*v2) < H * .012: continue
            if math.atan2(v1[0] * v2[1] - v1[1] * v2[0], v1[0] * v2[0] + v1[1] * v2[1]) * s > .9: cand.append((-(b[0] - x0) / W * .5 - (b[1] - y0) / H + rnd.random() * .2, b))
    cand.sort(reverse=True); picks = []
    for sc, b in cand:
        if len(picks) < 2 and all(math.hypot(b[0] - q[0], b[1] - q[1]) > H * .2 for q in picks): picks.append(b)
    gl = ''.join(f'<ellipse cx="{gx:.0f}" cy="{gy:.0f}" rx="{H * .11:.0f}" ry="{hair * 1.4:.1f}" fill="url(#{uid}st)" opacity=".7"/><ellipse cx="{gx:.0f}" cy="{gy:.0f}" rx="{hair * 1.8:.1f}" ry="{H * .04:.0f}" fill="url(#{uid}st)" opacity=".6"/><circle cx="{gx:.0f}" cy="{gy:.0f}" r="{H * .028:.0f}" fill="url(#{uid}co)" opacity=".75"/>' for j, (gx, gy) in enumerate(picks))
    d = H * .02; pad = H * .1
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0 - pad:.0f} {y0 - pad:.0f} {W + 2 * pad:.0f} {H + 2 * pad:.0f}" role="img" aria-label="AKARI ITO"><defs><clipPath id="{uid}c"><path d="{front}"/></clipPath>'
            f'<radialGradient id="{uid}co"><stop offset="0" stop-color="#fff"/><stop offset=".12" stop-color="#fff" stop-opacity=".85"/><stop offset=".4" stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="{uid}st"><stop offset="0" stop-color="#fff"/><stop offset=".25" stop-color="#fff" stop-opacity=".7"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="{uid}body" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6f9ff" stop-opacity=".42"/><stop offset=".55" stop-color="#e3ecf8" stop-opacity=".22"/><stop offset="1" stop-color="#f6f9ff" stop-opacity=".36"/></linearGradient>'
            f'<filter id="{uid}gl" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="{hair * 2.2:.1f}"/></filter><filter id="{uid}sh" x="-20%" y="-20%" width="140%" height="160%"><feGaussianBlur stdDeviation="{d * .9:.1f}"/></filter>{gdefs}<linearGradient id="{uid}pg" x1="0" y1="0" x2=".25" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".45" stop-color="#aaa"/><stop offset=".8" stop-color="#3a3a3a"/><stop offset="1" stop-color="#888"/></linearGradient><mask id="{uid}pm" maskUnits="userSpaceOnUse" x="{x0:.0f}" y="{y0:.0f}" width="{W:.0f}" height="{H:.0f}"><rect x="{x0:.0f}" y="{y0:.0f}" width="{W:.0f}" height="{H:.0f}" fill="url(#{uid}pg)"/></mask></defs>'
            f'<path d="{front}" fill="#31457e" fill-opacity=".28" transform="translate({d * .3:.1f},{d * 2:.1f})" filter="url(#{uid}sh)"/>'
            f'<path d="{front}" fill="url(#{uid}body)"/><g clip-path="url(#{uid}c)"><g mask="url(#{uid}pm)">{panes}</g>'
            f'<path d="{quads["dark"]}" fill="{COL["dark"][0]}" fill-opacity="{COL["dark"][1]}"/><path d="{quads["steel"]}" fill="{COL["steel"][0]}" fill-opacity="{COL["steel"][1]}"/><path d="{quads["clear"]}" fill="#fff" fill-opacity=".34"/><path d="{quads["white"]}" fill="#fff" fill-opacity=".97"/>{gw}'
            f'<path d="{inner}" fill="none" stroke="#fff" stroke-opacity=".9" stroke-width="{hair * 1.2:.1f}" stroke-linejoin="round"/><path d="{miters}" stroke="#fff" stroke-opacity=".9" stroke-width="{hair:.1f}"/></g>'
            f'<path d="{front}" fill="none" stroke="#fff" stroke-opacity=".18" stroke-width="{hair * 3:.1f}" stroke-linejoin="round" filter="url(#{uid}gl)"/><path d="{front}" fill="none" stroke="#fff" stroke-width="{hair * 1.5:.1f}" stroke-linejoin="round"/>{gl}</svg>')
