# 「前にあるもの」だけの切り抜きを作る（字から人がはみ出すロゴ用）。
# 写真の奥行きを Depth Anything V2（small、ONNX）で推定し、人物のうちカメラに近い部分（＋顔が切れないよう頭）だけを残す。
# 使い方：python3 tools/depth_front.py <人物の透明PNGのフォルダ> <写真...> → images/breakout/<名前>.webp と data/breakout.json
# モデル：~/.depth/depth_anything_v2_vits.onnx（github.com/fabio-sim/Depth-Anything-ONNX の release v2.0.0）
import sys, json, os
import numpy as np
from PIL import Image, ImageFilter
import onnxruntime as ort
from scipy import ndimage as ndi

def depth(im, sess):
    a = np.asarray(im.convert('RGB').resize((518, 518), Image.BICUBIC), np.float32) / 255.
    a = (a - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]
    d = sess.run(None, {sess.get_inputs()[0].name: a.transpose(2, 0, 1)[None].astype(np.float32)})[0][0]
    d = (d - d.min()) / (d.max() - d.min() + 1e-6)                      # 大きいほど手前
    return np.asarray(Image.fromarray((d * 255).astype(np.uint8)).resize(im.size, Image.BICUBIC), np.float32) / 255.

def front(photo, cutdir, sess, near=.5, head=.17, debug=None):
    n = os.path.basename(photo).rsplit('.', 1)[0]
    im = Image.open(photo).convert('RGB'); im.thumbnail((1300, 1300))
    al = np.asarray(Image.open(f'{cutdir}/{n}__birefnet-general.png').split()[-1].resize(im.size, Image.LANCZOS), np.float32) / 255.
    d = depth(im, sess); person = al > .5; ys, xs = np.where(person); y0, y1 = ys.min(), ys.max()
    dv = d[person]; thr = np.quantile(dv, 1 - near)
    m = (d >= thr) & person
    hd = person & (np.arange(im.size[1])[:, None] < y0 + (y1 - y0) * head)   # 頭は必ず残す（顔を字で切らない）
    m = m | hd
    r = max(3, im.size[1] // 160)
    m = ndi.binary_closing(m, iterations=r); m = ndi.binary_opening(m, iterations=max(2, r // 2))
    lab, k = ndi.label(m)                                                    # 小さなかけらは捨てる
    if k: sz = ndi.sum(m, lab, range(1, k + 1)); m = np.isin(lab, [i + 1 for i, s in enumerate(sz) if s > m.sum() * .03])
    soft = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6)), np.float32) / 255.
    a = np.clip(soft * 1.6 - .3, 0, 1) * al
    out = np.dstack([np.asarray(im), (a * 255).astype(np.uint8)])
    os.makedirs('images/breakout', exist_ok=True); p = f'images/breakout/{n}.webp'; Image.fromarray(out, 'RGBA').save(p, 'WEBP', quality=86, method=6)
    if debug:
        dbg = Image.new('RGB', (im.size[0] * 3, im.size[1]), (200, 60, 60)); dbg.paste(im, (0, 0)); dbg.paste(Image.fromarray((d * 255).astype(np.uint8)).convert('RGB'), (im.size[0], 0)); dbg.paste(Image.fromarray(out, 'RGBA'), (im.size[0] * 2, 0), Image.fromarray(out, 'RGBA')); dbg.thumbnail((1500, 700)); dbg.save(f'{debug}/{n}.jpg', quality=80)
    return p, float(a.sum() / max(1., al.sum()))

if __name__ == '__main__':
    cutdir = sys.argv[1]; sess = ort.InferenceSession(os.path.expanduser('~/.depth/depth_anything_v2_vits.onnx'), providers=['CPUExecutionProvider'])
    try: J = json.load(open('data/breakout.json'))
    except FileNotFoundError: J = {}
    dbg = os.environ.get('DBG')
    for ph in sys.argv[2:]:
        p, share = front(ph, cutdir, sess, debug=dbg); J[ph] = {'src': p, 'share': round(share, 2)}; print(ph, p, round(share, 2), flush=True)
    json.dump(J, open('data/breakout.json', 'w'), indent=0)
