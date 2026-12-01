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
