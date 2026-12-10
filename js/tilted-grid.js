/* Curved row of course covers — vanilla port of "TiltedGridHero".
   One row streams right→left round the inside of a cylinder: flat in the
   centre, ends curling toward the viewer and fading out. Each tile is cut
   into vertical strips (facets); one rotateY animation per tile carries it
   along the arc. A tile takes the next course each time it wraps off-screen. */
(() => {
  const root = document.getElementById('tgh'), band = document.getElementById('tghBand');
  if (!root || !band) return;
  const caption = document.getElementById('tghCaption');
  if (caption && matchMedia('(hover: none)').matches) caption.textContent = caption.dataset.default = 'Toca una portada para abrir el curso';

  const COURSES = [
    ['Apocalipsis', 'Mariano Sennewald', 'p/apocalipsis-la-revelacion-de-los-ultimos-tiempos'],
    ['Carácter de Reino', 'Maximiliano Zeravika', 'p/curso-caracter-de-reino'],
    ['Cultura de Reino', 'Rafael Keller', 'p/cultura-de-reino'],
    ['Daniel', 'MiSion Instituto', 'l/pdp/daniel'],
    ['El Evangelio que predicaron los apóstoles', 'Mariano Sennewald', 'p/el-evangelio-que-predicaron-los-apostoles'],
    ['Experiencias con el Espíritu Santo', 'Mariano Sennewald', 'p/experiencias-con-el-espiritu-santo1'],
    ['La Iglesia de los últimos tiempos', 'MiSion Instituto', 'p/laiglesiadelosultimostiempos'],
    ['Liderazgo espiritual', 'Mariano Sennewald', 'p/liderazgo-espiritual1'],
    ['Mensaje Maranata', 'Maximiliano Zeravika', 'p/introduccion-a-los-ultimos-tiempos1'],
    ['Ministerio profético', 'Mariano Sennewald', 'p/ministerio-profetico-d'],
    ['Restaurando los cinco ministerios', 'Mariano Sennewald', 'p/restaurando-los-cinco-ministerios1'],
    ['Sanidad interior', 'Analía Sennewald', 'p/sanidad-interior1'],
    ['Membresía', 'Todos los cursos', 'p/membresia'],
  ].map(([title, by, path], i) => ({ title, by, href: 'https://misiononline.com/' + path, src: `media/cursos/c${i + 1}.jpg` }));
  COURSES.forEach(c => { new Image().src = c.src; });

  // Same defaults as the component, tile a bit larger for a section band.
  const SLICES = 16, CAMERA = 1.6;
  let MAX_WIDTH = 55; // phones: narrower tiles so ~3 fit
  const SPEED = 3.5, TILE = 34, ASPECT = 16 / 9, GAP = 6, AXIS = 50, CURVE = 58, FADE = 9;
  const bend = CURVE * Math.PI / 180;
  const arc = b => (CAMERA - 1 + Math.cos(b)) / (2 * CAMERA * Math.sin(b));
  const deg = r => r * 180 / Math.PI, round = n => +n.toFixed(4);

  function measure(width, height) {
    const h = Math.min(TILE / 100 * height, MAX_WIDTH / 100 * width / ASPECT);
    const radius = width * arc(bend);
    if (!(h > 0) || !(radius > 0)) return null;
    const unit = deg(h / radius);
    const pitch = (ASPECT + GAP / 100) * unit;
    const limit = deg(bend) + ASPECT * unit / 2;
    const columns = Math.min(60, Math.max(2, Math.ceil(2 * limit / pitch)));
    const sweep = round(columns * pitch / 2);
    return { columns, sweep, unit: round(unit), limit: round(Math.min(sweep, limit)) };
  }

  const u = n => `calc(${round(n)} * min(${TILE}cqh, ${round(MAX_WIDTH / ASPECT)}cqw))`;
  const r = 100 * arc(bend), radius = `${r.toFixed(3)}cqw`;
  const turn = d => `translateZ(${radius}) rotateY(${round(d)}deg) translateZ(-${radius})`;
  const share = ASPECT / SLICES;

  band.style.perspective = `${(r * CAMERA).toFixed(3)}cqw`;
  band.style.perspectiveOrigin = `50% ${AXIS}%`;
  const mask = `linear-gradient(90deg,transparent,#000 ${FADE}%,#000 ${100 - FADE}%,transparent)`;
  band.style.maskImage = band.style.webkitMaskImage = mask;

  const style = document.createElement('style');
  document.head.appendChild(style);
  let layout = null;

  function setCourse(tile, c) {
    if (tile.dataset.i === String(c.i)) return;
    tile.dataset.i = c.i;
    tile.href = c.href;
    tile.setAttribute('aria-label', `${c.title} — ${c.by}. Abrir el curso en MiSion Online`);
    tile.querySelectorAll('img').forEach(im => { im.src = c.src; });
  }
  const pick = n => ({ ...COURSES[((n % COURSES.length) + COURSES.length) % COURSES.length], i: ((n % COURSES.length) + COURSES.length) % COURSES.length });

  function build(L) {
    const { columns, sweep, unit, limit } = L;
    const hide = round((sweep - limit) / (2 * sweep || 1) * 100);
    style.textContent =
      `@keyframes tgh-orbit{from{transform:${turn(-sweep)}}to{transform:${turn(sweep)}}` +
      `0%,${hide}%,${100 - hide}%,100%{visibility:hidden}` +
      `${hide + .001}%,${100 - hide - .001}%{visibility:visible}}`;
    const duration = columns * SPEED;
    band.textContent = '';
    for (let t = 0; t < columns; t++) {
      const first = columns - 1 - t;
      const a = document.createElement('a');
      a.className = 'tgh-tile';
      a.target = '_blank'; a.rel = 'noopener';
      Object.assign(a.style, {
        left: `calc(50% - ${u(ASPECT / 2)})`, top: `calc(${AXIS}% - ${u(.5)})`,
        width: u(ASPECT), height: u(1),
        animation: `tgh-orbit ${duration}s linear ${-t * SPEED}s infinite`,
      });
      for (let k = 0; k < SLICES; k++) {
        const s = document.createElement('div');
        s.className = 'tgh-slice' + (k === 0 ? ' l' : '') + (k === SLICES - 1 ? ' r' : '');
        Object.assign(s.style, {
          left: u((ASPECT - share) / 2),
          width: k === SLICES - 1 ? u(share) : `calc(${u(share)} + 1px)`,
          height: u(1),
          transform: turn((ASPECT / 2 - (k + .5) * share) * unit),
        });
        const im = document.createElement('img');
        im.alt = ''; im.draggable = false;
        Object.assign(im.style, { left: u(-k * share), width: u(ASPECT), height: u(1) });
        s.appendChild(im); a.appendChild(s);
      }
      setCourse(a, pick(first));
      a.addEventListener('animationiteration', e => {
        const lap = Math.round(e.elapsedTime / duration);
        setCourse(a, pick(lap * columns + first));
      });
      const show = () => { if (caption) caption.innerHTML = `<b>${COURSES[a.dataset.i].title}</b> · ${COURSES[a.dataset.i].by}`; };
      a.addEventListener('mouseenter', show); a.addEventListener('focus', show);
      band.appendChild(a);
    }
  }

  new ResizeObserver(([entry]) => {
    const { width, height } = entry.contentRect;
    const mw = width < 768 ? 36 : 55;
    if (mw !== MAX_WIDTH) { MAX_WIDTH = mw; layout = null; }
    const next = measure(width, height);
    if (!next) return;
    if (layout && layout.columns === next.columns && layout.sweep === next.sweep && layout.unit === next.unit) return;
    layout = next; build(layout); root.classList.add('ready');
  }).observe(root);

  root.addEventListener('mouseleave', () => { if (caption) caption.innerHTML = caption.dataset.default; });

  // Only animate while on screen.
  new IntersectionObserver(([e]) => root.classList.toggle('off', !e.isIntersecting)).observe(root);
})();
