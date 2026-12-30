# 11D 定稿：r4-snog.html から 11d-final.html を作る。python3 tools/build_11d_final.py
# 依頼（2026-12-29）：はじめの大きな文字→V1（強調せず、ふわっと消える）／名前ロゴとジャンル名→H8／profile・stylist・mail＋封筒／色はそのまま（赤）
import re
h = open('r4-snog.html', encoding='utf-8').read()
L = open('logo.html', encoding='utf-8').read()
def paths(k):
    i = L.index(f'data-id="{k}"'); a = L.index('<svg', i); return ''.join(re.findall(r'<path[^>]*/>', L[a:L.index('</svg>', a)]))
V1 = f'<svg viewBox="28 -770 5450 772" fill="currentColor" aria-hidden="true">{paths("V1")}</svg>'
H8 = f'<svg viewBox="28 -707 6376 713" fill="currentColor" aria-hidden="true">{paths("H8")}</svg>'
# 封筒：lucide-static 0.460.0 の mail（ISC）
MAIL = '<svg class="env" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/></svg>'
def r(a, b, n=1):
    global h
    assert h.count(a) >= 1, a[:90]
    h = h.replace(a, b) if n == 0 else h.replace(a, b, n)
def cut(a, b, new=''):
    global h
    i = h.index(a); j = h.index(b, i); h = h[:i] + new + h[j:]

r('<meta charset="utf-8">', '<meta charset="utf-8"><!--v11df-1-->')
r('stylist-works/r4-snog.html', 'stylist-works/11d-final.html')
# 色は赤に決定：候補の切りかえを外す
cut('<script>\n/* 文字色の候補', '<style>')
cut('/* 文字色の候補。決まったら', '*{box-sizing')
r('--tint:#a39166;\n  --ink:#786850;', '--tint:#dc2f1e;\n  --ink:#dc2f1e;')
cut('/* ---------- 文字色の候補を切り替える小さな箱', '#lb .nv:focus-visible{outline:none}')
h = re.sub(r'  #tones\{left:8px[^\n]*\n  body\.lb-open #tones[^\n]*\n', '', h)
cut('<div id="tones"', '<section id="about"')
cut('  /* ---------- 文字色の候補（確認用。', '  /* ---------- foot (narrow')
r("[nav, $('tones')].forEach", '[nav].forEach')
# 書体：Anton → Italiana（H8 と同じ字、同じ広さの字間）
r('@font-face{font-family:"Anton";src:url("assets/fonts/anton-latin.woff2")', '@font-face{font-family:"Italiana";src:url("assets/fonts/italiana-latin.woff2")')
r('--display:"Anton"', '--display:"Italiana"')
r('--wm:0.28665;            /* 1 / (wordmark width ÷ font-size) */', '--mw:27vw;               /* 名前ロゴ（H8）の幅 */\n  --mh:calc(var(--mw) * .1118);\n  --ls:.2em;               /* H8 の字間 */')
r('.wm{font-family:var(--display);font-weight:400;line-height:1;text-transform:uppercase;white-space:nowrap;display:block;color:var(--tint)}',
  '.wm{font-family:var(--display);font-weight:400;line-height:1;letter-spacing:var(--ls);margin-right:calc(var(--ls) * -1);text-transform:uppercase;white-space:nowrap;display:block;color:var(--tint)}\n.logo{display:block;color:var(--tint)}\n.logo svg{display:block;width:100%;height:auto}\n.env{width:1.15em;height:1.15em;margin-left:.45em;vertical-align:-.22em}')
r('#nav .mark{position:absolute;left:50%;top:10px;', '#nav .mark{position:absolute;left:50%;top:var(--edge);')
r('#nav .mark .wm{font-size:calc(21vw * var(--wm))}\n#nav .who{display:block;margin-top:4px;text-transform:none}', '#nav .mark .logo{width:var(--mw)}\n#nav .who{display:block;margin-top:14px;font-size:14px;letter-spacing:.12em;text-transform:none}\n#nav .l,#nav .r{text-transform:none}')
r('font-size:12vw;line-height:1;text-transform:uppercase;white-space:nowrap;pointer-events:none;color:var(--tint)}', 'font-size:11vw;line-height:1;letter-spacing:var(--ls);text-indent:var(--ls);padding-bottom:.12em;text-transform:uppercase;white-space:nowrap;pointer-events:none;color:var(--tint)}')
cut('#loader .wm{', '/* ---------- category view', '''#loader .logo{width:clamp(210px,24vw,400px);opacity:0;animation:nameIn .7s ease-out .1s forwards}
#loader.out .logo{animation:nameOut .85s cubic-bezier(.4,0,.6,1) forwards}
@keyframes nameIn{to{opacity:1}}
@keyframes nameOut{0%{opacity:1;transform:none;filter:blur(0)}100%{opacity:0;transform:translateY(-8px);filter:blur(7px)}}
#loader.clear{background:none;pointer-events:none}
#stage{transition:opacity .35s ease-out}
body.pre #stage{opacity:0}

''')
r('font-family:var(--text);font-weight:400;font-size:clamp(22px,2.4vw,34px);line-height:1;letter-spacing:.06em;text-transform:none;', 'font-family:var(--display);font-weight:400;font-size:clamp(30px,4vw,56px);line-height:1;letter-spacing:var(--ls);text-indent:var(--ls);text-transform:uppercase;')
r('font-size:clamp(34px,5.2vw,72px);line-height:1.2;text-transform:uppercase;', 'font-size:clamp(24px,3.2vw,44px);line-height:1.6;letter-spacing:var(--ls);text-transform:uppercase;')
cut('#about h2{', '#about p{', '#about h2{margin:0 0 34px;width:min(100%,420px)}\n')
r('#detail .in{max-width:1180px;margin:0 auto;padding:calc(6.1vw + 90px)', '#detail .in{max-width:1180px;margin:0 auto;padding:calc(var(--mh) + 130px)')
# 携帯
r(':root{--small:14px;--edge:10px}\n  #loader,#ring{display:none !important}', ':root{--small:14px;--edge:10px;--mw:76vw}\n  #ring{display:none !important}\n  #loader .logo{width:52vw}')
r('#nav .mark .wm{font-size:calc(85vw * var(--wm))}\n  #nav .who{margin-top:6px}', '#nav .who{margin-top:12px;font-size:13px}')
r('top:calc(18px + 85vw * var(--wm) + 26px);padding:15px 10px', 'top:calc(18px + var(--mh) + 30px);padding:15px 14px')
r('top:calc(18px + 85vw * var(--wm) + 22px)', 'top:calc(18px + var(--mh) + 34px)')
r('#stage{padding:24.6vh 10px 0}', '#stage{padding:calc(18px + var(--mh) + 84px) 10px 0}')
r('.cap .wm{font-size:15vw}', '.cap .wm{font-size:10.5vw}')
r('padding:calc(18px + 85vw * var(--wm) + 100px) 10px 16vh', 'padding:calc(18px + var(--mh) + 110px) 10px 16vh')
r('#detail h2{font-size:22px;', '#detail h2{font-size:30px;')
r('height:calc(18px + 85vw * var(--wm) + 78px)', 'height:calc(18px + var(--mh) + 78px)')
# 名前・言葉
r('<div id="loader" aria-hidden="true"><span class="wm" data-name></span></div>', f'<div id="loader" aria-hidden="true"><span class="logo">{V1}</span></div>')
r('<span class="wm" data-name></span><span class="who s"', f'<span class="logo" id="mark">{H8}</span><span class="who s"')
r('type="button">プロフィール</button>', 'type="button" aria-label="プロフィール">profile</button>')
r('href="#">お問い合わせ</a>', f'href="#" aria-label="お問い合わせ（メール）">mail{MAIL}</a>')
r("  Array.prototype.forEach.call(doc.querySelectorAll('[data-name]'), function(n){ n.textContent = nameEn; });\n", "  function mailTo(a){ a.href = 'mailto:' + PRO.email; a.textContent = 'mail'; a.setAttribute('aria-label', 'お問い合わせ（メール）'); a.appendChild($('mail').querySelector('svg').cloneNode(true)); return a; }\n")
r("+ '｜スタイリスト';", "+ '｜stylist';")
r("dhead.textContent = '— ' + (g.en || g.title) + ' —';", "dhead.textContent = g.en || g.title;")
r("var c = el('p', 'c'), m = el('a', null, 'お仕事のご相談・お問い合わせ'); m.href = 'mailto:' + PRO.email; c.appendChild(m);", "var c = el('p', 'c'); c.appendChild(mailTo(el('a')));")
r("box.appendChild(el('h2', null, nameEn));", "var hd = el('h2', 'logo'); hd.setAttribute('aria-label', nameEn); hd.appendChild($('mark').querySelector('svg').cloneNode(true)); box.appendChild(hd);")
r("'｜スタイリスト'));\n    box.appendChild(el('p', null, ''));", "'｜stylist'));")
r("(PRO.bio || []).forEach(function(line)", "if (!/ダミー/.test((PRO.bio || []).join(''))) (PRO.bio || []).forEach(function(line)")   # 仮の経歴は出さない。本文が入れば自動で出る
r("line('スタイリスト');", "line('stylist');")
r("el('button', null, 'プロフィール')", "el('button', null, 'profile')")
r("var m = el('a', null, PRO.email); m.href = 'mailto:' + PRO.email; line(m);", "line(mailTo(el('a')));")
# 始まり：V1 がふわっと消え、そこから写真がひらく（携帯でも名前は出す）
cut("  function intro(){", "  /* ---------- pick a tile", '''  function intro(){
    if (calm()){ loader.style.display = 'none'; setP(1); setNav(1); setBusy(false); panOn = true; return; }
    var nar = narrow();
    body.classList.add('pre'); setNav(0);
    if (nar) setP(1); else setP(0);
    var t0 = now(), started = false, need = nar ? tiles.slice(0, 1) : tiles, left = need.length;
    function go(){
      if (started) return; started = true;
      loader.classList.add('out');
      setTimeout(function(){                               /* 名前がほとんど消えたところで、同じ場所から写真がひらく */
        loader.classList.add('clear'); body.classList.remove('pre');
        if (nar){ setBusy(false); panOn = true; } else burst();
        setTimeout(function(){ run(700, outCubic, setNav, function(){ setNav(1); }); }, nar ? 0 : 420);
      }, 620);
      setTimeout(function(){ loader.style.display = 'none'; }, 900);
    }
    function ready(){ var w = 1500 - (now() - t0); if (w > 0) setTimeout(go, w); else go(); }
    need.forEach(function(t){
      function one(){ if (--left === 0) ready(); }
      if (t.img.complete) one(); else { t.img.addEventListener('load', one); t.img.addEventListener('error', one); }
    });
    setTimeout(go, 2600);           /* 写真が遅くても、これ以上は待たせない */
  }

''')
r("setNav(1); pan.x = pan.y = 0; setPan(); loader.style.display = 'none';", "setNav(1); pan.x = pan.y = 0; setPan(); loader.style.display = 'none'; body.classList.remove('pre');")
# 細い字が写真に重なっても読めるように、画面の端から白をぼかして敷く（色は変えない）
r('/* ================= narrow: plain list', """@media (min-width:768px){
  #nav::before{content:"";position:absolute;z-index:-1;left:0;top:0;width:100%;height:calc(var(--mh) + 110px);background:linear-gradient(#fff 0,rgba(255,255,255,.9) 52%,rgba(255,255,255,0));pointer-events:none;transition:opacity .25s linear}
  body.deep #nav::before{opacity:0}
  #title{padding-top:9vw;background:linear-gradient(rgba(255,255,255,0),rgba(255,255,255,.86) 46%,rgba(255,255,255,.94));animation:titleIn .28s ease-out}
}
@keyframes titleIn{from{opacity:0}}

/* ================= narrow: plain list""")
r('#about p.k{margin-bottom:.4em;line-height:1}', '#about p.k{margin-bottom:2.4em;line-height:1}')
for bad in ('--wm)', 'Anton', 'tones', 'data-name', 'data-tone'):
    assert bad not in h, bad
open('11d-final.html', 'w', encoding='utf-8').write(h)
