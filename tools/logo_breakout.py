# ロゴ「破框」：写真を太い字の中に入れ、切り抜いた人物だけを字の前に重ねて、字の外へはみ出させる。
# 手本：小红书「一张照片，玩出字体破框艺术」（語図）。作り：色の面 → 写真で塗った字 → 細い楕円の線 → 切り抜いた人物 → 小さい文字。
# python3 tools/logo_breakout.py <切り抜きの元PNGのフォルダ> → logo-breakout.html
import sys, json, re, colorsys, time
sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
import lettering_x as X

OUT = sys.argv[1] if len(sys.argv) > 1 else None
FRONT = json.load(open('data/breakout.json'))
CUT = json.loads(re.search(r'window\.CUTOUTS = (\{.*\});', open('data/cutouts.js').read(), re.S).group(1))
SIZES = None

def bbox_frac(src):
    """切り抜き（余白を切りつめた WebP）が、元の写真のどこにあるか（割合）。元の透明 PNG から量る。無ければ data/cutbox.json"""
    n = src.split('/')[-1].rsplit('.', 1)[0]
    a = np.array(Image.open(f'{OUT}/{n}__birefnet-general.png'))[:, :, 3]; ys, xs = np.where(a > 10); h, w = a.shape
    return [float(xs.min() / w), float(ys.min() / h), float((xs.max() + 1) / w), float((ys.max() + 1) / h)]

def tone(cut_src):
    """人物のいちばん鮮やかな色から、背景の色を決める（濃く・はっきり）"""
    im = Image.open(cut_src).convert('RGBA'); im.thumbnail((200, 200)); a = np.array(im).reshape(-1, 4); a = a[a[:, 3] > 200][:, :3] / 255.
    hsv = np.array([colorsys.rgb_to_hsv(*p) for p in a]); sc = hsv[:, 1] * (.4 + hsv[:, 2]); top = hsv[np.argsort(sc)[-max(20, len(hsv) // 8):]]
    h = float(np.median(top[:, 0])); s = float(np.clip(np.median(top[:, 1]) * 1.15, .55, .9)); v = float(np.clip(np.median(top[:, 2]), .42, .78))
    if np.median(hsv[:, 1]) < .12 and np.median(top[:, 1]) < .3: s, v = .5, .3            # 色の少ない写真は濃い紺
    r, g, b = colorsys.hsv_to_rgb(h, s, v); return '#%02x%02x%02x' % (int(r * 255), int(g * 255), int(b * 255))

def wrap(t, g):
    """clipPath の中には <g> を置けないので、外側の変形を各 path に直接つける"""
    return g.replace('<path transform="', '<path transform="' + t + ' ')

def glyphs(f, text, ls):
    g, box, pos, W = X.run(f, text, ls, 0); return g, box

def card(src, word='stack', font='anton', bg=None, uid='b'):
    c = CUT[src]; fx0, fy0, fx1, fy1 = BOX[src]; pw, ph = Image.open(src).size
    VW, VH = 1000, 1380
    f = X.FP('anton-latin.woff2') if font == 'anton' else X.F('bodoni-moda', 900)
    if word == 'stack':
        g1, b1 = glyphs(f, 'AKARI', 6 if font == 'anton' else -40); g2, b2 = glyphs(f, 'ITO', 6 if font == 'anton' else -30)
        bw = 840; k1 = bw / (b1[2] - b1[0]); k2 = bw / (b2[2] - b2[0]); h1 = (b1[3] - b1[1]) * k1; h2 = (b2[3] - b2[1]) * k2; gap = 26
        if h1 + h2 + gap > 1060: s = 1060 / (h1 + h2 + gap); bw *= s; k1 *= s; k2 *= s; h1 *= s; h2 *= s
        x0 = (VW - bw) / 2; y0 = 150; bh = h1 + gap + h2
        letters = (wrap(f'translate({x0 - b1[0] * k1:.1f},{y0 + h1 + b1[1] * k1:.1f}) scale({k1:.4f})', g1)
                   + wrap(f'translate({x0 - b2[0] * k2:.1f},{y0 + bh + b2[1] * k2:.1f}) scale({k2:.4f})', g2))
    else:
        g1, b1 = glyphs(f, word, 6 if font == 'anton' else -40); bw = 880; k1 = bw / (b1[2] - b1[0]); h1 = (b1[3] - b1[1]) * k1
        VH = 1000; x0 = (VW - bw) / 2; bh = h1; y0 = (VH - bh) / 2 - 40
        letters = wrap(f'translate({x0 - b1[0] * k1:.1f},{y0 + h1 + b1[1] * k1:.1f}) scale({k1:.4f})', g1)
    # 写真の大きさと位置：字のかたまりを覆う。人物は字より少し大きく（上か下へはみ出す）
    cover = max(bw / pw, bh / ph); pers = (bh * 1.12) / ((fy1 - fy0) * ph); sc = max(cover, min(pers, cover * 1.6))
    W, H = pw * sc, ph * sc; pcx = (fx0 + fx1) / 2 * W; pcy = (fy0 + fy1) / 2 * H
    px = x0 + bw / 2 - pcx; py = y0 + bh / 2 - pcy
    px = min(x0, max(x0 + bw - W, px)); py = min(y0, max(y0 + bh - H, py))             # 字の中に写真の無い所を作らない
    cx, cy, cw, ch = px + fx0 * W, py + fy0 * H, (fx1 - fx0) * W, (fy1 - fy0) * H
    bg = bg or tone(c['src']); ink = '#fff4dc'; fr = FRONT[src]['src']
    ex, ey = VW / 2, y0 + bh * .62
    orbit = f'<ellipse cx="{ex:.0f}" cy="{ey:.0f}" rx="{bw * .56:.0f}" ry="{bh * .2:.0f}" transform="rotate(-9 {ex:.0f} {ey:.0f})" fill="none" stroke="{ink}" stroke-width="3"/>'
    ty = y0 + bh + (VH - y0 - bh) * .55
    small = (f'<text x="{VW / 2}" y="{ty:.0f}" text-anchor="middle" font-size="26" letter-spacing="14" fill="{ink}" font-family="Arial,Helvetica,sans-serif">STYLIST</text>'
             f'<text x="{VW / 2}" y="{ty + 44:.0f}" text-anchor="middle" font-size="24" letter-spacing="10" fill="{ink}" font-family="Hiragino Kaku Gothic ProN,Hiragino Sans,Yu Gothic,Noto Sans JP,Meiryo,sans-serif">伊藤 あかり</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {VW} {VH}" role="img" aria-label="AKARI ITO">'
            f'<defs><clipPath id="{uid}c">{letters}</clipPath><filter id="{uid}s" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur in="SourceAlpha" stdDeviation="9"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .42 0"/></filter></defs><rect width="{VW}" height="{VH}" fill="{bg}"/>'
            f'<g clip-path="url(#{uid}c)"><rect x="{x0:.0f}" y="{y0:.0f}" width="{bw:.0f}" height="{bh:.0f}" fill="{ink}"/><image href="{src}" x="{px:.1f}" y="{py:.1f}" width="{W:.1f}" height="{H:.1f}" preserveAspectRatio="none"/></g>'
            # 手前の部分の影を、字の中の写真に落とす（前と後ろの差を見せる）
            f'<g clip-path="url(#{uid}c)"><image href="{fr}" x="{px + 10:.1f}" y="{py + 16:.1f}" width="{W:.1f}" height="{H:.1f}" preserveAspectRatio="none" filter="url(#{uid}s)"/></g>'
            f'{orbit}<image href="{fr}" x="{px:.1f}" y="{py:.1f}" width="{W:.1f}" height="{H:.1f}" preserveAspectRatio="none"/>{small}</svg>')

PICK = [('images/works/personal-04.jpg', 'stack', 'anton'), ('images/tumblr/01-uniqlo-01.jpg', 'stack', 'anton'), ('images/tumblr/01-uniqlo-10.jpg', 'stack', 'anton'),
        ('images/tumblr/05-uniqlo-2-01.jpg', 'stack', 'anton'), ('images/tumblr/04-elura-06.jpg', 'stack', 'anton'), ('images/tumblr/07-global-work-02.jpg', 'stack', 'anton'),
        ('images/tumblr/06-kids-04.jpg', 'stack', 'anton'), ('images/works/personal-04.jpg', 'AKARI', 'anton'), ('images/tumblr/01-uniqlo-10.jpg', 'ITO', 'anton')]

PAGE = """<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>AKARI ITO ロゴ：字から人がはみ出す</title><!--STAMP-->
<style>
:root{--bg:#f3eee3;--ink:#111;--mute:#5b5750;--line:#d8d0c2}*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:14px/1.7 "Hiragino Kaku Gothic ProN","Hiragino Sans","Yu Gothic","Noto Sans JP",Meiryo,sans-serif}
main{max-width:1180px;margin:0 auto;padding:24px 14px 60px}h1{font-size:22px;line-height:1.3;margin:0 0 6px}h2{font-size:16px;margin:26px 0 8px;padding-top:12px;border-top:2px solid var(--ink)}
.lead{color:var(--mute);margin:0 0 12px;max-width:52em;font-size:13px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:10px}
figure{margin:0;background:#fff;border:1px solid var(--line);padding:10px}figure svg,figure img{display:block;width:100%;height:auto}figcaption{font-size:12px;color:var(--mute);margin-top:6px}figcaption b{color:var(--ink);font-size:14px;margin-right:6px}
.refs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;max-width:640px}a{color:inherit}
table{border-collapse:collapse;width:100%;font-size:13px;background:#fff;margin-top:8px}th,td{border:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}
</style></head><body><main>
<h1>ロゴ：写真を字の中に入れて、人が字の外へはみ出す</h1>
<p class="lead">手本は小红书「一张照片，玩出字体破框艺术」。上が手本（参考）、下が同じ作りで作った AKARI ITO です。人物を全部字の前に置くのではなく、写真の奥行きを量って、<b>手前にある部分（頭・手前の脚や腕・かばん）だけ</b>が字の外へ出て、<b>奥にある部分は字の中</b>に残るようにしました。文字は名前と肩書きだけ（手本にある手書きの英語の一言は、作った文句になるので入れていません）。<a href="logo.html">ロゴ案の一覧へ戻る</a></p>
<h2>手本（参考）</h2>
<div class="refs"><figure><img src="images/ref/breakout/hoops.jpg" alt="手本 1" loading="lazy"><figcaption>上：もとの写真／下：字の中に写真、人だけが字の前に出る</figcaption></figure><figure><img src="images/ref/breakout/hike.jpg" alt="手本 2" loading="lazy"><figcaption>背景の色は写真から取り、線と小さい文字は1色</figcaption></figure></div>
<h2>再現（AKARI ITO）</h2>
<div class="grid">CARDS</div>
<h2>手本とのちがい（並べて見て）</h2>
<table><tr><th>手本</th><th>こちら</th></tr>
<tr><td>手前のもの（手・ボール・前の脚）は字の外、奥のもの（胴・後ろの脚・背景）は字の中</td><td>奥行きを推定して、人物の手前半分＋頭を字の外に出した。境目は奥行きの数字で切っているので、腕の途中で切れるなど不自然な所がある</td></tr>
<tr><td>手前のものは大きく写っていて（広角）、前後の差がはっきり</td><td>手持ちの写真は望遠ぎみで前後の差が小さい。手前の部分の影を字の中に落として差を足した</td></tr>
<tr><td>顔は必ず全部見える</td><td>頭は必ず字の外に出すようにした（頭だけ浮いて見える写真がある）</td></tr>
<tr><td>手書きの一言・落書き・ざらつき</td><td>入れていない（作った文句を使わない決まり）</td></tr></table>
</main></body></html>"""

if __name__ == '__main__':
    global BOX
    try: BOX = json.load(open('data/cutbox.json'))
    except FileNotFoundError: BOX = {}
    if OUT:
        for s in CUT: BOX[s] = bbox_frac(s)
        json.dump(BOX, open('data/cutbox.json', 'w'), indent=0)
    cards = ''
    for i, (src, word, font) in enumerate(PICK):
        nm = f'B{i + 1}'; d = ('2行' if word == 'stack' else word + ' だけ') + '・' + ('太い細身の字' if font == 'anton' else 'N1 の書体')
        cards += f'<figure>{card(src, word, font, uid=nm.lower())}<figcaption><b>{nm}</b>{d}</figcaption></figure>'
    stamp = 'vbk-' + time.strftime('%H%M%S'); open('logo-breakout.html', 'w').write(PAGE.replace('STAMP', stamp).replace('CARDS', cards)); print(stamp)
