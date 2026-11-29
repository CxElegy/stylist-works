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

# ------------------------------------------------------------------ 第10案：依頼主がよいと言った参考（Pentagram「serif」・ROYCE・Clinica Ramita・Miles Davis・chavín）のやり方で
import json
A='assets/fonts/art/'
def weights(f, cap):
    from catlogo8 import scan
    s = scan(f, 'I', cap * .5); tk = s[-1] - s[0]
    ys = sorted(set(round(p[1]) for c in contours(f, 'T') for p in c['pts'] if p[1] > cap * .7))
    th = max(cap * .02, (ys[-1] - ys[-2]) if len(ys) > 1 else cap * .04)
    return tk, th
abril=Face(A+'abril-fatface-latin-400-normal.woff2');pit=Face(A+'playfair-display-latin-900-italic.woff2');bod=Face('assets/fonts/bodoni-moda-400-latin.woff2');bit=Face('assets/fonts/bodoni-moda-400-italic-latin.woff2')
CATS=json.load(open('assets/logo/cats-pd.json'))
def n1(f=abril,ls=24,sp=560):
    # ROYCE 式：細い線が字から字へ渡る。R の足 → I の下をくぐる → 語の間を上がって T の横棒につながる。T の横棒の右は短く巻いて玉で止まる
    pos,w=layout(f,'AKARI ITO',ls,sp);cap=f.g('I')['b'][3];tk,th=weights(f,cap)
    x0,_=foot(f,pos,3,cap);xI=pos[4][0]+pos[4][1]['b'][2];xT=pos[7][0]+pos[7][1]['b'][0];yb=cap-th/2
    a=(x0-tk*.3,cap*.03);low=(xI+cap*.05,-cap*.2)
    segs=[(a,(x0+cap*.2,-cap*.22),(xI-cap*.25,-cap*.3),low),(low,(xI+cap*.45,-cap*.05),(xT-cap*.75,yb),(xT+cap*.05,yb))]
    hair=lambda s: th*(1+1.4*max(0,math.sin(math.pi*min(1,s*2.4)))**2 if s<.42 else 1)
    xb=pos[7][0]+pos[7][1]['b'][2];xe=pos[8][0]+pos[8][1]['b'][2]+cap*.28
    segs2=[((xb-cap*.05,yb),(xb+cap*.5,yb),(xe-cap*.3,yb),(xe-cap*.12,yb)),((xe-cap*.12,yb),(xe+cap*.02,yb),(xe+cap*.04,yb-cap*.1),(xe-cap*.02,yb-cap*.18))]
    return svg(glyphs(pos)+stroke(segs,hair)+stroke(segs2,lambda s:th,ball=th*2),w,cap,right=.42,down=.42)
def n2(f=pit,ls=6,sp=260):
    # serif 式：斜体の小文字。k の足が大きくふくらむ払い、i の点を大きな玉に
    pos,w=layout(f,'akari ito',ls,sp);cap=f.g('k')['b'][3];xh=f.g('x')['b'][3];from lettering import weights
    tk=xh*.3;th=xh*.035
    x0,_=foot(f,pos,1,xh);x1=pos[4][0]+pos[4][1]['b'][2]+xh*.3
    segs=[((x0-tk*.2,xh*.02),(x0+xh*.5,-xh*.55),(x1-xh*1.2,-xh*.75),(x1-xh*.2,-xh*.3)),((x1-xh*.2,-xh*.3),(x1+xh*.15,-xh*.12),(x1+xh*.2,xh*.15),(x1+xh*.02,xh*.22))]
    wd=lambda s: th+(tk*1.15-th)*(max(0,math.sin(math.pi*min(1,s*1.6)))**1.6 if s<.62 else 0)
    return svg(glyphs(pos)+stroke(segs,wd,ball=th*2.4),w,cap,up=1.2,down=.75,right=.2)
def n3(f=bod,ls=150,sp=420):
    # Ramita 式：細い大文字。ITO の I を、細い線で描いた猫に置き換える（猫は字より少し高い）
    pos,w=layout(f,'AKARI ITO',ls,sp);cap=f.g('I')['b'][3];tk,th=weights(f,cap)
    x,g,_=pos[6];c=CATS['sit'];h=cap*1.22;k=h/c['h'];cw=c['w']*k;cx=x+(g['b'][0]+g['b'][2])/2
    cat=f'<path transform="translate({cx-cw/2:.1f},{-h:.1f}) scale({k:.4f})" d="{c["d"]}" fill="none" stroke="currentColor" stroke-width="{th/k*1.1:.1f}" stroke-linejoin="round"/>'
    return svg(glyphs(pos,skip=(6,))+cat,w,cap,up=1.4,down=.15)
def n4(f=abril):
    # Miles Davis 式：2行、字を詰めて重ねる。ITO は AKARI と同じ幅まで大きく
    cap=f.g('I')['b'][3];p1,w1=layout(f,'AKARI',-34,0);p2,w2=layout(f,'ITO',-30,0);k=w1/w2
    top=glyphs(p1);bot=f'<g transform="translate(0,{cap*k*1.0+cap*.06:.1f}) scale({k:.4f})">{glyphs(p2)}</g>'
    H=cap+cap*k+cap*.06
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-cap*.08:.0f} {-cap*1.08:.0f} {w1+cap*.16:.0f} {H+cap*.2:.0f}" role="img" aria-label="AKARI ITO"><g fill="currentColor">{top}{bot}</g></svg>'
def n5(f=bit,ls=110,sp=380):
    # chavín 式：斜体の小文字を広く空けて並べる。最初の a に入りの線、最後の o から出る払い
    pos,w=layout(f,'akari ito',ls,sp);cap=f.g('k')['b'][3];xh=f.g('x')['b'][3];th=xh*.04
    xo=pos[8][0]+pos[8][1]['b'][2]
    segs=[((xo-xh*.1,xh*.75),(xo+xh*.5,xh*1.0),(xo+xh*1.1,xh*.6),(xo+xh*.9,xh*.25)),((xo+xh*.9,xh*.25),(xo+xh*.8,xh*.05),(xo+xh*.55,xh*.02),(xo+xh*.5,xh*.2))]
    return svg(glyphs(pos)+stroke(segs,lambda s:th,ball=th*2.2),w,cap,up=1.2,down=.4,right=.9)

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
.big{{padding:8px 4px}}.big svg{{display:block;width:100%;height:auto;max-height:300px}}
.row{{display:grid;grid-template-columns:1fr 1fr;gap:8px}}
.small,.dark{{display:flex;align-items:center;justify-content:center;padding:12px;min-height:80px;border:1px solid var(--line)}}
.small svg,.dark svg{{display:block;height:48px;width:auto;max-width:100%}}.dark{{background:#111;color:#f3eee3;border-color:#111}}
.src{{margin-top:32px;font-size:12px;color:var(--mute)}}
</style></head><body><main>
<h1>AKARI ITO 専用レタリング案（第10案）</h1>
<p class="lead">「对对对」と言ってもらった参考のやり方で、5つの方向を作りました。番号の横が、手本にした作品です。<!--{stamp}--></p>
<div class="grid">{cards}</div>
<p class="src">足した線（細い線の渡り・払い・玉の止め）は、このロゴのために設計したもの。P3 の猫はパブリックドメインの影絵の輪郭を細い線でなぞったもの。土台の字：Abril Fatface・Playfair Display・Bodoni Moda（SIL OFL）。前の案：<a href="logo-9.html">第9案</a>・<a href="logo-8.html">第8案</a>・<a href="logo-7.html">第7案</a>。</p>
</main></body></html>'''

if __name__ == '__main__':
    import time
    L = [('P1', '細い線が字から字へ渡る', '手本：ROYCE。R の足から細い線が I の下をくぐり、語の間を上がって T の横棒につながる。', n1),
         ('P2', '斜体と、大きくふくらむ払い', '手本：Pentagram「serif」。小文字の斜体。k の足が大きくふくらんで ari の下をくぐる。', n2),
         ('P3', '字のひとつが、細い線の猫に', '手本：Clinica Ramita（I が花）。ITO の I の位置に、細い線だけで描いた座る猫。字より少し高い。', n3),
         ('P4', '2行に重ねて、詰める', '手本：Miles Davis。字を重なるほど詰め、ITO を AKARI と同じ幅まで大きく。', n4),
         ('P5', '広く空けた斜体と、出の払い', '手本：chavín。小文字の斜体を広く空けて並べ、最後の o から細い払いが出て玉で止まる。', n5)]
    stamp = 'v10-' + time.strftime('%H%M%S')
    cards = ''.join(f'<section class="card"><header><b>{i}</b><h2>{n}</h2><p>{d}</p></header><div class="big">{fn()}</div><div class="row"><div class="small">{fn()}</div><div class="dark">{fn()}</div></div></section>' for i, n, d, fn in L)
    open('logo.html', 'w').write(PAGE.format(cards=cards, stamp=stamp)); print(stamp)
