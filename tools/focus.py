# 写真ごとに「人物の中心」を量って data/focus.js に書く（13H 第 3 版：写真を切って大きく見せるとき、顔を切らないため）。
# 使い方：python3 tools/focus.py <切り抜きの追加フォルダ>
# 切り抜きは images/cutout/mask-<名前>.png（元写真と同じ大きさ）、追加フォルダの <名前>__birefnet-portrait.png の順に探す。
# 値：[x, y]（0〜1）。x = 人物の上半分（頭と胸）の左右の重心、y = 人物の上端から高さの 18% の所（顔のあたり）。
import sys, json, re, os
from PIL import Image
import numpy as np

extra = sys.argv[1] if len(sys.argv) > 1 else ""
txt = open("data/selection.js", encoding="utf-8").read()
items = []
for m in re.finditer(r'"(images/[^"]+\.jpg)"', txt):
    if m.group(1) not in items: items.append(m.group(1))

def alpha_of(name):
    for p in (f"images/cutout/mask-{name}.png", os.path.join(extra, f"{name}__birefnet-portrait.png")):   # images/cutout/*.webp は人物の外側を切りつめてあるので位置に使えない
        if os.path.exists(p):
            im = Image.open(p)
            a = np.asarray(im.getchannel("A") if "A" in im.getbands() else im.convert("L"), dtype=np.float32) / 255
            return a, p
    return None, None

out, report = {}, []
for src in items:
    name = src.split("/")[-1][:-4]
    a, p = alpha_of(name)
    if a is None: report.append(f"{name}: 切り抜きなし → 中央上寄り"); continue
    h, w = a.shape
    ys, xs = np.nonzero(a > .5)
    if len(ys) < 50: report.append(f"{name}: 人物が見つからない"); continue
    top, bot = ys.min(), ys.max()
    up = (ys <= top + (bot - top) * .45)
    fx = float(xs[up].mean()) / w
    fy = float(top + (bot - top) * .18) / h
    out[src] = [round(fx, 3), round(min(.6, fy), 3)]
    report.append(f"{name}: x {fx:.2f} y {fy:.2f}（{os.path.basename(p)}）")

with open("data/focus.js", "w", encoding="utf-8") as f:
    f.write("/* 写真ごとの人物の中心 [x, y]（0〜1）。tools/focus.py が切り抜きから量って書く。13H で写真を切って見せるときの位置 */\n")
    f.write("window.FOCUS = " + json.dumps(out, ensure_ascii=False, indent=0) + ";\n")
print("\n".join(report))
