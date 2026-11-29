# 芸術的な書体の見本ページ（fonts.html）を作る。書体ファイル（assets/fonts/art/）から「AKARI ITO」「akari ito」の輪郭を取り出して並べる。
import sys, os, time
sys.path.insert(0, 'tools')
from catlogo import Face
A = 'assets/fonts/art/'
FONTS = [  # (番号, 名前, ファイル, 仲間, ひとこと)
 ('A1', 'Abril Fatface', 'abril-fatface-latin-400', 'ディドン（雑誌の題字）', '太い細いの差が大きい。ファッション誌の表紙の字。'),
 ('A2', 'Playfair Display Black', 'playfair-display-latin-900', 'ディドン（雑誌の題字）', '上品で読みやすい。'),
 ('A3', 'Bodoni Moda Bold', None, 'ディドン（雑誌の題字）', '13A で使っている書体。'),
 ('A4', 'Rozha One', 'rozha-one-latin-400', 'ディドン（雑誌の題字）', 'いちばん太く、黒が強い。'),
 ('A5', 'Gloock', 'gloock-latin-400', 'ディドン（雑誌の題字）', '少しやわらかい今風の明朝。'),
 ('A6', 'Yeseva One', 'yeseva-one-latin-400', 'ディドン（雑誌の題字）', '丸みがあり、女性的。'),
 ('A7', 'Fraunces Black', 'fraunces-latin-900', 'やわらかい明朝', 'ぽってりして、少しゆがんだ味がある。'),
 ('A8', 'Caprasimo', 'caprasimo-latin-400', 'やわらかい明朝', '70年代の雑誌のような、丸く太い明朝。'),
 ('A9', 'Young Serif', 'young-serif-latin-400', 'やわらかい明朝', '素朴で温かい。'),
 ('A10', 'Chonburi', 'chonburi-latin-400', 'やわらかい明朝', '太い細いの差が大きく、丸い。'),
 ('A11', 'Gravitas One', 'gravitas-one-latin-400', '極太の明朝', 'ポスターの極太明朝。'),
 ('A12', 'Ultra', 'ultra-latin-400', '極太の明朝', '西部劇の看板のような極太。'),
 ('A13', 'Limelight', 'limelight-latin-400', 'アール・デコ', '1920年代の映画館の字。'),
 ('A14', 'Poiret One', 'poiret-one-latin-400', 'アール・デコ', '細い線の幾何学。'),
 ('A15', 'Cinzel Black', 'cinzel-latin-900', '碑文', '古代ローマの石碑の字。大文字だけ。'),
 ('A16', 'Kalnia Bold', 'kalnia-latin-700', '装飾的な明朝', '線の先が広がる、きらびやかな明朝。'),
 ('A17', 'Syne ExtraBold', 'syne-latin-800', '現代美術のゴシック', '美術館のポスターのような、幅の広い字。'),
 ('A18', 'Unbounded Black', 'unbounded-latin-900', '現代美術のゴシック', '丸く幅広い、未来的な字。'),
 ('A19', 'Climate Crisis', 'climate-crisis-latin-400', '現代美術のゴシック', '極太で、すき間がほとんどない。'),
 ('A20', 'Righteous', 'righteous-latin-400', '丸い幾何学', 'アール・デコ風の丸い字。'),
 ('A21', 'Bagel Fat One', 'bagel-fat-one-latin-400', 'かわいい極太', 'ふくらんだ、パンのような字。'),
 ('A22', 'Modak', 'modak-latin-400', 'かわいい極太', 'いちばん丸く太い。'),
 ('A23', 'Titan One', 'titan-one-latin-400', 'かわいい極太', '丸い太字。お菓子の箱のよう。'),
 ('A24', 'Lilita One', 'lilita-one-latin-400', 'かわいい極太', '少し細身の丸い太字。'),
 ('A25', 'Chango', 'chango-latin-400', 'かわいい極太', 'ぽってりした太字。'),
 ('A26', 'Shrikhand', 'shrikhand-latin-400', '筆記体', '太い斜体の筆記体。'),
 ('A27', 'Bowlby One', 'bowlby-one-latin-400', '木版のポスター', '古い木版ポスターの極太ゴシック。'),
 ('A28', 'Monoton', 'monoton-latin-400', 'ネオン', '線を重ねたネオン管の字。'),
]
def line(f, s, ls=20, space=260):
    x = 0; out = ''; ys = []
    for ch in s:
        if ch == ' ': x += space; continue
        if ord(ch) not in f.cm: return None
        g = f.g(ch); out += f'<path transform="translate({x:.1f},0) scale(1,-1)" d="{g["d"]}"/>'; x += g['adv'] + ls; ys += [g['b'][1], g['b'][3]]
    top, bot = max(ys), min(ys); pad = (top - bot) * .08
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad:.0f} {-top - pad:.0f} {x - ls + 2 * pad:.0f} {top - bot + 2 * pad:.0f}" role="img" aria-label="{s}"><g fill="currentColor">{out}</g></svg>'
if __name__ == '__main__':
    stamp = 'art-' + time.strftime('%H%M%S'); cards = ''; last = None
    for no, name, fn, fam, note in FONTS:
        f = Face(A + fn + '-normal.woff2') if fn else Face('assets/fonts/bodoni-moda-700-latin.woff2')
        if fam != last: cards += f'<h2>{fam}</h2>'; last = fam
        rows = ''.join(f'<div class="ln">{v}</div>' for v in (line(f, 'AKARI ITO'), line(f, 'Akari Ito'), line(f, 'akari ito')) if v)
        cards += f'<section class="card"><header><b>{no}</b><h3>{name}</h3><p>{note}</p></header>{rows}</section>'
    open('fonts.html', 'w').write(f'''<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>芸術的な書体の見本</title>
<style>
:root{{--bg:#f3eee3;--ink:#111;--mute:#5b5750;--line:#d8d0c2}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.7 "Hiragino Kaku Gothic ProN","Hiragino Sans","Yu Gothic","Noto Sans JP",Meiryo,sans-serif}}
main{{max-width:1080px;margin:0 auto;padding:32px 16px 80px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:12px}}
h1,.lead,h2,.src{{grid-column:1/-1;margin:0}}h1{{font-size:26px;line-height:1.3}}.lead{{color:var(--mute);max-width:46em;margin-bottom:8px}}
h2{{font-size:17px;margin-top:20px;padding-top:12px;border-top:2px solid var(--ink)}}
.card{{background:#fff;border:1px solid var(--line);padding:14px;display:grid;gap:10px;align-content:start}}
.card header{{display:grid;grid-template-columns:auto 1fr;column-gap:10px;align-items:baseline}}.card b{{font-size:18px}}.card h3{{font-size:14px;margin:0;font-weight:400}}.card p{{grid-column:1/-1;margin:2px 0 0;font-size:12px;color:var(--mute)}}
.ln svg{{display:block;height:44px;width:auto;max-width:100%}}.ln:first-of-type svg{{height:52px}}
.src{{font-size:12px;color:var(--mute);margin-top:24px}}
</style></head><body><main>
<h1>芸術的な書体の見本（28種）</h1>
<p class="lead">「AKARI ITO」を、ポスターや雑誌の題字に使われる書体で並べました。大文字・頭だけ大文字・小文字の3通りです。気になる番号（A1〜A28）を教えてください。その書体で、猫を字の切れ込みに入れたロゴを作ります。太い書体ほど、猫を入れる余地があります。<!--{stamp}--></p>
{cards}
<p class="src">どれも無料で商用にも使える書体です（SIL Open Font License）。</p>
</main></body></html>'''); print(stamp)
