# 第17案：ロゴ全体をひとつの形として作る（手本：小红书「品牌专属视觉符号｜LOGO设计」＝ MOKU・川一三木・PEBOTO・Hair・Q.M WORLD）。
# 学んだこと：同じ太さの一本線／直線・円・45°だけ／字を簡単にする（A の横棒を取る、K の幹と「く」を離す）／四角いマス目に並べる／余白を広く。
# 字は書体を使わず、骨格（線）から自分で組む。座標は 1 マス = 100、y は下向き。
import math

def G(ch, v=0):
    """字の骨格：(path の d, 幅)。v は別の形"""
    if ch == 'A':
        if v == 1: return 'M0,100L50,0L100,100M27,64H73', 100       # 横棒あり
        if v == 2: return 'M0,100L50,0L100,100M50,58V100', 100      # 中に I（AI の印）
        return 'M0,100L50,0L100,100', 100                            # 横棒なし
    if ch == 'K':
        if v == 1: return 'M0,0V100M80,0L0,50L80,100', 80           # つながる K
        return 'M0,0V100M84,0L30,50L84,100', 84                      # 幹と「く」を離す
    if ch == 'R':
        if v == 1: return 'M0,100V0H50A28,28 0 0 1 50,56H0M44,56L80,100', 80
        return 'M0,100V0H48A29,29 0 0 1 48,58H22M48,58L78,100', 78
    if ch == 'I': return 'M0,0V100', 0
    if ch == 'T': return 'M0,0H90M45,0V100', 90
    if ch == 'O': return 'M50,0A50,50 0 1 1 49.9,0Z', 100
    if ch == '.': return None, 0

def row(text, gap=46, v={}, x0=0, y0=0, k=1.0):
    """1行に並べる。戻り値：[(d, x, y, k)], 幅"""
    out = []; x = x0
    for i, ch in enumerate(text):
        if ch == ' ': x += gap * 1.6 * k; continue
        d, w = G(ch, v.get(ch, 0)); out.append((d, x, y0, k)); x += (w + gap) * k
    return out, x - gap * k - x0

def draw(parts, sw, cap='butt', join='miter'):
    return ''.join(f'<path transform="translate({x:.1f},{y:.1f}) scale({k:.3f})" d="{d}" stroke-width="{sw / k:.2f}"/>' for d, x, y, k in parts)

def svg(inner, box, sw, pad=24, cap='butt', join='miter', extra=''):
    x0, y0, x1, y1 = box
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0 - pad:.0f} {y0 - pad:.0f} {x1 - x0 + 2 * pad:.0f} {y1 - y0 + 2 * pad:.0f}" role="img" aria-label="AKARI ITO">'
            f'<g fill="none" stroke="currentColor" stroke-linecap="{cap}" stroke-linejoin="{join}">{inner}</g>{extra}</svg>')

def one_line(sw=9, gap=46, cap='butt', v={}):
    p, w = row('AKARI ITO', gap, v); return svg(draw(p, sw), [0, 0, w, 100], sw, cap=cap, join='round' if cap == 'round' else 'miter')

def two_rows(sw=9, cap='butt', v={}, frame=False, lead=64):
    """AKARI / ITO。2行の幅をそろえる（ITO は字の間を広げる）"""
    p1, w1 = row('AKARI', 40, v); wI = sum(G(c, v.get(c, 0))[1] for c in 'ITO'); g2 = (w1 - wI) / 2
    p2, w2 = row('ITO', g2, v, 0, 100 + lead); inner = draw(p1 + p2, sw); box = [0, 0, w1, 200 + lead]
    if frame:
        m = 70; inner += f'<rect x="{-m}" y="{-m}" width="{w1 + 2 * m}" height="{200 + lead + 2 * m}" stroke-width="{sw}"/>'; box = [-m, -m, w1 + m, 200 + lead + m]
    return svg(inner, box, sw, cap=cap, join='round' if cap == 'round' else 'miter')

def grid3(sw=9, cell=100, gap=58, cap='butt', v={}, dot='square', frame=False):
    """3×3 のマス目：A K A／R I ■／I T O。空いたマスに小さな四角"""
    rows = ['AKA', 'RI.', 'ITO']; parts = []; extra = ''; step = cell + gap
    for r, line in enumerate(rows):
        for c, ch in enumerate(line):
            cx = c * step; cy = r * step
            if ch == '.':
                s = sw * 1.6
                extra = (f'<rect x="{cx + cell / 2 - s:.1f}" y="{cy + cell / 2 - s:.1f}" width="{2 * s:.1f}" height="{2 * s:.1f}" fill="currentColor"/>' if dot == 'square'
                         else f'<circle cx="{cx + cell / 2:.1f}" cy="{cy + cell / 2:.1f}" r="{s:.1f}" fill="currentColor"/>'); continue
            d, w = G(ch, v.get(ch, 0)); parts.append((d, cx + (cell - w) / 2, cy, 1.0))
    W = 3 * cell + 2 * gap; inner = draw(parts, sw); box = [0, 0, W, W]
    if frame:
        m = gap; inner += f'<rect x="{-m}" y="{-m}" width="{W + 2 * m}" height="{W + 2 * m}" stroke-width="{sw}"/>'; box = [-m, -m, W + m, W + m]
    return svg(inner, box, sw, cap=cap, join='round' if cap == 'round' else 'miter', extra=extra)

def mark(kind='frame', sw=9):
    """AI の印（戻り値：部品、大きさ）。frame：四角の中に Λ と I／nest：A の中に I／split：四角を斜めに割って A、右の辺が I"""
    if kind == 'nest': return [('M0,100L50,0L100,100M50,52V100', 0, 0, 1.0)], 100, ''
    if kind == 'split':
        return [('M0,0H100V100H0Z', 0, 0, 1.0), ('M18,100L50,22L82,100', 0, 0, 1.0)], 100, ''
    if kind == 'side':   # Λ と I が同じ高さで並び、上と下の線でひとつの四角に
        return [('M0,100L42,0L84,100', 0, 0, 1.0), ('M118,0V100', 0, 0, 1.0)], 118, ''
    return [('M0,0H150V150H0Z', 0, 0, 1.0), ('M28,116L62,34L96,116', 0, 0, 1.0), ('M122,34V116', 0, 0, 1.0)], 150, ''

def lockup(kind='frame', sw=9, layout='below', name_k=.34, cap='butt', v={}, jp=False):
    """印＋名前（手本：PEBOTO は印の下に名前、SNEX は印の右に名前）"""
    mp, ms, _ = mark(kind, sw); H = 150 if kind == 'frame' else 100; extra = ''
    if layout == 'below':
        n, w = row('AKARI ITO', 60, v, 0, 0, name_k); w0 = w; dx = (ms - w0) / 2; y = H + 62
        n = [(d, x + dx, y, k) for d, x, _, k in n]
        inner = draw(mp, sw) + draw(n, sw * .62); box = [min(0, dx), 0, max(ms, dx + w0), y + 100 * name_k]
    else:
        k = name_k * 1.35; n, w = row('AKARI ITO', 54, v, ms + 70, (H - 100 * k) / 2 - (14 if jp else 0), k)
        inner = draw(mp, sw) + draw(n, sw * .7); box = [0, 0, ms + 70 + w, H]
        if jp:
            extra = f'<text x="{ms + 70:.0f}" y="{(H + 100 * k) / 2 + 26:.0f}" font-size="22" letter-spacing="9" fill="currentColor" font-family="Hiragino Kaku Gothic ProN,Hiragino Sans,Yu Gothic,Noto Sans JP,Meiryo,sans-serif">伊藤 あかり</text>'
    return svg(inner, box, sw, cap=cap, extra=extra)

def fused(sw=13, cap='round'):
    """手本：Hair（H と a が1本の横線でつながる）。A の横棒・K の折れ目・A の横棒・R の腰を同じ高さの1本の線に"""
    y = 58; g = 30; x = 0; d = ''
    d += f'M{x},100L{x + 50},0L{x + 100},100'; a1 = x + 100 - 21; x += 100 + g                       # A
    xk = x; d += f'M{xk},0V100M{xk + 76},0L{xk},{y}L{xk + 76},100'; x += 76 + g                   # K（折れ目が横線の高さ）
    xa = x; d += f'M{xa},100L{xa + 50},0L{xa + 100},100'; x += 100 + g                               # A
    xr = x; d += f'M{xr},100V0H{xr + 46}A29,29 0 0 1 {xr + 46},{y}H{xr}M{xr + 44},{y}L{xr + 78},100'; x += 78 + g + 6   # R
    d += f'M{x},0V100'; xi = x                                                                      # I
    d += f'M{29},{y}H{xk}'                                                                         # A の横棒 → K の幹まで
    d += f'M{xa + 29},{y}H{xr}'                                                                    # A の横棒 → R の腰まで
    x += 110; d += f'M{x},0V100'; x += 44; d += f'M{x},0H{x + 90}M{x + 45},0V100'; x += 90 + 34; d += f'M{x + 50},0A50,50 0 1 1 {x + 49.9},0Z'; x += 100
    return svg(f'<path d="{d}" stroke-width="{sw}"/>', [0, 0, x, 100], sw, cap=cap, join='round')

def bars(sw=22):
    """手本：川一三木（太い棒だけで組んだ四角いかたまり）。AKARI / ITO を太い棒で、同じ幅の2行に"""
    v = {'K': 1, 'R': 1}; p1, w1 = row('AKARI', 34, v); wI = sum(G(c)[1] for c in 'ITO'); g2 = (w1 - wI) / 2
    p2, w2 = row('ITO', g2, v, 0, 100 + 44)
    return svg(draw(p1 + p2, sw), [0, 0, w1, 244], sw)

ALL = [('G1', '3×3 のマス目', lambda: grid3()),
       ('G2', '3×3・太い線', lambda: grid3(sw=16)),
       ('G3', '3×3・四角い枠', lambda: grid3(sw=8, frame=True)),
       ('G4', '3×3・丸い線・丸い点', lambda: grid3(sw=11, cap='round', dot='dot')),
       ('G5', '2行・幅をそろえる', lambda: two_rows()),
       ('G6', '2行・四角い枠（はんこ風）', lambda: two_rows(sw=8, frame=True)),
       ('G7', '2行・太い棒', lambda: bars()),
       ('G8', '1行・細い線', lambda: one_line(sw=6, gap=58)),
       ('G9', '1行・太い線', lambda: one_line(sw=15, gap=40)),
       ('G10', '1行・横棒ありの A', lambda: one_line(sw=9, v={'A': 1, 'K': 1, 'R': 1})),
       ('G11', '1本の横線でつなぐ', lambda: fused()),
       ('G12', '1本の横線・細い', lambda: fused(sw=7, cap='butt')),
       ('G13', '印（四角の中に A と I）＋名前', lambda: lockup('frame')),
       ('G14', '印（A の中に I）＋名前', lambda: lockup('nest')),
       ('G15', '印（四角の中の A）＋名前', lambda: lockup('split')),
       ('G16', '印＋名前を横に', lambda: lockup('frame', layout='side')),
       ('G17', '印＋名前＋日本語', lambda: lockup('nest', layout='side', jp=True)),
       ('G18', '印（A と I が並ぶ）＋名前', lambda: lockup('side'))]
if __name__ == '__main__':
    S = '/tmp/claude-0/-home-user/8e9b0926-5715-5300-8555-ac6cfd5ef825/scratchpad/'
    open(S + 'geo.html', 'w').write('<body style="background:#fff;color:#111">' + ''.join(f'<div style="display:inline-block;width:300px;margin:8px;font:12px sans-serif;vertical-align:top">{n} {t}<div style="height:150px;padding:10px">{fn().replace("<svg ", "<svg style=\'width:100%;height:100%\' ")}</div></div>' for n, t, fn in ALL))
