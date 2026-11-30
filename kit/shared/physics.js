// Physics drawing kit: static SVG art (window.ART.*) + per-frame dynamic elements (window.PHY.dyn.*).
// Everything is computed from real equations so diagrams stay physically correct.
(function () {
  const INK = '#2B2140';
  const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
  const txt = (x, y, s, o = {}) => `<text x="${x}" y="${y}" font-family="${o.font || 'HKBold'}" font-size="${o.fs || 30}" fill="${o.fill || INK}" text-anchor="${o.anchor || 'middle'}"${o.extra || ''}>${esc(s)}</text>`;
  const arrowHead = (x, y, ang, size, color) => {
    const a = ang * Math.PI / 180, s = size;
    const p1 = [x - s * Math.cos(a - 0.45), y - s * Math.sin(a - 0.45)], p2 = [x - s * Math.cos(a + 0.45), y - s * Math.sin(a + 0.45)];
    return `<path d="M${x} ${y} L${p1[0]} ${p1[1]} L${p2[0]} ${p2[1]}Z" fill="${color}" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/>`;
  };

  // ------------------------------------------------------------ graph
  // opt: {w,h,x:[min,max],y:[min,max],xl,yl,xt:[ticks],yt:[ticks],grid,curves:[{pts|fn,color,w,dash,label}],
  //       fill:[{pts,color,op}], pts:[{x,y,label,color}], guides:[{x,y}]}  (data coordinates)
  function graphParts(o) {
    const W = o.w || 760, H = o.h || 560, L = 90, R = 40, T = 30, B = 80;
    const [x0, x1] = o.x || [0, 10], [y0, y1] = o.y || [0, 10];
    const X = v => L + (v - x0) / (x1 - x0) * (W - L - R), Y = v => H - B - (v - y0) / (y1 - y0) * (H - T - B);
    const pathOf = pts => pts.map((p, i) => (i ? 'L' : 'M') + X(p[0]).toFixed(1) + ' ' + Y(p[1]).toFixed(1)).join(' ');
    const sample = (fn, n = 120) => Array.from({ length: n + 1 }, (_, i) => { const x = x0 + (x1 - x0) * i / n; return [x, fn(x)]; });
    let s = o.bare ? '' : `<rect x="0" y="0" width="${W}" height="${H}" rx="28" fill="#FFFDF4" stroke="${INK}" stroke-width="6"/>`;
    if (o.grid !== false && !o.bare) {
      (o.xt || []).forEach(v => s += `<path d="M${X(v)} ${Y(y0)} L${X(v)} ${Y(y1)}" stroke="#E4DCF0" stroke-width="2"/>`);
      (o.yt || []).forEach(v => s += `<path d="M${X(x0)} ${Y(v)} L${X(x1)} ${Y(v)}" stroke="#E4DCF0" stroke-width="2"/>`);
    }
    (o.fill || []).forEach(f => s += `<path class="fl" d="${pathOf(f.pts)}Z" fill="${f.color || '#FFD84D'}" opacity="${f.op || .55}"/>`);
    // axes (y axis through x=max(x0,0), x axis through y=0 if in range)
    const ax = Y(Math.max(y0, Math.min(0, y1)));
    if (!o.bare) s += `<path d="M${X(x0)} ${ax} L${X(x1) + 10} ${ax}" stroke="${INK}" stroke-width="5"/>` + arrowHead(X(x1) + 24, ax, 0, 22, INK);
    if (!o.bare) s += `<path d="M${X(x0)} ${Y(y0)} L${X(x0)} ${Y(y1) - 10}" stroke="${INK}" stroke-width="5"/>` + arrowHead(X(x0), Y(y1) - 24, -90, 22, INK);
    if (!o.bare) (o.xt || []).forEach(v => s += txt(X(v), ax + 36, v, { fs: 26 }));
    if (!o.bare) (o.yt || []).forEach(v => s += txt(X(x0) - 14, Y(v) + 9, v, { fs: 26, anchor: 'end' }));
    (o.labels || []).forEach(l => s += txt(X(l.x), Y(l.y), l.text, { fs: l.fs || 34, font: 'HKBlack', fill: l.color || INK, extra: ' stroke="#fff" stroke-width="8" paint-order="stroke"' }));
    if (o.bare) { } else if (o.xl) s += txt(W - R - 4, ax - 16, o.xl, { fs: 28, anchor: 'end', font: 'HKBlack' });
    if (o.yl && !o.bare) s += txt(X(x0) + 14, Y(y1) + 6, o.yl, { fs: 28, anchor: 'start', font: 'HKBlack' });
    (o.guides || []).forEach(g => s += `<path d="M${X(g.x)} ${ax} L${X(g.x)} ${Y(g.y)} L${X(x0)} ${Y(g.y)}" fill="none" stroke="#8E96A8" stroke-width="3" stroke-dasharray="10 8"/>`);
    (o.curves || []).forEach((c, i) => {
      const pts = c.pts || sample(new Function('x', 'return ' + c.fn));
      s += `<path class="dr" pathLength="1" d="${pathOf(pts)}" fill="none" stroke="${c.color || ['#E2483D', '#4A6FD8', '#3FAE6B'][i % 3]}" stroke-width="${c.w || 8}" stroke-linecap="round" stroke-linejoin="round"${c.dash ? ' stroke-dasharray="16 12"' : ''}/>`;
      if (c.label) { const p = pts[pts.length - 1]; s += txt(X(p[0]) - 10, Y(p[1]) - 18, c.label, { fs: 28, anchor: 'end', fill: c.color || '#E2483D', font: 'HKBlack' }); }
    });
    (o.pts || []).forEach(p => s += `<circle cx="${X(p.x)}" cy="${Y(p.y)}" r="11" fill="${p.color || '#FFD84D'}" stroke="${INK}" stroke-width="4"/>` + (p.label ? txt(X(p.x) + 16, Y(p.y) - 16, p.label, { fs: 28, anchor: 'start', font: 'HKBlack' }) : ''));
    return { W, H, X, Y, s, pathOf };
  }
  const graph = (o = {}) => { const g = graphParts(o); return `<svg viewBox="0 0 ${g.W} ${g.H}" xmlns="http://www.w3.org/2000/svg">${g.s}</svg>`; };

  // ------------------------------------------------------------ arrow (vector)
  // opt: {len, color, label, w, labelPos:'above'|'below'}   (point it with element r)
  const arrow = (o = {}) => {
    const L = o.len || 300, w = o.w || 22, c = o.color || '#E2483D';
    return `<svg viewBox="0 -60 ${L + 20} 120" xmlns="http://www.w3.org/2000/svg" overflow="visible">
      <path d="M8 0 L${L - 30} 0" stroke="${INK}" stroke-width="${w + 8}" stroke-linecap="round"/>
      <path d="M8 0 L${L - 30} 0" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>
      <path d="M${L - 48} ${-w * 1.5} L${L + 6} 0 L${L - 48} ${w * 1.5}Z" fill="${c}" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>
      ${o.label ? txt(L / 2, o.labelPos === 'below' ? 56 : -26, o.label, { fs: o.fs || 40, font: 'HKBlack', fill: c, extra: ' stroke="#fff" stroke-width="8" paint-order="stroke"' }) : ''}</svg>`;
  };

  // ------------------------------------------------------------ lens ray diagram (thin lens, real geometry)
  // opt: {kind:'convex'|'concave', f, u, h, w, H}  pixel units; object on the left at distance u
  const lens = (o = {}) => {
    const W = o.w || 900, Hh = o.H || 520, cx = W / 2, cy = Hh / 2, f = o.f || 150, u = o.u || 300, h = o.h || 90;
    const fs = o.kind === 'concave' ? -f : f;
    const v = 1 / (1 / fs - 1 / u);              // real-is-positive convention: 1/f = 1/u + 1/v
    const m = -v / u, hi = m * h;                // image height (negative = inverted)
    const ox = cx - u, ix = cx + v;
    let s = `<rect x="0" y="0" width="${W}" height="${Hh}" rx="28" fill="#FFFDF4" stroke="${INK}" stroke-width="6"/>`;
    s += `<path d="M20 ${cy} L${W - 20} ${cy}" stroke="#8E96A8" stroke-width="3"/>`;
    s += o.kind === 'concave'
      ? `<path d="M${cx - 16} ${cy - 200} Q${cx + 2} ${cy} ${cx - 16} ${cy + 200} L${cx + 16} ${cy + 200} Q${cx - 2} ${cy} ${cx + 16} ${cy - 200}Z" fill="#BFE6FF" stroke="${INK}" stroke-width="4"/>`
      : `<path d="M${cx} ${cy - 200} Q${cx + 34} ${cy} ${cx} ${cy + 200} Q${cx - 34} ${cy} ${cx} ${cy - 200}Z" fill="#BFE6FF" stroke="${INK}" stroke-width="4"/>`;
    [cx - f, cx + f].forEach(x => s += `<circle cx="${x}" cy="${cy}" r="8" fill="${INK}"/>` + txt(x, cy + 40, 'F', { fs: 30, font: 'HKBlack' }));
    const arr = (x, y0, hh, c, dash) => `<path d="M${x} ${y0} L${x} ${y0 - hh}" stroke="${c}" stroke-width="10"${dash ? ' stroke-dasharray="14 10"' : ''}/>` + arrowHead(x, y0 - hh, hh > 0 ? -90 : 90, 26, c);
    s += arr(ox, cy, h, '#E2483D', false) + txt(ox, cy + 40, '物', { fs: 30, font: 'HKBlack', fill: '#E2483D' });
    const ray = (pts, dash) => `<path class="dr" pathLength="1" d="M${pts.map(p => p.join(' ')).join(' L')}" fill="none" stroke="#F2A600" stroke-width="5"${dash ? ' stroke-dasharray="12 10"' : ''}/>`;
    const tipY = cy - h, iy = cy - hi, far = W - 30;
    // ray 1: parallel to axis, then through/away from focus
    const slope1 = (cy - tipY) / fs;            // after lens: passes (cx+fs, cy)
    s += ray([[ox, tipY], [cx, tipY], [far, tipY + slope1 * (far - cx)]]);
    // ray 2: through optical centre, undeviated
    const slope2 = (cy - tipY) / (cx - ox);
    s += ray([[ox, tipY], [far, tipY + slope2 * (far - ox)]]);
    if (v < 0) {   // virtual image: dashed back-extensions
      s += ray([[cx, tipY], [ix, iy]], true) + ray([[ox, tipY], [ix, iy]], true);
    }
    s += arr(ix, cy, hi, '#4A6FD8', v < 0) + txt(ix, cy + (hi > 0 ? 40 : -16) + (hi > 0 ? 0 : 0), '像', { fs: 30, font: 'HKBlack', fill: '#4A6FD8' });
    return `<svg viewBox="0 0 ${W} ${Hh}" xmlns="http://www.w3.org/2000/svg">${s}</svg>`;
  };

  // ------------------------------------------------------------ circuit (rectangular loop with components)
  // opt: {w,h, comps:[{type:'cell'|'resistor'|'bulb'|'switch'|'ammeter'|'voltmeter', side:'top'|'bottom'|'left'|'right', at:0..1, label}]}
  const COMP = {
    cell: l => `<path d="M-14 -40 L-14 40" stroke="${INK}" stroke-width="8"/><path d="M14 -22 L14 22" stroke="${INK}" stroke-width="14"/>` + (l ? txt(0, -56, l, { fs: 30, font: 'HKBlack' }) : ''),
    resistor: l => `<rect x="-55" y="-22" width="110" height="44" fill="#FFFDF4" stroke="${INK}" stroke-width="7"/>` + (l ? txt(0, -38, l, { fs: 30, font: 'HKBlack' }) : ''),
    bulb: l => `<circle r="36" fill="#FFF3A0" stroke="${INK}" stroke-width="7"/><path d="M-25 -25 L25 25 M25 -25 L-25 25" stroke="${INK}" stroke-width="6"/>` + (l ? txt(0, -50, l, { fs: 30, font: 'HKBlack' }) : ''),
    switch: l => `<circle cx="-40" cy="0" r="8" fill="${INK}"/><circle cx="40" cy="0" r="8" fill="${INK}"/><path d="M-40 0 L32 -34" stroke="${INK}" stroke-width="7"/>` + (l ? txt(0, -48, l, { fs: 30, font: 'HKBlack' }) : ''),
    ammeter: l => `<circle r="36" fill="#FFFDF4" stroke="${INK}" stroke-width="7"/>` + txt(0, 13, 'A', { fs: 40, font: 'HKBlack' }) + (l ? txt(0, -50, l, { fs: 30, font: 'HKBlack' }) : ''),
    voltmeter: l => `<circle r="36" fill="#FFFDF4" stroke="${INK}" stroke-width="7"/>` + txt(0, 13, 'V', { fs: 40, font: 'HKBlack' }) + (l ? txt(0, -50, l, { fs: 30, font: 'HKBlack' }) : ''),
  };
  const circuit = (o = {}) => {
    const W = o.w || 760, H = o.h || 520, m = 70;
    const pos = c => {
      const k = c.at === undefined ? .5 : c.at;
      return c.side === 'bottom' ? [m + k * (W - 2 * m), H - m, 0] : c.side === 'left' ? [m, m + k * (H - 2 * m), 90]
        : c.side === 'right' ? [W - m, m + k * (H - 2 * m), 90] : [m + k * (W - 2 * m), m, 0];
    };
    let s = `<rect x="${m}" y="${m}" width="${W - 2 * m}" height="${H - 2 * m}" fill="none" stroke="${INK}" stroke-width="7" stroke-linejoin="round"/>`;
    (o.comps || []).forEach(c => {
      const [x, y, r] = pos(c);
      s += `<g transform="translate(${x} ${y}) rotate(${r})"><rect x="-62" y="-14" width="124" height="28" fill="#FFFDF4" stroke="none"/>${COMP[c.type](r ? '' : c.label)}</g>`;
      if (r && c.label) s += txt(c.side === 'left' ? x - 60 : x + 60, y + 10, c.label, { fs: 30, font: 'HKBlack', anchor: c.side === 'left' ? 'end' : 'start' });
    });
    return `<svg viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg">${s}</svg>`;
  };

  // ------------------------------------------------------------ simple clay objects
  const crate = (o = {}) => `<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg"><rect x="10" y="10" width="200" height="180" rx="18" fill="${o.color || '#E0A55E'}" stroke="${INK}" stroke-width="7"/>
      <path d="M10 70 L210 70 M10 130 L210 130" stroke="${INK}" stroke-opacity=".35" stroke-width="5"/>${txt(110, 118, o.text || '2 kg', { fs: o.fs || 46, font: 'HKBlack' })}</svg>`;
  const ball = (o = {}) => `<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg"><circle cx="60" cy="60" r="52" fill="${o.color || '#E2483D'}" stroke="${INK}" stroke-width="7"/><ellipse cx="42" cy="40" rx="16" ry="10" fill="#fff" opacity=".6"/></svg>`;
  const car = (o = {}) => `<svg viewBox="0 0 360 200" xmlns="http://www.w3.org/2000/svg">
      <path d="M20 130 L20 95 Q30 70 80 66 L120 30 Q140 18 200 18 L250 22 Q280 26 300 66 L330 74 Q346 80 346 100 L346 130Z" fill="${o.color || '#4A6FD8'}" stroke="${INK}" stroke-width="7" stroke-linejoin="round"/>
      <path d="M134 40 L196 34 L196 66 L112 66Z M212 34 L246 36 Q262 42 276 66 L212 66Z" fill="#BFE6FF" stroke="${INK}" stroke-width="5"/>
      <circle class="wh" cx="95" cy="138" r="36" fill="#3B3F52" stroke="${INK}" stroke-width="6"/><circle cx="95" cy="138" r="13" fill="#C9C9D6"/>
      <circle class="wh" cx="275" cy="138" r="36" fill="#3B3F52" stroke="${INK}" stroke-width="6"/><circle cx="275" cy="138" r="13" fill="#C9C9D6"/></svg>`;
  const atom = (o = {}) => `<svg viewBox="0 0 300 300" xmlns="http://www.w3.org/2000/svg">
      ${[0, 60, 120].map(a => `<ellipse cx="150" cy="150" rx="130" ry="46" fill="none" stroke="${INK}" stroke-opacity=".5" stroke-width="4" transform="rotate(${a} 150 150)"/>`).join('')}
      ${[[140, 140, '#E2483D'], [160, 145, '#8E96A8'], [148, 162, '#E2483D'], [158, 128, '#8E96A8']].map(([x, y, c]) => `<circle cx="${x}" cy="${y}" r="16" fill="${c}" stroke="${INK}" stroke-width="4"/>`).join('')}
      ${[[280, 150], [85, 37], [85, 263]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="11" fill="#4A6FD8" stroke="${INK}" stroke-width="4"/>`).join('')}</svg>`;
  const magnet = (o = {}) => `<svg viewBox="0 0 320 120" xmlns="http://www.w3.org/2000/svg"><rect x="10" y="10" width="150" height="100" rx="10" fill="#E2483D" stroke="${INK}" stroke-width="7"/>
      <rect x="160" y="10" width="150" height="100" rx="10" fill="#4A6FD8" stroke="${INK}" stroke-width="7"/>${txt(85, 78, 'N', { fs: 60, font: 'HKBlack', fill: '#fff' })}${txt(235, 78, 'S', { fs: 60, font: 'HKBlack', fill: '#fff' })}</svg>`;
  const thermo = (o = {}) => `<svg viewBox="0 0 120 420" xmlns="http://www.w3.org/2000/svg"><rect x="38" y="10" width="44" height="330" rx="22" fill="#FFFDF4" stroke="${INK}" stroke-width="7"/>
      <rect class="lvl" x="50" y="${330 - (o.level || .5) * 300}" width="20" height="${(o.level || .5) * 300 + 20}" fill="#E2483D"/><circle cx="60" cy="360" r="46" fill="#E2483D" stroke="${INK}" stroke-width="7"/></svg>`;
  const beaker = (o = {}) => `<svg viewBox="0 0 300 320" xmlns="http://www.w3.org/2000/svg"><path d="M40 20 L40 290 Q40 306 56 306 L244 306 Q260 306 260 290 L260 20" fill="#FFFFFF" fill-opacity=".5" stroke="${INK}" stroke-width="7"/>
      <path d="M46 ${306 - (o.level || .6) * 280} L254 ${306 - (o.level || .6) * 280} L254 290 Q254 300 244 300 L56 300 Q46 300 46 290Z" fill="${o.color || '#7FC8F8'}" opacity=".85"/>${o.text ? txt(150, 230, o.text, { fs: 40, font: 'HKBlack' }) : ''}</svg>`;
  const planet = (o = {}) => `<svg viewBox="0 0 300 300" xmlns="http://www.w3.org/2000/svg"><circle cx="150" cy="150" r="130" fill="${o.color || '#4FA3E0'}" stroke="${INK}" stroke-width="7"/>
      <path d="M70 110 Q110 80 140 110 Q160 150 120 170 Q80 170 70 110Z M180 170 Q220 150 240 190 Q220 240 180 220Z" fill="#6CC28A" stroke="${INK}" stroke-width="4"/><ellipse cx="100" cy="80" rx="34" ry="18" fill="#fff" opacity=".5"/></svg>`;

  window.ART = Object.assign(window.ART || {}, { graph, arrow, lens, circuit, crate, ball, car, atom, magnet, thermo, beaker, planet });

  // ------------------------------------------------------------ dynamic (per-frame) elements
  // Each fn(el, tl, opt) receives local time tl = t - at (≥0) and must be deterministic.
  const dyn = {};
  // travelling sine wave: {w,h,A,lambda,f,color,dots}
  dyn.wave = (el, tl, o) => {
    const W = o.w || 900, H = o.h || 300, A = o.A || 80, lam = o.lambda || 300, f = o.f || 0.5, cy = H / 2;
    let d = '';
    for (let x = 0; x <= W; x += 6) d += (x ? 'L' : 'M') + x + ' ' + (cy - A * Math.sin(2 * Math.PI * (x / lam - f * tl))).toFixed(1);
    const dots = (o.dots || []).map(x => `<circle cx="${x}" cy="${(cy - A * Math.sin(2 * Math.PI * (x / lam - f * tl))).toFixed(1)}" r="14" fill="#FFD84D" stroke="${INK}" stroke-width="4"/>`).join('');
    el.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg"><path d="M0 ${cy} L${W} ${cy}" stroke="#8E96A8" stroke-width="3" stroke-dasharray="10 8"/>
      <path d="${d}" fill="none" stroke="${o.color || '#4A6FD8'}" stroke-width="9" stroke-linecap="round"/>${dots}</svg>`;
  };
  // projectile: {u, angle(deg), g, scale(px per m), w, h, slow, h0}
  dyn.projectile = (el, tl, o) => {
    const W = o.w || 900, H = o.h || 600, g = o.g || 9.81, k = o.scale || 30, a = (o.angle || 45) * Math.PI / 180;
    const ux = o.u * Math.cos(a), uy = o.u * Math.sin(a), h0 = o.h0 || 0;
    const tf = (uy + Math.sqrt(uy * uy + 2 * g * h0)) / g;
    const tt = Math.min(tl / (o.slow || 1), tf);
    const P = t => [60 + ux * t * k, H - 60 - (h0 + uy * t - g * t * t / 2) * k];
    let d = '';
    for (let i = 0; i <= 60; i++) { const [x, y] = P(tt * i / 60); d += (i ? 'L' : 'M') + x.toFixed(1) + ' ' + y.toFixed(1); }
    const [bx, by] = P(tt);
    el.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg"><path d="M20 ${H - 60} L${W - 20} ${H - 60}" stroke="${INK}" stroke-width="6"/>
      <path d="${d}" fill="none" stroke="#E2483D" stroke-width="6" stroke-dasharray="14 10"/>
      ${o.vectors ? `<path d="M${bx} ${by} L${bx + ux * 4} ${by}" stroke="#4A6FD8" stroke-width="7"/><path d="M${bx} ${by} L${bx} ${by - (uy - g * tt) * 4}" stroke="#3FAE6B" stroke-width="7"/>` : ''}
      <circle cx="${bx}" cy="${by}" r="22" fill="#FFD84D" stroke="${INK}" stroke-width="6"/></svg>`;
  };
  // number counter: {from,to,dur,dp,unit,fs,color}
  dyn.counter = (el, tl, o) => {
    const k = Math.min(1, tl / (o.dur || 1.5)), e = 1 - Math.pow(1 - k, 3);
    const v = (o.from || 0) + ((o.to || 0) - (o.from || 0)) * e;
    el.textContent = v.toFixed(o.dp || 0) + (o.unit ? ' ' + o.unit : '');
  };
  // marker moving along a graph curve with guide lines: graph opt + {trace:{curve:0,dur:3}}
  dyn.graphTrace = (el, tl, o) => {
    const g = graphParts(o), c = o.curves[o.trace.curve || 0];
    const pts = c.pts;
    const k = Math.min(1, tl / (o.trace.dur || 3));
    // walk along polyline by x
    const xA = pts[0][0], xB = pts[pts.length - 1][0], x = xA + (xB - xA) * k;
    let y = pts[0][1];
    for (let i = 1; i < pts.length; i++) if (x <= pts[i][0]) { const [p0, p1] = [pts[i - 1], pts[i]]; y = p0[1] + (p1[1] - p0[1]) * (x - p0[0]) / Math.max(1e-9, p1[0] - p0[0]); break; }
    const mk = `<path d="M${g.X(x)} ${g.Y(0)} L${g.X(x)} ${g.Y(y)} L${g.X(o.x[0])} ${g.Y(y)}" fill="none" stroke="#8E96A8" stroke-width="3" stroke-dasharray="10 8"/>
      <circle cx="${g.X(x)}" cy="${g.Y(y)}" r="14" fill="#FFD84D" stroke="${INK}" stroke-width="5"/>`;
    el.innerHTML = `<svg viewBox="0 0 ${g.W} ${g.H}" xmlns="http://www.w3.org/2000/svg">${g.s}${mk}</svg>`;
  };
  // electrons drifting round a rectangular loop: {w,h,n,speed,m}
  dyn.current = (el, tl, o) => {
    const W = o.w || 760, H = o.h || 520, m = o.m || 70, per = 2 * (W - 2 * m) + 2 * (H - 2 * m), n = o.n || 14;
    const at = s => { s = ((s % per) + per) % per; const a = W - 2 * m, b = H - 2 * m;
      return s < a ? [m + s, m] : s < a + b ? [W - m, m + s - a] : s < 2 * a + b ? [W - m - (s - a - b), H - m] : [m, H - m - (s - 2 * a - b)]; };
    el.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg">${Array.from({ length: n }, (_, i) => { const [x, y] = at(i * per / n + tl * (o.speed || 80)); return `<circle cx="${x}" cy="${y}" r="10" fill="#FFD84D" stroke="${INK}" stroke-width="3"/>`; }).join('')}</svg>`;
  };
  window.PHY = { dyn, graphParts };
})();
