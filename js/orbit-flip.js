/* Orbit flip slider — vanilla port (no GSAP). Course covers orbit on a ring;
   four camera modes morph into each other; hover/focus flips a card to show
   the course details on its back. */
(() => {
  const root = document.getElementById('ofs'), track = document.getElementById('ofsTrack');
  if (!root || !track) return;

  const COURSES = [
    ['Apocalipsis', 'La revelación de Jesús y Su plan en los últimos tiempos.', 'Mariano Sennewald', 'p/apocalipsis-la-revelacion-de-los-ultimos-tiempos'],
    ['Carácter de Reino', 'Viviendo los principios del Sermón del monte.', 'Maximiliano Zeravika', 'p/curso-caracter-de-reino'],
    ['Cultura de Reino', 'Renovando nuestro entendimiento a la realidad del Cielo.', 'Rafael Keller', 'p/cultura-de-reino'],
    ['Daniel', 'Entendiendo los tiempos finales.', 'MiSion Instituto', 'l/pdp/daniel'],
    ['El Evangelio que predicaron los apóstoles', 'El mensaje transformador de la iglesia primitiva.', 'Mariano Sennewald', 'p/el-evangelio-que-predicaron-los-apostoles'],
    ['Experiencias con el Espíritu Santo', 'Caminando en una continua relación con Su Presencia.', 'Mariano Sennewald', 'p/experiencias-con-el-espiritu-santo1'],
    ['La Iglesia de los últimos tiempos', 'Las profecías de una Iglesia preparada.', 'MiSion Instituto', 'p/laiglesiadelosultimostiempos'],
    ['Liderazgo espiritual', 'Levantando líderes conforme al corazón de Dios.', 'Mariano Sennewald', 'p/liderazgo-espiritual1'],
    ['Mensaje Maranata', 'Preparándonos para el regreso del Señor.', 'Maximiliano Zeravika', 'p/introduccion-a-los-ultimos-tiempos1'],
    ['Ministerio profético', 'Restaurando la habilidad de escuchar a Dios.', 'Mariano Sennewald', 'p/ministerio-profetico-d'],
    ['Restaurando los cinco ministerios', 'Modelando la plenitud de Cristo en la Iglesia.', 'Mariano Sennewald', 'p/restaurando-los-cinco-ministerios1'],
    ['Sanidad interior', 'Restaurando nuestro espíritu, alma y cuerpo.', 'Analía Sennewald', 'p/sanidad-interior1'],
    ['Membresía', 'Accede a todos los cursos sin límite de tiempo.', 'MiSion Online', 'p/membresia'],
  ];

  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const MOBILE = 768, DUR = 900, ROT_SPEED = 4;
  const rad = d => d * Math.PI / 180;

  // Same transforms as the original component's demo, tuned for 16:9 covers.
  const T = {
    flat: { radiusX: 1.6, radiusY: 1.15, scale: 1 },
    tilt: { x: 70, y: 0, z: 0, radiusX: 1.9, radiusY: 1.05, scale: 1, moveY: -0.07 }, // moveY as share of height
    ring: { x: 31, y: 56, z: -25, radiusX: 1.5, radiusY: 1.2, scale: 1, moveY: 0 },
    gallery: { x: 0, y: 0, z: 0, radiusX: 1.3, radiusY: 1.5, scale: 1.2, moveY: 0 },
  };

  // Build cards
  const cards = COURSES.map(([title, desc, by, path], i) => {
    const a = document.createElement('a');
    a.className = 'ofs-card';
    a.href = 'https://misiononline.com/' + path;
    a.target = '_blank'; a.rel = 'noopener';
    a.setAttribute('aria-label', `${title} — ${by}. Abrir el curso en MiSion Online`);
    a.innerHTML = `<div class="ofs-inner"><div class="ofs-face ofs-front"><img src="media/cursos/c${i + 1}.jpg" alt="" loading="lazy" draggable="false"></div>` +
      `<div class="ofs-face ofs-back"><b>${title}</b><p>${desc}</p><small>${by}</small><span>Ver curso →</span></div></div>`;
    track.appendChild(a);
    return a;
  });

  const N = cards.length;
  let W = 0, H = 0, cw = 176, ch = 99, mobile = false;
  const measure = () => {
    const r = track.getBoundingClientRect(); W = r.width; H = r.height;
    mobile = innerWidth < MOBILE;
    cw = mobile ? 104 : Math.round(Math.min(196, Math.max(150, W / 7.2))); ch = Math.round(cw * 9 / 16);
  };

  const baseRadius = () => { const span = Math.max(cw, ch); return Math.max(N * span / (2 * Math.PI) * 0.62, span * 0.9); };

  const tf = mode => {
    const t = T[mode]; if (!mobile) return t;
    if (mode === 'flat') return { ...t, radiusX: t.radiusX * 0.5 };
    if (mode === 'tilt') return { ...t, radiusX: t.radiusX * 0.48, radiusY: t.radiusY * 0.8 };
    return { ...t, scale: t.scale * 0.6 };
  };

  function layout(mode, off) {
    const cx = W / 2, cy = H / 2, base = baseRadius(), t = tf(mode);
    if (mode === 'flat') {
      const rx = base * t.radiusX, ry = base * t.radiusY;
      return cards.map((_, i) => {
        const a = (i / N) * Math.PI * 2 - Math.PI / 2 + rad(off);
        return { x: cx + (rx * Math.cos(a)) * t.scale, y: cy + (ry * Math.sin(a)) * t.scale, w: cw * t.scale, h: ch * t.scale, z: i + 1 };
      });
    }
    const g = mode === 'gallery';
    const R = base * (g ? 1.55 : 1.12), cam = R * (g ? 1.55 : 1.75);
    const posK = g ? 0.28 : 0.45, sizeK = g ? 0.16 : 0.42, tilt = rad(t.x);
    const zr = rad(t.z), cos = Math.cos(zr), sin = Math.sin(zr);
    const moveY = (t.moveY || 0) * H;
    return cards.map((_, i) => {
      const th = rad(-90 + t.y + off + (i / N) * 360);
      const px = R * Math.sin(th), pz0 = -R * Math.cos(th);
      const py = -pz0 * Math.sin(tilt), pz = pz0 * Math.cos(tilt);
      const s = Math.max(cam / (cam + pz), 0.05);
      const ps = 1 + (s - 1) * posK, ss = 1 + (s - 1) * sizeK;
      // radius stretch → uniform scale → z spin
      let dx = px * ps * t.radiusX * t.scale, dy = py * ps * t.radiusY * t.scale;
      const rx = dx * cos - dy * sin, ry = dx * sin + dy * cos;
      return { x: cx + rx, y: cy + ry + moveY, w: cw * ss * t.scale, h: ch * ss * t.scale, z: Math.round(s * 1000) + 1 };
    });
  }

  const easeInOut = p => p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2; // power3.inOut
  const lerp = (a, b, k) => a + (b - a) * k;

  let mode = 'flat', from = null, tStart = 0, off = 0, hovered = 0, visible = false, last = performance.now();

  function commit(boxes) {
    for (let i = 0; i < N; i++) {
      const b = boxes[i], c = cards[i].style;
      c.width = b.w.toFixed(1) + 'px'; c.height = b.h.toFixed(1) + 'px';
      c.transform = `translate3d(${(b.x - b.w / 2).toFixed(1)}px,${(b.y - b.h / 2).toFixed(1)}px,0)`;
      c.zIndex = b.z;
    }
  }

  function frame(now) {
    const dt = Math.min(.05, (now - last) / 1000); last = now;
    const morphing = from !== null;
    if (!reduce && !hovered && !morphing) off += ROT_SPEED * dt;
    const target = layout(mode, off);
    if (morphing) {
      const src = layout(from, off);
      const out = target.map((b, i) => {
        const p = Math.min(1, Math.max(0, (now - tStart - i * 15) / DUR)), k = easeInOut(p);
        return { x: lerp(src[i].x, b.x, k), y: lerp(src[i].y, b.y, k), w: lerp(src[i].w, b.w, k), h: lerp(src[i].h, b.h, k), z: k < .5 ? src[i].z : b.z };
      });
      commit(out);
      if (now - tStart > DUR + N * 15) from = null;
    } else commit(target);
    if (visible || morphing) requestAnimationFrame(frame); else running = false;
  }
  let running = false;
  const start = () => { if (!running) { running = true; last = performance.now(); requestAnimationFrame(frame); } };

  // Mode buttons
  const btns = root.querySelectorAll('[data-mode]');
  btns.forEach(b => b.addEventListener('click', () => {
    const m = b.dataset.mode; if (m === mode) return;
    from = reduce ? null : mode; mode = m; tStart = performance.now();
    btns.forEach(x => x.setAttribute('aria-pressed', String(x === b)));
    start(); if (reduce) commit(layout(mode, off));
  }));

  // Hover / focus flip (desktop). On touch: first tap flips, second tap opens.
  const touch = matchMedia('(hover: none)').matches;
  cards.forEach(c => {
    const on = () => { if (!c.classList.contains('flip')) { hovered++; c.classList.add('flip'); } };
    const off_ = () => { if (c.classList.contains('flip')) { hovered = Math.max(0, hovered - 1); c.classList.remove('flip'); } };
    if (!touch) { c.addEventListener('mouseenter', on); c.addEventListener('mouseleave', off_); }
    c.addEventListener('focus', on); c.addEventListener('blur', off_);
    if (touch) c.addEventListener('click', e => {
      if (!c.classList.contains('flip')) { e.preventDefault(); cards.forEach(o => o !== c && o.blur()); cards.forEach(o => o !== c && o.classList.contains('flip') && (o.classList.remove('flip'), hovered = Math.max(0, hovered - 1))); on(); }
    });
  });
  if (touch) document.addEventListener('click', e => { if (!track.contains(e.target)) cards.forEach(c => { if (c.classList.contains('flip')) { c.classList.remove('flip'); hovered = Math.max(0, hovered - 1); } }); });

  measure(); commit(layout(mode, off));
  addEventListener('resize', () => { measure(); commit(layout(mode, off)); });
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; if (visible) start(); }, { rootMargin: '100px' }).observe(track);
})();
