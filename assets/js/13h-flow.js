/* 13H 第 3 版：1 本の流れ。写真は大きく（幅 100% か、片側の端にはみ出す 86%）、
   ジャンルが変わるときは次の写真が小さな窓として現れ、スクロールで画面いっぱいまで広がる（手本：The Offset Web Design Atlas）。
   規格と点検：verify/investigations/13h-v3.md */
(function () {
  "use strict";
  var P = window.PROFILE || {}, SEL = window.SELECTION || {}, SZ = window.SIZES || {}, FO = window.FOCUS || {};
  var G = (SEL.groups || []).filter(function (g) { return g.items && g.items.length; });
  var reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  function $(id) { return document.getElementById(id); }
  function el(t, c, x) { var e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; }
  /* 写真：切って大きく見せる。見せる位置は切り抜きから量った人物の中心（data/focus.js） */
  function pic(src, cls, eager) {
    var f = el("figure", "ph " + (cls || "")), i = el("img"); i.src = src; i.alt = ""; i.decoding = "async"; if (!eager) i.loading = "lazy";
    var s = SZ[src]; if (s) { i.width = s[0]; i.height = s[1]; }
    i.dataset.f = JSON.stringify(FO[src] || [.5, .3]); f.appendChild(i); PICS.push(i); if (i.complete) place(i); else i.addEventListener("load", function () { place(i); }); return f;
  }
  /* 顔を箱の中央へ：箱と写真の縦横比から、見える範囲の中で顔（focus）が真ん中に来る object-position を計算する。
     object-position の % は「写真の % の点を箱の % の点に合わせる」なので、そのまま focus を入れると細長い箱で顔が切れる */
  var PICS = [];
  function place(i) { var f = JSON.parse(i.dataset.f), b = { width: i.parentNode.offsetWidth, height: i.parentNode.offsetHeight }, W = i.naturalWidth || i.width, H = i.naturalHeight || i.height; if (!b.width || !W) return;
    var s = Math.max(b.width / W, b.height / H), vx = b.width / (W * s), vy = b.height / (H * s);
    var px = vx >= .999 ? .5 : Math.max(0, Math.min(1, (f[0] - vx / 2) / (1 - vx))), py = vy >= .999 ? .5 : Math.max(0, Math.min(1, (f[1] - vy * .42) / (1 - vy)));   /* 顔は見える高さの上から 42% に */
    i.style.objectPosition = (px * 100).toFixed(1) + "% " + (py * 100).toFixed(1) + "%"; }
  var rz = 0; addEventListener("resize", function () { clearTimeout(rz); rz = setTimeout(function () { PICS.forEach(place); }, 120); });
  var ALL = [];   /* 拡大表示の順番 */
  function tapOpen(f, src, g) { var k = ALL.length; ALL.push({ src: src, g: g }); f.tabIndex = 0; f.setAttribute("role", "button"); f.setAttribute("aria-label", (g ? g.title + " の" : "") + "作品を大きく見る");
    f.addEventListener("click", function () { openLB(k); }); f.addEventListener("keydown", function (e) { if (e.key === "Enter") openLB(k); }); }

  /* はじめ：1 枚目の写真を画面いっぱいに、ロゴを写真の上に幅いっぱい */
  var lead = SEL.lead || [], heroSrc = lead[0] || G[0].items[0];
  var hero = $("hero"), heroIn = hero.querySelector(".in"); var hp = pic(heroSrc, "full", true); hero.insertBefore(hp, hero.firstChild);
  $("h-role").textContent = (P.role || "") + "　" + (P.nameJa || ""); $("a-lead").textContent = P.lead || "";   /* はじめはロゴと 1 行だけ（評審 1 回目：文字が多く、窓にかぶる） */

  /* ジャンル：窓が広がる → 名前 → 残りの写真を端に寄せて大きく */
  var flow = $("flow"), zooms = [];
  /* 並べ方（評審 1〜5 回目の結論）：
     edge r / l = 片側の端に付けた 92%、full = 幅 100%（4:5）、tall = 幅 100% で 1 画面の縦長（9:16）、detail = 120% / detail2 = 140% で写真の一部だけ。
     ジャンルごとに順番を変える。大きく見せる枠（full・tall・detail・表紙）には解像度の高い写真から入れる（評審 5 回目：小さい元写真を引きのばすとぼける）。
     幅 400px 未満の写真は流れに入れない（引きのばしに耐えない） */
  var PATTERNS = [["r", "detail", "tall", "l"], ["tall", "l", "detail2", "r", "full"], ["l", "full", "r", "detail"], ["detail2", "r", "tall", "l"], ["r", "tall", "l", "detail"], ["full", "l", "detail2", "r"]];
  var BIG = { full: 1, tall: 1, detail: 1, detail2: 1 };
  function wOf(s) { return (SZ[s] || [0])[0]; }
  G.forEach(function (g, gi) {
    var items = g.items.filter(function (s) { return wOf(s) >= 400 || !SZ[s]; });
    var cover = items.slice().sort(function (a, b) { return wOf(b) - wOf(a); })[0];   /* 表紙はいちばん解像度の高い写真 */
    var z = el("section", "zoom"); z.setAttribute("aria-label", g.en + " " + g.title);
    var st = el("div", "zst"), veil = el("div", "veil"), win = el("div", "win"); st.appendChild(veil);
    var cp = pic(cover, "full", gi === 0); win.appendChild(cp); tapOpen(cp, cover, g);
    var cap = el("div", "cap"); cap.appendChild(el("h2", "", g.en)); cap.appendChild(el("p", "", g.title)); win.appendChild(cap);
    st.appendChild(win); z.appendChild(st); flow.appendChild(z);
    win.style.transformOrigin = gi % 2 ? "0% 100%" : "100% 100%";   /* 片側の下の角から広がる */
    zooms.push({ z: z, win: win, cap: cap, veil: veil, cur: null });
    /* 残り：枠の並びを決めてから、大きい枠には解像度の高い順に、端の枠には残りを元の順で入れる */
    var rest = items.filter(function (s) { return s !== cover; }), pat = PATTERNS[gi % PATTERNS.length], slots = [];
    for (var i = 0; i < rest.length; i++) slots.push(pat[i % pat.length]);
    var bigN = slots.filter(function (k) { return BIG[k]; }).length, byRes = rest.slice().sort(function (a, b) { return wOf(b) - wOf(a); });
    var bigs = byRes.slice(0, bigN), smalls = rest.filter(function (s) { return bigs.indexOf(s) < 0; }), body = el("div", "rest");
    bigs = rest.filter(function (s) { return bigs.indexOf(s) >= 0; });
    slots.forEach(function (kind) {
      var src = BIG[kind] ? bigs.shift() : smalls.shift();
      var cls = kind === "full" ? "full4" : kind === "tall" ? "full4 tall" : kind === "detail" ? "detail" : kind === "detail2" ? "detail d2" : "edge " + kind;
      var f = pic(src, cls); tapOpen(f, src, g); body.appendChild(f); });
    flow.appendChild(body);
  });

  /* はじめの写真を止めておくのは、最初の窓が広がりきるまで（はじめと最初の窓を 1 つの箱に入れ、sticky の範囲をその箱に限る） */
  var intro = el("div", "intro"); hero.parentNode.insertBefore(intro, hero); intro.appendChild(hero); intro.appendChild(zooms[0].z);

  /* おわり：連絡の写真の上に、紹介文と媒体名（作り話は書かない：data/profile.js の値だけ。bio はダミーなので出さない） */

  var endSrc = lead[3] || lead[lead.length - 1]; var ep = pic(endSrc, "full"); $("contact").insertBefore(ep, $("contact").firstChild);
  var mail = $("c-mail");
  if (P.email) { mail.textContent = P.email; mail.href = "mailto:" + P.email + "?subject=" + encodeURIComponent("お仕事のご相談"); }
  else { mail.remove(); }
  $("c-copy").addEventListener("click", function () { var b = this; if (navigator.clipboard && P.email) navigator.clipboard.writeText(P.email).then(function () { b.textContent = "コピーしました"; setTimeout(function () { b.textContent = "アドレスをコピー"; }, 1800); }); });

  /* 窓が広がる：スクロールで決まる目標へ、表示はなめらかに追いつく（transform だけを動かす） */
  function ss(a, b, x) { x = Math.max(0, Math.min(1, (x - a) / (b - a))); return x * x * (3 - 2 * x); }
  var tick = 0, anim = 0, last = 0;
  function measure() { tick = 0; var vh = innerHeight, vw = innerWidth;
    zooms.forEach(function (o) { var r = o.z.getBoundingClientRect(); if (r.bottom < -vh || r.top > vh * 1.5) { o.tgt = r.top > 0 ? 0 : 1; return; }
      o.tgt = reduce ? 1 : ss(0, 1, -r.top / Math.max(1, r.height - vh)); if (o.cur == null) o.cur = o.tgt; });
    var r0 = zooms[0].z.getBoundingClientRect(); heroIn.style.opacity = reduce ? 1 : (1 - ss(.42, .72, 1 - r0.top / vh)).toFixed(3);   /* はじめの文字は、最初の窓が下から上がってくる間に消える（評審 3 回目：窓がロゴにかぶる） */
    if (!anim) { last = performance.now(); anim = requestAnimationFrame(ease); }
  }
  function ease(now) { var dt = Math.min(.05, Math.max(0, (now - last) / 1000)); last = now; var k = reduce ? 1 : 1 - Math.exp(-dt / .1), busy = false, vw = innerWidth;
    zooms.forEach(function (o) { if (o.tgt == null) return; if (o.cur == null) o.cur = o.tgt; o.cur += (o.tgt - o.cur) * k; if (Math.abs(o.tgt - o.cur) > .001) busy = true; else o.cur = o.tgt;
      if (o.drawn != null && Math.abs(o.drawn - o.cur) < .0005) return; o.drawn = o.cur;
      /* 窓：角から、幅 40% → 100%。影・角丸・傾きなし（評審 1 回目：カードに見える）。名前は広がりきってから出す */
      var p = o.cur, s0 = vw < 700 ? .4 : .3, sc = s0 + (1 - s0) * ss(0, .85, p);
      o.win.style.transform = "scale(" + sc.toFixed(4) + ")";
      o.veil.style.opacity = (.42 * ss(0, .6, p)).toFixed(3);   /* 後ろの画面を少し暗くして、窓が手前に来るのを分かるように（評審 4 回目：窓が後ろの顔に重なって見える） */
      o.cap.style.opacity = ss(.95, 1, p).toFixed(3);
 });
    anim = busy ? requestAnimationFrame(ease) : 0;
  }
  addEventListener("scroll", function () { if (!tick) tick = requestAnimationFrame(measure); }, { passive: true });
  addEventListener("resize", measure); measure(); PICS.forEach(place);   /* 箱が並んでから位置を決める（読み込み済みの写真も） */

  /* ヘッダー：下が写真なら白（影つき）、明るい地なら黒。ジャンル名が上に来たら隠す。はじめの画面ではロゴを隠す（大きなロゴがある） */
  var head = $("head");
  function headTone() { head.classList.toggle("inhero", hero.getBoundingClientRect().bottom > innerHeight * .35);
    [[head.querySelector(".home"), 34], [head.querySelector(".ask"), innerWidth - 50]].forEach(function (a) {   /* ロゴとボタンを別々に：それぞれの真下が写真かどうか */
      var under = document.elementsFromPoint(a[1], 26).filter(function (e) { return !head.contains(e); })[0];
      a[0].classList.toggle("onphoto", !!(under && under.closest && under.closest(".ph, #hero, #contact"))); });
    var hide = zooms.some(function (o) { var r = o.cap.getBoundingClientRect(); return o.cur > .85 && r.top < 90 && r.bottom > 0; }); head.classList.toggle("off", hide); }
  addEventListener("scroll", function () { requestAnimationFrame(headTone); }, { passive: true }); headTone();

  /* 拡大表示 */
  var lb = $("lb"), lbi = $("lb-img"), cur = 0, back = null;
  function show() { var w = ALL[cur]; lbi.src = w.src; $("lb-n").textContent = (w.g ? w.g.en + "　" + w.g.title : ""); $("lb-c").href = P.email ? "mailto:" + P.email + "?subject=" + encodeURIComponent("作品について：" + (w.g ? w.g.en : "")) + "&body=" + encodeURIComponent(location.href.split("#")[0] + "\n" + w.src) : "#contact"; }
  function openLB(k) { back = document.activeElement; cur = k; show(); lb.classList.add("open"); document.documentElement.style.overflow = "hidden"; if (lenis) lenis.stop(); $("lb-x").focus(); }
  function close() { lb.classList.remove("open"); document.documentElement.style.overflow = ""; if (lenis) lenis.start(); if (back) back.focus(); }
  function step(d) { cur = (cur + d + ALL.length) % ALL.length; show(); }
  $("lb-x").addEventListener("click", close); $("lb-p").addEventListener("click", function () { step(-1); }); $("lb-nx").addEventListener("click", function () { step(1); });
  $("lb-c").addEventListener("click", function () { if (!P.email) close(); });
  addEventListener("keydown", function (e) { if (!lb.classList.contains("open")) return; if (e.key === "Escape") close(); if (e.key === "ArrowLeft") step(-1); if (e.key === "ArrowRight") step(1); });
  var tx = null; lb.addEventListener("touchstart", function (e) { tx = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener("touchend", function (e) { if (tx == null) return; var d = e.changedTouches[0].clientX - tx; if (Math.abs(d) > 50) step(d < 0 ? 1 : -1); tx = null; });

  /* なめらかなスクロール（パソコンのみ） */
  var lenis = null;
  if (window.Lenis && !reduce && matchMedia("(pointer: fine)").matches) {
    lenis = new Lenis({ lerp: .1 }); (function lr(t) { lenis.raf(t); requestAnimationFrame(lr); })(performance.now());
    document.addEventListener("click", function (e) { if (e.defaultPrevented || e.button) return; var a = e.target.closest && e.target.closest('a[href^="#"]'); if (!a) return;
      var id = a.getAttribute("href").slice(1), to = id === "top" ? 0 : id ? document.getElementById(id) : null; if (to === null) return; e.preventDefault(); lenis.scrollTo(to === 0 ? 0 : to.getBoundingClientRect().top + scrollY); });
  }
  window.__flow = { zooms: zooms, all: ALL, lenis: lenis };
})();
