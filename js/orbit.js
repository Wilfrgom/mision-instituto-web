/* Globo en órbita: versión sin React del globo de "Quote Orbit".
   Un globo de alambre gira despacio; cada punto es un país de donde vienen alumnos.
   El globo lleva cada país al frente por turnos y muestra su nombre. */
(() => {
  const root = document.getElementById('orbit');
  if (!root) return;

  const voices = [
    { name: 'Argentina', color: '#c0702f', ring: 45, angle: 4 },
    { name: 'México', color: '#2f6f5e', ring: 60, angle: 72 },
    { name: 'España', color: '#b8432c', ring: 45, angle: -128 },
    { name: 'Chile', color: '#34479a', ring: 60, angle: -58 },
    { name: 'Estados Unidos', color: '#1d1d1d', ring: 45, angle: 140 },
  ];

  // Espacio de diseño del componente original
  const G_CX = 640, G_CY = 706.7, AV_R = 409.3, GL_R = 417, TILT = 0.4, PERSP = 3249;
  const TOP = 250; // y del escenario que coincide con el borde superior
  const D2R = Math.PI / 180;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  const clamp01 = v => (v < 0 ? 0 : v > 1 ? 1 : v);
  const smooth = (a, b, x) => { const t = clamp01((x - a) / (b - a)); return t * t * (3 - 2 * t); };
  const project = (lat, lon, rot, R = AV_R) => {
    const l = (lon + rot) * D2R, p = lat * D2R;
    const px = Math.cos(p) * Math.sin(l) * R, py = Math.sin(p) * R, pz = Math.cos(p) * Math.cos(l) * R;
    const y2 = py * Math.cos(TILT) - pz * Math.sin(TILT);
    const z2 = py * Math.sin(TILT) + pz * Math.cos(TILT);
    const s = PERSP / (PERSP - z2);
    return { x: G_CX + px * s, y: G_CY - y2 * s, zn: z2 / R };
  };
  const depthOpacity = zn => Math.pow(clamp01(zn / 0.26), 1.15);
  const depthBlur = zn => clamp01((0.3 - zn) / 0.3) * 1.6;
  const depthSize = zn => Math.max(12, 22 + 17 * zn);
  const tone = hex => {
    const c = [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16) / 255)
      .map(x => (x <= 0.04045 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4)));
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2] > 0.3 ? 'dark' : 'light';
  };
  // Isotipo de MiSion: círculo de color con la montaña en blanco
  const glyph = (color, t) => {
    const fg = '#fff';
    return `<svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="50" fill="${color}"/><path d="M6 67 L36.5 33.5 Q37.5 32.5 38.6 33.4 L54.5 47.5 L62 39.2 Q63 38.2 64 39.2 L94 67 Q50 59.5 6 67 Z" fill="${fg}"/></svg>`;
  };

  const canvas = document.createElement('canvas');
  canvas.className = 'orbit-globe';
  canvas.setAttribute('aria-hidden', 'true');
  root.appendChild(canvas);
  const tag = document.createElement('div');
  tag.className = 'orbit-tag';
  tag.setAttribute('aria-live', 'polite');
  root.appendChild(tag);

  const dots = voices.map((v, i) => {
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'orbit-av';
    b.setAttribute('aria-label', `Alumnos desde ${v.name}`);
    b.innerHTML = glyph(v.color, tone(v.color));
    b.addEventListener('click', () => select(i));
    b.addEventListener('pointerenter', () => (hoverT[i] = 1));
    b.addEventListener('pointerleave', () => (hoverT[i] = 0));
    b.addEventListener('focus', () => (hoverT[i] = 1));
    b.addEventListener('blur', () => (hoverT[i] = 0));
    root.appendChild(b);
    return b;
  });

  const hover = voices.map(() => 0), hoverT = voices.map(() => 0);
  let rot = -voices[0].angle, vel = 0, target = rot, active = 0, lastSwitch = 0;
  let dragging = false, dragX = 0, dragRot = 0, lastX = 0, lastT = 0, over = false, visible = false;
  let k = 1, ox = 0, oy = 0, W = 0, H = 0, globeKey = '';

  const layout = () => {
    W = root.clientWidth;
    k = Math.min(1.4, Math.max(0.62, W / 890));
    H = Math.round((G_CY + 30 - TOP) * k);
    root.style.height = H + 'px';
    ox = W / 2 - G_CX * k;
    oy = -TOP * k;
    globeKey = '';
  };

  // Lleva el país i al frente por el camino más corto
  function select(i) {
    if (i === active && dragging) return;
    active = i;
    lastSwitch = performance.now();
    let goal = -voices[i].angle;
    goal += Math.round((target - goal) / 360) * 360;
    target = goal;
    tag.textContent = `Alumnos desde ${voices[i].name}`;
    dots.forEach((d, j) => d.setAttribute('aria-pressed', j === i));
  }

  const drawGlobe = () => {
    const dpr = Math.min(2, devicePixelRatio || 1);
    const cw = Math.round(W * dpr), ch = Math.round(H * dpr);
    const key = `${cw}x${ch}:${rot.toFixed(2)}`;
    if (key === globeKey) return;
    globeKey = key;
    if (canvas.width !== cw || canvas.height !== ch) { canvas.width = cw; canvas.height = ch; }
    const ctx = canvas.getContext('2d');
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, cw, ch);
    ctx.setTransform(dpr * k, 0, 0, dpr * k, dpr * ox, dpr * oy);
    ctx.strokeStyle = '#1a1a1a';
    ctx.lineCap = 'round';
    const boost = 2.6; // el original es casi invisible; aquí el globo es protagonista
    [0.012, 0.016, 0.032, 0.045, 0.045, 0.04].forEach((a, r) => {
      ctx.globalAlpha = a * boost;
      ctx.lineWidth = 1.1;
      ctx.beginPath();
      for (let lon = 0; lon <= 360; lon += 3) {
        const p = project(r * 15, lon, 0, GL_R);
        lon ? ctx.lineTo(p.x, p.y) : ctx.moveTo(p.x, p.y);
      }
      ctx.stroke();
    });
    ctx.lineWidth = 1;
    for (let m = 0; m < 16; m++) {
      let prev = project(0, m * 22.5, rot, GL_R);
      for (let lat = 3; lat <= 90; lat += 3) {
        const p = project(lat, m * 22.5, rot, GL_R);
        ctx.globalAlpha = 0.032 * boost * (0.1 + 0.9 * smooth(10, 82, lat - 1.5));
        ctx.beginPath(); ctx.moveTo(prev.x, prev.y); ctx.lineTo(p.x, p.y); ctx.stroke();
        prev = p;
      }
    }
    const rr = (GL_R * PERSP) / Math.sqrt(PERSP * PERSP - GL_R * GL_R);
    ctx.globalAlpha = 0.075 * boost;
    ctx.lineWidth = 1.2;
    ctx.beginPath(); ctx.arc(G_CX, G_CY, rr + 3.5, 0, Math.PI * 2); ctx.stroke();
    ctx.globalAlpha = 1;
  };

  let last = -1;
  const tick = now => {
    requestAnimationFrame(tick);
    if (!visible || document.hidden) { last = -1; return; }
    if (last < 0) last = now;
    const dt = Math.min(0.05, (now - last) / 1000);
    last = now;

    if (!dragging) {
      if (!reduce) target += 3 * dt;
      const w = 7.5, z = 0.92;
      vel += (-2 * z * w * vel - w * w * (rot - target)) * dt;
      rot += vel * dt;
      if (reduce) { rot = target; vel = 0; }
    }
    drawGlobe();

    if (!reduce && !over && !dragging && now - lastSwitch > 4200) select((active + 1) % voices.length);

    let tagPos = null;
    voices.forEach((v, i) => {
      const p = project(v.ring, v.angle, rot);
      const isOn = i === active ? 1 : 0;
      hover[i] += (Math.max(hoverT[i], isOn) - hover[i]) * (reduce ? 1 : 1 - Math.exp(-dt * 10));
      const hv = hover[i];
      const d = depthSize(p.zn) * (1 + 0.45 * hv) * k;
      const op = Math.max(depthOpacity(p.zn), hv * clamp01(p.zn * 4 + 0.6));
      const blur = depthBlur(p.zn) * (1 - hv) * k;
      const sx = ox + p.x * k, sy = oy + p.y * k, size = 36 * k;
      const el = dots[i];
      el.style.width = el.style.height = size + 'px';
      el.style.transform = `translate3d(${(sx - size / 2).toFixed(1)}px,${(sy - size / 2).toFixed(1)}px,0) scale(${(d / size).toFixed(3)})`;
      el.style.opacity = op.toFixed(3);
      el.style.filter = blur > 0.05 ? `blur(${blur.toFixed(2)}px)` : 'none';
      el.style.zIndex = String(10 + Math.round((p.zn + 1) * 50));
      el.style.visibility = op < 0.02 ? 'hidden' : 'visible';
      el.tabIndex = op < 0.2 ? -1 : 0;
      if (i === active) tagPos = { x: sx, y: sy - d / 2, op };
    });
    if (tagPos) {
      tag.style.transform = `translate3d(${tagPos.x.toFixed(1)}px,${(tagPos.y - 12).toFixed(1)}px,0) translate(-50%,-100%)`;
      tag.style.opacity = clamp01((tagPos.op - 0.4) * 2.5).toFixed(3);
    }
  };

  // Arrastrar el globo de lado
  root.addEventListener('pointerdown', e => {
    if (e.button !== 0 || e.target.closest('button')) return;
    dragging = true; dragX = lastX = e.clientX; dragRot = rot; lastT = performance.now(); vel = 0;
    root.setPointerCapture(e.pointerId);
  });
  root.addEventListener('pointermove', e => {
    if (!dragging) return;
    const per = 0.32 / k, t = performance.now();
    rot = dragRot + (e.clientX - dragX) * per;
    vel = (((e.clientX - lastX) * per) / Math.max(1, t - lastT)) * 1000;
    lastX = e.clientX; lastT = t;
  });
  const endDrag = () => { if (!dragging) return; dragging = false; target = rot; vel = Math.max(-900, Math.min(900, vel)); lastSwitch = performance.now(); };
  root.addEventListener('pointerup', endDrag);
  root.addEventListener('pointercancel', endDrag);
  root.addEventListener('pointerenter', e => (over = e.pointerType === 'mouse'));
  root.addEventListener('pointerleave', () => { over = false; endDrag(); });
  root.addEventListener('keydown', e => {
    if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
    e.preventDefault();
    const i = (active + (e.key === 'ArrowRight' ? 1 : voices.length - 1)) % voices.length;
    select(i); dots[i].focus();
  });

  new ResizeObserver(layout).observe(root);
  new IntersectionObserver(([e]) => (visible = e.isIntersecting)).observe(root);
  layout();
  select(0);
  requestAnimationFrame(tick);
})();
