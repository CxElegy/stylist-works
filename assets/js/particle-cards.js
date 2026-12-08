/* 粒子カード：写真を黒い点の網（半調）で見せ、指す・押すと点が散って色の写真が現れる。
   手本：Framer「Particle Team Cards」（小红书「Framer神仙组件！鼠标悬停解锁粒子人像」）。動画を 6 コマ／秒で見て数えた値：
   ・点は正方形の格子、横に約 42 個。暗い所ほど大きく、明るい所はほぼ点なし（写真の色は使わず墨 1 色）
   ・指すと：点がカーソルから外へ散りながら消える（約 0.5 秒）→ 色の写真が粗いモザイクから細かくなって現れる（約 0.7 秒で完成）
   ・離すと逆：写真が粗くなり、点が戻って集まる
   描き方：WebGL2 があれば点と写真を GPU で描く（1 コマあたりの手間がほぼ 0。2D の円を数千個描くと携帯で 30 ms を超えてカクつくため）。なければ 2D。
   使い方：ParticleCards.mount(要素, { src: 写真, onOpen: 関数 })。写真は切らない（枠の縦横比を写真に合わせる） */
(function () {
  "use strict";
  var reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var COLS = 42, INK = "#1c1b19";
  function clamp(x, a, b) { return x < a ? a : x > b ? b : x; }
  function ss(a, b, x) { var t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); }

  /* ---- WebGL2：点は gl.POINTS、散り方は 2D 版と同じ式を頂点シェーダで。写真はミップマップでモザイク（ブロックの平均色） ---- */
  var VS_D = "#version 300 es\nin vec4 aD;uniform vec2 uRes,uFrom;uniform float uT,uCell,uDiag,uDpr;out float vR,vS;\nfloat ss(float a,float b,float x){float t=clamp((x-a)/(b-a),0.,1.);return t*t*(3.-2.*t);}\nvoid main(){vec2 h=aD.xy,d=h-uFrom;float dl=max(length(d),1.),nr=1.-clamp(dl/uDiag,0.,1.);float pu=ss(0.,.7,uT)*(uCell*6.+nr*uCell*10.)*(.6+aD.w*.8);vec2 p=h+d/dl*pu+vec2((aD.w-.5)*uT*uCell*4.,0.);float r=aD.z*(1.-.5*ss(0.,.6,uT));vR=r*uDpr;vS=r<.25?0.:2.*r*uDpr+2.;gl_PointSize=vS;vec2 c=p/uRes*2.-1.;gl_Position=vec4(c.x,-c.y,0.,1.);}";
  var FS_D = "#version 300 es\nprecision mediump float;in float vR,vS;uniform float uA;uniform vec3 uInk;out vec4 o;void main(){float d=length(gl_PointCoord-.5)*vS;float a=clamp(vR-d+.5,0.,1.)*uA;o=vec4(uInk*a,a);}";
  var VS_P = "#version 300 es\nin vec2 aP;out vec2 vUv;void main(){vUv=aP;vec2 c=aP*2.-1.;gl_Position=vec4(c.x,-c.y,0.,1.);}";
  var FS_P = "#version 300 es\nprecision highp float;in vec2 vUv;uniform sampler2D uImg;uniform vec2 uRes;uniform float uBlk,uPA,uLod;out vec4 o;void main(){vec2 uv=vUv;if(uBlk>1.2){uv=(floor(vUv*uRes/uBlk)+.5)*uBlk/uRes;}vec3 c=textureLod(uImg,uv,uLod).rgb;o=vec4(c*uPA,uPA);}";
  function glInit(gl) {
    try {
      function sh(type, src) { var x = gl.createShader(type); gl.shaderSource(x, src); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(x)); return x; }
      function pr(v, f) { var p = gl.createProgram(); gl.attachShader(p, sh(gl.VERTEX_SHADER, v)); gl.attachShader(p, sh(gl.FRAGMENT_SHADER, f)); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p)); return p; }
      var PD = pr(VS_D, FS_D), PP = pr(VS_P, FS_P), U = function (p, n) { return gl.getUniformLocation(p, n); };
      var vaD = gl.createVertexArray(), bD = gl.createBuffer(), vaP = gl.createVertexArray(), bP = gl.createBuffer(), tex = gl.createTexture(), n = 0, tw = 1;
      gl.bindVertexArray(vaP); gl.bindBuffer(gl.ARRAY_BUFFER, bP); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 1]), gl.STATIC_DRAW);
      var la = gl.getAttribLocation(PP, "aP"); gl.enableVertexAttribArray(la); gl.vertexAttribPointer(la, 2, gl.FLOAT, false, 0, 0);
      gl.bindVertexArray(vaD); gl.bindBuffer(gl.ARRAY_BUFFER, bD); var ld = gl.getAttribLocation(PD, "aD"); gl.enableVertexAttribArray(ld); gl.vertexAttribPointer(ld, 4, gl.FLOAT, false, 0, 0); gl.bindVertexArray(null);
      var ink = [0x1c / 255, 0x1b / 255, 0x19 / 255];
      return {
        upload: function (dots, img) {
          var a = new Float32Array(dots.length * 4); for (var i = 0; i < dots.length; i++) { var p = dots[i]; a[i * 4] = p.hx; a[i * 4 + 1] = p.hy; a[i * 4 + 2] = p.r; a[i * 4 + 3] = p.s; }
          n = dots.length; gl.bindBuffer(gl.ARRAY_BUFFER, bD); gl.bufferData(gl.ARRAY_BUFFER, a, gl.STATIC_DRAW);
          if (tw === 1) { gl.bindTexture(gl.TEXTURE_2D, tex); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, img); gl.generateMipmap(gl.TEXTURE_2D);
            gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); tw = img.naturalWidth; }
        },
        draw: function (W, H, dpr, cell, t, from, pa, blk, da) {
          gl.viewport(0, 0, gl.drawingBufferWidth, gl.drawingBufferHeight); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
          gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
          if (pa > 0) { gl.useProgram(PP); gl.bindVertexArray(vaP); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tex);
            gl.uniform1i(U(PP, "uImg"), 0); gl.uniform2f(U(PP, "uRes"), W, H); gl.uniform1f(U(PP, "uBlk"), blk); gl.uniform1f(U(PP, "uPA"), pa);
            gl.uniform1f(U(PP, "uLod"), Math.max(0, Math.log2(blk > 1.2 ? blk * tw / W : tw / (W * dpr)))); gl.drawArrays(gl.TRIANGLES, 0, 6); }
          if (da > 0 && n) { gl.useProgram(PD); gl.bindVertexArray(vaD); gl.uniform2f(U(PD, "uRes"), W, H); gl.uniform2f(U(PD, "uFrom"), from.x * W, from.y * H);
            gl.uniform1f(U(PD, "uT"), t); gl.uniform1f(U(PD, "uCell"), cell); gl.uniform1f(U(PD, "uDiag"), Math.hypot(W, H)); gl.uniform1f(U(PD, "uDpr"), dpr); gl.uniform1f(U(PD, "uA"), da); gl.uniform3fv(U(PD, "uInk"), ink); gl.drawArrays(gl.POINTS, 0, n); }
          gl.bindVertexArray(null);
        }
      };
    } catch (err) { if (window.console) console.warn("particle-cards: WebGL を使えないので 2D で描きます", err); return null; }
  }
  function mount(box, opt) {
    var cols = opt.cols || COLS, cv = document.createElement("canvas"), gl = opt.gl === false ? null : cv.getContext("webgl2", { premultipliedAlpha: true, antialias: false, alpha: true }), R = gl && glInit(gl), g = R ? null : cv.getContext("2d"), img = new Image(), dots = [], W = 0, H = 0, dpr = Math.min(devicePixelRatio || 1, 2);
    var t = 0, target = 0, from = { x: .5, y: .5 }, raf = 0, last = 0, cell = 1, small = document.createElement("canvas"), sg = small.getContext("2d");
    if (gl && !R) { cv = document.createElement("canvas"); g = cv.getContext("2d"); }   /* WebGL の準備に失敗したら、2D 用に新しい画布 */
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
      if (R) R.upload(dots, img);
      draw();
    }
    function draw() {
      if (R) { if (W) R.draw(W, H, dpr, cell, t, from, ss(.22, .62, t), Math.max(1, cell * 1.8 * (1 - ss(.35, .95, t))), 1 - ss(.15, .6, t)); return; }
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
    return { show: function (e) { go(1, e); }, hide: function (e) { go(0, e); }, get on() { return target === 1; }, get t() { return t; }, get gl() { return !!R; }, seek: function (v, f) { if (f) from = f; if (raf) cancelAnimationFrame(raf); raf = 0; t = target = v; draw(); } };
  }
  window.ParticleCards = { mount: mount };
})();
