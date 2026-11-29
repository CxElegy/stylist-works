# 第11案（REA の手順）：字の一部を作り変えて、字どうしを同じ線でつなぐ。記録：verify/investigations/logo.md「第11案」
# 土台：Gloock（太い線 0.207H・細い線 0.018H。量った手本 ROYCE / Miles Davis と同じ帯）。足す線の太さはこの2つだけを使う。
import sys, math, time
sys.path.insert(0, 'tools')
from catlogo import Face
from catlogo5 import contours
from lettering import stroke, layout

F = Face('assets/fonts/art/gloock-latin-400-normal.woff2')
CAP = 750.0; TK = 155.0; TH = 14.0
_n = [0]

def P(pts):  # y 上向きの点列 → SVG の多角形
    return '<path d="M' + 'L'.join(f'{x:.1f},{-y:.1f}' for x, y in pts) + 'Z"/>'

def rect(x0, y0, x1, y1): return P([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])

def wrap(pos, w, erase, add, up=1.12, down=.14, left=.08, right=.08, extra_h=0, label='AKARI ITO'):
    """erase: {字の番号: 消す形}（その字だけに効く）"""
    vb = (-CAP * left, -CAP * up, w + CAP * (left + right), CAP * (up + down) + extra_h)
    box = f'x="{vb[0]:.0f}" y="{vb[1]:.0f}" width="{vb[2]:.0f}" height="{vb[3]:.0f}"'
    defs = ''; gl = ''
    for i, p in enumerate(pos):
        if not p: continue
        g = f'<path transform="translate({p[0]:.1f},{-p[3] if len(p) > 3 else 0:.1f}) scale(1,-1)" d="{p[1]["d"]}"/>'
        if i in erase:
            _n[0] += 1; m = f'm{_n[0]}'
            defs += f'<mask id="{m}" maskUnits="userSpaceOnUse" {box}><rect {box} fill="#fff"/><g fill="#000">{erase[i]}</g></mask>'
            g = f'<g mask="url(#{m})">{g}</g>'
        gl += g
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]:.0f} {vb[1]:.0f} {vb[2]:.0f} {vb[3]:.0f}" role="img" aria-label="{label}">'
            f'<defs>{defs}</defs><g fill="currentColor">{gl}{add}</g></svg>')

# ---- 部品 ----
def k_leg_erase(xk, dy=0):
    return P([(xk + 312, dy - 30), (xk + 312, dy + 12), (xk + 268, dy + 12), (xk + 224, dy + 56), (xk + 224, dy + 392), (xk + 325, dy + 486), (xk + 900, dy + 486), (xk + 900, dy - 30)])

def k_to_a(xk, xa, dy=0, n=40):
    """K の足を作り直す：もとの足と同じ太さ・同じ向きで下り、基線の手前で細くなって折り返し、次の A の細い斜線になる（ROYCE の R→O と同じ動き）。
    中心線＋太さではなく、足の両側のふちを別々の曲線で描く（ふちがでこぼこしない）"""
    from lettering import bez
    d = (0.378, 0.926); v = (0.64, -0.77)
    l0 = (xk + 223, dy + 407); bq = (xa - 14, dy); le = (xa + 96.5, dy + 130)        # 外側（下）のふち：幹 → 基線 → A の斜線の右のふち
    u0 = (xk + 325, dy + 486); bi = (xa + 6, dy + TH + 8); ue = (xa + 79.5, dy + 125)  # 内側（上）のふち：腕 → 折り返しの内側 → A の斜線の左のふち
    L = [(l0, (l0[0] + v[0] * 230, l0[1] + v[1] * 230), (bq[0] - 190, bq[1]), bq), (bq, (bq[0] + 62, bq[1]), (le[0] - d[0] * 62, le[1] - d[1] * 62), le)]
    U = [(u0, (u0[0] + v[0] * 330, u0[1] + v[1] * 330), (bi[0] - 70, bi[1]), bi), (bi, (bi[0] + 40, bi[1]), (ue[0] - d[0] * 52, ue[1] - d[1] * 52), ue)]
    lp = [bez(*sg, i / n) for sg in L for i in range(n + 1)]; up = [bez(*sg, i / n) for sg in U for i in range(n + 1)]
    return P(lp + up[::-1])

def a_foot_erase(xa, dy=0): return rect(xa - 40, dy - 30, xa + 180, dy + 123)
def a_bar_erase(xa, dy=0): return P([(xa + 148, dy + 261), (xa + 393, dy + 261), (xa + 387, dy + 278), (xa + 154, dy + 278)])
def t_arm_erase(xt, side, dy=0):
    return rect(xt - 10, dy + 500, xt + 269, dy + 760) if side == 'l' else rect(xt + 426, dy + 500, xt + 700, dy + 760)
def hbar(x0, x1, y): return rect(x0, y - TH / 2, x1, y + TH / 2)

# ---- 案 ----
def kern(pos, i, d):
    return [p if (p is None or k < i) else (p[0] + d,) + tuple(p[1:]) for k, p in enumerate(pos)]

def t_to_o(xt, xo, dy=0):
    # T の横棒（736–750）をそのまま右へまっすぐ伸ばし、O の肩に入れる（O の輪の中には出ない）
    return rect(xt + 423, dy + 736, xo + 352, dy + 750)

def q1(ls=-6, sp=330, kto=-70):
    """ROYCE 式：K の足 → A の細い斜線。T の横棒の右 → O のてっぺん"""
    pos, w = layout(F, 'AKARI ITO', ls, sp); pos = kern(pos, 2, 34); pos = kern(pos, 7, 36); pos = kern(pos, 8, kto); w += kto + 70
    xk, xa, xt, xo = pos[1][0], pos[2][0], pos[7][0], pos[8][0]
    er = {1: k_leg_erase(xk), 2: a_foot_erase(xa), 7: t_arm_erase(xt, 'r')}
    return wrap(pos, w, er, k_to_a(xk, xa) + t_to_o(xt, xo))

def q3(ls=-6, kto=-70):
    """2行（Miles Davis：行で線の太さを変えない）。ITO は同じ大きさのまま右にそろえる"""
    p1, w1 = layout(F, 'AKARI', ls, 0); p1 = kern(p1, 2, 34); w1 += 34; xk, xa = p1[1][0], p1[2][0]
    gap = CAP * .13; dy = -(CAP + gap)
    p2, w2 = layout(F, 'ITO', ls, 0); p2 = kern(p2, 1, 36); p2 = kern(p2, 2, kto); w2 += kto + 36
    off = w1 - w2 + 20
    p2 = [(p[0] + off, p[1], p[2], dy) for p in p2]; xt, xo = p2[1][0], p2[2][0]
    er = {1: k_leg_erase(xk), 2: a_foot_erase(xa), 6: t_arm_erase(xt, 'r', dy)}
    return wrap(p1 + p2, w1, er, k_to_a(xk, xa) + t_to_o(xt, xo, dy), extra_h=CAP + gap)

PAGE = """<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>AKARI ITO ロゴ案</title>
<style>
:root{--bg:#f3eee3;--ink:#111;--mute:#5b5750;--line:#d8d0c2}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.7 "Hiragino Kaku Gothic ProN","Hiragino Sans","Yu Gothic","Noto Sans JP",Meiryo,sans-serif}
main{max-width:1080px;margin:0 auto;padding:32px 16px 80px}h1{font-size:26px;line-height:1.3;margin:0 0 8px}.lead{color:var(--mute);margin:0 0 24px;max-width:46em}
.card{background:#fff;border:1px solid var(--line);padding:16px;display:grid;gap:12px;margin-bottom:16px}
.card header{display:grid;grid-template-columns:auto 1fr;column-gap:12px;align-items:baseline}.card b{font-size:20px}.card h2{font-size:16px;margin:0}.card p{grid-column:1/-1;margin:4px 0 0;font-size:13px;color:var(--mute)}
.big{padding:16px 4px}.big svg{display:block;width:100%;height:auto;max-height:420px}
.row{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.small,.dark{display:flex;align-items:center;justify-content:center;padding:12px;min-height:88px;border:1px solid var(--line)}
.small svg,.dark svg{display:block;height:VARpx;width:auto;max-width:100%}.dark{background:#111;color:#f3eee3;border-color:#111}
.src{margin-top:32px;font-size:12px;color:var(--mute)}
</style></head><body><main>
<h1>AKARI ITO 専用レタリング案（第12案）</h1>
<p class="lead">手本（ROYCE・serif・Miles Davis）を量って分かったこと：飾りの線を足すのではなく、字の一部そのものが次の字の一部になっている。線の太さは「太い・細い」の2つだけ。つなぐ線は字の高さの外に出ない。それに合わせて作り直しました。R1・R2 は小文字、Q1・Q2 は大文字です。<!--STAMP--></p>
CARDS
<p class="src">K の足と T の横棒は、このロゴのために描き直したもの。土台の字：Gloock・Playfair Display Italic（SIL OFL）。前の案：<a href="logo-10.html">第10案</a>・<a href="logo-9.html">第9案</a>・<a href="logo-8.html">第8案</a>・<a href="logo-7.html">第7案</a>。</p>
</main></body></html>"""

import lettering_lc as LC
ALL = [('R1', '小文字・広く空けて、1本の線で書いたようにつなぐ', '斜体の字がもともと持っている「出の細い線」を次の字まで延ばした。t の横棒は o まで。語の間はつながない。', lambda: LC.word(400, 70, 420), 44),
       ('R2', '小文字・太く詰める', '同じ考えで、太い斜体を詰めたもの。つなぐのは a→r・t→o だけ（詰めると線が幹と二重に見えるため）。', lambda: LC.word(600, -36, 250, body=False), 44),
       ('Q1', '大文字・1行', 'K の足が下りて細くなり、基線で折り返して A の細い斜めの線になる。T の横棒はそのまま伸びて O の肩に入る。', q1, 40),
       ('Q2', '大文字・2行', '同じつなぎ方で2行に。上下とも字の高さと線の太さは同じ（Miles Davis は行で太さを変えていない）。', q3, 64)]
if __name__ == '__main__':
    S = '/tmp/claude-0/-home-user/8e9b0926-5715-5300-8555-ac6cfd5ef825/scratchpad/'
    stamp = 'v12-' + time.strftime('%H%M%S'); cards = ''
    for i, n, d, fn, h in ALL:
        open(S + i + '.svg', 'w').write(fn())
        cards += (f'<section class="card"><header><b>{i}</b><h2>{n}</h2><p>{d}</p></header><div class="big">{fn()}</div>'
                  f'<div class="row"><div class="small">{fn()}</div><div class="dark">{fn()}</div></div></section>').replace('<div class="small"><svg', f'<div class="small"><svg style="height:{h}px"').replace('<div class="dark"><svg', f'<div class="dark"><svg style="height:{h}px"')
    open('logo.html', 'w').write(PAGE.replace('VAR', '40').replace('STAMP', stamp).replace('CARDS', cards)); print(stamp)
