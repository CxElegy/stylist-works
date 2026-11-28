# 「AKARI ITO」猫入り文字ロゴ 第5案（logo.html）。依頼主が丸を付けた参考（太い字の中を猫の形に抜く版）に合わせる。
# 考え方：猫を字の横に置かない。太い字の「中の白い所」そのものを猫の形にする（字の黒が猫の輪郭を作る）。
# 猫の形は描かない：assets/logo/cats-pd.json（Wikimedia Commons のパブリックドメインの影絵をなぞったもの）。
import json, re, sys
sys.path.insert(0, 'tools')
from catlogo import Face
F = 'assets/fonts/'
CATS = json.load(open('assets/logo/cats-pd.json'))

def contours(face, ch):
    """字の輪郭を1本ずつ取り出す（外側の輪郭が先頭）。"""
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    from fontTools.pens.svgPathPen import SVGPathPen
    r = DecomposingRecordingPen(face.gs); face.gs[face.cm[ord(ch)]].draw(r)
    out = []; cur = []
    for op, args in r.value:
        cur.append((op, args))
        if op in ('closePath', 'endPath'):
            sp = SVGPathPen(face.gs); pts = []
            for o, a in cur:
                getattr(sp, o)(*a); pts += [p for p in a if p is not None]
            xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
            out.append({'d': sp.getCommands(), 'b': (min(xs), min(ys), max(xs), max(ys)), 'pts': pts}); cur = []
    out.sort(key=lambda c: -(c['b'][2] - c['b'][0]) * (c['b'][3] - c['b'][1]))
    return out

def hull(pts):
    pts = sorted(set(pts))
    def half(ps):
        h = []
        for p in ps:
            while len(h) >= 2 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) <= 0: h.pop()
            h.append(p)
        return h
    lo, up = half(pts), half(pts[::-1]); return lo[:-1] + up[:-1]

def logo(face, text, uid, ls=40, space=220, cuts=()):
    """cuts: [(字の番号, 猫の名前, 幅の割合, 縦位置(0=下端 1=上端にそろえる), 左右反転, 塗りつぶし方 'counter'|'hull')]"""
    x = 0; out = []; defs = ''; pos = {}
    cap = face.g('I')['b'][3]
    for i, ch in enumerate(text):
        if ch == ' ': x += space; continue
        g = face.g(ch); pos[i] = (x, g)
        cut = [c for c in cuts if c[0] == i]
        if not cut:
            out.append(f'<path transform="translate({x:.1f},0) scale(1,-1)" d="{g["d"]}"/>')
        else:
            _, name, wk, vy, flip, mode = cut[0]; cs = contours(face, ch); outer = cs[0]; b = outer['b']
            solid = outer['d'] if mode == 'counter' else 'M' + 'L'.join(f'{px:.1f},{py:.1f}' for px, py in hull(outer['pts'])) + 'Z'
            c = CATS[name]; cw = (b[2] - b[0]) * wk; k = cw / c['w']; chh = c['h'] * k
            cx = x + (b[0] + b[2]) / 2 - cw / 2
            top = -(b[1] + (b[3] - b[1] - chh) * vy) - chh      # SVG の y（下向き）での猫の上端
            t = f'translate({cx + (cw if flip else 0):.1f},{top:.1f}) scale({-k if flip else k:.4f},{k:.4f})'
            m = f'{uid}{i}'
            defs += f'<mask id="{m}" maskUnits="userSpaceOnUse" x="-5000" y="-5000" width="20000" height="10000"><rect x="-5000" y="-5000" width="20000" height="10000" fill="#fff"/><path transform="{t}" d="{c["d"]}" fill="#000"/></mask>'
            out.append(f'<g mask="url(#{m})"><path transform="translate({x:.1f},0) scale(1,-1)" d="{solid}"/></g>')
        x += g['adv'] + ls
    w = x - ls
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-cap * .08:.0f} {-cap * 1.1:.0f} {w + cap * .16:.0f} {cap * 1.2:.0f}" role="img" aria-label="AKARI ITO"><defs>{defs}</defs><g fill="currentColor">{"".join(out)}</g></svg>'

if __name__ == '__main__':
    anton = Face(F + 'anton-latin.woff2'); black = Face(F + 'archivo-var-latin.woff2', {'wght': 900, 'wdth': 100}); wide = Face(F + 'archivo-var-latin.woff2', {'wght': 900, 'wdth': 125})
    T = 'AKARI ITO'
    L = [
      ('E1', 'O の中が、座る猫', '細長い太字。最後の O の白い所が、しっぽを巻いて座る猫の形。ほかの字はそのまま。', lambda u: logo(anton, T, u, cuts=[(8, 'sit', .62, .5, False, 'counter')])),
      ('E2', 'A の中が、座る猫', '最初の A の白い所が猫。A の三角の中に猫が座っている。', lambda u: logo(anton, T, u, cuts=[(0, 'sit', .36, .1, False, 'hull')])),
      ('E3', '丸い O の中で、見上げる猫', '幅の広い太字。丸い O の白い所が、見上げる猫の形。', lambda u: logo(wide, T, u, ls=60, space=330, cuts=[(8, 'look', .60, .5, False, 'counter')])),
      ('E4', 'O に座る猫（ふつうの幅の太字）', 'E1 と同じ考えを、丸みのある太字で。', lambda u: logo(black, T, u, ls=50, space=300, cuts=[(8, 'sit', .40, .5, False, 'counter')])),
      ('E5', 'A と O の両方', '最初の A と最後の O、両端に猫。名前を2匹がはさむ。', lambda u: logo(anton, T, u, cuts=[(0, 'sit', .36, .1, False, 'hull'), (8, 'sit', .62, .5, True, 'counter')])),
    ]
    cards = ''.join(f'<section class="card"><header><b>{i}</b><h2>{n}</h2><p>{d}</p></header><div class="big">{fn(i.lower() + "a")}</div><div class="row"><div class="small">{fn(i.lower() + "b")}</div><div class="dark">{fn(i.lower() + "c")}</div></div></section>' for i, n, d, fn in L)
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
<h1>AKARI ITO 文字ロゴ案（猫入り）第5案</h1>
<p class="lead">丸を付けてもらった参考（太い字の中を猫の形に抜く版）に合わせました。猫を字の横に置くのをやめ、<strong>太い字の中の白い所そのものを猫の形</strong>にしています。字の黒が猫の輪郭を作ります。各案の下は、小さく使ったときと黒地のときの見え方です。</p>
<div class="grid">{cards}</div>
<p class="src">猫の形は描いていません：Wikimedia Commons のパブリックドメインの影絵（Cat silhouette.svg／Sitting cat silhouette with eye.svg）をなぞったもの。文字：Anton・Archivo（SIL OFL）。前の案（L・N・P・Q）は取り下げました。</p>
</main></body></html>''')
