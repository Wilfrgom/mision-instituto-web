#!/usr/bin/env python3
"""Generates MiSion's inner pages from the shared shell of index.html.
Run from the project root:  python3 _build/build_pages.py
Content is taken from misioninstituto.com (December 2026)."""
import re, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
INDEX = (ROOT / 'index.html').read_text(encoding='utf-8')

# ---------------------------------------------------------------- local routes
ROUTES = {
    'vision-y-proposito': 'vision-y-proposito.html', 'declaracion-de-fe': 'declaracion-de-fe.html',
    'nuestro-equipo': 'nuestro-equipo.html', 'mision-musica': 'mision-musica.html', 'donaciones': 'donaciones.html',
    'carrera-internado': 'carrera-internado.html', 'carrera-de-liderazgo': 'carrera-de-liderazgo.html',
    'carrera-de-adoracion': 'carrera-de-adoracion.html', 'carrera-de-medios-audiovisuales': 'carrera-de-medios-audiovisuales.html',
    'carrera-generacion-emergente': 'carrera-generacion-emergente.html', 'carrera-nueva-generacion': 'carrera-nueva-generacion.html',
    'carrera-ministerial-online': 'carrera-ministerial-online.html', 'congresos': 'eventos.html', 'contacto': 'contacto.html',
}

def localize(s):
    """Point misioninstituto.com page links at the local pages."""
    def rep(m):
        slug = m.group(1)
        return f'href="{ROUTES[slug]}"' if slug in ROUTES else m.group(0)
    s = re.sub(r'href="https://misioninstituto\.com/([a-z0-9-]+)/?"(?: target="_blank" rel="noopener")?', rep, s)
    return s

ICON_DEFS = re.search(r'<svg width="0" height="0".*?</svg>', INDEX, re.S).group(0)
NAV = localize(re.search(r'<nav id="nav".*?</nav>', INDEX, re.S).group(0))

E = html.escape
EXT = 'target="_blank" rel="noopener"'
ARROW = '<svg><use href="#arrow"/></svg>'
WA = 'https://wa.me/5491176060023?text='

IC = {
 'cal': '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="4.5" width="14" height="12.5" rx="2.5"/><path d="M3 8.5h14M7 2.5v4M13 2.5v4"/></svg>',
 'clock': '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="10" cy="10" r="7.5"/><path d="M10 5.5V10l3 2"/></svg>',
 'pin': '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M10 18s6-5.2 6-10a6 6 0 1 0-12 0c0 4.8 6 10 6 10z"/><circle cx="10" cy="8" r="2.2"/></svg>',
 'users': '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="7.5" cy="7" r="3"/><path d="M2 17c.6-3 2.8-4.6 5.5-4.6S12.4 14 13 17"/><path d="M13 4.2a3 3 0 0 1 0 5.6M15 12.6c1.6.5 2.6 2 3 4.4"/></svg>',
 'check': '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 10.5l4 4 8-9"/></svg>',
 'screen': '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="2.5" y="3.5" width="15" height="10" rx="2"/><path d="M7 17h6M10 13.5V17"/></svg>',
 'home': '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 9l7-5.5L17 9v8H3z"/><path d="M8 17v-5h4v5"/></svg>',
 'music': '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M7.5 15V4.5l9-2V13"/><circle cx="5.5" cy="15" r="2"/><circle cx="14.5" cy="13" r="2"/></svg>',
 'book': '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 4.5c2.5-1 5-1 7 .8 2-1.8 4.5-1.8 7-.8V16c-2.5-1-5-1-7 .8-2-1.8-4.5-1.8-7-.8z"/><path d="M10 5.3V16.8"/></svg>',
 'mail': '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="2.5" y="4.5" width="15" height="11" rx="2"/><path d="M3 5.5l7 5.5 7-5.5"/></svg>',
 'phone': '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 2.5h3l1.5 4-2 1.3a9 9 0 0 0 4.7 4.7l1.3-2 4 1.5v3a2 2 0 0 1-2 2A14.5 14.5 0 0 1 3 4.5a2 2 0 0 1 2-2z"/></svg>',
 'wa': '<svg viewBox="0 0 32 32" fill="currentColor"><path d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.9 2 7L3 29l6.4-2c2 1.1 4.3 1.7 6.6 1.7 7.2 0 13-5.7 13-12.8S23.2 3 16 3zm0 23.4c-2.1 0-4.1-.6-5.8-1.6l-.4-.2-3.8 1.2 1.2-3.7-.3-.4c-1.2-1.7-1.8-3.8-1.8-5.9C5.1 9.9 10 5.1 16 5.1s10.9 4.8 10.9 10.7S22 26.4 16 26.4z"/></svg>',
 'heart': '<svg viewBox="0 0 16 16"><path d="M8 13.6S2.2 10.2 2.2 6.1A2.9 2.9 0 0 1 8 4.6a2.9 2.9 0 0 1 5.8 1.5C13.8 10.2 8 13.6 8 13.6z" fill="currentColor"/></svg>',
}

# ---------------------------------------------------------------- building blocks
def media(src, poster=None, cls=''):
    if src.endswith('.mp4'):
        return f'<video autoplay{cls} src="{src}" poster="{poster or src[:-4] + ".jpg"}" muted loop playsinline preload="metadata" data-bg aria-hidden="true"></video>'
    return f'<img{cls} src="{src}" alt="" loading="lazy" decoding="async">'

def hero(crumb, title, lead, bg, chips=(), ctas=''):
    cr = ''.join(f'<i></i><a href="{h}">{E(t)}</a>' if h else f'<i></i><span>{E(t)}</span>' for t, h in crumb)
    ch = ''.join(f'<span class="badge glass">{E(k)}<b>{E(v)}</b></span>' for k, v in chips)
    m = media(bg).replace(' loading="lazy"', ' fetchpriority="high"').replace('preload="metadata"', 'preload="auto" autoplay')
    return f'''<section class="pg-hero" aria-label="Apertura">
  <div class="pg-media" aria-hidden="true">{m}</div>
  <div class="shade"></div><div class="grain" aria-hidden="true"></div>
  <div class="pg-hero-c">
    <div><div class="crumbs" role="navigation" aria-label="Ruta"><a href="index.html">Inicio</a>{cr}</div><h1 data-split>{title}</h1></div>
    <div class="pg-side">{f'<div class="chips">{ch}</div>' if ch else ''}<p>{lead}</p>{f'<div class="pg-ctas">{ctas}</div>' if ctas else ''}</div>
  </div>
  <div class="scroll-cue" aria-hidden="true"></div>
</section>'''

def intro(kicker, heading, paras, light=True):
    ps = ''.join(f'<p>{p}</p>' for p in paras)
    return f'''<div class="pg-intro"><div class="k rv"><span class="eyebrow">{kicker}</span><h2>{heading}</h2></div><div class="t rv" style="--dl:.15s">{ps}</div></div>'''

def quote(text, cite, bg):
    return f'''<section class="pg-quote" aria-label="Cita">
  <div class="qbg" aria-hidden="true">{media(bg)}</div><div class="qveil" aria-hidden="true"></div>
  <div class="qwrap"><figure><blockquote>{text}</blockquote><figcaption><span class="badge glass">{cite}</span></figcaption></figure></div>
</section>'''

def pillars(words, label='Nuestros pilares'):
    items = ''.join(f'<div class="pi">{w}</div>' for w in words)
    return f'<div class="pg-pillars" aria-label="{E(label)}"><div class="lbl">{E(label)}</div><div class="marquee"><div class="track">{items}</div></div></div>'

def facts(rows):
    out = []
    for i, (val, label) in enumerate(rows):
        m = re.fullmatch(r'(\d+)(.*)', val)
        v = f'<div class="num" data-to="{m.group(1)}">{m.group(1)}<i>{m.group(2)}</i></div>' if m else f'<div class="val">{val}</div>'
        out.append(f'<div class="pg-fact rv" style="--dl:{i * .08:.2f}s"><small>{label}</small>{v}</div>')
    return f'<div class="pg-facts" style="--n:{len(rows)}">{"".join(out)}</div>'

def keyfacts(rows):
    cells = []
    for i, (ic, label, val, unit, note) in enumerate(rows):
        u = f'<span>{unit}</span>' if unit else ''
        cells.append(f'<li class="kf-c rv" style="--dl:{i * .07:.2f}s"><div class="kf-h"><span class="kf-ic">{IC[ic]}</span><small>{label}</small></div>'
                     f'<p class="kf-v">{val}{u}</p><p class="kf-n">{note}</p></li>')
    return f'<ul class="kf" role="list">{"".join(cells)}</ul>'

def head(eyebrow, h, p=''):
    return f'<div class="pg-head"><div class="rv"><div class="eyebrow">{eyebrow}</div><h2>{h}</h2></div>{f"<p class=\"rv\" style=\"--dl:.15s\">{p}</p>" if p else ""}</div>'

def split(h, paras, img, badge='', rev=False, extra='', eyebrow=''):
    ps = ''.join(f'<p>{p}</p>' for p in paras)
    b = f'<span class="badge glass">{badge}</span>' if badge else ''
    return f'''<div class="pg-split{' rev' if rev else ''}"><div class="pg-wipe">{media(img)}{b}</div><div class="txt rv">{f'<div class="eyebrow">{eyebrow}</div>' if eyebrow else ''}<h2>{h}</h2>{ps}{extra}</div></div>'''

def modules(mods, note=''):
    uid = f'm{abs(hash(str(mods))) % 99999}'
    tabs = ''.join(f'<button class="pg-tab" role="tab" id="{uid}t{i}" aria-controls="{uid}p{i}" aria-selected="{str(i == 0).lower()}">{E(name)}</button>' for i, (name, _) in enumerate(mods))
    panels = ''
    for i, (name, subs) in enumerate(mods):
        cards = ''.join(f'<article class="subj"><span class="n">{k + 1:02d}</span><h3>{E(s)}</h3></article>' for k, s in enumerate(subs))
        panels += f'<div class="pg-panel" role="tabpanel" id="{uid}p{i}" aria-labelledby="{uid}t{i}"{" hidden" if i else ""}>{cards}</div>'
    return f'<div class="pg-mods rv" data-tabs><div class="pg-tabs" role="tablist" aria-label="Plan de estudio">{tabs}</div>{panels}{f"<p class=\"pg-note\">{note}</p>" if note else ""}</div>'

def cards(items, acc='#f2876b'):
    return spot_cards(items, acc)

CROSS = '<svg class="sc-x" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1" stroke-linecap="round" aria-hidden="true"><path d="M5 12h14M12 5v14"/></svg>'
def spot_cards(items, acc='#f2876b'):
    """Adapted from 21st 'Feature Grid Spotlight Cards' (hirael feature-08, MIT)."""
    out = ''
    for i, (ic, h, body) in enumerate(items):
        if isinstance(body, (list, tuple)):
            short = all(len(re.sub('<[^>]+>', '', x)) <= 16 for x in body)
            b = f'<ul class="{"sc-chips" if short else "sc-list"}">' + ''.join(f'<li>{x}</li>' for x in body) + '</ul>'
        else:
            b = f'<p>{body}</p>'
        out += (f'<article class="sc-card rv" style="--dl:{i * .08:.2f}s"><span class="sc-spot" aria-hidden="true"></span>'
                f'<i class="sc-rail v l"></i><i class="sc-rail v r"></i><i class="sc-rail h t"></i><i class="sc-rail h b"></i>{CROSS.replace("sc-x", "sc-x tl")}{CROSS.replace("sc-x", "sc-x br")}'
                f'<span class="sc-n">{i + 1:02d}</span><div class="sc-h"><span class="sc-ic">{IC[ic]}</span><h3>{h}</h3></div>{b}</article>')
    return f'<div class="sc-grid" style="--acc:{acc}">{out}</div>'

def faq(items):
    out = ''
    for q, a in items:
        body = ('<ul>' + ''.join(f'<li>{x}</li>' for x in a) + '</ul>') if isinstance(a, (list, tuple)) else a
        out += f'<details><summary>{q}<i aria-hidden="true"></i></summary><div class="a"><div>{body}</div></div></details>'
    return f'<div class="pg-faq rv">{out}</div>'

def cta(badge, h, p, bg, ctas):
    return f'''<div class="pg-cta">{media(bg)}<div class="c"><span class="badge glass">{badge}</span><h2>{h}</h2><p>{p}</p><div class="pg-ctas">{ctas}</div></div></div>'''

def pill(t, href, ext=False, ghost=False):
    cls = 'gbtn glass' if ghost else 'pill'
    return f'<a class="{cls}" href="{href}"{" " + EXT if ext else ""}>{t} {ARROW}</a>'

def wa_btn(msg, ghost=True, label='Escríbenos por WhatsApp'):
    return f'<a class="{"gbtn glass" if ghost else "pill"}" href="{WA}{msg.replace(" ", "%20")}" {EXT}>{label} {ARROW}</a>'

CAREERS = [
    ('carrera-internado.html', 'Internado Intensivo', 'Presencial · 3 años', 'media/pages/card-internado.jpg'),
    ('carrera-de-liderazgo.html', 'Carrera de Liderazgo', 'Presencial · 3 años', 'media/pages/card-liderazgo.jpg'),
    ('carrera-de-adoracion.html', 'Carrera de Adoración', 'Presencial · 3 años', 'media/pages/card-adoracion.jpg'),
    ('carrera-de-medios-audiovisuales.html', 'Medios Audiovisuales', 'Presencial · 2 años', 'media/pages/card-medios.jpg'),
    ('carrera-generacion-emergente.html', 'Generación Emergente', 'Adolescentes · 3 años', 'media/pages/card-emergente.jpg'),
    ('carrera-nueva-generacion.html', 'Nueva Generación', 'Niños · 2 años', 'media/pages/nuevagen.jpg'),
    ('carrera-ministerial-online.html', 'Carrera Ministerial Online', 'Online · 3 años', 'media/pages/card-online.jpg'),
]

def related(exclude=None, title='Otras carreras', eyebrow='Sigue explorando'):
    cs = ''.join(f'<a class="rcard{" bn" if "/card-" in img else ""}" href="{h}"><img src="{img}" alt="" loading="lazy"><span class="go glass">{ARROW}</span><div class="rc"><span>{E(meta)}</span><h3>{E(t)}</h3></div></a>' for h, t, meta, img in CAREERS if h != exclude)
    return f'{head(eyebrow, title)}<div class="pg-rel pg-stagger" role="list">{cs}</div>'

FOOT_COLS = [
    ('Nosotros', [('Visión y Propósito', 'vision-y-proposito.html', ''), ('Declaración de Fe', 'declaracion-de-fe.html', ''), ('Nuestro Equipo', 'nuestro-equipo.html', ''), ('MiSion Música', 'mision-musica.html', '')]),
    ('Carreras', [('Internado Intensivo', 'carrera-internado.html', ''), ('Liderazgo', 'carrera-de-liderazgo.html', ''), ('Adoración', 'carrera-de-adoracion.html', ''), ('Ministerial Online', 'carrera-ministerial-online.html', '')]),
    ('Accesos', [('Eventos', 'eventos.html', ''), ('Campus', 'https://misioninstituto.com/campus/', EXT), ('Donar', 'donaciones.html', ''), ('Acceso alumnos', 'https://misioninstituto.quinttos.com', EXT), ('Contacto', 'contacto.html', '')]),
]
# Layout adapted from 21st "Minimal Two-Column Footer" (footer-17); curtain reveal kept from "Cinematic Footer".
FOOTER = f'''<div class="cf-wrap" id="oficinas">
<footer class="cf">
  <div class="cf-in">
    <div class="cf-top">
      <div class="cf-brand">
        <img class="flogo" src="media/mision-logo-blanco.png" alt="MiSion" width="151" height="32">
        <p class="cf-sign">Manifestando su <em>Reino.</em></p>
        <p class="cf-tag">Centro de entrenamiento ministerial desde 2003.</p>
      </div>
      <div class="cf-cols">{''.join(f'<div><h4>{h}</h4><ul>' + ''.join(f'<li><a href="{u}" {x}>{t}</a></li>' for t, u, x in links) + '</ul></div>' for h, links in FOOT_COLS)}</div>
    </div>
    <div class="cf-base">
      <p>© <span id="yr">2026</span> MiSion Instituto · Benavidez 280, Monte Grande · <a href="mailto:info@misioninstituto.com">info@misioninstituto.com</a></p>
      <div class="cf-soc" aria-label="Redes">
      <a href="https://www.instagram.com/mision_instituto/" {EXT} aria-label="Instagram"><svg viewBox="0 0 16 16"><path d="M8 1.4c2.1 0 2.4 0 3.2.05 2.2.1 3.2 1.1 3.3 3.3.05.8.05 1.1.05 3.2s0 2.4-.05 3.2c-.1 2.2-1.1 3.2-3.3 3.3-.8.05-1.1.05-3.2.05s-2.4 0-3.2-.05c-2.2-.1-3.2-1.1-3.3-3.3C1.4 10.4 1.4 10.1 1.4 8s0-2.4.05-3.2c.1-2.2 1.1-3.2 3.3-3.3C5.6 1.4 5.9 1.4 8 1.4zM8 4.6a3.4 3.4 0 100 6.8 3.4 3.4 0 000-6.8zm0 5.6a2.2 2.2 0 110-4.4 2.2 2.2 0 010 4.4zm3.5-6.5a.8.8 0 100 1.6.8.8 0 000-1.6z"/></svg></a>
      <a href="https://www.youtube.com/@MiSionCEM" {EXT} aria-label="YouTube"><svg viewBox="0 0 16 16"><path d="M15.3 4.6a2 2 0 00-1.4-1.4C12.7 2.9 8 2.9 8 2.9s-4.7 0-5.9.3A2 2 0 00.7 4.6 21 21 0 00.4 8a21 21 0 00.3 3.4 2 2 0 001.4 1.4c1.2.3 5.9.3 5.9.3s4.7 0 5.9-.3a2 2 0 001.4-1.4c.2-1.1.3-2.3.3-3.4s-.1-2.3-.3-3.4zM6.5 10.2V5.8L10.4 8z"/></svg></a>
      <a href="https://www.facebook.com/mision.instituto" {EXT} aria-label="Facebook"><svg viewBox="0 0 16 16"><path d="M9.2 15V8.6h2.1l.3-2.5H9.2V4.5c0-.7.2-1.2 1.2-1.2h1.3V1.1A17 17 0 009.8 1C8 1 6.7 2.1 6.7 4.2v1.9H4.6v2.5h2.1V15z"/></svg></a>
    </div>
    </div>
  </div>
</footer>
</div>'''

def page(slug, title, desc, body):
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=Libre+Caslon+Text:ital,wght@1,400;1,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/halden.css">
<link rel="stylesheet" href="css/pages.css">
<title>{E(title)} — MiSion Instituto</title>
<meta name="description" content="{E(desc)}">
</head>
<body data-recede>
{ICON_DEFS}
<div class="veil-top"></div>
{NAV}

<main id="top">
{body}
</main>

{FOOTER}
<script src="js/halden.js"></script>
<script src="js/pages.js"></script>
</body>
</html>
'''

PAGES = {}
def add(slug, title, desc, *sections):
    PAGES[slug] = page(slug, title, desc, '\n'.join(sections))

LIGHT = lambda *x, cls='', aria='': f'<section class="light {cls}"{f" aria-label=\"{aria}\"" if aria else ""}>' + ''.join(x) + '</section>'
DARK = lambda *x, cls='', aria='': f'<section class="pg-dark {cls}" style="padding-bottom:170px"{f" aria-label=\"{aria}\"" if aria else ""}>' + ''.join(x) + '</section>'

PILLARS = ['Intimidad', '<em>Biblia</em>', 'Iglesia', '<em>Carácter</em>', 'Últimos tiempos', '<em>Cultura de Reino</em>', 'Gran Comisión']
REQ_ADULT = ['Tener aval pastoral de tu iglesia local', 'Ser miembro activo de tu congregación', 'Ser mayor de 18 años']
SUBJ_NOTE = 'Las materias no son correlativas: el orden no es determinante, pero hay que completarlas todas para graduarse. La cursada va de mediados de marzo a mediados de julio y de mediados de agosto a mediados de diciembre.'

# ================================================================ NOSOTROS
add('vision-y-proposito', 'Visión y Propósito',
    'MiSion es un centro de entrenamiento ministerial donde hombres y mujeres son preparados para manifestar el Reino de Dios en la tierra.',
    hero([('Nosotros', None), ('Visión y Propósito', None)], 'Una Iglesia entrenada, ungida y <em>apasionada.</em>',
         'MiSion es un centro de entrenamiento ministerial donde hombres y mujeres son preparados para manifestar el Reino de Dios en la tierra.',
         'media/pages/lampara.mp4', ctas=pill('Ver las carreras', '#carreras')),
    LIGHT(intro('Propósito', '«Entrenando hijos e hijas de Dios para manifestar el <em>Reino eterno</em> en las naciones»', [
        'Entendemos que el plan de Dios para la tierra se llevará a cabo a través de una Iglesia preparada, sana y activa en los dones y poder del Espíritu Santo.',
        'El mundo necesita hombres y mujeres que manifiesten el Reino de Dios aquí y ahora, que se preparen para el establecimiento absoluto y literal del Reino de los cielos en el segundo regreso de Cristo.',
        'Una Iglesia entrenada, ungida y apasionada es clave para manifestar la luz de Cristo en medio de tanta oscuridad y establecer el gobierno de Jesús en las naciones. Nuestra meta es ver la restauración del primero y segundo mandamientos en los hijos de Dios.']),
        keyfacts([('cal', 'Entrenando desde', '2003', '', 'Más de 20 años formando líderes'),
                  ('book', 'Carreras y programas', '7', '', 'Presencial, internado y online'),
                  ('heart', 'Pilares de formación', '7', '', 'De la intimidad con Dios a la Gran Comisión'),
                  ('users', 'Alumnos enviados', '<em>Miles</em>', '', 'A sus iglesias, ciudades y naciones')]),
        aria='Propósito'),
    quote('La creación gime por ver la manifestación de los <em>hijos de Dios.</em>', 'Romanos 8:19', 'media/pages/adoracion.mp4'),
    DARK(pillars(PILLARS),
         split('Vidas transformadas al <em>diseño original.</em>', [
             'En MiSion trabajamos, clamamos y servimos para ver vidas transformadas al diseño original, que amen lo que Dios ama y vean lo que Él ve. Anhelamos ver restaurada la cultura del Reino eterno en esta generación.',
             'Desde 2003 entrenamos a todos aquellos que quieren corresponder a esta misión divina y que entienden que la base de todo llamado y propósito se encuentra en una vida de intimidad con Dios.'],
             'media/pages/eventos.mp4', badge='Desde 2003'),
         head('Carreras y programas', 'Líderes facilitadores que transforman su <em>área de influencia.</em>',
              'Capacitación técnica, teológica y práctica en un entorno de adoración, intimidad con Dios, comunión con el Espíritu Santo y pasión por Jesús.').replace('<div class="pg-head">', '<div class="pg-head" id="carreras">'),
         '<div class="pg-rel pg-stagger" role="list">' + ''.join(f'<a class="rcard{" bn" if "/card-" in img else ""}" href="{h}"><img src="{img}" alt="" loading="lazy"><span class="go glass">{ARROW}</span><div class="rc"><span>{E(m)}</span><h3>{E(t)}</h3></div></a>' for h, t, m, img in CAREERS) + '</div>',
         head('Programas', 'Encuentros para edificar el <em>Cuerpo de Cristo.</em>'),
         cards([('users', 'Congresos y conferencias', ['Congreso Intimidad con el Amado', 'Conferencia profética Jesús el Placer Superior', 'Generación Inconmovible']),
                ('heart', 'Oración y compasión', ['Jornadas de 24 h de adoración e intercesión', 'Cuarto de intimidad «Betania»', 'Día de Compasión y Justicia']),
                ('book', 'Formación', ['Jornadas de capacitación en Liderazgo', 'Jornada Pasión por Israel', 'Día de las Naciones', 'Plataforma MiSion Online'])]),
         cta('Es urgente', 'Esta generación tiene que <em>despertar.</em>',
             'Dios está buscando una generación que quiera corresponder a este llamado, estar preparada y entrenar a la Iglesia para todo lo que ha de acontecer.',
             'media/pages/emergente.mp4', pill('Elegir mi carrera', '#carreras') + wa_btn('Hola, quiero conocer más sobre MiSion'))))

CREED = [
 ('Creemos que sólo los 66 libros de la Biblia son la Palabra inspirada de Dios, y por lo tanto son la infalible Palabra de Dios. La Biblia es la autoridad final para todo lo que creemos y define cómo hemos de vivir.', 'Mt. 5:18; Jn. 10:35, 17:17; 2 Ti. 3:16-17; 2 P. 1:20-21'),
 ('Creemos que Jesucristo es Dios encarnado, completamente Dios y completamente Hombre, que fue concebido y nacido de una virgen, vivió una vida sin pecado, y se ofreció a sí mismo como un sacrificio penal y sustituto por los pecadores. Por su sangre derramada en la cruz, obtuvo para nosotros redención eterna, el perdón de pecados y vida eterna. Él fue levantado físicamente al tercer día y ascendió a la diestra del Padre para interceder por siempre por los santos.', 'Mt. 1:18-25; Jn. 1:1-18; Ro. 8:34; 1 Co. 15:1-28; 2 Co. 5:21; Gá. 3:10-14; Ef. 1:7; Fil. 2:6-11; Col. 1:15-23; Heb. 7:25, 9:13-15, 10:19; 1 P. 2:21-25; 1 Jn. 2:1-2'),
 ('Creemos que la salvación es solo por gracia, y solo a través de la fe en Cristo. Ninguna ordenanza, ritual, obra o actividad es requerida o aceptada para poder ser salvos. Esta gracia salvadora de Dios también nos santifica al habilitarnos a través del Espíritu Santo para hacer aquello que es agradable a los ojos de Dios y así ser conformados progresivamente a la imagen de Cristo.', 'Jn. 1:12-13, 6:37-44 y 10:25-30; Hch. 16:30-31; Ro. 3-4, 8:1-17, 31-39, 10:8-10; Ef. 2:8-10; Fil. 2:12-13; Tito 3:3-7; 1 Jn. 1:7, 9'),
 ('Creemos que el Señor Jesucristo bautiza a los creyentes en el Espíritu Santo, con quien somos sellados para el día de la redención. El Espíritu Santo regenera al cristiano y habita dentro de él para siempre, equipándole para vivir una vida de santidad y servicio. Luego de la conversión, el Espíritu desea llenar a los creyentes y ungirlos con poder para ministrar y testificar. También creemos que las señales y los prodigios, así como todos los dones del Espíritu descritos en el Nuevo Testamento, operan actualmente y están diseñados para testificar de la presencia del Reino, y para edificar y llenar de poder a la Iglesia con el fin de que cumpla su llamamiento y misión.', 'Mt. 3:11; Jn. 1:12-13, 3:1-15; Hch. 4:29-30; Ro. 8:9, 12:3-8; 1 Co. 12:12-13; 2 Co. 1:21-22; Gá. 3:1-5; Ef. 1:13-14, 5:18'),
 ('Creemos que el único Dios verdadero existe eternamente en tres personas —Padre, Hijo y Espíritu Santo— y que estos, siendo un solo Dios, son iguales en deidad, poder y gloria. Creemos que Dios no solo creó el mundo, sino que también sostiene, gobierna y dirige providencialmente todo lo que existe, y que Él va a traer todas las cosas a su consumación en Cristo Jesús para la gloria de su nombre.', 'Sal. 104, 139; Mt. 10:29-31, 28:19; Hch. 17:24-28; 2 Co. 13:14; Ef. 1:9-12, 4:4-6; Col. 1:16-17; Heb. 1:1-3; Ap. 1:4-6'),
 ('Creemos que cuando los cristianos mueren pasan inmediatamente a la bendita Presencia de Cristo, donde disfrutan de comunión consciente con el Salvador hasta el día de la resurrección y transformación gloriosa de sus cuerpos. Los salvos morarán para siempre en deleitosa comunión con su gran Dios trino. También creemos que cuando los incrédulos mueren son enviados al infierno, allí esperan por el día del juicio cuando serán castigados en el lago de fuego con una separación eterna, consciente y tormentosa de la Presencia de Dios.', 'Mt. 25:46; Lc. 16:19-31; Jn. 5:25-29; 1 Co. 15:35-58; 2 Co. 5:1-10; Fil. 1:19-26, 3:20-21; 2 Ts. 1:5-10; Ap. 20:11-15, 21:1-22:15'),
 ('Creemos que el bautismo en agua y la Cena del Señor son las dos ordenanzas que la Iglesia debe observar hasta el regreso de Cristo. Estos no son medios de salvación, sino canales para la gracia santificadora de Dios y para la bendición de los fieles en Cristo Jesús.', 'Mt. 26:26-29, 28:19; Ro. 6:3-11; 1 Co. 11:23-34; 1 P. 3:21'),
 ('Creemos en la segunda venida de Cristo, evento que manifestará Su regreso a la tierra de manera personal y visible con el propósito de consumar su reino. Creemos que la Iglesia será arrebatada y transformada recibiendo un cuerpo glorificado para gobernar junto a Jesús sobre las naciones. Creemos que el entendimiento de los últimos tiempos es vital para la predicación completa e integral del evangelio. También creemos y oramos por una gran cosecha de almas en los últimos tiempos y el levantamiento de una Iglesia victoriosa que experimentará unidad, pureza y el poder sin precedentes del Espíritu Santo para el tiempo más oscuro de la historia.', 'Sal. 2:7-9, 22:27-28; Jn. 14:12, 17:20-26; Ro. 11:25-32; 1 Co. 15:20-28, 50-58; Ef. 4:11-16; Fil. 3:20-21; 1 Ts. 4:13-5:11; 2 Ts. 1:3-12; Ap. 7:9-14'),
 ('Creemos que la Iglesia es el instrumento principal a través del cual Dios está cumpliendo sus propósitos redentores en la tierra. Para equipar a los santos para la obra del ministerio, Dios le ha dado a la Iglesia apóstoles, profetas, evangelistas, pastores y maestros. También afirmamos el sacerdocio de todos los creyentes y la importancia de que todo cristiano esté unido y activamente involucrado en una comunidad local de los santos. Predicamos la unidad del Cuerpo de Cristo por encima de diferencias culturales y denominacionales. Creemos que las mujeres no son menos que los hombres y son llamadas y dotadas para proclamar el Evangelio y hacer todas las obras del Reino.', 'Mt. 16:17-19; Hch. 2:17-18, 42; Ef. 3:14-21, 4:11-16; 1 Ti. 2:11-15; Heb. 10:23-25; 1 P. 2:4-5, 9-10'),
 ('Creemos que Dios ha llamado a la Iglesia a predicar el Evangelio a todas las naciones, cumpliendo así la gran comisión de enseñar, bautizar, liberar y discipular. Este ministerio es una expresión del corazón del Señor Jesucristo y es parte esencial del Reino de Dios.', 'Is. 58:6-12, 61:1; Mt. 5-7, 28:18-20; Lc. 4:18, 21:1-4; Gá. 2:10; 1 Ti. 6:8'),
 ('Creemos que Satanás, originalmente el gran y buen ángel Lucifer, se rebeló contra Dios y se llevó a una multitud de ángeles con él. Fue expulsado de la Presencia de Dios y ahora está obrando con sus huestes demoníacas con el fin de establecer su adverso reino de tinieblas, maldad y caos en la tierra. Satanás fue juzgado y derrotado en la cruz de Cristo, y al final de la era será echado para siempre al lago de fuego que ha sido preparado para él y sus ángeles.', 'Is. 14:10-17; Ez. 28:11-19; Mt. 12:25-29, 25:41; Jn. 12:31, 16:11; Ef. 6:10-20; Col. 2:15; 2 P. 2:4; Jud. 6; Ap. 12:7-9, 20:10'),
]
add('declaracion-de-fe', 'Declaración de Fe',
    'Lo que creemos en MiSion: once artículos de fe con sus referencias bíblicas.',
    hero([('Nosotros', None), ('Declaración de Fe', None)], 'En esto <em>creemos.</em>',
         'Creemos que el plan de Dios se llevará a cabo a través de una Iglesia entrenada, ungida y apasionada, manifestando la luz de Cristo en medio de tanta oscuridad para establecer el gobierno de Jesús en la tierra.',
         'media/pages/biblia.jpg', chips=[('Artículos', '11')]),
    LIGHT('<div class="statement rv" style="padding-top:170px"><span class="badge glass">Nuestro lema</span><h2 style="margin-top:26px">«Entrenar hijos e hijas de Dios para manifestar el <em>Reino eterno</em> en las naciones»</h2></div>',
          '<div class="pg-creed">' + ''.join(f'<article class="cr"><div class="no">{i + 1:02d}</div><div class="rv"><p>{t}</p><div class="refs">({r})</div></div></article>' for i, (t, r) in enumerate(CREED)) + '</div>',
          cta('Una sola Iglesia', 'Unidad del Cuerpo de Cristo por encima de toda <em>diferencia.</em>',
              'Si tienes preguntas sobre lo que creemos o sobre cómo entrenamos, escríbenos.', 'media/pages/eventos.mp4',
              pill('Conocer las carreras', 'vision-y-proposito.html#carreras') + wa_btn('Hola, tengo una consulta sobre MiSion')),
          aria='Artículos de fe'))

TEAM = [('rafa', 'Rafael Keller Coelho', 'Director de carrera de Liderazgo'), ('maxi', 'Maxi Zeravika', 'Staff principal y profesor'),
        ('agustin', 'Agustín Salces', 'Director equipo ministerial'), ('daiana', 'Daiana Salces', 'Coordinadora general de Betania'),
        ('flor', 'Florencia Caceres', 'Directora carrera de Medios'), ('daiam', 'Daiam Ortiz', 'Director carrera Generación Emergente'),
        ('mati', 'Matías León', 'Director Carrera Ministerial Online'), ('damaris', 'Damaris Gauna', 'Directora carrera de Adoración'),
        ('yani', 'Yanina Rossi', 'Coordinadora de finanzas'), ('caro', 'Carolina Barrios', 'Coordinadora de administración'),
        ('jona', 'Jonatan Quiroz', 'Staff principal y equipo de finanzas'), ('soli', 'Solange Presas', 'Staff Nueva Generación')]
BOOKS = ['El jardín de la amistad', 'Hijos de la intimidad', 'El poder transformador de la devoción extrema', 'Las pasiones del corazón de Dios', 'La iglesia integral', 'Maranata: descubriendo la profecía de las profecías']
add('nuestro-equipo', 'Nuestro Equipo',
    'Mariano y Analía Sennewald y el equipo de liderazgo del Instituto MiSion.',
    hero([('Nosotros', None), ('Nuestro Equipo', None)], 'Personas llenas del amor de <em>Dios.</em>',
         'Un staff de líderes, profesores y profesionales de diferentes congregaciones y denominaciones, capacitados teológica y técnicamente en su área.',
         'media/pages/equipo.mp4', chips=[('Staff', 'MiSion')]),
    LIGHT(f'''<div class="pg-lead"><div class="ph pg-wipe"><img src="media/pages/sennewald.jpg" alt="Mariano y Analía Sennewald con sus hijas Constanza y Catalina" loading="lazy"></div>
<div class="rv"><div class="eyebrow">Fundadores y directores</div><h2>Mariano y Analía <em>Sennewald</em></h2>
<p>Dirigen el Instituto MiSion, donde miles de personas de Argentina y Latinoamérica se capacitan para ser líderes y ministros que manifiesten el Reino de Dios en las naciones.</p>
<p><b>Mariano</b> es fundador y director general. Recorre ciudades y naciones compartiendo el llamado a la intimidad con Dios y la pasión por Jesús: la restauración del primer y segundo mandamiento, la preparación de la Iglesia para el regreso de Cristo y la manifestación del Reino eterno en las naciones.</p>
<p><b>Analía</b> coordina el programa de Internados y es profesora en el área de sanidad interior, acompañando procesos de restauración e identidad en los alumnos.</p>
<p>Son pastores en la Iglesia El Encuentro y viven en Buenos Aires junto a sus hijas, Constanza y Catalina.</p>
<div class="books">{''.join(f'<span>{E(b)}</span>' for b in BOOKS)}</div></div></div>''',
          head('Equipo de liderazgo', 'Invierten su vida para preparar a la <em>novia.</em>',
               'Para que en las naciones sea restaurado el corazón de la iglesia en intimidad con Dios y para preparar a la novia para la venida de Jesús.'),
          '<div class="pg-team pg-stagger">' + ''.join(f'<article class="tm"><div class="in3d"><div class="ph"><img src="media/pages/equipo/{k}.jpg" alt="{E(n)}" loading="lazy"></div><div class="tx"><h3>{E(n)}</h3><p>{E(r)}</p></div></div></article>' for k, n, r in TEAM) + '</div>',
          cta('Únete', 'Sé parte de lo que Dios está <em>haciendo.</em>', 'Conoce las carreras y programas en los que este equipo entrena a miles de personas.', 'media/pages/predica.mp4' if False else 'media/pages/liderazgo.mp4',
              pill('Ver carreras', 'vision-y-proposito.html#carreras') + wa_btn('Hola, quiero información sobre MiSion')),
          aria='Equipo'))

add('mision-musica', 'MiSion Música',
    'Un equipo ministerial de familias que manifiestan el Reino eterno de Dios a través de la música profética.',
    hero([('Nosotros', None), ('MiSion Música', None)], 'Cantamos de lo que Él hizo, hace y <em>hará.</em>',
         'Un equipo ministerial conformado por familias que anhelan manifestar el Reino eterno de Dios en la tierra a través de la música profética.',
         'media/pages/musica.mp4', ctas=pill('Escuchar en Spotify', 'http://open.spotify.com/artist/51ahRWn64eMFzkocEoQ0qy', True)),
    LIGHT(split('Una cultura de adoración <em>constante y verdadera.</em>', [
        'MiSion Música nació con el propósito de llevar a las personas hacia una verdadera adoración y devoción íntima por Jesús, y para preparar a la Iglesia para Su segunda venida.',
        'Creemos que la música profética tiene el poder de transformar y avivar vidas. Cada canción y arreglo porta un mensaje para la edificación del Cuerpo de Cristo.'],
        'media/pages/musica-equipo.jpg', badge='MiSion Música').replace('aspect-ratio:4/5', ''),
        pillars(['Intimidad con Jesús', '<em>La Iglesia</em>', 'Discipulado', '<em>Su Palabra</em>', 'Carácter', '<em>Últimos tiempos</em>', 'Cultura del Reino'], 'Los pilares de cada canción'),
        head('Escúchanos', 'Música para la <em>intimidad.</em>'),
        f'<div class="spot rv"><a class="spot-card" href="http://open.spotify.com/artist/51ahRWn64eMFzkocEoQ0qy" {EXT}><img src="media/pages/musica-equipo.jpg" alt="Equipo de MiSion Música" loading="lazy"><div class="sc"><small>Artista en Spotify</small><b>MiSion Música</b><span>Escucha las canciones y álbumes del equipo.</span><span class="play" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z" fill="currentColor"/></svg></span></div></a>'
        f'<div class="links-row"><a class="gbtn glass" href="https://www.youtube.com/@mision.musica" {EXT}>YouTube {ARROW}</a><a class="gbtn glass" href="http://music.amazon.com/artists/B09QBCHP9Y/mision-musica" {EXT}>Amazon Music {ARROW}</a><a class="gbtn glass" href="https://drive.google.com/drive/folders/1B160tmaUxHxZPteOgshmh2mOz23vINsM?usp=sharing" {EXT}>Descargar los charts {ARROW}</a></div></div>',
        cta('Carrera de Adoración', 'Lleva a tu iglesia a la <em>Presencia.</em>', 'Entrénate como músico adorador con excelencia técnica e intimidad con Dios.', 'media/pages/adoracion.mp4',
            pill('Conocer la carrera', 'carrera-de-adoracion.html')),
        aria='MiSion Música'))

BANK = [('Cuenta corriente en pesos', '180-013095/6'), ('CBU', '0720180220000001309568'), ('Alias', 'MISION.CEM'), ('Razón social', 'MISION CENTRO DE CAPACITACION'), ('CUIT', '30716282666')]
bank_rows = ''.join(f'<div><span>{k}</span><b>{v}</b><button class="copy" type="button" data-copy="{v}">Copiar</button></div>' for k, v in BANK)
add('donaciones', 'Donaciones',
    'Tu siembra sostiene el entrenamiento de esta generación, el cuarto de oración Betania, becas y el nuevo campus.',
    hero([('Nosotros', None), ('Donaciones', None)], 'El alma generosa será <em>prosperada.</em>',
         'Gracias al aporte de muchos hermanos alrededor del mundo, MiSion se sostiene y crece en obras de luz para las naciones.',
         'media/pages/auditorio.jpg', chips=[('Proverbios', '11:25')], ctas=pill('Donar ahora', '#donar')),
    LIGHT(intro('Tu siembra', 'Levantar mensajeros del <em>Evangelio Eterno.</em>', [
        'A través de tu siembra económica estarás ayudando a financiar la visión de entrenar a esta generación y levantar mensajeros que anuncien el mensaje más poderoso de la historia: el Evangelio Eterno.',
        'También estarás contribuyendo a proyectos como «Pasión por Israel», el cuarto de oración «Betania» día y noche y becas para estudiantes internados en situación de imposibilidad económica.']),
        cards([('heart', 'Pasión por Israel', 'Ayudar a la edificación del Cuerpo de Cristo en la tierra de Jesús.'),
               ('clock', 'Betania, día y noche', 'Un cuarto de oración y adoración sostenido las 24 horas.'),
               ('users', 'Becas de internado', 'Para estudiantes internados en situación de imposibilidad económica.')]),
        head('Opciones para donar', 'Elige cómo <em>sembrar.</em>').replace('<div class="pg-head">', '<div class="pg-head" id="donar">'),
        f'''<div class="pg-give pg-stagger">
<article class="give"><span class="flag">🇦🇷 Desde Argentina</span><h3>Mercado Pago o transferencia</h3><p>Paga con Mercado Pago o transfiere a nuestra cuenta bancaria.</p>
<div class="bank">{bank_rows}</div><div class="acts"><a class="pill" href="http://bit.ly/3EdqkAq" {EXT}>Pagar con Mercado Pago {ARROW}</a></div></article>
<article class="give"><span class="flag">🌎 Desde el exterior</span><h3>Tarjeta internacional</h3><p>Dona en dólares con tarjeta de forma segura a través de Stripe.</p><p>Si estás en Argentina y quieres transferir en dólares, escríbenos a <a href="mailto:adm.mision@gmail.com" style="text-decoration:underline">adm.mision@gmail.com</a>.</p>
<div class="acts"><a class="pill" href="https://buy.stripe.com/7sI8x5bif6dTcJq288" {EXT}>Donar desde el exterior {ARROW}</a></div></article>
<article class="give feat"><span class="flag">Donación exclusiva</span><h3>Nuevo Campus</h3><p>Cada aporte es una piedra fundamental en la edificación de un lugar consagrado al Señor.</p>
<div class="acts"><a class="pill" href="https://buy.stripe.com/8wM14DaebeKpgZG4gr" {EXT}>Donar al campus {ARROW}</a><a class="gbtn glass" href="https://misioninstituto.com/campus/" {EXT}>Conocer el proyecto</a></div></article>
</div>''',
        aria='Opciones para donar'),
    quote('Y el que saciare, él también será <em>saciado.</em>', 'Proverbios 11:25', 'media/pages/eventos.mp4'))

# ================================================================ CARRERAS

ACCENT = {'carrera-de-liderazgo': '#5fd8f2', 'carrera-de-adoracion': '#ff4a3d', 'carrera-de-medios-audiovisuales': '#8ff06c',
          'carrera-generacion-emergente': '#ffd23f', 'carrera-ministerial-online': '#b49bff', 'carrera-internado': '#8f7dff', 'carrera-nueva-generacion': '#f2876b'}
def hero_banner(slug, name, title, lead, banner, chips, ctas):
    meta = ''.join(f'<div><small>{E(k)}</small><b>{E(v)}</b></div>' for k, v in chips)
    return f'''<section class="ch" style="--acc:{ACCENT.get(slug, '#f2876b')}" aria-label="{E(name)}">
  <div class="ch-in">
    <div class="ch-top">
      <div><div class="crumbs ch-crumbs" role="navigation" aria-label="Ruta"><a href="index.html">Inicio</a><i></i><span>Carreras</span><i></i><span>{E(name)}</span></div>
      <h1 data-split>{title}</h1></div>
      <div class="ch-side"><p>{lead}</p><div class="pg-ctas">{ctas}</div></div>
    </div>
    <figure class="ch-banner"><img src="{banner}" alt="Banner de la {E(name)}: inscripciones abiertas" fetchpriority="high"></figure>
    <div class="ch-meta">{meta}</div>
  </div>
</section>'''


def career_facts(years, n_mats, start, mode):
    y = years.split()[0]
    online = 'online' in mode.lower() or 'virtual' in mode.lower()
    return keyfacts([('clock', 'Duración', y, 'años', 'Cursado por módulos anuales'),
                     ('book', 'Plan de estudio', str(n_mats), 'materias', 'Formación técnica, teológica y práctica'),
                     ('cal', 'Próximo inicio', start, '', 'Inscripciones abiertas'),
                     ('screen' if online else 'pin', 'Modalidad', mode, '', ('Elige cómo cursar' if '/' in mode else 'Desde cualquier lugar') if online else 'Sede Monte Grande, Bs. As.')])


HT_PHOTO = {'Devocionales semanales': 'emergente', 'Materia ministerial': 'liderazgo', 'Instrumento musical': 'musica', 'Creatividad de Reino': 'medios',
            'Clases semanales': 'equipo', 'Seguimiento personalizado': 'biblia', 'En vivo por Zoom': 'medios', 'Devocional semanal': 'adoracion',
            'Consultas académicas': 'liderazgo', 'Devocionales': 'nuevagen', 'Materia creativa': 'musica'}
ICON_PHOTO = {'cal': 'adoracion', 'book': 'liderazgo', 'music': 'musica', 'screen': 'medios', 'users': 'equipo', 'mail': 'biblia'}
def howto(items, acc):
    items = [(img if '/' in img else f"media/pages/{HT_PHOTO.get(t) or ICON_PHOTO.get(img, 'auditorio')}.jpg", t, d) for img, t, d in items]
    pics = ''.join(f'<img src="{img}" alt="" loading="lazy"{" class=on" if i == 0 else ""} data-i="{i}">' for i, (img, _, _) in enumerate(items))
    rows = ''.join(f'<li class="ht-row rv{" on" if i == 0 else ""}" data-i="{i}" tabindex="0" style="--dl:{i * .08:.2f}s">'
                   f'<img class="ht-m" src="{img}" alt="" loading="lazy"><span class="ht-n">{i + 1:02d}</span>'
                   f'<div><h3>{E(t)}</h3><p>{E(d)}</p></div></li>' for i, (img, t, d) in enumerate(items))
    return f'<div class="ht" style="--acc:{acc}"><div class="ht-media" aria-hidden="true">{pics}<span class="ht-cap"></span></div><ol class="ht-list">{rows}</ol></div>'

def career(slug, name, title_html, lead, bg, start, years, mode, purpose_h, purpose, tagline, mods, mod_note, faqs, inscription, cta_bg, extra_cards=None, flyer=None, schedule=None, quote_bg=None):
    chips = [('Inicio', start), ('Duración', years), ('Modalidad', mode)]
    ctas = pill('Solicitud de ingreso', inscription, True) + wa_btn(f'Hola, quiero información sobre la {name}')
    secs = [hero_banner(slug, name, title_html, lead, flyer or bg.replace('.mp4', '.jpg'), chips, ctas)]
    light = [intro('Propósito', purpose_h, purpose),
             career_facts(years, sum(len(s) for _, s in mods), start, mode)]
    secs.append(LIGHT(*light, aria='Propósito'))
    secs.append(quote(tagline, 'MiSion · ' + name, quote_bg or bg))
    dark = []
    if extra_cards: dark += [head('Cómo se cursa', 'Un entorno de búsqueda de Dios, adoración y <em>práctica.</em>'), howto(extra_cards, ACCENT.get(slug, '#f2876b'))]
    dark += [head('Plan de estudio', 'Materias por <em>módulo.</em>', 'Pulsa cada módulo para ver sus materias.'), modules(mods, mod_note)]
    dark += [head('Preguntas frecuentes', 'Lo que necesitas <em>saber.</em>'), faq(faqs),
             cta(f'Inicio · {start}', 'Tu historia con Dios empieza con un <em>sí.</em>', 'Completa la solicitud de ingreso o escríbenos por WhatsApp para resolver tus dudas.', cta_bg,
                 pill('Solicitud de ingreso', inscription, True) + wa_btn(f'Hola, quiero inscribirme en la {name}')),
             related(slug + '.html')]
    secs.append(DARK(*dark, aria='Plan de estudio'))
    return secs

STD_MODE_CARDS = [('media/pages/liderazgo.jpg', 'Clases grupales', 'Cada semana se cursan las materias grupales del módulo, con docentes que enseñan desde la experiencia ministerial.'),
                  ('media/pages/adoracion.jpg', 'Devocionales de adoración', 'Tiempos semanales de adoración e intimidad con Dios: el corazón de todo lo que aprendemos.'),
                  ('media/pages/biblia.jpg', 'Unidad e intercesión', 'Estudiantes de otras iglesias y ciudades orando juntos en un mismo clima de unidad.'),
                  ('media/pages/auditorio.jpg', 'Programas especiales', 'Participación en congresos, conferencias y actividades extracurriculares de MiSion.')]

add('carrera-de-liderazgo', 'Carrera de Liderazgo',
    'Entrenando líderes llenos del Espíritu Santo y pasión por Jesús, que amen y guíen a otros a su destino de gloria.',
    *career('carrera-de-liderazgo', 'Carrera de Liderazgo', 'Carrera de <em>Liderazgo</em>',
        'Líderes que descubren su llamado y desarrollan un ministerio de excelencia y efectividad en el Cuerpo de Cristo.',
        'media/pages/liderazgo.mp4', 'Agosto 2026', '3 años', 'Presencial',
        'Amar a Dios de manera apasionada y guiar a otros a su <em>destino.</em>', [
            'Este programa está enfocado en entrenar líderes que descubran su llamado específico y que, por medio de dones espirituales, capacidades adquiridas y talentos naturales, desarrollen un ministerio de excelencia y efectividad en las distintas áreas del Cuerpo de Cristo.',
            'La capacitación, basada completamente en la Palabra de Dios, enfatiza el amor a Dios por sobre todas las cosas y el servicio efectivo al prójimo como manifestación del Reino de Dios en la tierra.',
            'Sus pilares son la recuperación de la identidad, el descubrimiento de dones espirituales y asignaciones específicas, la profundización en la Palabra de Dios y la dirección profética.'],
        'Entrenando líderes llenos del Espíritu Santo y pasión por Jesús, que amen y guíen a otros a su <em>destino de gloria.</em>',
        [('Módulo I', ['Experiencias con el Espíritu Santo', 'Cultura de Reino', 'Sanidad interior']),
         ('Módulo II', ['Liderazgo espiritual', 'Panorama bíblico del Nuevo Testamento', 'Pasión por su Presencia']),
         ('Módulo III', ['Apocalipsis: la revelación de Jesús en los últimos tiempos', 'Mensaje Maranata', 'Liderazgo práctico']),
         ('Módulo IV', ['Ministerio profético', 'Gran Comisión', 'Daniel']),
         ('Módulo V', ['Restaurando los 5 ministerios en el Cuerpo de Cristo', 'Corazón pastoral', 'Los 150 capítulos de los últimos tiempos']),
         ('Módulo VI', ['Apocalipsis: la revelación de Jesús en los últimos tiempos', 'Sermón del monte', 'La Iglesia gloriosa'])],
        SUBJ_NOTE + ' En cada semestre se cursa un módulo de 3 materias.',
        [('¿Cuáles son las opciones de cursada?', ['Semana: martes de 19:00 a 22:00 h y jueves de 18:45 a 22:00 h.', 'Sábados de 9:00 a 14:00 h.']),
         ('¿Cuál es la duración de la carrera?', 'La Carrera de Liderazgo dura 3 años.'),
         ('¿Cuáles son los requisitos?', REQ_ADULT)],
        'https://misioninstituto.quinttos.com/index.php/inscripcion/online/liderazgo', 'media/pages/aula.mp4' if False else 'media/pages/emergente.mp4',
        STD_MODE_CARDS, 'media/pages/flyer-liderazgo.jpg'))

add('carrera-de-adoracion', 'Carrera de Adoración',
    'Entrenando ministros que, a través de la música y la adoración, lleven a la Iglesia a experimentar la Presencia de Dios.',
    *career('carrera-de-adoracion', 'Carrera de Adoración', 'Carrera de <em>Adoración</em>',
        'Manifestar la gloria de Dios a través de la música, con excelencia técnica e íntima relación con Él.',
        'media/pages/adoracion.mp4', 'Agosto 2026', '3 años', 'Presencial',
        'Excelencia musical, dones espirituales e intimidad con <em>Dios.</em>', [
            'El propósito de la carrera es capacitar a los estudiantes para manifestar la gloria de Dios a través de la música, con herramientas prácticas para el ministerio efectivo dentro del Cuerpo de Cristo.',
            'Sus objetivos: guiar a los estudiantes hacia una genuina y profunda relación con Dios, desarrollar excelencia técnica y musical, y despertar un espíritu de revelación, amor y sabiduría para guiar a otros a la intimidad con Jesús.',
            'A través de las materias teológicas y las prácticas ministeriales, el estudiante recibe recursos espirituales para fortalecer el rol y la excelencia de los equipos de alabanza de cada congregación.'],
        'Entrenando ministros que, a través de la música y la adoración, lleven a la Iglesia a experimentar la <em>Presencia de Dios.</em>',
        [('Módulo I', ['Experiencias con el Espíritu Santo', 'El despertar de la novia', 'Composición de Reino']),
         ('Módulo II', ['Liderazgo espiritual', 'Discipulado: el carácter del músico adorador', 'El rol de los músicos en los últimos tiempos']),
         ('Módulo III', ['Apocalipsis: la revelación de Jesús en los últimos tiempos', 'Pasión por su Presencia', 'Reyes y sacerdotes']),
         ('Módulo IV', ['Ministerio profético', 'Principios de alabanza y adoración', 'Dinámicas de adoración']),
         ('Módulo V', ['Daniel', 'Prácticas de intercesión', 'Discipulado en adoración']),
         ('Módulo VI', ['Restaurando los 5 ministerios en el Cuerpo de Cristo', 'Apocalipsis: la revelación de Jesús en los últimos tiempos', 'Adoración profética']),
         ('Opcional', ['Panorama bíblico']),
         ('Instrumentos', ['Canto', 'Piano', 'Guitarra', 'Bajo', 'Batería'])],
        SUBJ_NOTE,
        [('¿Cuáles son las opciones de cursada?', ['Semana: martes de 19:00 a 22:00 h y jueves de 18:45 a 22:00 h.', 'Sábados de 9:00 a 14:00 h.', 'Entrenamiento musical (opcional): sábados cada 15 días, de 14:45 a 16:00 h.']),
         ('¿Cuál es la duración de la carrera?', 'La Carrera de Adoración dura 3 años.'),
         ('¿Qué instrumentos puedo cursar?', 'Canto, piano, guitarra, bajo y batería.'),
         ('¿Cuáles son los requisitos?', REQ_ADULT)],
        'https://misioninstituto.quinttos.com/index.php/inscripcion/online/adoracion', 'media/pages/musica.mp4',
        STD_MODE_CARDS, 'media/pages/flyer-adoracion.jpg', quote_bg='media/pages/eventos.mp4'))

add('carrera-de-medios-audiovisuales', 'Carrera de Medios Audiovisuales',
    'Entrenando comunicadores del corazón de Dios que manifiesten los diseños del cielo en la tierra a través del arte digital.',
    *career('carrera-de-medios-audiovisuales', 'Carrera de Medios Audiovisuales', 'Medios <em>Audiovisuales</em>',
        'Comunicadores creativos y espirituales de ideas divinas a través del video, el diseño y la imagen.',
        'media/pages/medios.mp4', 'Marzo 2027', '2 años', 'Presencial',
        'Excelencia técnica y revelación espiritual para expresar los diseños del <em>cielo.</em>', [
            'Este programa brinda capacitación en medios audiovisuales, entrenando a las personas para que sean comunicadores creativos y espirituales de ideas divinas a través de expresiones artísticas en video, diseño e imagen.',
            'La creatividad es uno de los atributos que Dios legó a sus hijos y se ve reflejada en cada aspecto de su creación (Sal. 19). Dios quiere impartir diseños, planos, ideas e imágenes a esta generación.',
            'Los alumnos se capacitan en trabajos para redes sociales, presentaciones en video, comunicación de instituciones, eventos, congresos, packaging y artículos personalizados para comunicar ideas, presentar ministerios y promocionar proyectos.'],
        'Entrenando comunicadores del corazón de Dios que manifiesten los diseños del cielo en la tierra a través del <em>arte digital.</em>',
        [('Módulo I', ['Creatividad digital', 'Producción de video', 'El carácter de un comunicador']),
         ('Módulo II', ['Diseño de eventos', 'Realización de streaming', 'Fotografía']),
         ('Módulo III', ['Liderazgo práctico', 'Creatividad divina', 'Animación']),
         ('Módulo IV', ['Discipulado en medios', 'Mensajeros creativos', 'Producción audiovisual']),
         ('Ministeriales', ['Apocalipsis: la revelación de Jesús en los últimos tiempos', 'Ministerio profético', 'Liderazgo espiritual', 'Restaurando los 5 ministerios en el Cuerpo de Cristo', 'Experiencias con el Espíritu Santo'])],
        SUBJ_NOTE,
        [('¿Cuáles son las opciones de cursada?', 'Sábados de 8:30 a 14:00 h.'),
         ('¿Cuál es la duración de la carrera?', 'La Carrera de Medios Audiovisuales dura 2 años.'),
         ('¿Cuáles son los requisitos?', REQ_ADULT)],
        'https://misioninstituto.quinttos.com/index.php/inscripcion/online/mediosaudiovisuales', 'media/pages/eventos.mp4',
        STD_MODE_CARDS, 'media/pages/flyer-medios.jpg'))

add('carrera-generacion-emergente', 'Carrera Generación Emergente',
    'Entrenando adolescentes que manifiesten con creatividad el corazón de Dios a esta generación.',
    *career('carrera-generacion-emergente', 'Carrera Generación Emergente', 'Generación <em>Emergente</em>',
        'Despertar y activar adolescentes de 12 a 17 años en el poder y el carácter del Espíritu Santo.',
        'media/pages/emergente.mp4', 'Agosto 2026', '3 años', 'Presencial / Online',
        'Una generación que pone su mirada en <em>Cristo.</em>', [
            'En medio de un sistema caído que intenta llamar la atención de nuestra juventud, la Palabra de Dios afirma que se levantará una generación que pone su mirada en Cristo, conoce su plan y resplandece en integridad para guiar a otros en tiempos difíciles.',
            'Joel 2:28 profetiza un derramamiento del Espíritu sin precedentes con una característica maravillosa: la unidad generacional. Por eso sembramos, profetizamos, bendecimos y creemos en esta generación como Dios lo hace.',
            'En tres años, Generación Emergente ofrece materias ministeriales para sanar, restaurar, equipar y activar a cada adolescente, devocionales de intimidad con Jesús y materias para desarrollar sus talentos en el arte y los medios audiovisuales.'],
        'Entrenando adolescentes que manifiesten con creatividad el corazón de Dios a <em>esta generación.</em>',
        [('Materias', ['Evangelio del Reino', 'Apocalipsis: descubriendo la profecía de las profecías', 'El carácter de los hijos', 'Amistad con el Espíritu Santo', 'Vidas proféticas']),
         ('Opcional', ['Creatividad de Reino (medios audiovisuales)']),
         ('Instrumentos', ['Canto', 'Piano', 'Guitarra', 'Batería'])],
        SUBJ_NOTE,
        [('¿Cuáles son las opciones de cursada?', 'Presencial u online: miércoles de 18:00 a 20:40 h.'),
         ('¿Cuál es la duración de la carrera?', 'La Carrera Generación Emergente dura 3 años.'),
         ('¿Cuáles son los requisitos?', ['Tener entre 12 y 17 años', 'Tener aval pastoral de tu iglesia local']),
         ('¿Quiénes pueden cursar un instrumento musical?', 'Solo quienes cursan en modalidad presencial. Quienes cursan online tienen como materia práctica «Creatividad de Reino» (medios audiovisuales, fotografía y dibujo).'),
         ('¿Cuál es el WhatsApp de la carrera?', f'Para consultas de Generación Emergente: <a href="https://wa.me/5491125853791" {EXT} style="text-decoration:underline">+54 9 11 2585-3791</a>.')],
        'https://misioninstituto.quinttos.com/index.php/inscripcion/online/generacionemergente', 'media/pages/nuevagen.mp4',
        [('cal', 'Devocionales semanales', 'Adoración e intimidad con Jesús cada semana.'),
         ('book', 'Materia ministerial', 'Clases semanales de la materia ministerial.'),
         ('music', 'Instrumento musical', 'Clases cada 15 días (solo presencial).'),
         ('screen', 'Creatividad de Reino', 'Opcional, cada 15 días: medios, fotografía y dibujo.')],
        'media/pages/flyer-emergente.jpg'))

add('carrera-nueva-generacion', 'Carrera Nueva Generación',
    'Entrenando niños llenos del Espíritu Santo para que sean adoradores e intercesores en esta generación.',
    *career('carrera-nueva-generacion', 'Carrera Nueva Generación', 'Nueva <em>Generación</em>',
        'Niños de 6 a 12 años que adoran con sus vidas, sus instrumentos y sus capacidades, desde una identidad sana y definida por Dios.',
        'media/pages/nuevagen.mp4', 'Agosto 2026', '2 años', 'Presencial / Online',
        'Un corazón sensible que crece en amor por Dios y por el <em>prójimo.</em>', [
            'Este programa entrena niños que adoren con sus vidas y con la ayuda de sus instrumentos y capacidades, desde una identidad sana y definida por Dios.',
            'A través de dinámicas y clases acordes a su edad, los niños aprenden a adorar a Dios con su instrumento y principios de alabanza, adoración e intercesión para aplicarlos en sus iglesias locales.',
            'El objetivo es despertar a una generación de niños que crezcan en intimidad con Dios y llenura del Espíritu, ministrando con autoridad e intercediendo con poder.'],
        'Entrenando niños llenos del Espíritu Santo para que sean adoradores e intercesores en <em>esta generación.</em>',
        [('Materias', ['Ante la presencia del Rey', 'Conociendo al que ha de venir I', 'Conociendo al que ha de venir II', 'Las pasiones del corazón de Dios', 'Nuestro amigo el Espíritu Santo', 'Vidas proféticas']),
         ('Creativas', ['Canto (presencial)', 'Batería (presencial)', 'Guitarra (presencial)', 'Piano (presencial)', 'Danza (presencial)', 'Dibujo (presencial y online)'])],
        SUBJ_NOTE,
        [('¿Cuáles son las opciones de cursada?', 'Presencial u online: lunes de 18:00 a 20:15 h.'),
         ('¿Cuál es la duración de la carrera?', 'La Carrera Nueva Generación dura 2 años.'),
         ('¿Cuáles son los requisitos?', ['Tener entre 6 y 12 años', 'Tener aval de los padres y del liderazgo de la iglesia local', 'Estar escolarizados en primaria'])],
        'https://misioninstituto.quinttos.com/index.php/inscripcion/online/nuevageneracion', 'media/pages/emergente.mp4',
        [('cal', 'Devocionales', 'Adoración e intimidad cada 15 días.'),
         ('book', 'Materia ministerial', 'Clases cada 15 días.'),
         ('music', 'Materia creativa', 'Instrumento, danza o dibujo cada 15 días.')]))

add('carrera-ministerial-online', 'Carrera Ministerial Online',
    'Un sistema de entrenamiento digital para crecer integralmente y cumplir tu rol en el Cuerpo de Cristo, desde cualquier lugar.',
    *career('carrera-ministerial-online', 'Carrera Ministerial Online', 'Carrera Ministerial <em>Online</em>',
        'Entrénate semana a semana desde cualquier lugar del mundo, con flexibilidad de horarios y una cursada completamente online.',
        'media/opt-online.mp4', 'Agosto 2026', '3 años', 'Online',
        'Herramientas que transforman tu interior y te capacitan para tu <em>rol.</em>', [
            'La Carrera Ministerial Online es un sistema de entrenamiento digital que te permite crecer integralmente, dándote herramientas que transformarán tu interior y te capacitarán para cumplir con tu rol asignado en el Cuerpo de Cristo.',
            'El plan consta de 18 materias en 6 semestres consecutivos. Cada materia tiene 18 clases que se suben semanalmente a la plataforma.',
            'Está disponible para residentes en Argentina y el resto de las naciones. Los importes se expresan en dólares; para residentes en Argentina hay medios de pago locales y pago en pesos.'],
        'Entrénate semana a semana desde <em>cualquier lugar.</em>',
        [('Módulo I', ['Experiencias con el Espíritu Santo', 'La Iglesia de los últimos tiempos', 'Panorama bíblico del Antiguo Testamento']),
         ('Módulo II', ['Liderazgo espiritual', 'Panorama bíblico del Nuevo Testamento', 'Pasión por su Presencia']),
         ('Módulo III', ['Apocalipsis: la revelación de Jesús en los últimos tiempos', 'Pasión por su Presencia', 'Carácter de Reino']),
         ('Módulo IV', ['Ministerio profético', 'Daniel', 'La Gran Comisión']),
         ('Módulo V', ['Restaurando los cinco ministerios en el Cuerpo de Cristo', 'Los 150 capítulos de los últimos tiempos', 'Corazón pastoral']),
         ('Módulo VI', ['Apocalipsis: la revelación de Jesús en los últimos tiempos', 'La Iglesia gloriosa', 'Sanidad interior'])],
        'Se cursan 3 materias por cuatrimestre. Cada materia tiene 18 clases semanales en la plataforma.',
        [('¿Cuánto dura la carrera?', 'Tres años, con 3 materias por cuatrimestre.'),
         ('¿Hay alguna certificación?', 'Al finalizar recibirás un certificado emitido por el Centro de Entrenamiento Ministerial MiSion Instituto. Los entrenamientos tienen carácter de «diplomado»: no cuentan con acreditación oficial del Ministerio de Educación de Argentina ni otorgan créditos universitarios.'),
         ('¿Cuáles son los días y horarios?', ['Clase en vivo: martes 19:00 y sábados 12:00 (hora de Argentina).', 'Clases pregrabadas: se habilitan todos los sábados desde las 8:00 (hora de Argentina).']),
         ('¿Cuáles son los requisitos?', ['Tener aval pastoral de tu iglesia local', 'Ser mayor de 16 años', 'Ser miembro de una iglesia local']),
         ('¿Puedo cursar desde fuera de Argentina?', 'Sí. Los importes se expresan en dólares estadounidenses; para residentes en Argentina hay medios de pago locales y pago en pesos.')],
        'https://misioninstituto.quinttos.com/index.php/inscripcion/online/inscripcioncmo', 'media/opt-online.mp4',
        [('screen', 'Clases semanales', 'Cada materia en la plataforma virtual, a tu ritmo.'),
         ('users', 'Seguimiento personalizado', 'Acompañamiento a cada alumno de la carrera.'),
         ('cal', 'En vivo por Zoom', 'Clases quincenales con el Pr. Mariano Sennewald y el staff de MiSion.'),
         ('music', 'Devocional semanal', 'A través de YouTube (MiSion CEM).'),
         ('mail', 'Consultas académicas', 'En los comentarios de cada clase o por email.')],
        'media/pages/flyer-online.jpg', quote_bg='media/pages/lampara.mp4'))

# Internado: richer page
INT_INSCR = 'https://misioninstituto.quinttos.com/index.php/inscripcion/online/INTERNADO'
Y1 = ['Corazón pastoral', 'Discipulado intensivo', 'Panorama de los últimos tiempos', 'Experiencias con el Espíritu Santo', 'Panorama Antiguo Testamento I y II', 'Los 150 capítulos', 'Sanidad interior', 'Perspectiva pastoral', 'Ministerio profético', 'Restaurando los cinco ministerios', 'Principios de alabanza y adoración', 'Temperamentos transformados por el Espíritu', 'Apocalipsis: la revelación de Jesús en los últimos tiempos', 'Taller de lectura I', 'Prácticas de intercesión', 'Prácticas de justicia', 'Plus musical', 'Plus medios audiovisuales']
Y2 = ['Discipulado efectivo', 'Pasión por su Presencia', 'Perspectiva pastoral', 'Evangelismo sobrenatural', 'Panorama Nuevo Testamento', 'Sermón del monte', 'Los 150 capítulos', 'Apocalipsis: la revelación de Jesús en los últimos tiempos', 'Misión Global', 'Discipulado intensivo', 'Experiencias con el Espíritu Santo', 'Daniel', 'Taller de lectura II', 'Prácticas de intercesión', 'Prácticas de justicia', 'Plus musical', 'Plus medios audiovisuales']
Y3 = ['Discipulado intensivo', 'Liderazgo y proyecto', 'Discipulado Biblia Antiguo Testamento', 'Discipulado Biblia Nuevo Testamento', 'Los 150 capítulos', 'Cultura de Reino', 'Carácter', 'Isaías I y II', 'Apocalipsis: la revelación de Jesús en los últimos tiempos', 'Prácticas de intercesión', 'Prácticas de predicación', 'Familias sanas', 'Experiencias con el Espíritu Santo', 'Perspectiva pastoral', 'El despertar de la novia', 'Prácticas de justicia', 'Taller de lectura III', 'Plus musical', 'Plus medios audiovisuales']
add('carrera-internado', 'Internado Intensivo',
    'Tres años apartado para ser entrenado en un contexto de pasión por Dios, viviendo la cultura del Reino de forma práctica e intensiva.',
    hero_banner('carrera-internado', 'Internado Intensivo', 'Prepárate para <em>las naciones.</em>',
         'Para quienes anhelan apartarse para ser entrenados en un contexto de pasión por Dios, experimentando la cultura del Reino de forma práctica e intensiva.',
         'media/pages/flyer-internado.jpg', [('Inicio', 'Marzo 2026'), ('Duración', '3 años'), ('Modalidad', 'Presencial')],
         pill('Formulario de inscripción', INT_INSCR, True) + wa_btn('Hola, quiero información sobre el Internado Intensivo')),
    LIGHT(intro('El programa', 'Mensajeros del corazón de Dios para esta <em>generación.</em>', [
        'El programa intensivo está orientado a quienes desean ser líderes, mensajeros del corazón de Dios para esta generación, que manifiesten el Reino eterno en sus ciudades y naciones a través de la Iglesia en los últimos tiempos.',
        'El objetivo es que los estudiantes descubran su ministerio específico, activen sus dones y habilidades y se conviertan en agentes de transformación para su iglesia local, ciudades y naciones.',
        'La capacitación se desarrolla a nivel ministerial, técnico y espiritual, nutriendo siete pilares fundamentales del primero al tercer año.']),
        keyfacts([('clock', 'Duración', '3', 'años', '10 meses por módulo anual'), ('book', 'Plan de estudio', '54', 'materias', 'Organizadas en 7 pilares'), ('cal', 'Próximo inicio', 'Marzo 2026', '', 'Inscripciones abiertas'), ('home', 'Modalidad', 'Internado', '', 'Presencial, con hospedaje')]),
        pillars(PILLARS), aria='El programa'),
    quote('Cuando Dios desea realizar algo grande con una vida, lo primero que hace es alejarla de su contexto y <em>rutina.</em>', '¿Por qué un internado?', 'media/pages/lampara.mp4'),
    DARK(split('Abraham, Moisés, David: todos fueron llevados al <em>desierto.</em>', [
            'Dios planificó hacer de Abraham una gran nación y le pidió que dejara su tierra. Quería formar un libertador en Moisés y antes lo sacó de su zona de comodidad. Llevó a David al desierto para procesarlo, ungirlo y transformarlo en líder, guerrero y adorador.',
            'El internado es un espacio para que te encuentres con Dios, actives tu propósito, expandas tu visión y vuelvas a tu tierra como un hijo de Dios que manifestará su Reino eterno en las naciones.',
            '¡Una aventura con Dios que afectará el resto de tu vida!'], 'media/pages/mesa.jpg' if False else 'media/pages/contacto.mp4', badge='La mies es mucha'),
         head('Modalidad de estudio', 'Formar el corazón y el carácter <em>ministerial.</em>',
              'El internado está dirigido a personas que residen fuera de Buenos Aires.'),
         spot_cards([('book', 'Clases ministeriales', 'Junto a devocionales de adoración y comunión con el Espíritu Santo.'),
                ('heart', 'Disciplinas espirituales', ['Intercesión', 'Ayuno', 'Evangelismo', 'Compasión']),
                ('users', 'Discipulado y tutorías', 'Discipulados y tutorías intensivas para formar el corazón y el carácter.'),
                ('home', 'Vida en residencia', 'Los solteros viven en residencias con alumnos del mismo sexo; los matrimonios, de forma independiente, con los mismos programas.')], '#8f7dff'),
         head('Plan de estudio', 'Tres años de entrenamiento <em>progresivo.</em>',
              'Primer año: bases y fundamentos. Segundo: profundizar y servir. Tercero: unificar todo lo aprendido y crear proyectos para tu iglesia local.'),
         modules([('Primer año', Y1), ('Segundo año', Y2), ('Tercer año', Y3)], SUBJ_NOTE),
         head('Categorías de alumnos', 'Un lugar para cada <em>etapa.</em>'),
         cards([('users', 'Solteros', ['Edad: 18 a 35 años', 'Hospedaje en residencias en MiSion', 'Alimentación por cuenta propia']),
                ('users', 'Solteros mayores', ['Edad: 36 a 45 años', 'Hospedaje y alimentación por cuenta propia']),
                ('heart', 'Matrimonios', ['Edad: hasta 45 años', 'Hospedaje y alimentación por cuenta propia'])]),
         head('Preguntas frecuentes', 'Lo que necesitas <em>saber.</em>'),
         faq([('¿Cuáles son los días de cursada?', 'De lunes a viernes, jornada completa.'),
              ('¿Qué otras actividades hay durante la semana?', ['Evangelismo en plazas, calles y trenes', 'Servicio comunitario en un comedor y en un hogar de niños', 'Participación en el cuarto de oración Betania', 'Ayudantías en las carreras de niños, adolescentes y ministerial online', 'Servicio en las distintas áreas de MiSion', 'Reunión de jóvenes o matrimonios']),
              ('¿Cuáles son los requisitos?', ['Tener aval pastoral de tu iglesia local', 'Ser miembro activo de tu congregación', 'Tener entre 18 y 45 años'])]),
         cta('Internado 2026', 'En el próximo capítulo, apareces <em>tú.</em>', 'Dios sigue escribiendo su historia en la tierra. Un proceso en el que cada persona es restaurada, encendida, activada y enviada.', 'media/pages/eventos.mp4',
             pill('Formulario de inscripción', INT_INSCR, True) + wa_btn('Hola, quiero inscribirme en el Internado')),
         related('carrera-internado.html'), aria='Modalidad'))

# ================================================================ EVENTOS / CAMPUS / CONTACTO
EVENTS = [('media/pages/evento-icea.jpg', 'Congreso', 'Intimidad con el <em>Amado</em>', 'Una convocatoria para todo el Cuerpo de Cristo, en la que año a año miles de personas de diferentes lugares experimentan encuentros con Dios que han afectado sus vidas, iglesias, ciudades y naciones.', 'https://intimidadconelamado.com/', 'Inscríbete'),
          ('media/pages/evento-eps.jpg', 'Conferencia profética', 'Jesús, el Placer <em>Superior</em>', 'Una conferencia en la que buscamos con pasión el corazón de Jesús, con profundos tiempos de intimidad y adoración.', 'https://www.gi-jeps.com/jeps', 'Más información'),
          ('media/pages/evento-gen.jpg', 'Entrenamiento intensivo', 'Generación <em>Inconmovible</em>', 'Cuatro días apartados para ser capacitado, entrenado y activado en los planes supremos de Dios, con clases de revelación bíblica, adoración y ministración, enfocados en los últimos tiempos.', 'https://www.gi-jeps.com/', 'Más información')]

CHECK = '<svg class="ck" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="10" cy="10" r="8"/><path d="M6.6 10.2l2.3 2.3 4.5-4.8"/></svg>'
def chip(ic, t): return f'<span class="f24-chip">{IC[ic]}{E(t)}</span>'
def mq(chips, dur, rev=False):
    grp = '<div class="g">' + ''.join(chip(i, t) for i, t in chips) + '</div>'
    return f'<div class="f24-mq{" rev" if rev else ""}" style="--duration:{dur}s">{grp * 4}</div>'
def f24_body(kind, title, p, bullets, href, btn, d='l'):
    bl = ''.join(f'<li class="rv f{d}" style="--dl:{.18 + k * .1:.2f}s">{CHECK}<p><b>{E(t)}:</b> {E(x)}</p></li>' for k, (t, x) in enumerate(bullets))
    return (f'<div class="f24-txt"><div class="rv f{d}"><span class="f24-kind">{kind}</span><h3>{title}</h3><p>{p}</p></div>'
            f'<ul>{bl}</ul><a class="ct-btn dark rv f{d}" style="--dl:.4s" href="{href}" {EXT}>{btn} {ARROW}</a></div>')
F24_ROW1 = (f'<article class="f24-row"><div class="f24-media rv fl"><img src="media/pages/adoracion.jpg" alt="Adoración en un congreso de MiSion" loading="lazy"><div class="veil"></div>'
            f'<div class="f24-mqs">{mq([("heart","Intimidad"),("music","Adoración"),("book","Palabra"),("users","Iglesias"),("pin","Naciones")], 22)}'
            f'{mq([("users","Pastores"),("music","Músicos"),("users","Jóvenes"),("heart","Familias")], 17, True)}'
            f'{mq([("clock","Oración"),("heart","Ministración"),("book","Enseñanza"),("pin","Ciudades")], 24)}</div></div>'
            + f24_body('Congreso', 'Intimidad con el <em>Amado</em>', 'Una convocatoria para todo el Cuerpo de Cristo, en la que año a año miles de personas de diferentes lugares experimentan encuentros con Dios.',
                       [('Para todo el Cuerpo de Cristo', 'pastores, líderes, jóvenes y familias de distintas iglesias y ciudades.'),
                        ('Encuentros que transforman', 'experiencias con Dios que han afectado vidas, iglesias, ciudades y naciones.')],
                       'https://intimidadconelamado.com/', 'Inscríbete', 'r') + '</article>')
F24_ROW2 = ('<article class="f24-row rev">' + f24_body('Conferencia profética', 'Jesús, el Placer <em>Superior</em>', 'Una conferencia en la que buscamos con pasión el corazón de Jesús, con profundos tiempos de intimidad y adoración.',
                       [('Pasión por Jesús', 'un tiempo apartado para conocer y amar más profundamente Su corazón.'),
                        ('Intimidad y adoración', 'largos tiempos de adoración, oración y ministración del Espíritu Santo.')],
                       'https://www.gi-jeps.com/jeps', 'Más información', 'l')
            + '<div class="f24-media rv fr"><img src="media/pages/lampara.jpg" alt="" loading="lazy"><div class="veil"></div>'
            '<div class="f24-ui"><div class="tabs"><span>' + IC['music'] + 'Adoración</span><span>' + IC['heart'] + 'Intimidad</span><span>' + IC['book'] + 'Profecía</span></div>'
            '<a class="f24-poster" href="https://www.gi-jeps.com/jeps" ' + EXT + '><img src="media/pages/evento-eps.jpg" alt="Afiche de Jesús, el Placer Superior" loading="lazy"><span class="t"><small>Conferencia profética</small><b>Jesús, el Placer Superior</b></span><span class="go">' + ARROW + '</span></a></div></div></article>')
F24_ROW3 = (f'<article class="f24-row"><div class="f24-media rv fl"><img src="media/pages/emergente.jpg" alt="Jóvenes en un entrenamiento de MiSion" loading="lazy"><div class="veil"></div>'
            f'<div class="f24-mqs">{mq([("cal","4 días"),("book","Revelación bíblica"),("music","Adoración"),("heart","Ministración")], 20)}'
            f'{mq([("clock","Últimos tiempos"),("users","Nueva generación"),("pin","Activación")], 16, True)}'
            f'{mq([("book","Clases"),("users","Comunidad"),("heart","Intimidad"),("cal","Entrenamiento")], 23)}</div></div>'
            + f24_body('Entrenamiento intensivo', 'Generación <em>Inconmovible</em>', 'Cuatro días apartados para ser capacitado, entrenado y activado en los planes supremos de Dios.',
                       [('Cuatro días apartados', 'clases de revelación bíblica, adoración y ministración.'),
                        ('Enfocado en los últimos tiempos', 'para entender los planes de Dios y ser activado en ellos.')],
                       'https://www.gi-jeps.com/', 'Más información', 'r') + '</article>')
F24 = ('<section class="light f24" id="eventos" aria-label="Congresos"><div class="f24-in">'
       '<div class="f24-head"><span class="f24-badge rv">Próximas convocatorias</span><h2 class="rv" style="--dl:.1s">Encuentros que afectan <em>naciones.</em></h2>'
       '<p class="rv" style="--dl:.2s">Congresos y conferencias para activar y afirmar la visión del Instituto, en ambientes de intimidad, adoración y revelación.</p></div>'
       + F24_ROW1 + F24_ROW2 + F24_ROW3 + '</div></section>')


GI_TICKETS = 'https://misioneventos.fint.app/eventos/gi-jeps-2027ext'
GI_INC = ['Clases de revelación bíblica', 'Adoración y ministración', 'Talleres intensivos', 'Cuarto de oración Betania', 'Cuartos proféticos', 'Certificado de finalización']
GI = (f'''<section class="gi gi-fly" id="gi" aria-label="Próximo entrenamiento: Generación Inconmovible">
  <div class="gi-in">
    <div class="gi-head rv"><span class="gi-kick">Próximo entrenamiento</span><span class="gi-when">22.02 al 27.02 · Bs. As., Argentina</span></div>
    <figure class="gi-poster pg-wipe wide">
      <img src="media/pages/gi-flyer.webp" width="1333" height="750" loading="lazy" alt="La lluvia tardía, Santiago 5:7. Generación Inconmovible, semana de entrenamiento intensivo en los últimos tiempos, y conferencia profética Jesús el Placer Superior. Del 22 al 27 de febrero, Buenos Aires, Argentina.">
    </figure>
    <div class="gi-bar rv" style="--dl:.15s">
      <div class="gi-count" data-countdown="2027-02-22T09:00:00-03:00" role="timer" aria-label="Cuenta regresiva para Generación Inconmovible">
        <div class="u"><b data-u="d">--</b><small>Días</small></div><div class="u"><b data-u="h">--</b><small>Horas</small></div><div class="u"><b data-u="m">--</b><small>Min</small></div><div class="u"><b data-u="s">--</b><small>Seg</small></div>
        <p class="done" hidden>¡El entrenamiento ya comenzó!</p>
      </div>
      <div class="gi-ctas"><a class="gi-btn" href="{GI_TICKETS}" {EXT}>Entradas</a><a class="gi-link" href="https://www.gi-jeps.com/" {EXT}>Más información {ARROW}</a></div>
    </div>
  </div>
</section>''')

add('eventos', 'Eventos',
    'Congresos y conferencias de MiSion: Intimidad con el Amado, Jesús el Placer Superior y Generación Inconmovible.',
    hero([('Eventos', None)], 'Congresos y <em>conferencias.</em>',
         'Cada jornada, congreso y actividad es parte del entrenamiento en ambientes de intimidad, adoración, enseñanza y revelación.',
         'media/pages/eventos.mp4', ctas=pill('Próximo: Generación Inconmovible', '#gi') + pill('Ver congresos', '#eventos', ghost=True)),
    GI,
    F24)

TIERS_USD = [('25', 'https://buy.stripe.com/5kQfZgaeR8zg6rcgRk8Ra0f'), ('50', 'https://buy.stripe.com/eVq4gygDf7vc2aW30u8Ra0g'), ('100', 'https://buy.stripe.com/bJe6oG3Qt3eW8zk0Sm8Ra0h')]
TIERS_ARS = [('40.000', 'https://www.mercadopago.com.ar/subscriptions/checkout?preapproval_plan_id=112830f424bb481bbc1460167def0abf'), ('75.000', 'https://www.mercadopago.com.ar/subscriptions/checkout?preapproval_plan_id=35c015445f354917979d78a2a0f5e0a4'), ('150.000', 'https://www.mercadopago.com.ar/subscriptions/checkout?preapproval_plan_id=8ed024541f7840eaa76211ae0bbb4bd8')]
tiers = lambda rows, cur: '<div class="tiers">' + ''.join(f'<a class="tier" href="{u.replace("&", "&amp;")}" {EXT}><b>{"$" if cur == "USD" else ""}{v}</b><span>{cur} / mes</span></a>' for v, u in rows) + '</div>'

CAMPUS_URL = 'https://misioninstituto.com/campus/'
CAMPUS_VIDEO = 'https://misioninstituto.com/wp-content/uploads/2026/09/FINAL-CAMPUS.mp4'
PHASES = [('Compra de terreno', '', 7, 'ok'), ('Etapa 1 · Bases y estructura general', 'Enero a diciembre de 2025', 11, 'ok'),
          ('Etapa 2 · Auditorio principal, frente y espacios comunitarios', 'Enero de 2026 a febrero de 2028', 40, 'now'),
          ('Etapa 3 · Aulas, oficinas y estacionamiento', 'Desde marzo de 2029', 42, 'next')]
LOG = [('Enero a marzo 2025', ['Se preparó el suelo de todo el perímetro a construir.', 'Se realizaron y hormigonaron 64 bases para sostener todo el edificio.', 'Se instalaron las cloacas y cañerías de desagüe.', 'Se asignaron los conductos para las redes de incendio.', 'Se completaron los encadenados.', 'Se hormigonó el 100% del piso de todo el edificio.']),
       ('Abril a septiembre 2025', ['Columnas, vigas, losetas y losa maciza de las losas 1, 2 y 3 del frente del edificio.', 'Instalación del portón de ingreso al predio.', 'Construcción de oficina administrativa, vestuarios, comedor y obrador de materiales.']),
       ('Octubre a noviembre 2025', ['Columnas, vigas y losa maciza de la losa 1: aulas, auditorio principal, oficinas y baños.', 'Escalera sobre el hall de la cafetería en planta baja.']),
       ('Diciembre 2025', ['Columnas y vigas de la losa 2 del auditorio principal, incluidas las gradas.', 'Losa de apoyo para los tanques de agua (terraza, frente del edificio).', 'Escalera principal hacia el auditorio.'])]
ST = {'ok': 'Completado', 'now': 'En curso', 'next': 'Próximamente'}
done_pct = sum(w for *_, w, st in PHASES if st == 'ok')
seg = ''.join(f'<i class="{st}" style="--w:{w}%" title="{E(t)}: {w}%"></i>' for t, _, w, st in PHASES)
rows = ''.join(f'<li class="cp-ph {st} rv" style="--dl:{i*.07:.2f}s"><span class="cp-dot">{IC["check"] if st == "ok" else i}</span><div class="cp-t"><b>{E(t)}</b>{f"<small>{E(d)}</small>" if d else ""}</div><span class="cp-st">{ST[st]}</span><span class="cp-w">{w}<i>%</i></span></li>' for i, (t, d, w, st) in enumerate(PHASES))
logs = ''.join(f'<details class="cp-log"{" open" if i == len(LOG) - 1 else ""}><summary><span>{E(t)}</span><i>{len(items)} avances</i></summary><ul>' + ''.join(f'<li>{E(x)}</li>' for x in items) + '</ul></details>' for i, (t, items) in enumerate(LOG))
CAMPUS_PROGRESS = (head('Progreso de obra', 'Piedra sobre piedra, la obra <em>avanza.</em>', 'Cada etapa representa una parte del total del proyecto.').replace('<div class="pg-head">', '<div class="pg-head" id="progreso">') +
    f'''<div class="cp">
  <div class="cp-sum rv"><div class="cp-big"><span class="num" data-to="{done_pct}">{done_pct}<i>%</i></span><small>del proyecto completado</small></div><div class="cp-bar" role="img" aria-label="{done_pct}% del proyecto completado; etapa 2 en curso">{seg}</div><div class="cp-key"><span><i class="ok"></i>Completado</span><span><i class="now"></i>En curso</span><span><i class="next"></i>Próximamente</span></div></div>
  <ol class="cp-list">{rows}</ol>
  <div class="cp-logs rv"><h3>Bitácora de obra</h3>{logs}</div>
  <p class="cp-src rv">Datos del proyecto publicados en <a href="{CAMPUS_URL}" {EXT}>misioninstituto.com/campus</a>. <a href="{CAMPUS_VIDEO}" {EXT}>Ver el video del proyecto {ARROW}</a></p>
</div>''')

add('campus', 'Nuevo Campus',
    'El nuevo campus de MiSion: un lugar para hospedar la Presencia de Dios y formar a más mensajeros para la Gran Comisión.',
    hero([('Campus', None)], 'Mensajeros fieles para la <em>Gran Comisión.</em>',
         'Estamos edificando un nuevo campus para recibir y formar integralmente a más personas, y preparar el camino del regreso del Señor.',
         'media/pages/campus.mp4', chips=[('Terreno', '2921 m²'), ('Etapa actual', '2 de 3')], ctas=pill('Sé parte', '#aportar') + pill('Ver el video del proyecto', CAMPUS_VIDEO, True, ghost=True)),
    LIGHT(intro('Visión', 'Rogar no es solo orar: es invertir nuestra vida en preparar a los <em>mensajeros.</em>', [
        'El Señor dijo que roguemos al Padre para que envíe obreros a la mies. Para nosotros, rogar es también trabajar e invertir nuestra vida en preparar a los mensajeros que van a llenar Latinoamérica del conocimiento de la gloria del Señor, y que irán a Medio Oriente, a Israel y a los países árabes.',
        'En estos veintiún años hemos entrenado y enviado miles de obreros a las naciones, formados de manera integral según el diseño de los cinco ministerios de Efesios 4.',
        'Hoy nuestra capacidad no alcanza para acoger a todas las personas que desean entrenarse aquí. Por eso dijimos que sí a la edificación de un campus.']),
        head('Este campus contará con', 'Espacios diseñados para entrenar a esta <em>generación.</em>'),
        '<div class="pg-big pg-stagger">' + ''.join(f'<div class="big"><div class="num" data-to="{n}" data-pre="+">+{n}</div><small>{t}</small></div>' for n, t in [('2000', 'Personas en el auditorio'), ('600', 'Personas en aulas'), ('300', 'Personas en aulas más pequeñas')]) + '</div>',
        cards([('home', 'Oficinas', 'Un sector dedicado al equipo de MiSion.'), ('book', 'Lugares de estudio', 'Espacios para leer, estudiar y preparar.'), ('heart', 'Cafetería', 'Un lugar de encuentro y comunión.'), ('clock', 'Casa de oración 24/7', 'Las instalaciones actuales quedarán destinadas por completo a la oración.')]),
        aria='Visión'),
    quote('Un lugar de refugio y renovación espiritual para las <em>naciones.</em>', 'Isaías 56:6-7', 'media/pages/campus-aereo.jpg'),
    DARK(split('Inmersos en su <em>historia.</em>', [
            'Este nuevo lugar tendrá como propósito principal hospedar su Presencia: un refugio y espacio de renovación para las naciones, y un lugar donde recibir y formar integralmente a un mayor número de personas.',
            'Creemos que este despertar se debe a que somos parte de la generación que verá la segunda venida de Jesús.'], 'media/pages/campus-obra.jpg', badge='En construcción'),
         CAMPUS_PROGRESS,
         head('Sé parte de este sueño de Dios', 'Cada aporte es una piedra <em>fundamental.</em>', 'Una inversión en el establecimiento y avance del Reino de Dios (Mt. 6:19-21).').replace('<div class="pg-head">', '<div class="pg-head" id="aportar">'),
         f'''<div class="pg-give pg-stagger">
<article class="give"><span class="flag">Suscripción mensual · Stripe</span><h3>En dólares</h3><p>Elige un aporte mensual.</p>{tiers(TIERS_USD, 'USD')}</article>
<article class="give"><span class="flag">Suscripción mensual · Mercado Pago</span><h3>En pesos argentinos</h3><p>Elige un aporte mensual.</p>{tiers(TIERS_ARS, 'ARS')}</article>
<article class="give feat"><span class="flag">Aporte único</span><h3>Donación libre</h3><p>Dona el monto que desees, en dólares o en pesos.</p><div class="acts"><a class="pill" href="https://buy.stripe.com/8wM14DaebeKpgZG4gr" {EXT}>Dólares · Stripe {ARROW}</a><a class="gbtn glass" href="https://link.mercadopago.com.ar/misioncem" {EXT}>Pesos · Mercado Pago</a></div></article>
</div>''',
         cta('Nuevo Campus', '¡Sé parte de su <em>historia!</em>', 'Si quieres más información sobre donaciones o modalidades de pago, será una honra ponernos en contacto contigo.', 'media/pages/eventos.mp4',
             wa_btn('Hola, quiero información para aportar al nuevo campus', ghost=False, label='Hablar con el equipo') + pill('Otras formas de donar', 'donaciones.html', ghost=True))))

CHEV = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M7.5 4.5 13 10l-5.5 5.5"/></svg>'
CHANNELS = [('wa', 'WhatsApp', '+54 9 11 7606-0023', f'{WA}Hola,%20quiero%20información%20sobre%20MiSion', True),
            ('phone', 'Teléfono', '+54 11 4290-0000', 'tel:+541142900000', False),
            ('mail', 'Email', 'info@misioninstituto.com', 'mailto:info@misioninstituto.com', False),
            ('pin', 'Dirección', 'Benavidez 280, Monte Grande', 'https://maps.google.com/?q=Benavidez+280,+Monte+Grande,+Buenos+Aires', True)]
chan = ''.join(f'<a class="ct-ch" href="{u}"{" " + EXT if x else ""}><span class="ic">{IC[i]}</span><span class="tx"><small>{l}</small><b>{v}</b></span><span class="go">{CHEV}</span></a>' for i, l, v, u, x in CHANNELS)
add('contacto', 'Contacto',
    'Consultá toda la información sobre las carreras, cursos, congresos y más.',
    f'''<section class="light ct" aria-label="Contacto">
  <div class="ct-grid">
    <div class="ct-panel">
      <form class="ct-form" id="cform" novalidate>
        <div class="crumbs ct-crumbs" role="navigation" aria-label="Ruta"><a href="index.html">Inicio</a><i></i><span>Contacto</span></div>
        <h1 class="rv bin">Escríbenos</h1>
        <p class="ct-sub rv bin" style="--dl:.06s">Consultas sobre carreras, cursos, congresos y más. Te respondemos en menos de 48 horas hábiles.</p>
        <div class="ct-quick rv bin" style="--dl:.12s">
          <a class="ct-btn" href="{WA}Hola,%20quiero%20información%20sobre%20MiSion" {EXT}><span class="wa-ic">{IC['wa']}</span>WhatsApp</a>
          <a class="ct-btn" href="tel:+541142900000">{IC['phone']}Llamar</a>
        </div>
        <div class="ct-or rv bin" style="--dl:.16s"><i></i>o por email<i></i></div>
        <div class="ct-fields rv bin" style="--dl:.2s">
          <div class="ct-two">
            <label class="ct-fld"><span>Nombre</span><input class="ct-in" name="nombre" required autocomplete="given-name" placeholder="Tu nombre"></label>
            <label class="ct-fld"><span>Apellido</span><input class="ct-in" name="apellido" autocomplete="family-name" placeholder="Tu apellido"></label>
          </div>
          <label class="ct-fld"><span>Email</span><input class="ct-in" name="email" type="email" required autocomplete="email" placeholder="email@ejemplo.com"></label>
          <div class="ct-two">
            <label class="ct-fld"><span>Nacionalidad</span><input class="ct-in" name="pais" autocomplete="country-name" placeholder="Argentina"></label>
            <label class="ct-fld"><span>Consulta sobre</span><select class="ct-in" name="tema"><option value="">Elige una opción</option><option>Carreras presenciales</option><option>Internado Intensivo</option><option>Carrera Online</option><option>Cursos Online</option><option>Congresos / Conferencias</option><option>Otros</option></select></label>
          </div>
          <label class="ct-fld"><span>Mensaje</span><textarea class="ct-in" name="mensaje" required rows="4" placeholder="¿En qué podemos ayudarte?"></textarea></label>
          <label class="ct-check"><span class="box"><input type="checkbox" name="novedades"><svg viewBox="0 0 12 12" fill="none" aria-hidden="true"><path d="M3 6.2 5 8.1 9 3.9" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></span><span>Quiero recibir novedades sobre carreras, congresos y eventos de MiSion.</span></label>
          <button class="ct-submit" type="submit">Enviar mensaje</button>
          <p class="ct-note">Se abrirá tu aplicación de correo con el mensaje listo para info@misioninstituto.com.</p>
          <div class="ct-sent" id="ct-sent" hidden role="status"><b>Tu mensaje está listo.</b><p>Si no se abrió tu correo, cópialo y envíalo a <strong>info@misioninstituto.com</strong>, o mándalo por WhatsApp.</p><div class="acts"><button class="ct-btn" type="button" id="ct-copy">Copiar mensaje</button><a class="ct-btn" id="ct-wa" href="#" {EXT}>Enviar por WhatsApp</a></div></div>
        </div>
      </form>
    </div>
    <div class="ct-art">
      <div class="ct-flutes" data-flutes="26" data-src="media/pages/adoracion.jpg" aria-hidden="true"></div>
      <div class="ct-shade" aria-hidden="true"></div>
      <div class="ct-art-c">
        <div class="ct-who rv bin"><img src="media/mision-logo-blanco.png" alt="MiSion" width="113" height="24"><i></i><small>Entrenando desde 2003</small></div>
        <blockquote class="rv bin" style="--dl:.12s">«Entrenando hijos e hijas de Dios para manifestar el Reino eterno en las naciones.»</blockquote>
      </div>
      <div class="ct-card rv bin" style="--dl:.22s">
        <div class="bar"><i></i><i></i><i></i><span>misioninstituto.com/contacto</span></div>
        <div class="list">{chan}</div>
      </div>
    </div>
  </div>
  <div class="ct-map rv">
    <svg class="streets" viewBox="0 0 1200 340" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><g class="thin"><path d="M-120 -20 L-30 380"/><path d="M-2 -20 L88 380"/><path d="M116 -20 L206 380"/><path d="M234 -20 L324 380"/><path d="M352 -20 L442 380"/><path d="M470 -20 L560 380"/><path d="M588 -20 L678 380"/><path d="M706 -20 L796 380"/><path d="M824 -20 L914 380"/><path d="M942 -20 L1032 380"/><path d="M1060 -20 L1150 380"/><path d="M1178 -20 L1268 380"/><path d="M1296 -20 L1386 380"/><path d="M-20 20 L1300 -40"/><path d="M-20 94 L1300 34"/><path d="M-20 168 L1300 108"/><path d="M-20 242 L1300 182"/><path d="M-20 316 L1300 256"/><path d="M-20 390 L1300 330"/></g><path class="ave" d="M-20 250 C 300 210, 520 230, 760 150 S 1100 60, 1240 40"/><path class="ave" d="M610 -20 L700 380"/></svg>
    <div class="pin" aria-hidden="true"><span></span></div>
    <div class="ct-addr"><small>Dónde estamos</small><b>Benavidez 280</b><span>Monte Grande, Buenos Aires, Argentina</span>
      <div class="acts"><a class="ct-btn dark" href="https://www.google.com/maps/search/?api=1&amp;query=Benavidez+280,+Monte+Grande,+Buenos+Aires" {EXT}>Abrir en Google Maps</a><a class="ct-btn" href="https://www.google.com/maps/dir/?api=1&amp;destination=Benavidez+280,+Monte+Grande,+Buenos+Aires" {EXT}>Cómo llegar</a></div></div>
  </div>
</section>''')

# Campus lives on the approved official page: campus.html only forwards there.
PAGES['campus'] = f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Campus — MiSion Instituto</title><meta http-equiv="refresh" content="0; url={CAMPUS_URL}"><style>body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#0a0a0a;color:#fff;font:16px/1.5 Inter,system-ui,sans-serif;text-align:center}}a{{color:#fff}}</style></head><body><p>Te llevamos a la página del Nuevo Campus…<br><a href="{CAMPUS_URL}" target="_blank" rel="noopener">Abrir misioninstituto.com/campus</a></p></body></html>'''

_ix = ROOT / 'index.html'; _t = _ix.read_text(encoding='utf-8')
_t = re.sub(r'(<footer id="oficinas">.*?</footer>|<div class="cf-wrap" id="oficinas">.*?</footer>\n</div>)', lambda m: FOOTER, _t, count=1, flags=re.S)
_ix.write_text(_t, encoding='utf-8')

for slug, htmltext in PAGES.items():
    (ROOT / f'{slug}.html').write_text(htmltext, encoding='utf-8')
    print('wrote', slug + '.html', len(htmltext))
