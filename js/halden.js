/* Halden — shared behaviour: headline split, reveals, counters, nav, decks, clocks */
{
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* seamless marquees: duplicate each track once */
document.querySelectorAll('.track').forEach(t => {
  [...t.children].forEach(c => { const d = c.cloneNode(true); d.setAttribute('aria-hidden', 'true'); d.querySelectorAll('a,button').forEach(x => x.tabIndex = -1); t.append(d); });
});

/* word-by-word headline entrance */
document.querySelectorAll('[data-split]').forEach(h => {
  let i = 0;
  const wrap = n => {
    if (n.nodeType === 3) {
      const frag = document.createDocumentFragment();
      n.textContent.split(/(\s+)/).forEach(t => {
        if (!t) return;
        if (/^\s+$/.test(t)) { frag.append(t); return; }
        const w = document.createElement('span'); w.className = 'w';
        const s = document.createElement('span'); s.textContent = t; s.style.setProperty('--i', i++);
        w.append(s); frag.append(w);
      });
      n.replaceWith(frag);
    } else if (!n.classList?.contains('nosplit')) [...n.childNodes].forEach(wrap);
  };
  [...h.childNodes].forEach(wrap);
});

/* counters */
const count = el => {
  if (reduce || el.dataset.done) return;
  el.dataset.done = 1;
  const to = +el.dataset.to, suf = el.querySelector('i')?.outerHTML || '', pre = el.dataset.pre || '';
  const t0 = performance.now(), D = 1600;
  const step = t => {
    const k = Math.min(1, (t - t0) / D), e = 1 - Math.pow(1 - k, 3);
    el.innerHTML = pre + Math.round(to * e).toLocaleString('es-ES') + suf;
    if (k < 1) requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
};

/* reveal on scroll */
const io = new IntersectionObserver(es => es.forEach(e => {
  if (!e.isIntersecting) return;
  e.target.classList.add('in');
  e.target.querySelectorAll('.num').forEach(count);
  if (e.target.classList.contains('num')) count(e.target);
  io.unobserve(e.target);
}), { threshold: .2 });
document.querySelectorAll('.rv, .sign, [data-io], .num').forEach(el => io.observe(el));

/* nav: active page + recede after the opening on pages that ask for it */
const nav = document.getElementById('nav');
const here = location.pathname.split('/').pop() || 'index.html';
nav?.querySelectorAll('.links a').forEach(a => { if (a.getAttribute('href') === here) a.setAttribute('aria-current', 'page'); });
if (document.body.hasAttribute('data-recede') && nav) {
  const first = document.querySelector('main > section');
  const upd = () => nav.classList.toggle('deep', scrollY > (first?.offsetHeight || 600) * .8);
  addEventListener('scroll', upd, { passive: true }); upd();
}

/* mobile menu */
const mt = document.getElementById('mtoggle');
mt?.addEventListener('click', () => {
  const o = nav.classList.toggle('open');
  mt.setAttribute('aria-expanded', o); mt.setAttribute('aria-label', o ? 'Cerrar menú' : 'Abrir menú');
  mt.querySelector('path').setAttribute('d', o ? 'M4 4l10 10M14 4L4 14' : 'M3 6h12M3 12h12');
});
nav?.querySelectorAll('.links a').forEach(a => a.addEventListener('click', () => { if (nav.classList.contains('open')) mt.click(); }));
addEventListener('keydown', e => { if (e.key === 'Escape' && nav?.classList.contains('open')) mt.click(); });

/* dropdowns (Nosotros / Carreras): hover on desktop, click/tap everywhere */
const dds = [...(nav?.querySelectorAll('.dd') || [])];
const setDD = (dd, o) => { dd.classList.toggle('is-open', o); dd.querySelector('.dd-t').setAttribute('aria-expanded', o); };
dds.forEach(dd => {
  dd.querySelector('.dd-t').addEventListener('click', e => { e.stopPropagation(); const o = !dd.classList.contains('is-open'); dds.forEach(x => setDD(x, false)); setDD(dd, o); });
  dd.addEventListener('mouseleave', () => { if (!nav.classList.contains('open')) setDD(dd, false); });
});
document.addEventListener('click', e => { if (!nav?.contains(e.target)) dds.forEach(x => setDD(x, false)); });
addEventListener('keydown', e => { if (e.key === 'Escape') dds.forEach(x => setDD(x, false)); });

/* fanned card decks */
document.querySelectorAll('[data-deck]').forEach(root => {
  const cards = [...root.querySelectorAll('.dcard')];
  const out = root.querySelector('.dcount');
  let cur = 0;
  const lay = () => cards.forEach((c, k) => {
    const o = (k - cur + cards.length) % cards.length;
    c.style.zIndex = cards.length - o;
    c.style.transform = o === 0 ? 'none' : `translateX(${o * (innerWidth < 600 ? 14 : 34)}px) translateY(${o * 6}px) rotate(${o * 4}deg) scale(${1 - o * .04})`;
    c.style.opacity = o > 3 ? 0 : 1 - o * .18;
    c.setAttribute('aria-hidden', o !== 0);
    c.classList.toggle('on', o === 0);
  }) || (out && (out.textContent = `${cur + 1} / ${cards.length}`));
  const go = d => { cur = (cur + d + cards.length) % cards.length; lay(); };
  root.querySelector('[data-prev]')?.addEventListener('click', () => go(-1));
  root.querySelector('[data-next]')?.addEventListener('click', () => go(1));
  root.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') go(-1); if (e.key === 'ArrowRight') go(1); });
  cards.forEach(c => c.addEventListener('click', () => { if (!c.classList.contains('on')) go(1); }));
  let sx = null;
  root.addEventListener('pointerdown', e => sx = e.clientX);
  root.addEventListener('pointerup', e => { if (sx !== null && Math.abs(e.clientX - sx) > 40) go(e.clientX < sx ? 1 : -1); sx = null; });
  lay();
});

/* footer clocks: hand-only, real local time */
const ck = document.getElementById('clocks');
if (ck) {
  const cities = ck.dataset.cities ? JSON.parse(ck.dataset.cities) : [['Lisboa', 'Europe/Lisbon'], ['Nueva York', 'America/New_York'], ['Singapur', 'Asia/Singapore']];
  ck.innerHTML = cities.map(([n], k) => `<div class="clock"><svg viewBox="0 0 48 48" aria-hidden="true">
    <line class="h" x1="24" y1="24" x2="24" y2="11" stroke-width="3"/><line class="m" x1="24" y1="24" x2="24" y2="5" stroke-width="2"/><line class="s" x1="24" y1="28" x2="24" y2="3" stroke-width="1"/></svg>
    <div class="city">${n}</div><div class="t"></div></div>`).join('');
  const acc = cities.map(() => ({ h: null, m: null, s: null }));
  const tick = () => cities.forEach(([, tz], k) => {
    const parts = new Intl.DateTimeFormat('en-GB', { timeZone: tz, hour: '2-digit', minute: '2-digit', second: '2-digit', hour12: false }).formatToParts(new Date());
    const g = t => +parts.find(p => p.type === t).value;
    const h = g('hour') % 24, m = g('minute'), s = g('second');
    const target = { h: (h % 12) * 30 + m * .5, m: m * 6 + s * .1, s: s * 6 };
    const el = ck.children[k];
    for (const key of ['h', 'm', 's']) {
      let prev = acc[k][key], t = target[key];
      if (prev !== null) { t += Math.floor(prev / 360) * 360; if (t < prev - 1) t += 360; }
      acc[k][key] = t;
      el.querySelector('.' + key).style.transform = `rotate(${t}deg)`;
    }
    el.querySelector('.t').textContent = String(h).padStart(2, '0') + ':' + String(m).padStart(2, '0') + ' hora local';
  });
  tick(); setInterval(tick, 1000);
}
const yr = document.getElementById('yr'); if (yr) yr.textContent = new Date().getFullYear();

/* ===== Barra de donación + WhatsApp flotante ===== */
{
  const WA_NUMBER = '5491176060023';
  const WA_TEXT = 'Hola, quiero información sobre las carreras de MiSion';
  const heart = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 13.6S2.2 10.2 2.2 6.1A2.9 2.9 0 0 1 8 4.6a2.9 2.9 0 0 1 5.8 1.5C13.8 10.2 8 13.6 8 13.6z" fill="currentColor"/></svg>';
  const KEY = 'mision-give-bar-closed';
  let closed = false; try { closed = localStorage.getItem(KEY) === '1'; } catch (e) {}
  if (!closed) {
    const bar = document.createElement('div');
    bar.className = 'give-bar'; bar.setAttribute('role', 'region'); bar.setAttribute('aria-label', 'Donaciones');
    bar.innerHTML = '<span class="msg-l">Tu ofrenda forma líderes para las naciones</span><span class="msg-s">Forma líderes para las naciones</span>' +
      '<a href="donaciones.html">' + heart + 'Donar →</a>' +
      '<button class="x" type="button" aria-label="Cerrar aviso de donación"><svg viewBox="0 0 16 16" width="12" height="12" aria-hidden="true"><path d="M3 3l10 10M13 3L3 13" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></button>';
    document.body.prepend(bar);
    document.body.classList.add('has-bar');
    bar.querySelector('.x').addEventListener('click', () => {
      document.body.classList.remove('has-bar');
      try { localStorage.setItem(KEY, '1'); } catch (e) {}
      setTimeout(() => bar.remove(), 400);
    });
  }
  const wa = document.createElement('a');
  wa.className = 'wa';
  wa.href = 'https://wa.me/' + WA_NUMBER + '?text=' + encodeURIComponent(WA_TEXT);
  wa.target = '_blank'; wa.rel = 'noopener';
  wa.setAttribute('aria-label', 'Escríbenos por WhatsApp');
  wa.innerHTML = '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.9 2 7L3 29l6.4-2c2 1.1 4.3 1.7 6.6 1.7 7.2 0 13-5.7 13-12.8S23.2 3 16 3zm0 23.4c-2.1 0-4.1-.6-5.8-1.6l-.4-.2-3.8 1.2 1.2-3.7-.3-.4c-1.2-1.7-1.8-3.8-1.8-5.9C5.1 9.9 10 5.1 16 5.1s10.9 4.8 10.9 10.7S22 26.4 16 26.4zm6-8c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2-.2.3-.8 1-1 1.2-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.4.3-.6.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.7s1.2 3.2 1.4 3.4c.2.2 2.4 3.6 5.8 5 .8.3 1.4.5 1.9.7.8.3 1.5.2 2.1.1.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4z"/></svg><span class="lbl">¿Dudas? Escríbenos</span>';
  document.body.append(wa);
  setTimeout(() => wa.classList.add('on'), 1500);
}
}

/* newsletter: validates, then opens a pre-filled subscription email (no backend in this build) */
document.querySelectorAll('.nl-form').forEach(f => {
  const note = f.querySelector('.nl-note'), input = f.querySelector('input');
  f.addEventListener('submit', e => {
    e.preventDefault();
    const v = input.value.trim();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) { note.textContent = 'Escribe un correo válido, por ejemplo nombre@correo.com.'; note.className = 'nl-note err'; input.focus(); return; }
    const body = encodeURIComponent(`Hola, quiero suscribirme al newsletter de MiSion con este correo: ${v}`);
    try { location.href = `mailto:info@misioninstituto.com?subject=${encodeURIComponent('Suscripción al newsletter')}&body=${body}`; } catch (_) {}
    note.textContent = '¡Gracias! Envía el correo que se abrió para confirmar tu suscripción.'; note.className = 'nl-note ok';
    f.closest('.nl').classList.add('done');
  });
});

/* hero: after load, scrolling frames it with a light border and rounded corners */
(() => {
  const hero = document.getElementById('hero');
  if (!hero || !hero.querySelector('.hero-frame')) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let ready = false, raf = 0;
  const upd = () => { raf = 0; if (!ready) return;
    const p = Math.min(1, Math.max(0, scrollY / (hero.offsetHeight * .35)));
    const e = reduce ? (p > 0 ? 1 : 0) : 1 - Math.pow(1 - p, 3);
    hero.style.setProperty('--f', e.toFixed(3)); hero.classList.toggle('framed', e > .02); };
  addEventListener('scroll', () => { if (!raf) raf = requestAnimationFrame(upd); }, { passive: true });
  const go = () => { ready = true; upd(); };
  document.readyState === 'complete' ? go() : addEventListener('load', go, { once: true });
})();

/* footer curtain reveal: the fixed footer is uncovered as the page scrolls past it */
{
  const wrap = document.querySelector('.cf-wrap'), cf = wrap && wrap.querySelector('.cf');
  if (cf) {
    const fit = () => { const tall = cf.offsetHeight > innerHeight; wrap.classList.toggle('flat', tall); wrap.style.height = tall ? '' : cf.offsetHeight + 'px'; };
    addEventListener('resize', fit);
    fit(); new ResizeObserver(fit).observe(cf);
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
      let raf = 0;
      const upd = () => { raf = 0; const r = wrap.getBoundingClientRect(); const p = Math.max(0, Math.min(1, (innerHeight - r.top) / r.height)); cf.style.setProperty('--p', p.toFixed(3)); };
      addEventListener('scroll', () => { if (!raf) raf = requestAnimationFrame(upd); }, { passive: true }); addEventListener('resize', upd); upd();
    }
  }
}
