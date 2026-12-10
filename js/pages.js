/* MiSion — inner page behaviour (runs after halden.js) */
{
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const fine = matchMedia('(pointer: fine)').matches;
const cl = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));

/* reveal helper for elements halden.js doesn't watch */
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .18 });
document.querySelectorAll('.pg-wipe,.pg-stagger,.pg-cta').forEach(el => io.observe(el));
document.querySelectorAll('.pg-stagger').forEach(g => [...g.children].forEach((c, k) => c.style.setProperty('--k', k)));

/* hero: parallax, blur and fade while scrolling away */
const hero = document.querySelector('.pg-hero');
if (hero && !reduce) {
  const media = hero.querySelector('.pg-media'), copy = hero.querySelector('.pg-hero-c');
  let on = true;
  const f = () => {
    const p = cl(scrollY / hero.offsetHeight);
    media.style.transform = `translate3d(0,${(p * 140).toFixed(1)}px,0) scale(${(1 + p * .12).toFixed(3)})`;
    media.style.filter = `blur(${(p * 8).toFixed(1)}px) brightness(${(1 - p * .5).toFixed(2)})`;
    copy.style.transform = `translateY(${(-p * 80).toFixed(1)}px)`;
    copy.style.opacity = (1 - p * 1.5).toFixed(2);
    if (on) requestAnimationFrame(f);
  };
  new IntersectionObserver(([e]) => { const w = on; on = e.isIntersecting; if (on && !w) requestAnimationFrame(f); }).observe(hero);
  requestAnimationFrame(f);
}

/* play background videos only while visible */
const vio = new IntersectionObserver(es => es.forEach(e => {
  const v = e.target;
  if (e.isIntersecting && !reduce && !document.hidden) { v.muted = true; v.play().catch(() => {}); } else v.pause();
}), { threshold: .05 });
document.querySelectorAll('video[data-bg]').forEach(v => { v.muted = true; v.playsInline = true; vio.observe(v); });

/* scroll-scrubbed quote: words light up one by one */
document.querySelectorAll('.pg-quote').forEach(sec => {
  const bq = sec.querySelector('blockquote'), bg = sec.querySelector('.qbg');
  const wrapWords = n => {
    if (n.nodeType === 3) {
      const fr = document.createDocumentFragment();
      n.textContent.split(/(\s+)/).forEach(t => { if (!t) return; if (/^\s+$/.test(t)) { fr.append(t); return; } const s = document.createElement('span'); s.className = 'sw'; s.textContent = t; fr.append(s); });
      n.replaceWith(fr);
    } else [...n.childNodes].forEach(wrapWords);
  };
  [...bq.childNodes].forEach(wrapWords);
  const words = [...bq.querySelectorAll('.sw')];
  let on = false;
  const f = () => {
    const r = sec.getBoundingClientRect(), p = cl(-r.top / Math.max(1, r.height - innerHeight));
    const lit = reduce ? words.length : Math.round(cl((p - .05) / .7) * words.length);
    words.forEach((w, k) => w.classList.toggle('on', k < lit));
    if (bg) bg.style.transform = `translate3d(0,${((p - .5) * -80).toFixed(1)}px,0)`;
    if (on) requestAnimationFrame(f);
  };
  new IntersectionObserver(([e]) => { const w = on; on = e.isIntersecting; if (on && !w) requestAnimationFrame(f); }).observe(sec);
  f();
});

/* module tabs */
document.querySelectorAll('[data-tabs]').forEach(root => {
  const tabs = [...root.querySelectorAll('[role=tab]')], panels = [...root.querySelectorAll('[role=tabpanel]')];
  const sel = i => {
    tabs.forEach((t, k) => { t.setAttribute('aria-selected', k === i); t.tabIndex = k === i ? 0 : -1; });
    panels.forEach((p, k) => {
      p.hidden = k !== i;
      if (k === i) [...p.children].forEach((c, j) => { c.style.setProperty('--k', j); c.style.animation = 'none'; c.offsetWidth; c.style.animation = ''; });
    });
  };
  tabs.forEach((t, k) => {
    t.addEventListener('click', () => sel(k));
    t.addEventListener('keydown', e => {
      const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
      if (d) { const n = (k + d + tabs.length) % tabs.length; sel(n); tabs[n].focus(); }
    });
  });
  sel(0);
});

/* FAQ: animate height of <details> */
document.querySelectorAll('.pg-faq details').forEach(d => {
  const sum = d.querySelector('summary'), a = d.querySelector('.a');
  sum.addEventListener('click', e => {
    if (reduce) return;
    e.preventDefault();
    if (d.open) {
      a.style.height = a.scrollHeight + 'px'; a.offsetHeight; a.style.height = '0px';
      a.addEventListener('transitionend', () => { d.open = false; a.style.height = ''; }, { once: true });
    } else {
      d.open = true; const h = a.scrollHeight; a.style.height = '0px'; a.offsetHeight; a.style.height = h + 'px';
      a.addEventListener('transitionend', () => { a.style.height = ''; }, { once: true });
    }
  });
});

/* beliefs: highlight the article in view */
const creed = [...document.querySelectorAll('.cr')];
if (creed.length) {
  const cio = new IntersectionObserver(es => es.forEach(e => e.target.classList.toggle('cur', e.isIntersecting)), { rootMargin: '-45% 0px -45% 0px' });
  creed.forEach(c => cio.observe(c));
}

/* event posters: gentle parallax */
const evs = [...document.querySelectorAll('.ev-m img')];
if (evs.length && !reduce) {
  const f = () => { evs.forEach(img => { const r = img.parentElement.getBoundingClientRect(); const k = (r.top + r.height / 2 - innerHeight / 2) / innerHeight; img.style.transform = `translate3d(0,${(k * -50).toFixed(1)}px,0)`; }); };
  addEventListener('scroll', () => requestAnimationFrame(f), { passive: true }); f();
}

/* team cards: subtle 3D tilt */
if (fine && !reduce) document.querySelectorAll('.tm').forEach(c => {
  const i = c.querySelector('.in3d');
  c.addEventListener('pointermove', e => { const r = c.getBoundingClientRect(); const x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5; i.style.transform = `rotateY(${x * 10}deg) rotateX(${-y * 10}deg) translateZ(0)`; });
  c.addEventListener('pointerleave', () => { i.style.transform = ''; });
});

/* copy-to-clipboard */
document.querySelectorAll('[data-copy]').forEach(b => b.addEventListener('click', async () => {
  try { await navigator.clipboard.writeText(b.dataset.copy); const t = b.textContent; b.textContent = 'Copiado'; setTimeout(() => b.textContent = t, 1600); } catch (e) {}
}));

/* contact form: opens the visitor's email app with the message ready */
const cf = document.getElementById('cform');
cf?.addEventListener('submit', e => {
  e.preventDefault();
  const v = n => (cf.elements[n]?.value || '').trim();
  const body = `Nombre: ${v('nombre')} ${v('apellido')}\nEmail: ${v('email')}\nNacionalidad: ${v('pais')}\nConsulta sobre: ${v('tema')}\n\n${v('mensaje')}${cf.elements.novedades?.checked ? '\n\nQuiero recibir novedades de MiSion.' : ''}`;
  try { location.href = `mailto:info@misioninstituto.com?subject=${encodeURIComponent('Consulta web: ' + (v('tema') || 'Información'))}&body=${encodeURIComponent(body)}`; } catch (_) {}
  const box = document.getElementById('ct-sent');
  if (box) {
    box.hidden = false;
    const wa = document.getElementById('ct-wa'); if (wa) wa.href = 'https://wa.me/5491176060023?text=' + encodeURIComponent(body);
    const cp = document.getElementById('ct-copy');
    if (cp) cp.onclick = () => navigator.clipboard?.writeText(body).then(() => { cp.textContent = 'Copiado ✓'; }, () => { cp.textContent = 'No se pudo copiar'; });
  }
});

/* nav turns dark over light sections */
const navCheck = () => { const y = 60; document.body.classList.toggle('nav-light', [...document.querySelectorAll('section.light')].some(l => { const r = l.getBoundingClientRect(); return r.top <= y && r.bottom >= y; })); };
addEventListener('scroll', navCheck, { passive: true }); addEventListener('resize', navCheck); navCheck();

/* fluted glass: each flute shows a slice of the image, slightly shifted (prism) */
document.querySelectorAll('[data-flutes]').forEach(el => {
  const n = +el.dataset.flutes || 24, img = new Image();
  for (let i = 0; i < n; i++) el.appendChild(document.createElement('span'));
  const spans = [...el.children];
  let k = .86, ox = 0;
  const lay = () => {
    if (!img.naturalWidth) return;
    const W = el.clientWidth, H = el.clientHeight, w = W / n;
    const sc = Math.max(W / img.naturalWidth, H / img.naturalHeight) * 1.14;
    const iw = img.naturalWidth * sc, ih = img.naturalHeight * sc, x0 = (iw - W) / 2, y0 = (ih - H) / 2;
    spans.forEach((s, i) => {
      s.style.backgroundImage = `url(${img.src})`;
      s.style.backgroundSize = `${iw}px ${ih}px`;
      s.style.backgroundPosition = `${-(x0 + i * w * k + ox)}px ${-y0}px`;
    });
  };
  img.onload = lay; img.src = el.dataset.src;
  addEventListener('resize', lay);
  if (!matchMedia('(prefers-reduced-motion: reduce)').matches && matchMedia('(hover:hover)').matches) {
    el.parentElement.addEventListener('pointermove', e => { const r = el.getBoundingClientRect(); const p = (e.clientX - r.left) / r.width - .5; k = .86 + p * .08; ox = p * 24; lay(); });
    el.parentElement.addEventListener('pointerleave', () => { k = .86; ox = 0; lay(); });
  }
});

/* countdown */
document.querySelectorAll('[data-countdown]').forEach(el => {
  const end = new Date(el.dataset.countdown).getTime(), pad = n => String(n).padStart(2, '0');
  const set = (u, v) => { const b = el.querySelector(`[data-u="${u}"]`); if (b && b.textContent !== v) { b.textContent = v; b.classList.remove('tick'); void b.offsetWidth; b.classList.add('tick'); } };
  const tick = () => {
    let t = Math.max(0, Math.floor((end - Date.now()) / 1000));
    if (!t) { el.querySelectorAll('.u').forEach(u => u.hidden = true); el.querySelector('.done').hidden = false; clearInterval(iv); return; }
    set('d', String(Math.floor(t / 86400))); t %= 86400; set('h', pad(Math.floor(t / 3600))); t %= 3600; set('m', pad(Math.floor(t / 60))); set('s', pad(t % 60));
  };
  const iv = setInterval(tick, 1000); tick();
});

/* how-to list: swap photo on hover/focus/scroll */
document.querySelectorAll('.ht').forEach(ht => {
  const rows = [...ht.querySelectorAll('.ht-row')], pics = [...ht.querySelectorAll('.ht-media img')];
  const set = i => { rows.forEach(r => r.classList.toggle('on', r.dataset.i == i)); pics.forEach(p => p.classList.toggle('on', p.dataset.i == i)); };
  rows.forEach(r => { r.addEventListener('mouseenter', () => set(r.dataset.i)); r.addEventListener('focus', () => set(r.dataset.i)); r.addEventListener('click', () => set(r.dataset.i)); });
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) set(e.target.dataset.i); }), { rootMargin: '-45% 0px -45% 0px' });
  rows.forEach(r => io.observe(r));
});

/* spotlight cards: pointer-follow glow */
document.querySelectorAll('.sc-card').forEach(c => c.addEventListener('pointermove', e => {
  const r = c.getBoundingClientRect(); c.style.setProperty('--mx', `${e.clientX - r.left}px`); c.style.setProperty('--my', `${e.clientY - r.top}px`);
}));
}
