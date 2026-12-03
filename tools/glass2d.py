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
    for m in re.finditer(r'<path transform="translate\(([-\d.]+),([-\d.]+)\) scale\(([-\d.]+),([-\d.]+)\)" d="([^"]+)"', svg):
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

def glass(svg=None, depth=.012, seed=7, uid='g'):
    svg = svg or X.locked(); vb, P = polys(svg); rnd = random.Random(seed)
    x0, y0, W, H = vb; cx, cy = x0 + W / 2, y0 + H / 2
    ex, ey = H * depth * .72, -H * depth                              # 奥の面：少し右上へずらした同じ形（横の辺の帯が太く、縦の辺の帯は細い）
    back = lambda p: (p[0] + ex, p[1] + ey)
    hair = H * .0016; front = ''.join(D(p) for p in P); backd = ''.join(D([back(q) for q in p]) for p in P)
    # --- 側面の帯：辺ごとに四角。向き（外向きの法線）で色を決め、長い辺は途中で区切る
    walls = {'white': '', 'clear': '', 'steel': '', 'dark': ''}; lines = ''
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
                walls[tone] += D([p0, p1, back(p1), back(p0)])
            i += 1
    # --- 面の上の白い区画：まっすぐな境目の斜めの板。濃さを変える
    panes = ''; diag = math.hypot(W, H)
    for (pos, wd, ang, op, grad) in [(.18, .14, -62, .62, 1), (.47, .06, -62, .3, 0), (.6, .2, -60, .46, 1), (.9, .1, -63, .6, 1), (.3, .16, -24, .2, 0)]:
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
        r = H * (.05 if j < 2 else .032); L = H * (.34 if j < 2 else .18)
        gl += (f'<ellipse cx="{gx:.0f}" cy="{gy:.0f}" rx="{L:.0f}" ry="{hair * 2.2:.1f}" fill="url(#{uid}st)"/><ellipse cx="{gx:.0f}" cy="{gy:.0f}" rx="{hair * 1.8:.1f}" ry="{L * .32:.0f}" fill="url(#{uid}st)"/>'
               f'<circle cx="{gx:.0f}" cy="{gy:.0f}" r="{r:.0f}" fill="url(#{uid}co)"/>')
    d = H * .02; pad = H * .1
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0 - pad:.0f} {y0 - pad:.0f} {W + 2 * pad:.0f} {H + 2 * pad:.0f}" role="img" aria-label="AKARI ITO"><defs>'
            f'<clipPath id="{uid}c"><path d="{front}"/></clipPath><clipPath id="{uid}all"><path d="{front}{backd}{"".join(walls.values())}" clip-rule="nonzero"/></clipPath>'
            f'<radialGradient id="{uid}co"><stop offset="0" stop-color="#fff"/><stop offset=".12" stop-color="#fff" stop-opacity=".85"/><stop offset=".4" stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="{uid}st"><stop offset="0" stop-color="#fff"/><stop offset=".25" stop-color="#fff" stop-opacity=".7"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="{uid}sg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8fb0c8"/><stop offset=".5" stop-color="#3f6f8f"/><stop offset="1" stop-color="#a9c4dc"/></linearGradient>'
            f'<filter id="{uid}sh" x="-20%" y="-20%" width="140%" height="160%"><feGaussianBlur stdDeviation="{d * .9:.1f}"/></filter>{"".join(re.findall(r"<linearGradient id=.g?p.*?</linearGradient>", ""))}</defs>'
            f'<path d="{front}" fill="#31457e" fill-opacity=".3" transform="translate({d * .4:.1f},{d * 2.2:.1f})" filter="url(#{uid}sh)"/>'
            f'<path d="{backd}" fill="#fff" fill-opacity=".1"/>'
            f'<path d="{walls["dark"]}" fill="#4a6690" fill-opacity=".7"/><path d="{walls["steel"]}" fill="url(#{uid}sg)" fill-opacity=".8"/>'
            f'<path d="{walls["clear"]}" fill="#fff" fill-opacity=".34"/><path d="{walls["white"]}" fill="#fff" fill-opacity=".94"/>'
            f'<path d="{backd}" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="{hair:.1f}" stroke-linejoin="round"/>'
            f'<path d="{front}" fill="#fff" fill-opacity=".1"/><g clip-path="url(#{uid}c)">{panes}</g>'
            f'<path d="{front}" fill="none" stroke="#33507e" stroke-opacity=".35" stroke-width="{hair * 2.6:.1f}" stroke-linejoin="round"/>'
            f'<path d="{front}" fill="none" stroke="#fff" stroke-width="{hair * 1.4:.1f}" stroke-linejoin="round"/>{gl}</svg>')

if __name__ == '__main__':
    s = glass(); open(sys.argv[1] if len(sys.argv) > 1 else 'assets/logo/n1-glass.svg', 'w').write(s); print(len(s))
