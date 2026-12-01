# 第22案：太い字のロゴに「透明なガラス」の質感をつける。
# 手本：小红书「设计师词典 25｜透明与半透明质感」の表紙の A（Transparent）。見たこと：面はほぼ透明で後ろが見える／字のふちの内側に、もう一本の線で区切られた
# 帯（面取り）がある／帯は白〜うすい青で、角に白い光／下に淡い青い影。→ 面・内側の線・帯・外のふち・斜めのつや・影 の6層で組む。
import re
_n = [0]

def glass(svg, bev=.03, kind='a'):
    """svg：ロゴ（黒い字）。bev：面取りの帯の幅（viewBox の高さに対する割合）。kind：a＝透明 / b＝半透明の青 / p＝ふちに虹色"""
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', svg).group(1).split()]
    inner = re.sub(r'^.*?<svg[^>]*>|</svg>\s*$', '', svg, flags=re.S)
    inner = re.sub(r'<(defs|clipPath)\b.*?</\1>', '', inner, flags=re.S)
    inner = re.sub(r'\s(fill|stroke|fill-opacity|stroke-width|stroke-linecap|stroke-linejoin|clip-path)="[^"]*"', '', inner)
    _n[0] += 1; i = f'gl{_n[0]}'; H = vb[3]; w = H * bev; hair = max(H * .0045, 1.2); d = H * .018
    pad = H * .08; box = f'{vb[0] - pad:.0f} {vb[1] - pad:.0f} {vb[2] + 2 * pad:.0f} {vb[3] + 2 * pad:.0f}'
    band = {'a': [('0', '#ffffff', '1'), ('.25', '#e6eeff', '.95'), ('.5', '#6f8dd2', '.9'), ('.78', '#4464b4', '.9'), ('1', '#f2f6ff', '1')],
            'b': [('0', '#ffffff', '.9'), ('.5', '#7ea2e6', '.75'), ('1', '#dfe9ff', '.9')],
            'p': [('0', '#ffd6f2', '.95'), ('.3', '#bfe3ff', '.9'), ('.55', '#c9ffd9', '.85'), ('.8', '#fff3b8', '.9'), ('1', '#ffc9e6', '.95')]}[kind]
    face = {'a': ('#f4f8ff', '.34'), 'b': ('#8fb0ee', '.5'), 'p': ('#ffffff', '.26')}[kind]
    stops = ''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in band)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" role="img" aria-label="AKARI ITO">'
            f'<defs><g id="{i}">{inner}</g><clipPath id="{i}c">{inner}</clipPath>'
            f'<linearGradient id="{i}g" x1="0" y1="0" x2="1" y2="1">{stops}</linearGradient>'
            f'<linearGradient id="{i}s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset=".38" stop-color="#fff" stop-opacity=".2"/><stop offset=".4" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            f'<filter id="{i}f" x="-10%" y="-20%" width="120%" height="150%"><feGaussianBlur stdDeviation="{d * .55:.1f}"/></filter></defs>'
            f'<use href="#{i}" fill="#3f5aa6" fill-opacity=".45" transform="translate({d * .6:.1f},{d * 1.6:.1f})" filter="url(#{i}f)"/>'
            f'<use href="#{i}" fill="{face[0]}" fill-opacity="{face[1]}"/>'
            f'<use href="#{i}" fill="url(#{i}s)"/>'
            f'<g clip-path="url(#{i}c)" fill="none" stroke-linejoin="round">'
            f'<use href="#{i}" stroke="#2f4688" stroke-opacity=".8" stroke-width="{2 * (w + hair * 2.2):.1f}"/>'
            f'<use href="#{i}" stroke="#ffffff" stroke-opacity="1" stroke-width="{2 * (w + hair):.1f}"/>'
            f'<use href="#{i}" stroke="url(#{i}g)" stroke-width="{2 * w:.1f}"/></g>'
            f'<use href="#{i}" fill="none" stroke="#ffffff" stroke-opacity=".95" stroke-width="{hair * 1.3:.1f}" stroke-linejoin="round"/></svg>')

# ---------------------------------------------------------------- 第23案：手本の7種類の質感（Transparent / Translucent / Frosted / Acrylic / Resin / Refraction / Prismatic）
# 字の後ろの背景も SVG の中に描く（すりガラスのぼかし・屈折のゆがみは、背景を字の形で切り抜いて加工するため）。
def _parse(svg):
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', svg).group(1).split()]
    inner = re.sub(r'^.*?<svg[^>]*>|</svg>\s*$', '', svg, flags=re.S)
    inner = re.sub(r'<(defs|clipPath)\b.*?</\1>', '', inner, flags=re.S)
    inner = re.sub(r'\s(fill|stroke|fill-opacity|stroke-width|stroke-linecap|stroke-linejoin|clip-path)="[^"]*"', '', inner)
    return vb, inner

def _spec(i, s, scale=5, const=1.1, exp=24, az=225, el=55, color='#ffffff'):
    return (f'<filter id="{i}" x="-15%" y="-25%" width="130%" height="150%" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="{s:.1f}" result="b"/>'
            f'<feSpecularLighting in="b" surfaceScale="{scale}" specularConstant="{const}" specularExponent="{exp}" lighting-color="{color}" result="sp"><feDistantLight azimuth="{az}" elevation="{el}"/></feSpecularLighting>'
            f'<feComposite in="sp" in2="SourceAlpha" operator="in" result="sp2"/><feComposite in="SourceGraphic" in2="sp2" operator="arithmetic" k1="0" k2="1" k3="1" k4="0"/></filter>')

def fx(svg, kind, bev=.024):
    vb, inner = _parse(svg); _n[0] += 1; i = f'fx{_n[0]}'; H = vb[3]; W = vb[2]
    px = max(W * .12, H * .25); py = H * .28; X0, Y0, BW, BH = vb[0] - px, vb[1] - py, W + 2 * px, H + 2 * py
    cx, cy = vb[0] + W / 2, vb[1] + H / 2; hair = max(H * .0045, 1.2); w = H * bev; d = H * .018
    R = lambda fill, op=1: f'<rect x="{X0:.0f}" y="{Y0:.0f}" width="{BW:.0f}" height="{BH:.0f}" fill="{fill}" fill-opacity="{op}"/>'
    C = lambda x, y, r, fill, op=1: f'<circle cx="{X0 + BW * x:.0f}" cy="{Y0 + BH * y:.0f}" r="{BH * r:.0f}" fill="{fill}" fill-opacity="{op}"/>'
    LG = lambda n, stops, x2=1, y2=1: f'<linearGradient id="{i}{n}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + ''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops) + '</linearGradient>'
    defs = f'<g id="{i}L">{inner}</g><clipPath id="{i}c">{inner}</clipPath>'
    defs += LG('s', [('0', '#fff', '.7'), ('.38', '#fff', '.18'), ('.4', '#fff', '0'), ('1', '#fff', '0')])
    defs += f'<filter id="{i}sh" x="-15%" y="-25%" width="130%" height="160%"><feGaussianBlur stdDeviation="{d * .6:.1f}"/></filter>'
    U = lambda extra: f'<use href="#{i}L" {extra}/>'
    body = ''
    if kind == 'transparent':
        defs += LG('g', [('0', '#ffffff', '1'), ('.25', '#e6eeff', '.95'), ('.5', '#6f8dd2', '.9'), ('.78', '#4464b4', '.9'), ('1', '#f2f6ff', '1')]) + LG('bg', [('0', '#cfd9f1', '1'), ('1', '#aebde3', '1')])
        bg = R(f'url(#{i}bg)') + C(.24, .56, .42, '#8ea3d6') + C(.78, .3, .5, '#c9bfe9', .5)
        body = (bg + U(f'fill="#3f5aa6" fill-opacity=".45" transform="translate({d * .6:.1f},{d * 1.6:.1f})" filter="url(#{i}sh)"') + U('fill="#f4f8ff" fill-opacity=".34"') + U(f'fill="url(#{i}s)"')
                + f'<g clip-path="url(#{i}c)" fill="none" stroke-linejoin="round">' + U(f'stroke="#2f4688" stroke-opacity=".8" stroke-width="{2 * (w + hair * 2.2):.1f}"') + U(f'stroke="#fff" stroke-width="{2 * (w + hair):.1f}"') + U(f'stroke="url(#{i}g)" stroke-width="{2 * w:.1f}"') + '</g>'
                + U(f'fill="none" stroke="#fff" stroke-opacity=".95" stroke-width="{hair * 1.3:.1f}" stroke-linejoin="round"'))
    elif kind == 'translucent':
        defs += LG('g', [('0', '#9fd2ee', '.78'), ('.5', '#8fa6ee', '.82'), ('1', '#b79bea', '.8')], 1, .3) + LG('bg', [('0', '#e9ecfb', '1'), ('1', '#d6dcf6', '1')])
        bg = R(f'url(#{i}bg)') + C(.2, .35, .4, '#b7c3f2', .7) + C(.75, .6, .5, '#cbbdf0', .55) + C(.55, .2, .25, '#a9d3f3', .6)
        body = (bg + U(f'fill="#5f78c8" fill-opacity=".22" transform="translate({d * .4:.1f},{d * 1.1:.1f})" filter="url(#{i}sh)"') + U(f'fill="url(#{i}g)"') + U(f'fill="url(#{i}s)" opacity=".7"')
                + U(f'fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="{hair * 1.2:.1f}"') + C(.36, .62, .34, '#ffffff', .2) + C(.68, .4, .3, '#8fa8ee', .16))
    elif kind == 'frosted':
        defs += LG('bg', [('0', '#eef0f6', '1'), ('1', '#e2e6f0', '1')])
        defs += f'<filter id="{i}bl" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="{H * .06:.1f}"/></filter>'
        defs += f'<filter id="{i}n" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="{1.6 / max(H, 1) * 60:.3f}" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .22 0"/></filter>'
        defs += f'<filter id="{i}so" x="-5%" y="-10%" width="110%" height="120%"><feGaussianBlur stdDeviation="{H * .006:.1f}"/></filter>'
        rx = BH * .08; px2, py2 = px * .45, py * .42; panel = f'x="{X0 + px2:.0f}" y="{Y0 + py2:.0f}" width="{BW - 2 * px2:.0f}" height="{BH - 2 * py2:.0f}" rx="{rx:.0f}"'
        defs += f'<clipPath id="{i}p"><rect {panel}/></clipPath>'
        blobs = C(.16, .3, .46, '#7ea6ea') + C(.86, .72, .44, '#f39a8c') + f'<path d="M{X0 + BW * .62:.0f},{Y0 + BH * .02:.0f}L{X0 + BW * .8:.0f},{Y0 + BH * .46:.0f}L{X0 + BW * .44:.0f},{Y0 + BH * .46:.0f}Z" fill="#6fc3a2"/>' + C(.3, .95, .3, '#f4c84a')
        bg = R(f'url(#{i}bg)') + blobs
        body = (bg + f'<g clip-path="url(#{i}p)"><g filter="url(#{i}bl)">{R("#e8ebf4")}{blobs}</g>{R("#ffffff", .38)}<rect {panel} filter="url(#{i}n)"/></g>'
                + f'<rect {panel} fill="none" stroke="#fff" stroke-opacity=".8" stroke-width="{hair * 1.4:.1f}"/>'
                + U(f'fill="#5b6a96" fill-opacity=".25" transform="translate(0,{d * .9:.1f})" filter="url(#{i}sh)"') + f'<g filter="url(#{i}so)">' + U('fill="#ffffff" fill-opacity=".86"') + '</g>')
    elif kind == 'acrylic':
        defs += LG('bg', [('0', '#3f79cf', '1'), ('.6', '#7ba6e3', '1'), ('1', '#b9d0f3', '1')], .3, 1) + _spec(f'{i}sp', H * .012, 6, 1.3, 30)
        n = 5; dx, dy = H * .007, H * .012; side = ''.join(U(f'fill="none" stroke="#fff" stroke-opacity="{.16 + .05 * k:.2f}" stroke-width="{hair:.1f}" transform="translate({dx * k:.1f},{dy * k:.1f})"') for k in range(n, 0, -1))
        body = (R(f'url(#{i}bg)') + C(.5, .1, .5, '#ffffff', .18) + U(f'fill="#2f55a8" fill-opacity=".35" transform="translate({dx * n * 1.3:.1f},{dy * n * 1.8:.1f})" filter="url(#{i}sh)"')
                + U(f'fill="#dfeaff" fill-opacity=".2" transform="translate({dx * n:.1f},{dy * n:.1f})"') + side
                + U(f'fill="#dbe8ff" fill-opacity=".34" filter="url(#{i}sp)"') + U(f'fill="url(#{i}s)"')
                + f'<g clip-path="url(#{i}c)" fill="none">' + U(f'stroke="#fff" stroke-opacity=".55" stroke-width="{2 * w * .7:.1f}"') + '</g>'
                + U(f'fill="none" stroke="#fff" stroke-width="{hair * 1.8:.1f}" stroke-linejoin="round"'))
    elif kind == 'resin':
        defs += LG('bg', [('0', '#fbf1e2', '1'), ('1', '#f3e2c8', '1')]) + LG('g', [('0', '#ef8f14', '1'), ('.3', '#f7b651', '.95'), ('.5', '#f6e7cf', '.85'), ('.72', '#8cc4ea', '.95'), ('1', '#4f9fdc', '1')])
        defs += _spec(f'{i}sp', H * .016, 7, .75, 34) + f'<filter id="{i}in" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="{H * .012:.1f}"/></filter>'
        body = (R(f'url(#{i}bg)') + C(.15, .25, .4, '#f8cf8f', .6) + C(.85, .75, .45, '#bfe1f4', .6)
                + U(f'fill="#b9722a" fill-opacity=".35" transform="translate({d * .5:.1f},{d * 1.6:.1f})" filter="url(#{i}sh)"')
                + U(f'fill="url(#{i}g)" filter="url(#{i}sp)"')
                + f'<g clip-path="url(#{i}c)" fill="none" filter="url(#{i}in)">' + U(f'stroke="#a85a10" stroke-opacity=".6" stroke-width="{2 * w:.1f}"') + '</g>'
                + f'<g clip-path="url(#{i}c)">' + C(.3, .2, .5, '#ffffff', .28) + '</g>' + U(f'fill="none" stroke="#fff" stroke-opacity=".8" stroke-width="{hair:.1f}"'))
    elif kind == 'refraction':
        g = H * .09; grid = ''.join(f'<path d="M{X0 + k * g:.0f},{Y0:.0f}V{Y0 + BH:.0f}" stroke="#c9c9c9" stroke-width="{hair * .5:.1f}"/>' for k in range(int(BW / g) + 2)) + ''.join(f'<path d="M{X0:.0f},{Y0 + k * g:.0f}H{X0 + BW:.0f}" stroke="#c9c9c9" stroke-width="{hair * .5:.1f}"/>' for k in range(int(BH / g) + 2))
        lx, ly, lr = cx + W * .1, cy + H * .02, min(BH * .47, W * .34)
        defs += (f'<clipPath id="{i}lens"><ellipse cx="{lx:.0f}" cy="{ly:.0f}" rx="{lr * 1.25:.0f}" ry="{lr:.0f}"/></clipPath>'
                 f'<filter id="{i}w" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="turbulence" baseFrequency="{.9 / max(H, 1):.5f} {1.6 / max(H, 1):.5f}" numOctaves="1" seed="7" result="t"/><feDisplacementMap in="SourceGraphic" in2="t" scale="{H * .09:.0f}" xChannelSelector="R" yChannelSelector="G"/></filter>'
                 f'<radialGradient id="{i}rg" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff" stop-opacity=".0"/><stop offset=".8" stop-color="#9fb4d8" stop-opacity=".12"/><stop offset="1" stop-color="#3b4a66" stop-opacity=".4"/></radialGradient>')
        sc = f'translate({lx:.1f},{ly:.1f}) scale(1.5) translate({-lx:.1f},{-ly:.1f})'
        body = (R('#ffffff') + grid + U('fill="#0d0d0d"')
                + f'<g clip-path="url(#{i}lens)">{R("#ffffff")}<g transform="{sc}" filter="url(#{i}w)">{grid}'
                + U(f'fill="#19c8ff" fill-opacity=".8" transform="translate({-H * .012:.1f},0)"') + U(f'fill="#ff3fb4" fill-opacity=".8" transform="translate({H * .012:.1f},0)"') + U('fill="#0d0d0d"') + '</g>'
                + f'<ellipse cx="{lx:.0f}" cy="{ly:.0f}" rx="{lr * 1.25:.0f}" ry="{lr:.0f}" fill="url(#{i}rg)"/></g>'
                + f'<ellipse cx="{lx:.0f}" cy="{ly:.0f}" rx="{lr * 1.25:.0f}" ry="{lr:.0f}" fill="none" stroke="#fff" stroke-width="{hair * 3:.1f}"/><ellipse cx="{lx:.0f}" cy="{ly:.0f}" rx="{lr * 1.25:.0f}" ry="{lr:.0f}" fill="none" stroke="#7d8aa3" stroke-opacity=".6" stroke-width="{hair:.1f}"/>'
                + f'<path d="M{lx - lr * .9:.0f},{ly - lr * .45:.0f}A{lr * 1.1:.0f},{lr * .9:.0f} 0 0 1 {lx - lr * .1:.0f},{ly - lr * .88:.0f}" fill="none" stroke="#fff" stroke-opacity=".9" stroke-width="{hair * 4:.1f}" stroke-linecap="round"/>')
    elif kind == 'prismatic':
        rain = [('0', '#2a1f8f', '1'), ('.16', '#3a5cf0', '1'), ('.3', '#19c6d8', '1'), ('.44', '#f4e23c', '1'), ('.58', '#ff7a2a', '1'), ('.72', '#e8338f', '1'), ('.86', '#5a2fd0', '1'), ('1', '#1f2a7a', '1')]
        defs += LG('bg', [('0', '#ebe6fb', '1'), ('1', '#d5dcf7', '1')]) + LG('r', rain, 1, .35) + LG('rb', [(o, c, '.55') for o, c, a in rain], 0, 1) + _spec(f'{i}sp', H * .012, 4, .5, 30)
        beam = f'<path d="M{X0 + BW * .34:.0f},{Y0 + BH * .5:.0f}L{X0 + BW:.0f},{Y0 + BH * .08:.0f}V{Y0 + BH * .7:.0f}Z" fill="url(#{i}rb)"/>'
        tri = f'<path d="M{X0 + BW * .2:.0f},{Y0 + BH * .86:.0f}L{X0 + BW * .34:.0f},{Y0 + BH * .1:.0f}L{X0 + BW * .5:.0f},{Y0 + BH * .86:.0f}Z" fill="#ffffff" fill-opacity=".35" stroke="#fff" stroke-width="{hair * 1.5:.1f}"/>'
        body = (R(f'url(#{i}bg)') + beam + tri + f'<path d="M{X0:.0f},{Y0 + BH * .62:.0f}L{X0 + BW * .3:.0f},{Y0 + BH * .52:.0f}" stroke="#fff" stroke-width="{hair * 2:.1f}"/>'
                + U(f'fill="#4a3aa8" fill-opacity=".3" transform="translate({d * .5:.1f},{d * 1.4:.1f})" filter="url(#{i}sh)"')
                + U(f'fill="url(#{i}r)" filter="url(#{i}sp)"') + U(f'fill="url(#{i}s)" opacity=".35"'))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{X0:.0f} {Y0:.0f} {BW:.0f} {BH:.0f}" role="img" aria-label="AKARI ITO"><defs>{defs}<clipPath id="{i}v"><rect x="{X0:.0f}" y="{Y0:.0f}" width="{BW:.0f}" height="{BH:.0f}"/></clipPath></defs><g clip-path="url(#{i}v)">{body}</g></svg>')

KINDS = ['transparent', 'translucent', 'frosted', 'acrylic', 'resin', 'refraction', 'prismatic']
