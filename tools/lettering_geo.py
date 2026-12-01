# 第17案・第18案：ロゴ全体をひとつの形として作る（手本：小红书「策界LOGO设计」の投稿5本。MOKU・川一三木・PEBOTO・Hair・Q.M WORLD・E HUI・MIKO・ALLIN・Amoroud・JINTING ほか）。
# 第18案で学んだこと：手本はロゴごとに字の作り方が違う（四角だけ／丸い太線／面で塗った形／小文字の丸と棒／切れ目のある太線／細い線＋長い線）。
# → 字の作り方を7種類に分け、案ごとに別の作り方を使う。字は書体を使わず、骨格から自分で組む。1 マス = 100、y は下向き。
import math

# 字の作り方ごとの骨格。値は [(種類, 中身)], 幅。種類：s=線 / f=塗り / dot=点（太さに合わせた丸）
def G(ch, st='geo'):
    S = lambda d: ('s', d); Fl = lambda d: ('f', d)
    if st == 'geo':      # 直線と円。A は横棒なし、K は幹と「く」を離す
        return {'A': ([S('M0,100L50,0L100,100')], 100), 'K': ([S('M0,0V100M84,0L30,50L84,100')], 84),
                'R': ([S('M0,100V0H48A29,29 0 0 1 48,58H22M48,58L78,100')], 78), 'I': ([S('M0,0V100')], 0),
                'T': ([S('M0,0H90M45,0V100')], 90), 'O': ([S('M50,0A50,50 0 1 1 50,100A50,50 0 1 1 50,0Z')], 100)}[ch]
    if st == 'sq':       # 縦と横の線だけ（四角い字）
        return {'A': ([S('M0,100V0H100V100M0,58H100')], 100), 'K': ([S('M0,0V100M0,50H52M100,0V34H52V66H100V100')], 100),
                'R': ([S('M0,100V0H100V54H0M68,54V100')], 100), 'I': ([S('M0,0V100')], 0),
                'T': ([S('M0,0H100M50,0V100')], 100), 'O': ([S('M0,0H100V100H0Z')], 100)}[ch]
    if st == 'rd':       # 丸いアーチと太い丸い線
        return {'A': ([S('M0,100V46A46,46 0 0 1 92,46V100M0,66H92')], 92), 'K': ([S('M0,0V100M78,0C78,34 44,50 0,50C44,50 78,66 78,100')], 78),
                'R': ([S('M0,100V0H44A29,29 0 0 1 44,58H0M40,58C64,58 76,76 76,100')], 76), 'I': ([S('M0,0V100')], 0),
                'T': ([S('M0,0H88M44,0V100')], 88), 'O': ([S('M50,0A50,50 0 1 1 50,100A50,50 0 1 1 50,0Z')], 100)}[ch]
    if st == 'lc':       # 小文字：丸と棒（x の高さ 60、背の高い字 100）
        return {'a': ([S('M60,70A30,30 0 1 1 0,70A30,30 0 1 1 60,70M60,40V100')], 60), 'k': ([S('M0,0V100M50,40L0,74M19,61L52,100')], 52),
                'r': ([S('M0,40V100M0,70A30,30 0 0 1 30,40H38')], 38), 'i': ([S('M0,40V100'), ('dot', (0, 14))], 0),
                't': ([S('M20,6V78A22,22 0 0 0 42,100H48M0,40H46')], 48), 'o': ([S('M60,70A30,30 0 1 1 0,70A30,30 0 1 1 60,70Z')], 60)}[ch]
    if st == 'sh':       # 面で塗った形（三角・四角・円）
        return {'A': ([Fl('M0,100L50,0L100,100ZM37,100L50,70L63,100Z')], 100), 'K': ([Fl('M0,0H26V100H0ZM34,50L92,0V100Z')], 92),
                'R': ([Fl('M0,0H52A29,29 0 0 1 52,58H26V100H0ZM34,58H62L92,100H62Z')], 92), 'I': ([Fl('M0,0H26V100H0Z')], 26),
                'T': ([Fl('M0,0H92V24H59V100H33V24H0Z')], 92), 'O': ([Fl('M50,0A50,50 0 1 1 49.9,0ZM50,30A20,20 0 1 0 50.1,30Z')], 100)}[ch]
    if st == 'ct':       # 太い線に切れ目を入れる（ステンシル風）。A は横棒の代わりに点
        return {'A': ([S('M0,100L50,0L100,100'), ('dot', (50, 86))], 100), 'K': ([S('M0,0V100M86,0L36,50L86,100')], 86),
                'R': ([S('M0,100V0H46A29,29 0 0 1 46,58H30M56,68L78,100')], 78), 'I': ([S('M0,0V100')], 0),
                'T': ([S('M0,0H90M45,20V100')], 90), 'O': ([S('M85.4,14.6A50,50 0 1 0 100,50')], 100)}[ch]

def row(text, st='geo', gap=46, x0=0, y0=0, k=1.0):
    out = []; x = x0
    for ch in text:
        if ch == ' ': x += gap * 1.6 * k; continue
        parts, w = G(ch, st); out.append((parts, x, y0, k)); x += (w + gap) * k
    return out, x - gap * k - x0

def draw(items, sw):
    o = ''
    for parts, x, y, k in items:
        t = f'transform="translate({x:.1f},{y:.1f}) scale({k:.3f})"'
        for kind, d in parts:
            if kind == 's': o += f'<path {t} d="{d}" stroke-width="{sw / k:.2f}"/>'
            elif kind == 'f': o += f'<path {t} d="{d}" fill="currentColor" fill-rule="evenodd" stroke="none"/>'
            else: o += f'<circle {t} cx="{d[0]}" cy="{d[1]}" r="{sw * .78 / k:.2f}" fill="currentColor" stroke="none"/>'
    return o

def svg(inner, box, pad=24, cap='butt', extra=''):
    x0, y0, x1, y1 = box; join = 'round' if cap == 'round' else 'miter'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0 - pad:.0f} {y0 - pad:.0f} {x1 - x0 + 2 * pad:.0f} {y1 - y0 + 2 * pad:.0f}" role="img" aria-label="AKARI ITO">'
            f'<g fill="none" stroke="currentColor" stroke-linecap="{cap}" stroke-linejoin="{join}">{inner}</g>{extra}</svg>')

def name(st): return 'akari ito' if st == 'lc' else 'AKARI ITO'

def one_line(st='geo', sw=9, gap=46, cap='butt', roof=False):
    p, w = row(name(st), st, gap); inner = draw(p, sw)
    if roof: inner += f'<path d="M{-60},0H{w + 60}" stroke-width="{sw}"/><path d="M{-60},100H{w + 60}" stroke-width="{sw}"/>'
    return svg(inner, [-60 if roof else 0, 0, w + (60 if roof else 0), 100], cap=cap)

def two_rows(st='geo', sw=9, cap='butt', frame=False, lead=64, gap=40):
    a, b = name(st).split(' '); p1, w1 = row(a, st, gap); wI = sum(G(c, st)[1] for c in b); g2 = (w1 - wI) / (len(b) - 1)
    p2, w2 = row(b, st, g2, 0, 100 + lead); inner = draw(p1 + p2, sw); box = [0, 0, w1, 200 + lead]
    if frame:
        m = 70; inner += f'<rect x="{-m}" y="{-m}" width="{w1 + 2 * m}" height="{200 + lead + 2 * m}" stroke-width="{sw}"/>'; box = [-m, -m, w1 + m, 200 + lead + m]
    return svg(inner, box, cap=cap)

def grid3(st='geo', sw=9, cell=100, gap=58, cap='butt', dot='square', frame=False):
    """3×3 のマス目：A K A／R I ■／I T O"""
    t = name(st).replace(' ', ''); rows = [t[0:3], t[3:5] + '.', t[5:8]]; items = []; extra = ''; step = cell + gap
    for r, line in enumerate(rows):
        for c, ch in enumerate(line):
            cx = c * step; cy = r * step
            if ch == '.':
                s = max(sw, 9) * 1.6
                extra = (f'<rect x="{cx + cell / 2 - s:.1f}" y="{cy + cell / 2 - s:.1f}" width="{2 * s:.1f}" height="{2 * s:.1f}" fill="currentColor"/>' if dot == 'square'
                         else f'<circle cx="{cx + cell / 2:.1f}" cy="{cy + cell / 2:.1f}" r="{s:.1f}" fill="currentColor"/>'); continue
            parts, w = G(ch, st); items.append((parts, cx + (cell - w) / 2, cy, 1.0))
    W = 3 * cell + 2 * gap; inner = draw(items, sw); box = [0, 0, W, W]
    if frame:
        m = gap; inner += f'<rect x="{-m}" y="{-m}" width="{W + 2 * m}" height="{W + 2 * m}" stroke-width="{sw}"/>'; box = [-m, -m, W + m, W + m]
    return svg(inner, box, cap=cap, extra=extra)

def mark(kind):
    """AI の印：[(種類, d)], 幅, 高さ"""
    S = lambda d: ('s', d); Fl = lambda d: ('f', d)
    return {'frame': ([S('M0,0H150V150H0Z'), S('M28,116L62,34L96,116'), S('M122,34V116')], 150, 150),      # 四角の中に Λ と I
            'nest': ([S('M0,100L50,0L100,100M50,52V100')], 100, 100),                                        # A の中に I
            'link': ([S('M0,100L46,0L92,100M24,62H150M150,0V100')], 150, 100),                                # A の横棒が伸びて I につながる
            'solid': ([Fl('M0,100L50,0L100,100ZM37,100L50,70L63,100Z'), Fl('M112,0H138V100H112Z')], 138, 100),  # 三角の A と四角い I
            'seal': ([S('M0,0H160V160H0Z'), S('M30,130V30H86V130M30,84H86'), S('M126,30V130')], 160, 160),    # 四角い字の A と I を四角い枠に
            'half': ([Fl('M0,0H150V150H0ZM30,122L62,30L94,122H78L62,74L46,122ZM108,30H122V122H108Z')], 150, 150)}[kind]  # 塗った四角から A と I を抜く

def lockup(kind='frame', st='geo', sw=9, layout='below', name_k=.34, cap='butt', jp=False):
    """印＋名前（手本：PEBOTO・LORUEN は印の下に名前、SNEX は印の右）"""
    mp, mw, mh = mark(kind); extra = ''; m = [(mp, 0, 0, 1.0)]
    if layout == 'below':
        n, w = row(name(st), st, 60, 0, 0, name_k); dx = (mw - w) / 2; y = mh + 62
        n = [(p, x + dx, y, k) for p, x, _, k in n]
        inner = draw(m, sw) + draw(n, sw * .62); box = [min(0, dx), 0, max(mw, dx + w), y + 100 * name_k]
    else:
        k = name_k * 1.35; n, w = row(name(st), st, 54, mw + 70, (mh - 100 * k) / 2 - (14 if jp else 0), k)
        inner = draw(m, sw) + draw(n, sw * .7); box = [0, 0, mw + 70 + w, mh]
        if jp: extra = f'<text x="{mw + 70:.0f}" y="{(mh + 100 * k) / 2 + 26:.0f}" font-size="22" letter-spacing="9" fill="currentColor" font-family="Hiragino Kaku Gothic ProN,Hiragino Sans,Yu Gothic,Noto Sans JP,Meiryo,sans-serif">伊藤 あかり</text>'
    return svg(inner, box, cap=cap, extra=extra)

def fused(sw=13, cap='round'):
    """手本：Hair（H と a が1本の横線でつながる）。A の横棒・K の折れ目・A の横棒・R の腰を同じ高さの1本の線に"""
    y = 58; g = 30; x = 0; d = f'M{x},100L{x + 50},0L{x + 100},100'; x += 100 + g
    xk = x; d += f'M{xk},0V100M{xk + 76},0L{xk},{y}L{xk + 76},100'; x += 76 + g
    xa = x; d += f'M{xa},100L{xa + 50},0L{xa + 100},100'; x += 100 + g
    xr = x; d += f'M{xr},100V0H{xr + 46}A29,29 0 0 1 {xr + 46},{y}H{xr}M{xr + 44},{y}L{xr + 78},100'; x += 78 + g + 6
    d += f'M{x},0V100M29,{y}H{xk}M{xa + 29},{y}H{xr}'
    x += 110; d += f'M{x},0V100'; x += 44; d += f'M{x},0H{x + 90}M{x + 45},0V100'; x += 90 + 34; d += f'M{x + 50},0A50,50 0 1 1 {x + 49.9},0Z'; x += 100
    return svg(f'<path d="{d}" stroke-width="{sw}"/>', [0, 0, x, 100], cap=cap)

def vertical(st='sq', sw=26, small='geo'):
    """手本：MIKO（太い字を縦に積む）。ITO を太く縦に、AKARI を小さく横に添える"""
    items = []; y = 0
    for ch in 'ITO':
        parts, w = G(ch, st); items.append((parts, (100 - w) / 2, y, 1.0)); y += 100 + 34
    H = y - 34; k = .2; n, w = row('AKARI', small, 60, 0, 0, k)
    n = [(p, 150, H - 100 * k - (w - x) * 0 + 0, kk) for p, x, _, kk in n]   # 置き直し（下で回す）
    nn, w = row('AKARI', small, 60, 0, 0, k); inner = draw(items, sw) + f'<g transform="translate(160,{H}) rotate(-90)">{draw(nn, sw * .28)}</g>'
    return svg(inner, [0, 0, 160 + 100 * k, H])

ALL = [('G1', '3×3 のマス目・細い線', lambda: grid3()),
       ('G2', '四角い字・四角い枠（はんこ風）', lambda: grid3('sq', sw=9, frame=True)),
       ('G3', '面で塗った形（三角・四角・円）', lambda: grid3('sh', gap=40)),
       ('G4', '小文字の丸と棒・丸い線', lambda: grid3('lc', sw=11, cap='round', dot='dot')),
       ('G5', '2行・四角い枠', lambda: two_rows(sw=8, frame=True)),
       ('G6', '2行・四角い字・太い', lambda: two_rows('sq', sw=18, gap=34, lead=50)),
       ('G7', '2行・面で塗った形', lambda: two_rows('sh', gap=22, lead=40)),
       ('G8', '1行・小文字の丸と棒', lambda: one_line('lc', sw=10, gap=30, cap='round')),
       ('G9', '1行・丸いアーチ・太い丸い線', lambda: one_line('rd', sw=17, gap=38, cap='round')),
       ('G10', '1行・切れ目のある太い線', lambda: one_line('ct', sw=17, gap=38)),
       ('G11', '1行・面で塗った形', lambda: one_line('sh', gap=26)),
       ('G12', '1行・四角い字・細い線', lambda: one_line('sq', sw=6, gap=44)),
       ('G13', '細い字を上下の長い線ではさむ', lambda: one_line('geo', sw=5, gap=60, roof=True)),
       ('G14', '1本の横線でつなぐ', lambda: fused()),
       ('G15', '印（四角の中に A と I）＋名前', lambda: lockup('frame')),
       ('G16', '印（A の中に I）＋小文字の名前', lambda: lockup('nest', 'lc', sw=10, cap='round', name_k=.4)),
       ('G17', '印（三角の A と四角い I）＋名前', lambda: lockup('solid', 'sh', name_k=.3)),
       ('G18', '印（四角い字のはんこ）＋名前＋日本語', lambda: lockup('seal', 'sq', sw=9, layout='side', jp=True)),
       ('G19', '印（塗った四角から A と I を抜く）＋名前', lambda: lockup('half', 'geo', sw=9, layout='side')),
       ('G20', '太い字を縦に積む', lambda: vertical()),
       ('G21', '縦に積む・面で塗った形', lambda: vertical('sh', small='sh'))]
if __name__ == '__main__':
    S = '/tmp/claude-0/-home-user/8e9b0926-5715-5300-8555-ac6cfd5ef825/scratchpad/'; h = ''
    for n, t, fn in ALL:
        try: h += f'<div style="display:inline-block;width:300px;margin:8px;font:12px sans-serif;vertical-align:top">{n} {t}<div style="height:150px;padding:10px">{fn().replace("<svg ", "<svg style=\'width:100%;height:100%\' ")}</div></div>'
        except Exception as e:
            import traceback; print(n, 'ERR', repr(e)); traceback.print_exc(limit=3)
    open(S + 'geo.html', 'w').write('<body style="background:#fff;color:#111">' + h)
