/* "Your bank account could be emptied overnight": Lime Studio build.
   Times are seconds on the final voice track (see timeline.json / captions.js). */
(() => {
  const { el, A, fly, pop, smash, scene, th, trans, on, E, prog, clamp, lerp } = L;
  const W = 1080;
  const T = { u1: 5.995, u2: 9.535, u4: 22.545, u5: 26.70, th2: 29.305, u6: 34.269, u8: 43.239, th3: 44.979, u9: 49.367, end: 55.2 };

  /* captions: talking-head phrases sit higher so they stay above the eyes */
  const capPos = {};
  [0, 1, 12, 13, 21, 22, 23].forEach(i => capPos[i] = { top: 64 });
  L.buildCaptions(window.CAPS, capPos);

  const livePill = (root, text, t, out) => A(el('div', 'pill outline', root, null, `<span class="dot"></span>${text}`), { x: 84, y: 62, s: 1, in: pop(t), out: out && smash(out) });
  const srcTag = (root, html, x, y, t, out) => A(el('div', 'src', root, null, `<b>SOURCE</b>${html}`), { x, y, in: fly(t, 'up', 40, { d: .3 }), out: out && smash(out) });

  /* ---------------- 1. talking head: hook ---------------- */
  th({ t0: 0, t1: T.u1, dir: 'frames/th1', frames: 176, push: .012, framing: [{ t: 0, s: 1.0 }, { t: 3.0, s: 1.12, y: 10 }] });
  scene('th1', 0, T.u1, 'th', root => {
    // balance draining card (the hook)
    const c = A(el('div', 'card red', root, { width: '620px', height: '210px' }), { x: 230, y: 1250, in: fly(1.9, 'up', 220), out: smash(5.75) });
    el('div', 'abs', c, { left: '32px', top: '30px', width: '54px', height: '54px', background: '#fff', borderRadius: '14px', padding: '10px' }, ICON.bank('#0E0C0D'));
    el('div', 'abs label', c, { left: '106px', top: '30px', fontSize: '30px' }, 'Checking account');
    el('div', 'abs meta', c, { left: '106px', top: '66px', fontSize: '26px' }, 'available balance');
    const bal = el('div', 'abs', c, { left: '32px', top: '108px', fontSize: '76px', fontWeight: 900, letterSpacing: '-0.03em' });
    const tag = A(el('div', 'chip red', c), { x: 430, y: 34, in: pop(2.6) });
    tag.textContent = 'SENDING…';
    on(t => {
      const p = E.inOutCubic(prog(t, 2.1, 1.1)), v = 12480 * (1 - p);
      bal.textContent = '$' + v.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
      bal.style.color = p > .98 ? '#DF2056' : '#fff';
      if (t > 3.3) tag.textContent = '0 ALERTS';
    });
  });
  trans('rack', T.u1, .24);

  /* ---------------- 2. green: BSI + rumour + what RSA protects ---------------- */
  scene('g1', T.u1, T.u4, 'green', root => {
    livePill(root, 'LIVE · BSI REVIEW', 6.05, 12.9);
    // browser card with the real article
    const b = A(el('div', 'card browser', root, { width: '940px' }), { x: 70, y: 600, in: fly(6.25, 'up', 300), out: smash(9.42) });
    el('div', 'bar', b, null, `<i></i><i></i><i></i><div class="url">🔒 securityaffairs.com/…/bsi-reviews-unproven-rsa-2048-cracking-claim</div>`);
    const imgWrap = el('div', '', b, { position: 'relative' });
    el('img', '', imgWrap).src = 'src/src_bsi.png';
    const k = 937 / 1340;
    const h1 = A(el('div', 'hl', imgWrap, { width: 1195 * k + 'px', height: 27 * k * 1.25 + 'px' }), { x: 0, y: 414 * k - 2, in: { t: 7.74, d: .45, ease: 'outCubic', from: { o: 1, sx: 0 } } });
    h1.style.transformOrigin = '0 50%';
    const h2 = A(el('div', 'hl', imgWrap, { width: 450 * k + 'px', height: 27 * k * 1.25 + 'px' }), { x: 0, y: 457 * k - 2, in: { t: 8.18, d: .3, ease: 'outCubic', from: { o: 1, sx: 0 } } });
    h2.style.transformOrigin = '0 50%';
    srcTag(root, 'securityaffairs.com · Nov 30, 2026 · via Reuters', 84, 1070, 6.7, 9.42);
    const st = A(el('div', 'pill black', root, null, `<span class="dot" style="color:#C7FF36"></span>BSI assessment: <span style="color:#C7FF36">pending</span>`), { x: 84, y: 1150, in: pop(8.3), out: smash(9.42) });
    on(t => { st.querySelector('.dot').style.opacity = (0.35 + 0.65 * (0.5 + 0.5 * Math.sin(t * 9))).toFixed(2); });

    // the rumour: real post, unverified
    const tw = A(el('div', 'card lite', root, { width: '700px', padding: '0', overflow: 'hidden' }), { x: 190, y: 560, r: -2, in: fly(9.6, 'left', 420), out: smash(12.92) });
    el('img', '', tw, { width: '700px', display: 'block' }).src = 'src/src_tweet.png';
    A(el('div', 'pill black', root, null, `↻ Amplified by Elon Musk: <span class="meta" style="color:#cfcfcf;font-size:30px">“heard this from a few people”</span>`), { x: 84, y: 1360, in: fly(10.5, 'up', 120), out: smash(12.92) });
    A(el('div', 'stamp', root, { fontSize: '92px' }, 'UNVERIFIED'), { x: 250, y: 860, r: -9, in: { t: 11.42, d: .2, ease: 'outCubic', from: { s: 2.3, o: 0, blur: 8 } }, out: smash(12.92) });
    srcTag(root, 'X · @franzbruckhoff · Nov 28, 2026 (via SecurityAffairs)', 84, 1450, 9.9, 12.92);

    // the lock and what it protects
    const lockG = A(el('div', '', root, { width: '300px', height: '420px' }), {
      x: 390, y: 640, in: { t: 13.56, d: .45, ease: 'outBack', from: { s: .35, o: 0, blur: 20 } },
      keys: [{ t: 14.7, d: .45, ease: 'inOutCubic', to: { y: 520, s: .62 } }], out: smash(22.45) });
    el('div', '', lockG, { width: '300px', height: '360px', filter: 'drop-shadow(0 0 40px rgba(199,255,54,.45))' }, ICON.lock());
    A(el('div', 'chip lime', lockG, { fontSize: '30px', height: '56px' }, 'RSA-2048'), { x: 78, y: 372, in: pop(13.95) });

    // URL wall (behind the tiles)
    const sites = ['mail', 'shop', 'tax office', 'health', 'crypto wallet', 'cloud drive', 'work login', 'school', 'insurance', 'travel', 'social', 'streaming', 'gov portal', 'payroll'];
    const spots = [[60, 470], [700, 450], [40, 1450], [640, 1470], [300, 1500], [820, 560], [30, 770], [860, 820], [20, 1300], [870, 1300], [470, 455], [180, 1560], [560, 1560], [860, 1100]];
    sites.forEach((s, i) => {
      const n = el('div', 'pill black', root, { height: '54px', fontSize: '24px', padding: '0 20px', background: '#101010' }, `<span style="width:20px;height:24px;display:inline-block">${ICON.lock()}</span>${s}`);
      A(n, { x: spots[i][0], y: spots[i][1], r: ((i * 37) % 11) - 5, in: { t: 20.62 + i * .06, d: .32, ease: 'outQuart', from: { dy: -260, s: .9, o: 0, blur: 26 } }, out: smash(22.45) });
    });
    // four tiles
    const tile = (x, y, t, html, cls = 'card') => {
      const c = A(el('div', cls, root, { width: '450px', height: '250px' }, html), { x, y, in: fly(t, 'up', 220), out: smash(22.45) });
      A(el('div', '', c, { width: '44px', height: '52px', filter: 'drop-shadow(0 0 12px rgba(199,255,54,.6))' }, ICON.lock()), { x: 380, y: 24, in: pop(t + .25) });
      return c;
    };
    tile(75, 900, 15.55, `<div class="abs" style="left:30px;top:30px;width:56px;height:56px;background:#fff;border-radius:14px;padding:10px">${ICON.bank('#0E0C0D')}</div>
      <div class="abs label" style="left:104px;top:34px;font-size:30px">Online banking</div><div class="abs meta" style="left:104px;top:70px;font-size:26px">balance</div>
      <div class="abs" style="left:30px;top:130px;font-size:64px;font-weight:900;letter-spacing:-.03em">$12,480.00</div>`);
    tile(555, 900, 17.2, `<div class="abs" style="left:26px;top:26px;width:330px;height:200px;border-radius:22px;background:linear-gradient(135deg,#2c3a12,#0f1408 60%,#000);border:1.5px solid #3c4d1a">
      <div class="abs" style="left:24px;top:30px;width:58px;height:44px;border-radius:9px;background:linear-gradient(135deg,#e9d58a,#a8893a)"></div>
      <div class="abs mono" style="left:24px;top:110px;font-size:30px;letter-spacing:.12em;color:#e8e8e8">•••• 4821</div>
      <div class="abs meta" style="left:24px;top:150px;font-size:24px">card payments</div></div>`);
    tile(75, 1180, 17.98, `<div class="abs label" style="left:30px;top:30px;font-size:30px">Password</div>
      <div class="abs mono" style="left:30px;top:82px;width:390px;height:66px;border-radius:16px;background:#0c0c0c;border:1.5px solid #333;font-size:36px;letter-spacing:.2em;padding:12px 20px;color:#ddd">••••••••••</div>
      <div class="abs pill lime" style="left:30px;top:168px;height:54px;font-size:26px">Sign in</div>`);
    tile(555, 1180, 20.5, `<div class="abs" style="left:26px;top:40px;width:340px;height:62px;border-radius:31px;background:#0c0c0c;border:1.5px solid #333;display:flex;align-items:center;gap:10px;padding:0 20px;font-size:28px;color:#cfcfcf"><span style="width:24px;height:28px;display:inline-block">${ICON.lock()}</span>https://</div>
      <div class="abs label" style="left:30px;top:130px;font-size:34px">Every website</div><div class="abs meta" style="left:30px;top:176px;font-size:26px">you log into</div>`);
  });

  /* ---------------- 3. green: the giant number ---------------- */
  scene('g2', T.u4, T.u5, 'green', root => {
    const c = A(el('div', 'card', root, { width: '940px', height: '470px' }), { x: 70, y: 560, in: fly(22.6, 'up', 260), keys: [{ t: 23.44, d: .08, to: { s: 1.03 } }, { t: 23.52, d: .25, to: { s: 1 } }], out: smash(26.6) });
    el('div', 'abs label', c, { left: '34px', top: '30px', fontSize: '32px' }, 'RSA-2048 public key');
    el('div', 'abs chip grey', c, { right: '34px', top: '26px' }, '617 DIGITS');
    const num = el('div', 'abs mono', c, { left: '34px', top: '92px', width: '872px', fontSize: '25px', lineHeight: '25px', letterSpacing: '.09em', color: 'rgba(199,255,54,.78)', wordBreak: 'break-all' });
    let seed = 20480617; const digits = Array.from({ length: 617 }, () => { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return (seed >> 16) % 10; }).join('').replace(/^0/, '2');
    on(t => { const n = Math.floor(617 * E.outCubic(prog(t, 22.62, 1.0))); num.textContent = digits.slice(0, n); });
    const tc = A(el('div', 'card', root, { width: '940px', height: '320px' }), { x: 70, y: 1070, in: fly(23.85, 'up', 240), out: smash(26.6) });
    el('div', 'abs', tc, { left: '34px', top: '30px', width: '52px', height: '52px' }, ICON.cpu('#bdbdbd'));
    el('div', 'abs label', tc, { left: '100px', top: '32px', fontSize: '30px' }, 'Time to break it');
    el('div', 'abs meta', tc, { left: '100px', top: '68px', fontSize: '26px' }, 'normal computers, working nonstop');
    const yrs = el('div', 'abs', tc, { left: '34px', top: '124px', fontSize: '78px', fontWeight: 900, letterSpacing: '-.03em', whiteSpace: 'nowrap' });
    const track = el('div', 'bar-track', tc, { left: '34px', top: '238px', width: '872px' });
    const fill = el('div', 'bar-fill', track, { background: '#C7FF36', width: '0px' });
    const pct = el('div', 'abs mono', tc, { right: '34px', top: '196px', fontSize: '24px', color: '#9a9a9a' });
    const steps = [[23.9, '10 years'], [24.15, '10,000 years'], [24.4, '10 million years'], [24.72, '1 billion years'], [25.22, 'Billions of years']];
    on(t => {
      let s = steps[0][1]; for (const [tt, v] of steps) if (t >= tt) s = v;
      yrs.textContent = s; yrs.style.color = t >= 25.22 ? '#C7FF36' : '#fff';
      fill.style.width = (6 + 4 * Math.sin(t * 3)).toFixed(1) + 'px';
      pct.textContent = 'progress 0.0000001%';
    });
  });

  /* ---------------- 4. crimson: "if AI can break it in days" ---------------- */
  trans('blocks', T.u5);
  scene('c1', T.u5, T.th2, 'crimson', root => {
    A(el('div', 'pill red', root, null, `<span style="width:30px;height:30px;display:inline-block">${ICON.warn('#fff')}</span>IF THE RUMOUR WERE TRUE`), { x: 84, y: 470, in: pop(26.85) });
    const c = A(el('div', 'card red', root, { width: '860px', height: '420px' }), { x: 110, y: 580, in: fly(26.78, 'up', 200) });
    el('div', 'abs label', c, { left: '40px', top: '36px', fontSize: '32px' }, 'Time to break RSA-2048');
    const ai = A(el('div', 'pill white', c, { height: '56px' }, `<span style="width:30px;height:30px;display:inline-block;filter:invert(1)">${ICON.ai()}</span>with AI`), { x: 600, y: 26, in: pop(27.36) });
    const big = el('div', 'abs', c, { left: '40px', top: '130px', fontSize: '112px', fontWeight: 900, letterSpacing: '-.04em', whiteSpace: 'nowrap' });
    const sub = el('div', 'abs meta', c, { left: '42px', top: '300px', fontSize: '34px' });
    const steps = [[0, 'Billions of yrs'], [27.66, '1 million yrs'], [27.86, '1,000 yrs'], [28.04, '10 years'], [28.22, '1 year'], [28.4, '30 days'], [28.64, '3 days']];
    on(t => {
      let s = steps[0][1]; for (const [tt, v] of steps) if (t >= tt) s = v;
      big.textContent = s; big.style.color = t >= 28.64 ? '#DF2056' : '#fff';
      big.style.filter = t >= 27.66 && t < 28.64 ? 'blur(3px)' : 'none';
      sub.textContent = t >= 28.64 ? 'every lock above, open' : 'safe… for now';
    });
    // the cracking lock: two halves
    const half = (side) => {
      const h = el('div', '', root, { width: '240px', height: '290px', clipPath: side < 0 ? 'inset(0 50% 0 0)' : 'inset(0 0 0 50%)', filter: 'drop-shadow(0 0 30px rgba(223,32,86,.5))' }, ICON.lock('#DF2056'));
      return A(h, { x: 420, y: 1080, in: pop(27.1), keys: [{ t: 28.66, d: .5, ease: 'outCubic', to: { x: 420 + side * 70, y: 1150, r: side * 16 } }] });
    };
    half(-1); half(1);
  });

  /* ---------------- 5. talking head: hackers ---------------- */
  trans('pull', T.th2, .28);
  th({ t0: T.th2, t1: T.u6, dir: 'frames/th2', frames: 145, push: .014, framing: [{ t: T.th2, s: 1.06 }, { t: 31.4, s: 1.16, y: 10 }] });
  scene('th2', T.th2, T.u6, 'th', root => {
    const n = A(el('div', 'card', root, { width: '900px', height: '176px', background: 'rgba(28,28,28,.92)' }), { x: 90, y: 1170, in: fly(29.85, 'down', 160), out: smash(34.05) });
    el('div', 'abs', n, { left: '28px', top: '28px', width: '66px', height: '66px', background: '#fff', borderRadius: '16px', padding: '12px' }, ICON.bank('#0E0C0D'));
    el('div', 'abs label', n, { left: '114px', top: '26px', fontSize: '30px' }, 'YOUR BANK <span style="color:#C7FF36;font-size:24px">✓ verified</span>');
    el('div', 'abs meta', n, { right: '30px', top: '28px', fontSize: '26px' }, 'now');
    el('div', 'abs', n, { left: '114px', top: '76px', width: '740px', fontSize: '29px', color: '#e6e6e6', lineHeight: '1.25' }, 'Unusual sign-in detected. Confirm your account to keep it open →');
    A(el('div', 'stamp', root, { fontSize: '58px', background: 'rgba(20,0,6,.75)' }, 'SPOOFED'), { x: 640, y: 1120, r: -7, in: { t: 30.8, d: .2, ease: 'outCubic', from: { s: 2.2, o: 0, blur: 8 } }, out: smash(34.05) });
    const p = A(el('div', 'card red', root, { width: '900px', height: '190px', background: 'rgba(20,20,20,.94)' }), { x: 90, y: 1375, in: fly(31.9, 'up', 200), out: smash(34.05) });
    el('div', 'abs label', p, { left: '34px', top: '30px', fontSize: '32px' }, 'Payment approved');
    el('div', 'abs meta', p, { left: '34px', top: '74px', fontSize: '28px' }, 'signed with your key · 2:14 am');
    el('div', 'abs', p, { right: '34px', top: '40px', fontSize: '74px', fontWeight: 900, letterSpacing: '-.03em', color: '#DF2056' }, '−$4,980');
    A(el('div', 'stamp', root, { fontSize: '58px', background: 'rgba(20,0,6,.75)' }, 'NOT YOU'), { x: 560, y: 1460, r: 6, in: { t: 33.7, d: .2, ease: 'outCubic', from: { s: 2.2, o: 0, blur: 8 } }, out: smash(34.05) });
  });
  trans('rack', T.u6, .2);
  trans('flash', T.u6, .26);

  /* ---------------- 6. green: the truth + the record ---------------- */
  scene('g3', T.u6, T.u8, 'green', root => {
    livePill(root, 'FACT CHECK', 34.35);
    const f = A(el('div', 'card', root, { width: '940px', height: '470px' }), { x: 70, y: 600, in: fly(34.45, 'up', 260), out: smash(38.78) });
    el('div', 'abs label', f, { left: '34px', top: '30px', fontSize: '28px', color: '#9a9a9a', letterSpacing: '.06em' }, 'CLAIM');
    el('div', 'abs meta', f, { left: '34px', top: '66px', fontSize: '44px', color: '#fff' }, '“An AI lab cracked RSA-2048”');
    const row = (y, t, label, chipT, chipCls, chipText) => {
      const r = A(el('div', 'row', f, null, `<span>${label}</span>`), { x: 0, y, in: fly(t, 'right', 120, { d: .35 }) });
      r.style.left = '34px'; r.style.width = '872px';
      A(el('div', 'chip ' + chipCls, r, { fontSize: '26px', height: '52px' }, chipText), { x: 872 - 26 - 190, y: 26, in: pop(chipT) });
    };
    row(140, 34.55, 'AI lab named publicly', 36.0, 'red', '✕ NO');
    row(254, 34.65, 'BSI verdict', 36.62, 'grey', 'PENDING');
    row(368, 34.75, 'Public proof', 38.12, 'red', '✕ NONE');
    const q = A(el('div', 'card lite', root, { width: '940px', padding: '22px 20px' }), { x: 70, y: 1110, in: fly(35.3, 'up', 200), out: smash(38.78) });
    el('img', '', q, { width: '900px', display: 'block' }).src = 'src/src_nolab.png';
    srcTag(root, 'securityaffairs.com · quoting Reuters', 84, 1290, 35.6, 38.78);

    // the public record vs RSA-2048
    const c = A(el('div', 'card', root, { width: '940px', height: '440px' }), { x: 70, y: 600, in: fly(38.9, 'up', 260), out: smash(43.2) });
    el('div', 'abs label', c, { left: '34px', top: '32px', fontSize: '32px' }, 'Biggest RSA number cracked in public');
    const bar = (y, t0, label, meta, frac, color, bits) => {
      el('div', 'abs label', c, { left: '34px', top: y + 'px', fontSize: '30px' }, label);
      el('div', 'abs meta', c, { left: '34px', top: y + 38 + 'px', fontSize: '26px' }, meta);
      const tr = el('div', 'bar-track', c, { left: '34px', top: y + 84 + 'px', width: '872px', height: '54px' });
      const fl = el('div', 'bar-fill', tr, { background: color });
      const val = el('div', 'abs', c, { right: '34px', top: y + 'px', fontSize: '44px', fontWeight: 900, letterSpacing: '-.02em' });
      on(t => { const p = E.outCubic(prog(t, t0, .8)); fl.style.width = (872 * frac * p).toFixed(1) + 'px'; val.textContent = Math.round(bits * p) + ' bits'; val.style.opacity = p > 0 ? 1 : 0; });
    };
    bar(96, 39.5, 'RSA-896', 'factored Sep 2026 · the public record', 896 / 2048, '#C7FF36', 896);
    bar(262, 40.5, 'RSA-2048', 'what protects your bank', 1, '#e9e9e9', 2048);
    A(el('div', 'chip lime', c, { fontSize: '26px', height: '50px' }, '← still way smaller'), { x: 34 + 872 * 896 / 2048 + 18, y: 186, in: pop(42.45) });
    const s = A(el('div', 'card lite', root, { width: '940px', padding: '20px' }), { x: 70, y: 1080, in: fly(40.0, 'up', 200), out: smash(43.2) });
    el('img', '', s, { width: '900px', display: 'block' }).src = 'src/src_896.png';
    srcTag(root, 'securityaffairs.com · Wikipedia “RSA numbers”', 84, 1250, 40.2, 43.2);
  });

  /* ---------------- 7. green: don't panic, do this today ---------------- */
  scene('g4', T.u8, T.th3, 'green', root => {
    const c = A(el('div', 'card lime', root, { width: '940px', height: '330px' }), { x: 70, y: 640, in: fly(43.3, 'up', 240) });
    A(el('div', 'pill lime', c, null, `<span style="width:30px;height:34px;display:inline-block">${ICON.shield('#0b1200')}</span>DO THIS TODAY`), { x: 34, y: 34, in: pop(43.4) });
    const r = el('div', 'row', c, { top: '150px', height: '130px', fontSize: '40px' }, `<span id="todo-box" style="width:64px;height:64px;border-radius:16px;border:4px solid #C7FF36;display:inline-block;padding:6px"></span><span>Secure your bank login</span>`);
    A(r, { x: 0, y: 150, in: fly(44.3, 'right', 140, { d: .3 }) });
    r.style.left = '34px'; r.style.width = '872px'; r.style.top = '0px';
    const box = r.querySelector('#todo-box');
    on(t => { const on2 = t >= 44.75; box.style.background = on2 ? '#C7FF36' : 'transparent'; box.innerHTML = on2 ? ICON.check() : ''; });
  });

  /* ---------------- 8. talking head: what to turn on ---------------- */
  trans('pull', T.th3, .26);
  th({ t0: T.th3, t1: T.u9, dir: 'frames/th3', frames: 128, push: .014, framing: [{ t: T.th3, s: 1.04 }, { t: 46.5, s: 1.14, y: 10 }, { t: 47.94, s: 1.06 }] });
  scene('th3', T.th3, T.u9, 'th', root => {
    const a = A(el('div', 'card lime', root, { width: '450px', height: '250px', background: 'rgba(18,18,18,.94)' }), { x: 75, y: 1130, in: fly(45.55, 'up', 200), out: smash(49.2) });
    el('div', 'abs label', a, { left: '30px', top: '28px', fontSize: '28px' }, 'Authenticator');
    el('div', 'abs meta', a, { left: '30px', top: '64px', fontSize: '24px' }, 'your bank');
    const code = el('div', 'abs mono', a, { left: '30px', top: '120px', fontSize: '66px', fontWeight: 800, letterSpacing: '.06em', color: '#C7FF36' });
    const ring = el('div', 'abs', a, { left: '330px', top: '116px', width: '90px', height: '90px' });
    on(t => {
      code.textContent = t < 47.4 ? '482 913' : '106 557';
      const p = ((t - 45.55) % 3) / 3, C = 2 * Math.PI * 38;
      ring.innerHTML = `<svg viewBox="0 0 90 90" width="90" height="90"><circle cx="45" cy="45" r="38" fill="none" stroke="#2a2a2a" stroke-width="9"/><circle cx="45" cy="45" r="38" fill="none" stroke="#C7FF36" stroke-width="9" stroke-linecap="round" stroke-dasharray="${C}" stroke-dashoffset="${(C * p).toFixed(1)}" transform="rotate(-90 45 45)"/></svg>`;
    });
    const k = A(el('div', 'card lime', root, { width: '450px', height: '250px', background: 'rgba(18,18,18,.94)' }), { x: 555, y: 1130, in: fly(46.62, 'up', 200), out: smash(49.2) });
    el('div', 'abs', k, { left: '30px', top: '30px', width: '96px', height: '96px' }, ICON.finger());
    el('div', 'abs label', k, { left: '146px', top: '38px', fontSize: '30px', lineHeight: '1.15' }, 'Sign in with<br>a passkey');
    A(el('div', 'chip lime', k, { fontSize: '24px' }, '✓ NO CODE TO STEAL'), { x: 30, y: 168, in: pop(47.1) });
    const m = A(el('div', 'card', root, { width: '780px', height: '150px', background: 'rgba(18,18,18,.94)' }), { x: 150, y: 1410, in: fly(48.35, 'up', 180), out: smash(49.2) });
    el('div', 'abs', m, { left: '30px', top: '40px', width: '64px', height: '64px' }, ICON.msg('#9a9a9a'));
    el('div', 'abs label', m, { left: '116px', top: '30px', fontSize: '28px', color: '#bdbdbd' }, 'SMS');
    el('div', 'abs', m, { left: '116px', top: '70px', fontSize: '34px', fontWeight: 600 }, 'Your code is 739204');
    const strike = el('div', 'abs', m, { left: '100px', top: '86px', height: '7px', background: '#DF2056', borderRadius: '4px', width: '0px' });
    on(t => { strike.style.width = (460 * E.outCubic(prog(t, 48.5, .3))).toFixed(1) + 'px'; });
    A(el('div', 'chip red', m, { fontSize: '24px' }, 'NOT ENOUGH'), { x: 600, y: 52, in: pop(48.7) });
  });
  trans('rack', T.u9, .2);
  trans('flash', T.u9, .26);

  /* ---------------- 9. green: the series ---------------- */
  scene('g5', T.u9, 999, 'green', root => {
    livePill(root, 'NEW SERIES', 49.45);
    const c = A(el('div', 'card', root, { width: '940px', height: '760px' }), { x: 70, y: 560, in: fly(49.5, 'up', 260) });
    const sh = A(el('div', '', c, { width: '84px', height: '92px', filter: 'drop-shadow(0 0 22px rgba(199,255,54,.55))' }, ICON.shield()), { x: 34, y: 30, in: pop(49.6), keys: [{ t: 52.2, d: .1, to: { s: 1.3 } }, { t: 52.3, d: .35, ease: 'outBack', to: { s: 1 } }] });
    el('div', 'abs', c, { left: '140px', top: '30px', fontSize: '50px', fontWeight: 900, letterSpacing: '-.03em' }, 'Stay Secure');
    el('div', 'abs meta', c, { left: '142px', top: '88px', fontSize: '30px' }, 'a series · how to protect your money');
    const eps = [['Is RSA-2048 really broken?', 'NOW', 'lime'], ['Passkeys in 2 minutes', 'EP 2', 'grey'], ['Spot a fake bank call', 'EP 3', 'grey'], ['Stop SIM-swap attacks', 'EP 4', 'grey'], ['Lock down your email', 'EP 5', 'grey']];
    eps.forEach(([title, chip, cls], i) => {
      const r = A(el('div', 'row', c, { fontSize: '32px' }, `<span style="width:52px;height:52px;border-radius:14px;background:${i ? '#2b2b2b' : '#C7FF36'};display:inline-block;padding:12px">${ICON.play(i ? '#cfcfcf' : '#0b1200')}</span><span>${title}</span>`), { x: 0, y: 160 + i * 116, in: fly(50.1 + i * .09, 'right', 160, { d: .34 }) });
      r.style.left = '34px'; r.style.width = '872px';
      el('div', 'chip ' + cls + ' r', r, null, chip);
    });
    const follow = A(el('div', 'pill lime', root, { height: '96px', fontSize: '40px', padding: '0 46px', boxShadow: '0 0 60px rgba(199,255,54,.45)' }), { x: 290, y: 1370, in: pop(52.9), keys: [{ t: 54.42, d: .06, to: { s: .9 } }, { t: 54.48, d: .25, ease: 'outBack', to: { s: 1.06 } }] });
    on(t => { follow.textContent = t >= 54.48 ? 'Following ✓' : 'Follow for Part 2'; });
    A(el('div', '', root, { width: '70px', height: '70px', filter: 'drop-shadow(0 6px 10px rgba(0,0,0,.6))' }, ICON.cursor()), { x: 760, y: 1420, in: { t: 53.7, d: .7, ease: 'inOutCubic', from: { dx: 240, dy: 300, o: 0 } }, keys: [{ t: 54.42, d: .06, to: { s: .85 } }, { t: 54.48, d: .12, to: { s: 1 } }] });
  });
})();
