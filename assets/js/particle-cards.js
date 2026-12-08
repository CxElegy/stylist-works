/* 粒子カード：写真を黒い点の網（半調）で見せ、指す・押すと点が散って色の写真が現れる。
   手本：Framer「Particle Team Cards」（小红书「Framer神仙组件！鼠标悬停解锁粒子人像」）。動画を 6 コマ／秒で見て数えた値：
   ・点は正方形の格子、横に約 42 個。暗い所ほど大きく、明るい所はほぼ点なし（写真の色は使わず墨 1 色）
   ・指すと：点がカーソルから外へ散りながら消える（約 0.5 秒）→ 色の写真が粗いモザイクから細かくなって現れる（約 0.7 秒で完成）
   ・離すと逆：写真が粗くなり、点が戻って集まる
   使い方：ParticleCards.mount(要素, { src: 写真, onOpen: 関数 })。写真は切らない（枠の縦横比を写真に合わせる） */
(function () {
  "use strict";
  var reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var COLS = 42, INK = "#1c1b19";
  function clamp(x, a, b) { return x < a ? a : x > b ? b : x; }
  function ss(a, b, x) { var t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); }
  function mount(box, opt) {
    var cols = opt.cols || COLS, cv = document.createElement("canvas"), g = cv.getContext("2d"), img = new Image(), dots = [], W = 0, H = 0, dpr = Math.min(devicePixelRatio || 1, 2);
    var t = 0, target = 0, from = { x: .5, y: .5 }, raf = 0, last = 0, cell = 1, small = document.createElement("canvas"), sg = small.getContext("2d");
    box.appendChild(cv); img.decoding = "async"; var mk = null;
    function build() {
      var r = box.getBoundingClientRect(); W = r.width; H = r.height; if (!W || !img.naturalWidth) return;
      cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); cv.style.width = W + "px"; cv.style.height = H + "px";
      cell = W / cols; var rows = Math.ceil(H / cell), c = document.createElement("canvas"); c.width = cols; c.height = rows;
      var x = c.getContext("2d"); x.drawImage(img, 0, 0, cols, rows); var d = x.getImageData(0, 0, cols, rows).data, md = null; dots = [];
      if (mk) { var c2 = document.createElement("canvas"); c2.width = cols; c2.height = rows; var x2 = c2.getContext("2d"); x2.drawImage(mk, 0, 0, cols, rows); md = x2.getImageData(0, 0, cols, rows).data; }
      /* 明るさの幅を写真ごとに広げる（暗い所が最大、明るい所が 0） */
      var lo = 255, hi = 0, L = []; for (var i = 0; i < cols * rows; i++) { var l = .299 * d[i * 4] + .587 * d[i * 4 + 1] + .114 * d[i * 4 + 2]; L.push(l); if (md && md[i * 4] < 128) continue; if (l < lo) lo = l; if (l > hi) hi = l; }
      for (var j = 0; j < rows; j++) for (var k = 0; k < cols; k++) { var v = 1 - (L[j * cols + k] - lo) / Math.max(1, hi - lo); v = Math.pow(clamp((v - .12) / .88, 0, 1), .85);
        /* 人物の上だけ点（手本は地がほぼ白）。体の明るい所も小さな点で輪郭を残す */
        if (md) { var m = md[(j * cols + k) * 4] / 255; v = m > .5 ? Math.max(v, .07) : v * m * .5; }
        if (v < .05) continue;
        dots.push({ hx: (k + .5) * cell, hy: (j + .5) * cell, r: cell * .5 * Math.sqrt(v), s: Math.random() }); }
      draw();
    }
    function draw() {
      g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, W, H);
      var fx = from.x * W, fy = from.y * H, diag = Math.hypot(W, H);
      /* 写真：0.25 から現れ、粗いモザイク（点の 1.8 倍）から細かくなる */
      var pa = ss(.22, .62, t);
      if (pa > 0) { var blk = Math.max(1, cell * 1.8 * (1 - ss(.35, .95, t))), sw = Math.max(2, Math.round(W / blk)), sh = Math.max(2, Math.round(H / blk));
        small.width = sw; small.height = sh; sg.imageSmoothingEnabled = true; sg.drawImage(img, 0, 0, sw, sh);
        g.save(); g.globalAlpha = pa; g.imageSmoothingEnabled = blk <= 1.2; g.drawImage(small, 0, 0, sw, sh, 0, 0, W, H); g.restore(); }
      /* 点：カーソルから外へ散りながら消える */
      var da = 1 - ss(.15, .6, t); if (da > 0) { g.fillStyle = INK; g.globalAlpha = da; g.beginPath();
        for (var i = 0; i < dots.length; i++) { var p = dots[i], dx = p.hx - fx, dy = p.hy - fy, dl = Math.hypot(dx, dy) || 1, near = 1 - clamp(dl / diag, 0, 1);
          var push = ss(0, .7, t) * (cell * 6 + near * cell * 10) * (.6 + p.s * .8), x = p.hx + dx / dl * push + (p.s - .5) * t * cell * 4, y = p.hy + dy / dl * push;
          var r = p.r * (1 - .5 * ss(0, .6, t)); if (r < .25) continue; g.moveTo(x + r, y); g.arc(x, y, r, 0, 6.2832); }
        g.fill(); g.globalAlpha = 1; }
    }
    function loop(now) { var dt = Math.min(.05, (now - last) / 1000 || .016); last = now; var sp = target > t ? 1 / .75 : 1 / .9; t = target > t ? Math.min(target, t + dt * sp) : Math.max(target, t - dt * sp); draw(); if (t !== target) raf = requestAnimationFrame(loop); else raf = 0; }
    function go(v, e) { if (e && e.clientX != null) { var r = cv.getBoundingClientRect(); from = { x: (e.clientX - r.left) / r.width, y: (e.clientY - r.top) / r.height }; } target = v; if (reduce) { t = v; draw(); return; } if (!raf) { last = performance.now(); raf = requestAnimationFrame(loop); } }
    img.onload = function () { if (!opt.mask || (mk && mk.complete)) build(); }; img.src = opt.src;
    if (opt.mask) { mk = new Image(); mk.onload = function () { if (img.naturalWidth) build(); }; mk.onerror = function () { mk = null; build(); }; mk.src = opt.mask; } if (typeof ResizeObserver !== "undefined") new ResizeObserver(build).observe(box); else addEventListener("resize", build);
    return { show: function (e) { go(1, e); }, hide: function (e) { go(0, e); }, get on() { return target === 1; }, get t() { return t; }, seek: function (v, f) { if (f) from = f; if (raf) cancelAnimationFrame(raf); raf = 0; t = target = v; draw(); } };
  }
  window.ParticleCards = { mount: mount };
})();
