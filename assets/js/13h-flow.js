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
    var fo = FO[src] || [.5, .3]; i.style.objectPosition = (fo[0] * 100).toFixed(1) + "% " + (fo[1] * 100).toFixed(1) + "%";
    f.appendChild(i); return f;
  }
  var ALL = [];   /* 拡大表示の順番 */
  function tapOpen(f, src, g) { var k = ALL.length; ALL.push({ src: src, g: g }); f.tabIndex = 0; f.setAttribute("role", "button"); f.setAttribute("aria-label", (g ? g.title + " の" : "") + "作品を大きく見る");
    f.addEventListener("click", function () { openLB(k); }); f.addEventListener("keydown", function (e) { if (e.key === "Enter") openLB(k); }); }

  /* はじめ：1 枚目の写真を画面いっぱいに、ロゴを写真の上に幅いっぱい */
  var lead = SEL.lead || [], heroSrc = lead[0] || G[0].items[0];
  var hero = $("hero"); var hp = pic(heroSrc, "full", true); hero.insertBefore(hp, hero.firstChild);
  $("h-role").textContent = (P.role || "") + "　" + (P.nameJa || ""); $("h-lead").textContent = P.lead || "";

  /* ジャンル：窓が広がる → 名前 → 残りの写真を端に寄せて大きく */
  var flow = $("flow"), zooms = [];
  /* 並べ方（携帯）：full = 幅 100%、r = 右へはみ出す 86%、l = 左へはみ出す 86%、pair = 2 枚で幅を埋める */
  var PATTERNS = [["r", "l", "pair"], ["l", "full", "r"], ["r", "pair", "l"]];
  G.forEach(function (g, gi) {
    var z = el("section", "zoom"); z.setAttribute("aria-label", g.en + " " + g.title);
    var st = el("div", "zst"), win = el("div", "win"), cover = g.items[0];
    var cp = pic(cover, "full", gi === 0); win.appendChild(cp); tapOpen(cp, cover, g);
    var cap = el("div", "cap"); cap.appendChild(el("h2", "", g.en)); cap.appendChild(el("p", "", g.title + "　" + g.items.length + " 作品")); win.appendChild(cap);
    st.appendChild(win); z.appendChild(st); flow.appendChild(z);
    zooms.push({ z: z, win: win, cap: cap, cur: null });
    /* 残り */
    var rest = g.items.slice(1), pat = PATTERNS[gi % PATTERNS.length], body = el("div", "rest"), k = 0, pi = 0;
    while (k < rest.length) {
      var kind = pat[pi % pat.length]; pi++;
      if (kind === "pair") { if (rest.length - k < 2) kind = "r"; else { var row = el("div", "pair"); [rest[k], rest[k + 1]].forEach(function (s) { var f = pic(s, "half"); tapOpen(f, s, g); row.appendChild(f); }); body.appendChild(row); k += 2; continue; } }
      var f = pic(rest[k], kind === "full" ? "full4" : "edge " + kind); tapOpen(f, rest[k], g); body.appendChild(f); k++;
    }
    flow.appendChild(body);
  });

  /* おわり：経歴と連絡（作り話は書かない：data/profile.js の値だけ。bio はダミーなので出さない） */
  $("a-name").textContent = (P.nameJa || "") + " / " + (P.nameEn || ""); $("a-spec").textContent = P.specialty || "";
  $("a-cl").textContent = (P.clients || []).join("、");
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
    if (!anim) { last = performance.now(); anim = requestAnimationFrame(ease); }
  }
  function ease(now) { var dt = Math.min(.05, Math.max(0, (now - last) / 1000)); last = now; var k = reduce ? 1 : 1 - Math.exp(-dt / .1), busy = false, vw = innerWidth;
    zooms.forEach(function (o) { if (o.tgt == null) return; if (o.cur == null) o.cur = o.tgt; o.cur += (o.tgt - o.cur) * k; if (Math.abs(o.tgt - o.cur) > .001) busy = true; else o.cur = o.tgt;
      if (o.drawn != null && Math.abs(o.drawn - o.cur) < .0005) return; o.drawn = o.cur;
      /* 窓：幅 36% から 100% へ。少し前に傾いた紙が起き上がる（手本：窓は傾きながら近づく） */
      var p = o.cur, s0 = vw < 700 ? .44 : .32, sc = s0 + (1 - s0) * ss(0, .82, p), tilt = (1 - ss(0, .7, p)) * 14;
      o.win.style.transform = "perspective(1200px) rotateX(" + tilt.toFixed(2) + "deg) scale(" + sc.toFixed(4) + ")";
      o.win.style.borderRadius = ((1 - ss(.6, .9, p)) * 6 / sc).toFixed(2) + "px";
      o.cap.style.opacity = ss(.78, .95, p).toFixed(3); o.cap.style.transform = "translate3d(0," + ((1 - ss(.78, 1, p)) * 24).toFixed(1) + "px,0)"; });
    anim = busy ? requestAnimationFrame(ease) : 0;
  }
  addEventListener("scroll", function () { if (!tick) tick = requestAnimationFrame(measure); }, { passive: true });
  addEventListener("resize", measure); measure();

  /* ヘッダー：色は mix-blend-mode で下に合わせる。はじめの画面ではロゴを隠す（大きなロゴがある） */
  var head = $("head");
  function headTone() { head.classList.toggle("inhero", hero.getBoundingClientRect().bottom > innerHeight * .35); }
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
