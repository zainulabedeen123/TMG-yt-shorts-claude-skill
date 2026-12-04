/* Lime Studio engine: a deterministic, frame-exact motion engine.
   Every visual is a pure function of time t (seconds): window.seek(t) renders frame t.
   Layers: #content (#bgs, #th, #world) gets the transition filters; #cap and #fx sit above it. */
const L = (() => {
  const FPS = 30;
  const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  const lerp = (a, b, p) => a + (b - a) * p;
  const prog = (t, t0, d) => (d <= 0 ? (t >= t0 ? 1 : 0) : clamp((t - t0) / d));
  const E = {
    linear: x => x,
    outCubic: x => 1 - Math.pow(1 - x, 3),
    outQuart: x => 1 - Math.pow(1 - x, 4),
    outExpo: x => (x >= 1 ? 1 : 1 - Math.pow(2, -10 * x)),
    inCubic: x => x * x * x,
    inOutCubic: x => (x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2),
    outBack: x => { const s = 1.6; return 1 + (s + 1) * Math.pow(x - 1, 3) + s * Math.pow(x - 1, 2); },
  };
  const $ = s => document.querySelector(s);

  function el(tag, cls, parent, style, html) {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (style) Object.assign(n.style, style);
    if (html != null) n.innerHTML = html;
    if (parent) parent.appendChild(n);
    return n;
  }

  /* ---------- animated nodes ---------- */
  const anims = [], hooks = [], scenes = [];
  const DEF_IN = { d: .4, ease: 'outCubic', from: { dy: 0, dx: 0, s: 1, r: 0, o: 0, blur: 0, sx: 1 } };
  // spec: {x, y, s, r, o, in:{t,d,ease,from:{dx,dy,s,r,o,blur,sx}}, keys:[{t,d,ease,to:{x,y,s,r,o,blur}}],
  //        out:{t,d,ease,to:{dx,dy,s,r,o,blur}}, float:{amp,speed,phase}}
  function A(node, spec) {
    node.style.position = 'absolute';
    node.style.left = '0px'; node.style.top = '0px';
    node.style.willChange = 'transform, opacity, filter';
    anims.push({ node, spec });
    return node;
  }
  function stateAt(spec, t) {
    let b = { x: spec.x || 0, y: spec.y || 0, s: spec.s ?? 1, r: spec.r || 0, o: spec.o ?? 1, blur: 0, sx: 1 };
    const inn = spec.in;
    if (inn) {
      if (t < inn.t) return null;
      const f = Object.assign({}, DEF_IN.from, inn.from || {});
      const p = E[inn.ease || 'outCubic'](prog(t, inn.t, inn.d ?? .4));
      b = { x: b.x + (f.dx || 0) * (1 - p), y: b.y + (f.dy || 0) * (1 - p), s: lerp(f.s ?? 1, b.s, p), r: lerp(f.r ?? 0, b.r, p),
            o: lerp(f.o ?? 0, b.o, Math.min(1, p * 1.6)), blur: (f.blur || 0) * (1 - p), sx: lerp(f.sx ?? 1, 1, p) };
    }
    for (const k of spec.keys || []) {
      if (t < k.t) break;
      const p = E[k.ease || 'outCubic'](prog(t, k.t, k.d ?? .4));
      for (const key in k.to) b[key] = lerp(b[key], k.to[key], p);
    }
    if (spec.float && (!inn || t > inn.t)) {
      const f = spec.float; b.y += Math.sin((t * (f.speed || 1.2) + (f.phase || 0)) * Math.PI * 2) * (f.amp || 6);
      b.r += Math.sin((t * (f.speed || 1.2) * .7 + (f.phase || 0)) * Math.PI * 2) * (f.ramp || 0);
    }
    const out = spec.out;
    if (out && t >= out.t) {
      const d = out.d ?? .16;
      if (t >= out.t + d) return null;
      const p = E[out.ease || 'inCubic'](prog(t, out.t, d)), to = out.to || {};
      b = { x: b.x + (to.dx || 0) * p, y: b.y + (to.dy || 0) * p, s: lerp(b.s, to.s ?? b.s, p), r: lerp(b.r, to.r ?? b.r, p),
            o: lerp(b.o, to.o ?? 0, p), blur: lerp(b.blur, to.blur ?? 24, p), sx: lerp(b.sx, to.sx ?? 1, p) };
    }
    return b;
  }
  function applyAnim(a, t) {
    const st = stateAt(a.spec, t), n = a.node;
    if (!st || st.o <= 0.001) { n.style.visibility = 'hidden'; return; }
    n.style.visibility = '';
    n.style.opacity = clamp(st.o).toFixed(3);
    n.style.transform = `translate(${st.x.toFixed(2)}px, ${st.y.toFixed(2)}px) rotate(${st.r.toFixed(3)}deg) scale(${(st.s * st.sx).toFixed(4)}, ${st.s.toFixed(4)})`;
    n.style.filter = st.blur > .3 ? `blur(${st.blur.toFixed(1)}px)` : 'none';
  }

  /* fly-in presets (motion-blurred, crooked landing) */
  const fly = (t, dir = 'up', dist = 260, extra = {}) => {
    const v = { up: [0, dist], down: [0, -dist], left: [dist, 0], right: [-dist, 0] }[dir];
    return Object.assign({ t, d: .42, ease: 'outQuart', from: { dx: v[0], dy: v[1], s: .9, o: 0, blur: 30, sx: dir === 'left' || dir === 'right' ? 1.18 : 1 } }, extra);
  };
  const pop = (t, extra = {}) => Object.assign({ t, d: .38, ease: 'outBack', from: { s: .7, o: 0, blur: 14 } }, extra);
  const smash = (t, extra = {}) => Object.assign({ t, d: .14, ease: 'inCubic', to: { s: 1.12, o: 0, blur: 40 } }, extra);

  /* ---------- scenes and worlds ---------- */
  function scene(name, t0, t1, world, build) {
    const root = el('div', 'layer scene', $('#world'));
    root.dataset.name = name;
    const sc = { name, t0, t1, world, root };
    scenes.push(sc);
    build && build(root, sc);
    return sc;
  }
  function activeWorld(t) {
    for (const s of scenes) if (t >= s.t0 && t < s.t1 && s.world) return s.world;
    return null;
  }

  /* ---------- talking head ---------- */
  const thSegs = [];
  // seg: {t0, t1, dir, frames, framing:[{t, s, x, y}] (jump cuts), push: per-second scale growth}
  function th(seg) { thSegs.push(seg); }
  function thAt(t) { return thSegs.find(s => t >= s.t0 && t < s.t1); }

  /* ---------- transitions ---------- */
  const fx = [];  // {type:'rack'|'pull'|'flash'|'blocks'|'drain', t, d}
  function trans(type, t, d) { fx.push({ type, t, d }); }
  function contentFilter(t) {
    let blur = 0, bright = 1, sat = 1;
    for (const f of fx) {
      if (f.type === 'rack') { const d = f.d ?? .24; if (t >= f.t - d && t < f.t) { const p = E.inCubic(prog(t, f.t - d, d)); blur = Math.max(blur, 46 * p); bright = Math.max(bright, 1 + .18 * p); } }
      if (f.type === 'pull') { const d = f.d ?? .28; if (t >= f.t && t < f.t + d) { const p = E.outCubic(prog(t, f.t, d)); blur = Math.max(blur, 40 * (1 - p)); } }
      if (f.type === 'flash') { const d = f.d ?? .26; if (t >= f.t && t < f.t + d) { const p = E.outCubic(prog(t, f.t, d)); blur = Math.max(blur, 26 * (1 - p)); bright = Math.max(bright, 1 + 1.4 * (1 - p)); } }
      if (f.type === 'drain') { const d = f.d ?? 1; if (t >= f.t && t < f.t + d) { const a = prog(t, f.t, .14), b = 1 - prog(t, f.t + d - .14, .14); sat = Math.min(sat, 1 - Math.min(a, b)); } }
    }
    return { blur, bright, sat };
  }
  function flashOpacity(t) {
    let o = 0;
    for (const f of fx) if (f.type === 'flash') { const d = f.d ?? .26; if (t >= f.t - 1 / FPS && t < f.t + d) o = Math.max(o, t < f.t ? .55 : .95 * (1 - E.outCubic(prog(t, f.t, d)))); }
    return o;
  }
  let blockCanvas, bctx;
  function hash(n) { const v = Math.sin(n * 12.9898 + 78.233) * 43758.5453; return (v - Math.floor(v)) * 2 - 1; }
  function drawBlocks(t) {
    bctx.clearRect(0, 0, 1080, 1920);
    for (const f of fx) {
      if (f.type !== 'blocks') continue;
      const fr = Math.round((t - f.t) * FPS);  // frames relative to the cut
      if (fr < -2 || fr > 2) continue;
      const cover = [.45, .9, 1.1, .7, .3][fr + 2], B = 60, cols = 18, rows = 32, sweep = (fr + 2) / 4;
      const pal = f.pal || ['#000', '#12060a', '#2a0a14', '#40151F', '#DF2056', '#0a0a0a'];
      for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) {
        const h = (hash(i * 131 + j * 977 + fr * 7919) + 1) / 2;
        const rowBias = clamp(1 - Math.abs(j / rows - sweep) * 1.4);
        if (h < cover * (.45 + .55 * rowBias)) {
          bctx.fillStyle = pal[Math.floor(((hash(i * 7 + j * 13 + fr) + 1) / 2) * pal.length) % pal.length];
          const w = B * (1 + Math.floor(((hash(i + j * 3 + fr * 5) + 1) / 2) * 3));
          bctx.fillRect(i * B, j * B, w, B);
        }
      }
    }
  }

  /* ---------- captions ---------- */
  let caps = [], capPos = {};
  function buildCaptions(list, pos) {
    capPos = pos || {};
    const layer = $('#cap');
    caps = list.map((p, i) => {
      const box = el('div', 'cap', layer);
      const o = capPos[i] || {};
      if (o.top != null) box.style.top = o.top + 'px';
      if (o.left != null) box.style.left = o.left + 'px';
      const lead = el('div', 'lead', box), key = el('div', 'key', box), trail = el('div', 'trail', box);
      const words = [];
      for (const [w, ts] of p.lead) words.push({ n: el('span', 'w', lead, null, w), t: ts });
      for (const [w, ts] of p.trail) words.push({ n: el('span', 'w', trail, null, w), t: ts });
      key.textContent = p.key[0];
      if (!p.trail.length) trail.style.display = 'none';
      if (!p.lead.length) lead.style.display = 'none';
      return { p, box, key, words, kt: p.key[1] };
    });
  }
  function fitCaptions() {
    for (const c of caps) {
      let fs = 176; c.key.style.fontSize = fs + 'px';
      while (c.key.scrollWidth > 900 && fs > 96) { fs -= 4; c.key.style.fontSize = fs + 'px'; }
    }
  }
  function applyCaptions(t) {
    for (const c of caps) {
      const on = t >= c.p.t0 - .03 && t < c.p.t1;
      c.box.style.display = on ? 'block' : 'none';
      if (!on) continue;
      for (const w of c.words) {
        const p = prog(t, w.t - .05, .16);
        w.n.style.opacity = p <= 0 ? '0' : (.15 + .85 * p).toFixed(3);
        w.n.style.filter = p < 1 ? `blur(${(9 * (1 - p)).toFixed(1)}px)` : 'none';
      }
      const k = prog(t, c.kt - .07, .14), e = E.outCubic(k);
      if (k <= 0) { c.key.style.visibility = 'hidden'; continue; }
      c.key.style.visibility = 'visible';
      c.key.style.filter = k < 1 ? `blur(${(32 * (1 - e)).toFixed(1)}px)` : 'none';
      const g = Math.round(lerp(140, 255, e));
      c.key.style.color = `rgb(${g},${g},${g})`;
      c.key.style.opacity = lerp(.5, 1, e).toFixed(3);
      c.key.style.transform = `scale(${lerp(1.045, 1, e).toFixed(4)})`;
    }
  }

  /* ---------- per-frame ---------- */
  function on(fn) { hooks.push(fn); }
  async function seek(t) {
    // worlds
    const w = activeWorld(t);
    $('#bg-green').style.visibility = w === 'green' ? 'visible' : 'hidden';
    $('#bg-crimson').style.visibility = w === 'crimson' ? 'visible' : 'hidden';
    // talking head
    const seg = thAt(t), img = $('#thimg');
    let decode = null;
    if (seg && w === 'th') {
      $('#th').style.visibility = 'visible';
      const idx = clamp(Math.floor((t - seg.t0) * FPS + 1e-6), 0, seg.frames - 1) + 1;
      const src = `${seg.dir}/${String(idx).padStart(4, '0')}.jpg`;
      if (img.dataset.src !== src) { img.dataset.src = src; img.src = src; decode = img.decode().catch(() => {}); }
      let fr = { s: 1, x: 0, y: 0 };
      for (const f of seg.framing || []) if (t >= f.t) fr = f;
      const s = fr.s * (1 + (seg.push ?? .012) * (t - (fr.t ?? seg.t0)));
      img.style.transform = `translate(${fr.x || 0}px, ${fr.y || 0}px) scale(${s.toFixed(4)})`;
    } else $('#th').style.visibility = 'hidden';
    // scenes
    for (const s of scenes) s.root.style.display = t >= s.t0 && t < s.t1 ? 'block' : 'none';
    for (const a of anims) applyAnim(a, t);
    for (const h of hooks) h(t);
    applyCaptions(t);
    // transitions
    const cf = contentFilter(t), parts = [];
    if (cf.blur > .3) parts.push(`blur(${cf.blur.toFixed(1)}px)`);
    if (cf.bright !== 1) parts.push(`brightness(${cf.bright.toFixed(3)})`);
    if (cf.sat < 1) parts.push(`saturate(${cf.sat.toFixed(3)})`);
    $('#content').style.filter = parts.length ? parts.join(' ') : 'none';
    $('#flash').style.opacity = flashOpacity(t).toFixed(3);
    drawBlocks(t);
    if (decode) await decode;
    return true;
  }
  async function init() {
    blockCanvas = $('#blocks'); blockCanvas.width = 1080; blockCanvas.height = 1920; bctx = blockCanvas.getContext('2d');
    await document.fonts.ready;
    await Promise.all([...document.fonts].map(f => f.load().catch(() => {})));
    fitCaptions();
  }
  return { FPS, E, clamp, lerp, prog, el, A, fly, pop, smash, scene, th, trans, on, buildCaptions, seek, init, $ };
})();

/* ---------- small icon set (inline SVG strings) ---------- */
const ICON = {
  lock: (c = '#C7FF36', open = 0) => `<svg viewBox="0 0 100 120" width="100%" height="100%"><path d="M26 ${52 - open} V36 a24 24 0 0 1 48 0 V52" fill="none" stroke="${c}" stroke-width="11" stroke-linecap="round"/><rect x="10" y="50" width="80" height="64" rx="16" fill="${c}"/><circle cx="50" cy="78" r="8" fill="#0b1200"/><rect x="46" y="80" width="8" height="18" rx="4" fill="#0b1200"/></svg>`,
  check: (c = '#0b1200') => `<svg viewBox="0 0 24 24" width="100%" height="100%"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="${c}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>`,
  x: (c = '#fff') => `<svg viewBox="0 0 24 24" width="100%" height="100%"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="${c}" stroke-width="3.2" stroke-linecap="round"/></svg>`,
  warn: (c = '#DF2056') => `<svg viewBox="0 0 24 24" width="100%" height="100%"><path d="M12 3L2 21h20L12 3z" fill="${c}"/><rect x="11" y="9" width="2" height="6.5" rx="1" fill="#fff"/><circle cx="12" cy="18" r="1.2" fill="#fff"/></svg>`,
  bank: (c = '#fff') => `<svg viewBox="0 0 24 24" width="100%" height="100%"><path d="M12 2.5L2.5 7.5V9.5h19V7.5L12 2.5z" fill="${c}"/><rect x="4.5" y="10.5" width="2.4" height="7.5" fill="${c}"/><rect x="10.8" y="10.5" width="2.4" height="7.5" fill="${c}"/><rect x="17.1" y="10.5" width="2.4" height="7.5" fill="${c}"/><rect x="2.5" y="19" width="19" height="2.5" rx=".6" fill="${c}"/></svg>`,
  shield: (c = '#C7FF36') => `<svg viewBox="0 0 24 24" width="100%" height="100%"><path d="M12 2l8 3.2v6.1c0 5-3.4 9.1-8 10.7-4.6-1.6-8-5.7-8-10.7V5.2L12 2z" fill="${c}"/><path d="M8 12.2l2.8 2.8L16.3 9.4" fill="none" stroke="#0b1200" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>`,
  finger: (c = '#C7FF36') => `<svg viewBox="0 0 24 24" width="100%" height="100%" fill="none" stroke="${c}" stroke-width="1.7" stroke-linecap="round"><path d="M7.5 4.6A8.5 8.5 0 0 1 20.4 12"/><path d="M3.6 9.2A8.6 8.6 0 0 1 5.4 6.4"/><path d="M6 19.2c1-1.9 1.4-4 1.4-6.2a4.6 4.6 0 0 1 9.2 0c0 1-.06 2-.2 3"/><path d="M12 13c0 3.2-.9 6.1-2.6 8.4"/><path d="M15.9 18.6c-.4 1.1-.9 2.1-1.5 3"/><path d="M3.4 14.4c.4-1.4.6-2.4.6-3.4"/><path d="M20 15.6c.2-1.2.3-2.4.3-3.6"/></svg>`,
  cpu: (c = '#9a9a9a') => `<svg viewBox="0 0 24 24" width="100%" height="100%" fill="none" stroke="${c}" stroke-width="1.8"><rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5" rx="1" fill="${c}"/><path d="M9 2v3M15 2v3M9 19v3M15 19v3M2 9h3M2 15h3M19 9h3M19 15h3"/></svg>`,
  ai: () => `<svg viewBox="0 0 24 24" width="100%" height="100%"><path d="M12 2l2.2 6.3L20.5 10.5l-6.3 2.2L12 19l-2.2-6.3L3.5 10.5l6.3-2.2z" fill="#fff"/><path d="M19 15l.9 2.4 2.4.9-2.4.9L19 21.6l-.9-2.4-2.4-.9 2.4-.9z" fill="#fff"/></svg>`,
  cursor: () => `<svg viewBox="0 0 24 24" width="100%" height="100%"><path d="M4 2.5l15 8.6-6.6 1.6 3.9 7.3-2.6 1.4-3.9-7.3L4.9 19z" fill="#fff" stroke="#000" stroke-width="1.2" stroke-linejoin="round"/></svg>`,
  play: (c = '#0b1200') => `<svg viewBox="0 0 24 24" width="100%" height="100%"><path d="M8 5.5v13l10.5-6.5z" fill="${c}"/></svg>`,
  msg: (c = '#fff') => `<svg viewBox="0 0 24 24" width="100%" height="100%"><path d="M4 5h16v11H9l-5 4z" fill="${c}"/></svg>`,
};
