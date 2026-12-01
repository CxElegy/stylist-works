# 人物の切り抜き（背景を消す）。pip install rembg onnxruntime。使い方：python3 tools/cutout.py birefnet-general <出力フォルダ> <写真...>
# メモリを食うので1枚ずつ実行する。出力は透明 PNG。12K などで使う WebP と data/cutouts.js は、verify/specs/12k.md「第2版」の手順で作った。
import sys, time
from rembg import new_session, remove
from PIL import Image
model, out = sys.argv[1], sys.argv[2]; s = new_session(model)
for p in sys.argv[3:]:
    t = time.time(); im = Image.open(p).convert('RGB'); im.thumbnail((1600, 1600))
    r = remove(im, session=s, post_process_mask=False)
    n = p.split('/')[-1].rsplit('.', 1)[0]; r.save(f'{out}/{n}__{model}.png'); print(n, model, round(time.time() - t, 1), flush=True)
