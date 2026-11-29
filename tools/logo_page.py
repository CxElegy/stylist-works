# ロゴ案の一覧ページ（第13案）：方向ごとに小さく並べて選ぶ。python3 tools/logo_page.py → logo.html
import sys, time
sys.path.insert(0, 'tools')
import lettering_rea as Q, lettering_lc as LC, lettering_more as M

G = [('A', '小文字・斜体を1本の線でつなぐ', '手本：Pentagram「serif」・chavín', [
        ('A1', '細く、広く空ける', lambda: LC.word(400, 70, 420)),
        ('A2', '細く、詰める', lambda: LC.word(400, -30, 240)),
        ('A3', '太く、詰める', lambda: LC.word(600, -36, 250, body=False)),
        ('A4', '横棒なし', lambda: LC.word(400, 70, 420, bar=False))]),
     ('B', '大文字・字の一部が次の字になる', '手本：ROYCE・Miles Davis', [
        ('B1', '1行', Q.q1), ('B2', '2行', Q.q3)]),
     ('C', 'ステンシル（細い線を消して太い所だけ残す）', '手本：Meredith Liberty', [
        ('C1', '大文字', lambda: M.stencil()),
        ('C2', '大文字・広く空ける', lambda: M.stencil('AKARI ITO', r=8, ls=120, sp=460)),
        ('C3', '小文字', lambda: M.stencil('akari ito', ls=30, sp=300))]),
     ('D', '一本線の筆記体', '手本：Claudette・MailChimp・classic・Senhar', [
        ('D1', '丸い一本線＋ o から戻る下線', lambda: M.script('sacramento', 'Akari Ito', th=38, taper=False)),
        ('D2', '細い一本線＋下線', lambda: M.script('petit-formal-script', 'Akari Ito', th=16, tk=16, taper=False))]),
     ('E', '銅版の筆記体（太い・細いの差が大きい）', '手本：Piccola Noce・Chevalier・Hudnotts', [
        ('E1', 'o から戻る、ふくらむ下線', lambda: M.script('pinyon-script', 'Akari Ito', th=14, tk=70)),
        ('E2', '大きな頭文字＋下線', lambda: M.script('herr-von-muellerhoff', 'Akari Ito', th=12, tk=60)),
        ('E3', '小文字、t の横棒を長く', lambda: M.script('pinyon-script', 'akari ito', th=14, mode='bar', left=1.6, right=1.4))]),
     ('F', '筆の太い筆記体＋尾', '手本：Roam・Neil’s・Criterion・Bravory', [
        ('F1', '太い筆', lambda: M.script('mr-dafoe', 'Akari Ito', th=50, tk=130)),
        ('F2', 'やや細い筆', lambda: M.script('playball', 'Akari Ito', th=30, tk=110))])]

TODO = ['猫：まだどの案にも入っていない（方向が決まってから、その字の太さ・線に合わせて入れる）',
        '字のひとつを絵に置き換える（Clinica Ramita・Amora 式）',
        '大きな玉の止め・液体のような太い終わり（serif のポスター版）',
        '背の高い細身の飾り大文字、字の中の飾り線（Wonsowo・Genco）',
        '何重にも回る飾りの輪（Thud・Fly on the Wall・Bella Figura）',
        '一本線＋くるっと巻く輪、二重線のふち（Royale Montaine）',
        '太く丸い手書き（Bylines・Grail Club）',
        '2行の幅をぴったりそろえる組み方（Miles Davis）',
        '全部の字の骨格を描き直す（ROYCE は5字すべて。今は土台の書体の形が残っている）']

PAGE = """<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>AKARI ITO ロゴ案</title>
<style>
:root{--bg:#f3eee3;--ink:#111;--mute:#5b5750;--line:#d8d0c2}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:14px/1.7 "Hiragino Kaku Gothic ProN","Hiragino Sans","Yu Gothic","Noto Sans JP",Meiryo,sans-serif}
main{max-width:1180px;margin:0 auto;padding:28px 14px 72px}h1{font-size:24px;line-height:1.3;margin:0 0 6px}.lead{color:var(--mute);margin:0 0 8px;max-width:48em}
h2{font-size:16px;margin:32px 0 2px;padding-top:12px;border-top:2px solid var(--ink)}h2 b{font-size:20px;margin-right:8px}.ref{font-size:12px;color:var(--mute);margin:0 0 10px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,270px),1fr));gap:10px}
.card{background:#fff;border:1px solid var(--line);padding:10px;margin:0}
.card svg{display:block;width:100%;height:96px}
.card figcaption{margin-top:6px;font-size:12px;color:var(--mute)}.card figcaption b{color:var(--ink);font-size:14px;margin-right:6px}
.todo{margin:8px 0 0;padding-left:1.3em;font-size:13px}.src{margin-top:28px;font-size:12px;color:var(--mute)}
</style></head><body><main>
<h1>AKARI ITO ロゴ案（第13案・方向ごと）</h1>
<p class="lead">6つの方向、16案。気になる番号を教えてください（例：「A1 と C2」）。選んだ方向を作りこみます。<!--STAMP--></p>
BODY
<h2>まだ作っていないもの</h2><ul class="todo">TODO</ul>
<p class="src">D・E・F は土台の筆記体に、このロゴ用に設計した下線・尾・横棒を足したもの。C は土台の字から細い線を消して作り直したもの。土台の書体（すべて SIL OFL）：Playfair Display Italic・Gloock・Sacramento・Petit Formal Script・Pinyon Script・Herr Von Muellerhoff・Mr Dafoe・Playball。前の案：<a href="logo-12.html">第12案</a>・<a href="logo-10.html">第10案</a>・<a href="logo-9.html">第9案</a>・<a href="logo-8.html">第8案</a>・<a href="logo-7.html">第7案</a>。</p>
</main></body></html>"""

if __name__ == '__main__':
    body = ''; n = 0
    for g, name, ref, items in G:
        body += f'<h2><b>{g}</b>{name}</h2><p class="ref">{ref}</p><div class="grid">'
        for i, d, fn in items:
            body += f'<figure class="card">{fn()}<figcaption><b>{i}</b>{d}</figcaption></figure>'; n += 1
        body += '</div>'
    stamp = 'v13-' + time.strftime('%H%M%S')
    open('logo.html', 'w').write(PAGE.replace('STAMP', stamp).replace('BODY', body).replace('TODO', ''.join(f'<li>{t}</li>' for t in TODO)))
    print(stamp, n)
