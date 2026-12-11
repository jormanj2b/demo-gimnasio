# Genera las páginas HTML de FORJA v4 (ES/EN): inicio, portal y gestión.
import os, html
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
V = '4'
SITE = 'https://jormanbravo.com/demo-gimnasio/'

T = {
 'es': dict(
  skip='Saltar al contenido',
  demo='Demo de portafolio · FORJA es un gimnasio ficticio.<span class="more"> Reservas, precios y perfiles son de ejemplo.</span>',
  demo_link='Hecho por JB Studios', studio='https://jormanbravo.com/',
  nav=[('programas','Programas'),('horarios','Horarios'),('planes','Planes')],
  ids=dict(programas='programas',horarios='horarios',planes='planes',prueba='prueba',instalaciones='instalaciones',inicio='inicio'),
  portal='Mi portal', admin='Gestión (demo)', menu_open='Abrir menú', menu_close='Cerrar menú', nav_label='Navegación principal',
  cta='Semana gratis', other='EN', other_name='English',
  title='FORJA · Gimnasio de fuerza y entrenamiento funcional en Houston (demo)',
  desc='Clases de fuerza, funcional y movilidad en grupos de máximo 12 personas, con la primera semana gratis. Demo de sitio web para gimnasios hecha por JB Studios.',
  og_title='FORJA · Forja tu propia fuerza',
  hero_eyebrow='<b>East End</b> · Houston, TX',
  h1='Forja tu propia fuerza.',
  hero_lead='Clases de 50 minutos con un entrenador y un máximo de 12 personas. La primera semana es gratis.',
  hero_btn1='Reservar semana gratis', hero_btn2='Ver horarios',
  next_tag='Próxima clase', next_title='Lunes · 17:30 Funcional', next_meta='Laura Méndez · quedan 5 plazas',
  hero_alt='Una mujer entrena con kettlebell mientras su entrenador la observa en una nave con portón abierto',
  about_eyebrow='Quiénes somos',
  about_h2='Un gimnasio de barrio <span class="dim">con método.</span>',
  about_lead='Entrenamos en una antigua nave del East End. Cada clase sigue un plan por bloques y el entrenador corrige tu técnica mientras entrenas.',
  stats=[('12','','personas máx. por clase'),('50','<em>min</em>','por sesión'),('5:30','','primera clase'),('7','<em>días</em>','de prueba gratis')],
  prog_eyebrow='Programas',
  prog_h2='Cuatro programas. <span class="dim">Elige cómo entrenar.</span>',
  prev='Programa anterior', nextp='Programa siguiente',
  programs=[
   ('fuerza','Fuerza','Barra, discos y técnica.',['Todos los niveles','Fuerza'],'Sentadilla, peso muerto y press con cargas que suben poco a poco. El entrenador ajusta el peso contigo en cada serie.','Mujer preparada bajo una barra con discos en un rack de sentadilla'),
   ('funcional','Funcional','Cuerdas, remo y kettlebell.',['Intensidad alta','Circuitos'],'Circuitos cortos que suben el pulso y trabajan todo el cuerpo. Sales cansado y sin haber tocado una máquina complicada.','Cuerdas de batalla en el suelo de un gimnasio con luz de ventana'),
   ('movilidad','Movilidad 40+','Caderas, hombros y espalda.',['Suave','Ideal para empezar'],'Para quien vuelve a entrenar o pasa el día sentado. Trabajamos rango de movimiento y control, sin saltos.','Dos mujeres estirando sobre esterillas en una sala luminosa'),
   ('express','Express 30','Media hora al mediodía.',['30 minutos','Mediodía'],'Calentamiento, un bloque principal y estiramiento. Pensada para entrenar en la pausa del almuerzo.','Primer plano de manos sujetando una barra con discos antes de levantarla'),
  ],
  see_times='Ver horarios',
  sch_eyebrow='Horarios',
  sch_h2='Elige un día. <span class="dim">Reserva tu plaza.</span>',
  sch_lead='Agenda de ejemplo. La reserva se guarda solo en este navegador y la puedes cancelar desde Mi portal.',
  week='Esta semana', agenda='Clases del día', program_label='Programa',
  filter_opts=[('all','Todos'),('0','Fuerza'),('1','Funcional'),('2','Movilidad 40+'),('3','Express 30'),('4','Equipos')],
  my_bookings='Ver mis reservas',
  space_eyebrow='El espacio',
  space_h2='Una sola nave. <span class="dim">Tres zonas de trabajo.</span>',
  space_title='Hecho para moverte',
  zones=['Fuerza','Acondicionamiento','Movilidad'], zones_label='Zonas del gimnasio',
  zone_text='Racks, barras y discos. Aquí haces el trabajo de fuerza con cargas ajustadas a tu nivel.',
  space_alt='Grupo entrenando en remos y cajón de salto mientras un entrenador toma notas',
  coach_tag='Entrenador · perfil ficticio', coach_name='Rafael Ibarra',
  coach_quote='“El primer día aprendes a moverte. El peso llega después.”',
  coach_text='Lleva los programas de fuerza y la evaluación inicial de cada socio nuevo.',
  coach_alt='Retrato de un entrenador con silbato frente a un rack de mancuernas',
  plans_eyebrow='Planes',
  plans_h2='Sin matrícula. <span class="dim">Sin permanencia.</span>',
  plans_lead='Precios de ejemplo para esta demo. Primero pruebas una semana y luego decides.',
  per='/mes', choose='Elegir plan', badge='Recomendado',
  plans=[('2 días','69',['8 clases al mes','Reserva desde la web','Pausa un mes al año']),('Ilimitado','109',['Clases ilimitadas','Evaluación inicial con entrenador','Acceso a todos los programas']),('Pareja','129',['Dos membresías ilimitadas','Reservas separadas','Un solo pago mensual'])],
  trial_eyebrow='Semana gratis',
  trial_h2='Empieza esta semana. <span class="dim">Te ayudamos a elegir.</span>',
  steps=[('Cuéntanos tu objetivo','Fuerza, resistencia, movilidad o poco tiempo.'),('Te sugerimos un programa','Según tu experiencia y los días que tienes libres.'),('Reservas tu primera clase','Sin tarjeta. Si no te convence, no pasa nada.')],
  form_title='Encuentra tu programa',
  f_name='Nombre', f_name_hint='Solo letras y espacios.', f_phone='Teléfono', f_phone_hint='Solo números, de 7 a 15 dígitos.',
  f_goal='Objetivo', f_exp='Experiencia', f_days='Días libres por semana', select='Selecciona',
  goals=['Ganar fuerza','Mejorar resistencia','Mejorar movilidad','Entrenar con poco tiempo'],
  exps=[('beginner','Nunca he entrenado o hace mucho'),('regular','Entreno con regularidad')],
  f_check='Entiendo que es una demo y he leído la <a href="{r}privacidad.html">política de privacidad</a>.',
  f_submit='Ver mi programa', f_note='Demo: este formulario no envía datos a ningún servidor.',
  err_name='Escribe tu nombre solo con letras (mínimo 2).', err_phone='Escribe solo números, entre 7 y 15 dígitos.', err_req='Elige una opción.', err_check='Marca la casilla para continuar.',
  faq_eyebrow='Preguntas', faq_h2='Lo que suelen <span class="dim">preguntarnos.</span>',
  faqs=[('¿Puedo ir si nunca he entrenado?','Sí. En la primera clase el entrenador revisa cómo te mueves y adapta cada ejercicio a tu nivel.'),('¿Qué tengo que llevar?','Ropa cómoda, zapatillas planas y una botella de agua. Las toallas y el material los ponemos nosotros.'),('¿Cómo funcionan las reservas?','Eliges una clase en la agenda y la reservas. En esta demo la reserva se guarda en tu navegador y la cancelas desde Mi portal.'),('¿Las clases son en inglés o en español?','En los dos. Los entrenadores de FORJA dan las indicaciones en el idioma que prefieras.')],
  band_h2='Tu primera semana va por nuestra cuenta.', band_btn='Reservar semana gratis',
  f_about='Gimnasio de fuerza y entrenamiento funcional en el East End de Houston. Negocio ficticio creado como demo.',
  f_visit='Visítanos', f_addr='Dirección de ejemplo · East End, Houston, TX', f_hours='Lun a vie · 5:30 a 21:00', f_hours2='Sábado · 7:00 a 12:00',
  f_links='Enlaces', privacy='Privacidad', privacy_href='privacidad.html', cookies='Cookies', cookies_href='cookies.html', cookie_prefs='Preferencias de cookies',
  credits='Fotos: Unsplash (licencia Unsplash) y archivo de la demo.', made='Diseño y desarrollo: JB Studios',
  portal_title='Mi portal · FORJA (demo)', admin_title='Gestión · FORJA (demo)',
 ),
 'en': dict(
  skip='Skip to content',
  demo='Portfolio demo · FORJA is a fictional gym.<span class="more"> Bookings, prices and profiles are sample content.</span>',
  demo_link='Made by JB Studios', studio='https://jormanbravo.com/en/',
  nav=[('programs','Programs'),('schedule','Schedule'),('memberships','Memberships')],
  ids=dict(programas='programs',horarios='schedule',planes='memberships',prueba='free-week',instalaciones='space',inicio='top'),
  portal='My portal', admin='Staff panel (demo)', menu_open='Open menu', menu_close='Close menu', nav_label='Main navigation',
  cta='Free week', other='ES', other_name='Español',
  title='FORJA · Strength and functional training gym in Houston (demo)',
  desc='Strength, functional and mobility classes with no more than 12 people, and your first week free. A gym website demo built by JB Studios.',
  og_title='FORJA · Build your own strength',
  hero_eyebrow='<b>East End</b> · Houston, TX',
  h1='Build your own strength.',
  hero_lead='50-minute classes with a coach and no more than 12 people. Your first week is free.',
  hero_btn1='Book a free week', hero_btn2='See the schedule',
  next_tag='Next class', next_title='Monday · 5:30 PM Functional', next_meta='Laura Méndez · 5 spots left',
  hero_alt='A woman trains with a kettlebell while her coach watches, inside a warehouse with the door open',
  about_eyebrow='About us',
  about_h2='A neighborhood gym <span class="dim">with a plan.</span>',
  about_lead='We train in an old East End warehouse. Every class follows a block plan, and your coach fixes your form while you lift.',
  stats=[('12','','people max per class'),('50','<em>min</em>','per session'),('5:30','<em>am</em>','first class'),('7','<em>days</em>','free trial')],
  prog_eyebrow='Programs',
  prog_h2='Four programs. <span class="dim">Pick how you train.</span>',
  prev='Previous program', nextp='Next program',
  programs=[
   ('fuerza','Strength','Barbells, plates and form.',['All levels','Strength'],'Squats, deadlifts and presses with loads that go up a little each week. Your coach sets the weight with you, set by set.','A woman sets up under a loaded barbell in a squat rack'),
   ('funcional','Functional','Ropes, rowers and kettlebells.',['High intensity','Circuits'],'Short circuits that raise your heart rate and work your whole body. You leave tired, and you never touch a confusing machine.','Battle ropes on a gym floor lit by a window'),
   ('movilidad','Mobility 40+','Hips, shoulders and back.',['Gentle','Good for beginners'],'For people getting back into training or sitting all day. We work on range of motion and control, with no jumping.','Two women stretching on mats in a bright studio'),
   ('express','30-min Express','Half an hour at noon.',['30 minutes','Lunchtime'],'Warm-up, one main block and a cool-down. Built to fit into your lunch break.','Close-up of hands gripping a loaded barbell before a lift'),
  ],
  see_times='See class times',
  sch_eyebrow='Schedule',
  sch_h2='Pick a day. <span class="dim">Save your spot.</span>',
  sch_lead='Sample schedule. Your booking is saved only in this browser, and you can cancel it from My portal.',
  week='This week', agenda="Today's classes", program_label='Program',
  filter_opts=[('all','All'),('0','Strength'),('1','Functional'),('2','Mobility 40+'),('3','30-min Express'),('4','Teams')],
  my_bookings='See my bookings',
  space_eyebrow='The space',
  space_h2='One warehouse. <span class="dim">Three training zones.</span>',
  space_title='Built for moving',
  zones=['Strength','Conditioning','Mobility'], zones_label='Gym zones',
  zone_text='Racks, barbells and plates. This is where you do strength work with loads set for your level.',
  space_alt='A group trains on rowing machines and a plyo box while a coach takes notes',
  coach_tag='Coach · fictional profile', coach_name='Rafael Ibarra',
  coach_quote='“On day one you learn how to move. The weight comes later.”',
  coach_text='Runs the strength programs and the first assessment for every new member.',
  coach_alt='Portrait of a coach with a whistle in front of a dumbbell rack',
  plans_eyebrow='Memberships',
  plans_h2='No sign-up fee. <span class="dim">No contract.</span>',
  plans_lead='Sample prices for this demo. Try a week first, then decide.',
  per='/mo', choose='Choose plan', badge='Recommended',
  plans=[('2 days a week','69',['8 classes a month','Book online','Pause one month a year']),('Unlimited','109',['Unlimited classes','First assessment with a coach','All programs included']),('Couples','129',['Two unlimited memberships','Separate bookings','One monthly payment'])],
  trial_eyebrow='Free week',
  trial_h2='Start this week. <span class="dim">We will help you choose.</span>',
  steps=[('Tell us your goal','Strength, endurance, mobility or short on time.'),('Get a program suggestion','Based on your experience and the days you have free.'),('Book your first class','No card needed. If it is not for you, no problem.')],
  form_title='Find your program',
  f_name='Name', f_name_hint='Letters and spaces only.', f_phone='Phone', f_phone_hint='Numbers only, 7 to 15 digits.',
  f_goal='Goal', f_exp='Experience', f_days='Free days per week', select='Select',
  goals=['Get stronger','Build endurance','Move better','Train on a tight schedule'],
  exps=[('beginner','New to training, or it has been a while'),('regular','I train regularly')],
  f_check='I understand this is a demo and I have read the <a href="{r}en/privacy.html">privacy policy</a>.',
  f_submit='Show my program', f_note='Demo: this form does not send data to any server.',
  err_name='Use letters only for your name (at least 2).', err_phone='Use numbers only, 7 to 15 digits.', err_req='Choose an option.', err_check='Check the box to continue.',
  faq_eyebrow='Questions', faq_h2='What people <span class="dim">usually ask.</span>',
  faqs=[('Can I join if I have never trained?','Yes. In your first class the coach checks how you move and adjusts every exercise to your level.'),('What should I bring?','Comfortable clothes, flat shoes and a water bottle. We provide towels and all the equipment.'),('How do bookings work?','Pick a class on the schedule and book it. In this demo the booking is saved in your browser, and you cancel it from My portal.'),('Are classes in English or Spanish?','Both. FORJA coaches give cues in whichever language you prefer.')],
  band_h2='Your first week is on us.', band_btn='Book a free week',
  f_about='Strength and functional training gym in Houston\'s East End. A fictional business built as a demo.',
  f_visit='Visit us', f_addr='Sample address · East End, Houston, TX', f_hours='Mon to Fri · 5:30 AM to 9 PM', f_hours2='Saturday · 7 AM to 12 PM',
  f_links='Links', privacy='Privacy', privacy_href='en/privacy.html', cookies='Cookies', cookies_href='en/cookies.html', cookie_prefs='Cookie settings',
  credits='Photos: Unsplash (Unsplash License) and the demo archive.', made='Design and development: JB Studios',
  portal_title='My portal · FORJA (demo)', admin_title='Staff panel · FORJA (demo)',
 )}

ARROW = '<svg class="arrow" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4"/></svg>'
ARROW_L = '<svg class="arrow" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 8H3M7 4L3 8l4 4"/></svg>'
MARK = '<svg class="logo-mark" viewBox="0 0 32 32" aria-hidden="true"><rect x="1" y="1" width="30" height="30" rx="9" fill="#f5a524"/><path d="M9 23.5 12.6 8.5h11.4l-.9 3.6h-7.6l-.7 3h6.6l-.9 3.6h-6.6l-1.2 4.8z" fill="#0b0b0b"/></svg>'

def head(L, r, title, desc, canon=None, alt=None, robots=None, og=None):
    t = T[L]
    ck = f'{r}cookies.js' if L == 'es' else f'{r}en/cookies.js'
    pol = f'{r}cookies.html' if L == 'es' else f'{r}en/cookies.html'
    s = ['<!doctype html>', f'<html lang="{L}">', '<head>', '<meta charset="utf-8">', '<meta name="viewport" content="width=device-width,initial-scale=1">', '<meta name="theme-color" content="#000000">',
         f'<title>{html.escape(title)}</title>', f'<meta name="description" content="{html.escape(desc)}">']
    if robots: s.append(f'<meta name="robots" content="{robots}">')
    if canon:
        s += [f'<link rel="canonical" href="{canon}">', f'<link rel="alternate" hreflang="es" href="{SITE}">', f'<link rel="alternate" hreflang="en" href="{SITE}en/">', f'<link rel="alternate" hreflang="x-default" href="{SITE}">',
              '<meta property="og:type" content="website">', '<meta property="og:site_name" content="FORJA">', f'<meta property="og:locale" content="{"es_US" if L=="es" else "en_US"}">',
              f'<meta property="og:title" content="{html.escape(og)}">', f'<meta property="og:description" content="{html.escape(desc)}">', f'<meta property="og:url" content="{canon}">',
              f'<meta property="og:image" content="{SITE}img/og.jpg">', '<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">', '<meta name="twitter:card" content="summary_large_image">']
    s += ['<meta http-equiv="Content-Security-Policy" content="default-src \'self\'; img-src \'self\' data:; style-src \'self\'; script-src \'self\'; font-src \'self\'; connect-src \'self\'; object-src \'none\'; base-uri \'self\'; form-action \'self\'">',
          f'<link rel="icon" href="{r}favicon.svg?v=5" type="image/svg+xml">', f'<link rel="icon" href="{r}favicon.ico?v=5" sizes="16x16 32x32">', f'<link rel="icon" type="image/png" sizes="32x32" href="{r}icons/favicon-32.png?v=5">', f'<link rel="apple-touch-icon" sizes="180x180" href="{r}icons/apple-touch-icon.png?v=5">', f'<link rel="preload" href="{r}fonts/inter-latin-var.woff2" as="font" type="font/woff2" crossorigin>',
          f'<link rel="stylesheet" href="{r}fonts.css?v={V}">', f'<link rel="stylesheet" href="{r}forja.css?v={V}">', f'<link rel="stylesheet" href="{r}cookies.css?v=1">',
          f'<script src="{ck}?v=1" defer data-key="demo-gimnasio" data-owner="FORJA" data-policy="{pol}" data-accent="#f5a524"></script>', f'<script src="{r}forja.js?v={V}" defer></script>']
    if canon:
        s.append('<script type="application/ld+json">' + ('{"@context":"https://schema.org","@type":"ExerciseGym","name":"FORJA (demo)","description":"%s","url":"%s","image":"%simg/og.jpg","address":{"@type":"PostalAddress","addressLocality":"Houston","addressRegion":"TX","addressCountry":"US"},"inLanguage":"%s"}' % (desc.replace('"', ''), canon, SITE, L)) + '</script>')
    s.append('</head>')
    return '\n'.join(s)

def header(L, r, page, other_href):
    t = T[L]; home = r if L == 'es' else r + 'en/'
    hp = '' if page == 'home' else home
    links = ''.join(f'<a href="{hp}#{i}">{n}</a>' for i, n in t['nav'])
    cur = lambda p: ' aria-current="page"' if page == p else ''
    return f'''<a class="skip" href="#main">{t['skip']}</a>
<div class="demo-bar">{t['demo']} <a href="{t['studio']}">{t['demo_link']}</a></div>
<header class="top"><div class="wrap nav">
<a class="logo" href="{home}" aria-label="FORJA">{MARK}<span>FORJA</span><small>Training Club</small></a>
<nav class="nav-pill" id="menu" aria-label="{t['nav_label']}">{links}<a href="{home}portal/"{cur('portal')}>{t['portal']}</a><a href="{home}admin/"{cur('admin')}>{t['admin']}</a><a class="btn menu-cta" href="{hp}#{t['ids']['prueba']}">{t['cta']} {ARROW}</a></nav>
<div class="nav-right"><a class="lang" href="{other_href}" lang="{'en' if L=='es' else 'es'}" hreflang="{'en' if L=='es' else 'es'}" title="{t['other_name']}">{t['other']}</a>
<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="menu" aria-label="{t['menu_open']}" data-open="{t['menu_open']}" data-close="{t['menu_close']}"><span></span></button></div>
</div></header>'''

def footer(L, r):
    t = T[L]; home = r if L == 'es' else r + 'en/'
    links = ''.join(f'<li><a href="{home}#{i}">{n}</a></li>' for i, n in t['nav'])
    return f'''<footer class="foot"><div class="wrap">
<div class="footer-grid">
<div><a class="logo" href="{home}" aria-label="FORJA">{MARK}<span>FORJA</span></a><p>{t['f_about']}</p></div>
<div><h2 class="foot-h">{t['f_visit']}</h2><ul><li>{t['f_addr']}</li><li>{t['f_hours']}</li><li>{t['f_hours2']}</li></ul></div>
<div><h2 class="foot-h">{t['f_links']}</h2><ul>{links}<li><a href="{home}portal/">{t['portal']}</a></li><li><a href="{r}{t['privacy_href']}">{t['privacy']}</a></li><li><a href="{r}{t['cookies_href']}">{t['cookies']}</a></li></ul></div>
</div>
<div class="foot-base"><span>{t['credits']}</span><span><button type="button" data-cookie-prefs>{t['cookie_prefs']}</button> · <a href="{t['studio']}">{t['made']}</a></span></div>
</div></footer>'''

def home(L):
    t = T[L]; r = '' if L == 'es' else '../'
    canon = SITE if L == 'es' else SITE + 'en/'
    other = 'en/' if L == 'es' else '../'
    out = [head(L, r, t['title'], t['desc'], canon=canon, og=t['og_title']), '<body data-view="home">', header(L, r, 'home', other), '<main id="main">']
    out.append(f'''<section class="hero wrap" id="inicio"><div class="hero-card">
<picture><source media="(max-width:640px)" srcset="{r}img/hero-m-620.webp" width="620" height="900"><img src="{r}img/hero-1600.webp" srcset="{r}img/hero-800.webp 800w, {r}img/hero-1600.webp 1600w" sizes="100vw" width="1600" height="900" alt="{t['hero_alt']}" fetchpriority="high"></picture>
<div class="hero-body"><p class="eyebrow">{t['hero_eyebrow']}</p><h1>{t['h1']}</h1><p class="lead">{t['hero_lead']}</p>
<div class="actions"><a class="btn" href="#prueba">{t['hero_btn1']} {ARROW}</a><a class="btn ghost" href="#horarios">{t['hero_btn2']}</a></div></div>
<aside class="next-class" aria-label="{t['next_tag']}"><span class="tag">{t['next_tag']}</span><strong>{t['next_title']}</strong><span>{t['next_meta']}</span><span class="bar" aria-hidden="true"><i></i></span></aside>
</div></section>''')
    stats = ''.join(f'<div class="stat"><strong>{n}{suf}</strong><span>{lab}</span></div>' for n, suf, lab in t['stats'])
    out.append(f'''<section class="section wrap" aria-labelledby="about-h"><div class="about" data-reveal><div><p class="eyebrow">{t['about_eyebrow']}</p><h2 id="about-h">{t['about_h2']}</h2><p class="lead">{t['about_lead']}</p></div><div class="stats">{stats}</div></div></section>''')
    cards = []
    for i, (slug, name, tag, chips, text, alt) in enumerate(t['programs']):
        ch = ''.join(f'<span class="chip{" hot" if j==0 else ""}">{c}</span>' for j, c in enumerate(chips))
        cards.append(f'''<article class="program"><div class="program-media"><img src="{r}img/prog-{slug}-1000.webp" srcset="{r}img/prog-{slug}-600.webp 600w, {r}img/prog-{slug}-1000.webp 1000w, {r}img/prog-{slug}-1400.webp 1400w" sizes="(max-width:640px) 86vw, 720px" width="1400" height="933" loading="lazy" decoding="async" alt="{alt}"><span class="program-num">0{i+1} / 04</span><div class="program-label"><b>{name}</b><span>{tag}</span></div></div>
<div class="program-info"><div class="chips-row">{ch}</div><h3>{name}</h3><p>{text}</p><button type="button" class="btn sm outline" data-program="{i}">{t['see_times']} {ARROW}</button></div></article>''')
    out.append(f'''<section class="section" id="programas" aria-labelledby="prog-h"><div class="wrap section-head" data-reveal><div><p class="eyebrow">{t['prog_eyebrow']}</p><h2 id="prog-h">{t['prog_h2']}</h2></div>
<div class="rail-controls"><button type="button" class="circle" data-rail="-1" aria-label="{t['prev']}">{ARROW_L}</button><button type="button" class="circle solid" data-rail="1" aria-label="{t['nextp']}">{ARROW}</button></div></div>
<div class="rail" id="rail" tabindex="0" aria-label="{t['prog_eyebrow']}">{''.join(cards)}</div></section>''')
    opts = ''.join(f'<option value="{v}">{n}</option>' for v, n in t['filter_opts'])
    out.append(f'''<section class="section wrap" id="horarios" aria-labelledby="sch-h"><div class="section-head" data-reveal><div><p class="eyebrow">{t['sch_eyebrow']}</p><h2 id="sch-h">{t['sch_h2']}</h2><p class="lead">{t['sch_lead']}</p></div></div>
<div class="schedule" data-reveal><div class="panel"><p class="days-label">{t['week']}</p><div id="days" class="days" role="group" aria-label="{t['week']}"></div></div>
<div class="panel booking-box"><div class="booking-head"><h3>{t['agenda']}</h3><label class="field-inline" for="filter">{t['program_label']} <select id="filter">{opts}</select></label></div><div id="classes"></div><p id="booking-status" class="status" role="status"></p><a class="link-btn" href="portal/">{t['my_bookings']}</a></div></div></section>''')
    zb = ''.join(f'<button type="button" data-zone="{i}" aria-pressed="{"true" if i==0 else "false"}">{z}</button>' for i, z in enumerate(t['zones']))
    out.append(f'''<section class="section wrap" id="instalaciones" aria-labelledby="space-h"><div class="section-head" data-reveal><div><p class="eyebrow">{t['space_eyebrow']}</p><h2 id="space-h">{t['space_h2']}</h2></div></div>
<div class="duo" data-reveal><article class="photo-card"><img src="{r}img/clase-800.webp" srcset="{r}img/clase-400.webp 400w, {r}img/clase-800.webp 800w, {r}img/clase-1600.webp 1600w" sizes="(max-width:900px) 100vw, 56vw" width="1600" height="1200" loading="lazy" decoding="async" alt="{t['space_alt']}"><div class="inner"><h3>{t['space_title']}</h3><div class="zones" role="group" aria-label="{t['zones_label']}">{zb}</div><p id="zone-text" aria-live="polite">{t['zone_text']}</p></div></article>
<article class="photo-card coach-card"><img src="{r}img/coach-800.webp" srcset="{r}img/coach-400.webp 400w, {r}img/coach-800.webp 800w" sizes="(max-width:900px) 100vw, 44vw" width="800" height="600" loading="lazy" decoding="async" alt="{t['coach_alt']}"><div class="inner"><p class="eyebrow">{t['coach_tag']}</p><h3>{t['coach_name']}</h3><blockquote>{t['coach_quote']}</blockquote><p>{t['coach_text']}</p></div></article></div></section>''')
    pl = []
    for i, (name, price, feats) in enumerate(t['plans']):
        f = ''.join(f'<li>{x}</li>' for x in feats)
        feat = i == 1
        pl.append(f'''<article class="plan{' featured' if feat else ''}">{f'<span class="badge">{t["badge"]}</span>' if feat else ''}<h3>{name}</h3><p class="price">${price}<small>{t['per']}</small></p><ul>{f}</ul><button type="button" class="btn{'' if feat else ' outline'}" data-plan="{i}">{t['choose']} {ARROW}</button></article>''')
    out.append(f'''<section class="section wrap" id="planes" aria-labelledby="plans-h"><div class="section-head" data-reveal><div><p class="eyebrow">{t['plans_eyebrow']}</p><h2 id="plans-h">{t['plans_h2']}</h2><p class="lead">{t['plans_lead']}</p></div></div><div class="plans" data-reveal>{''.join(pl)}</div></section>''')
    steps = ''.join(f'<li><span><strong>{a}</strong>{b}</span></li>' for a, b in t['steps'])
    goals = ''.join(f'<option value="{i}">{g}</option>' for i, g in enumerate(t['goals']))
    exps = ''.join(f'<option value="{v}">{n}</option>' for v, n in t['exps'])
    out.append(f'''<section class="section wrap" id="prueba" aria-labelledby="trial-h"><div class="trial" data-reveal><div class="trial-intro"><div><p class="eyebrow">{t['trial_eyebrow']}</p><h2 id="trial-h">{t['trial_h2']}</h2></div><ol class="steps">{steps}</ol></div>
<form id="trial" class="panel form-panel" novalidate data-err-name="{t['err_name']}" data-err-phone="{t['err_phone']}" data-err-req="{t['err_req']}" data-err-check="{t['err_check']}"><h3>{t['form_title']}</h3><div class="form-grid">
<div class="field"><label for="name">{t['f_name']}</label><input id="name" name="name" type="text" autocomplete="given-name" maxlength="40" required pattern="[A-Za-zÀ-ÖØ-öø-ÿÑñ' ]{{2,40}}" aria-describedby="name-hint name-err"><span class="hint" id="name-hint">{t['f_name_hint']}</span><span class="err" id="name-err" aria-live="polite"></span></div>
<div class="field"><label for="phone">{t['f_phone']}</label><input id="phone" name="phone" type="tel" inputmode="numeric" autocomplete="tel" maxlength="15" required pattern="[0-9]{{7,15}}" aria-describedby="phone-hint phone-err"><span class="hint" id="phone-hint">{t['f_phone_hint']}</span><span class="err" id="phone-err" aria-live="polite"></span></div>
<div class="field full"><label for="goal">{t['f_goal']}</label><select id="goal" required aria-describedby="goal-err"><option value="">{t['select']}</option>{goals}</select><span class="err" id="goal-err" aria-live="polite"></span></div>
<div class="field"><label for="experience">{t['f_exp']}</label><select id="experience" required aria-describedby="experience-err"><option value="">{t['select']}</option>{exps}</select><span class="err" id="experience-err" aria-live="polite"></span></div>
<div class="field"><label for="frequency">{t['f_days']}</label><select id="frequency"><option value="2">2</option><option value="3" selected>3</option><option value="5">5</option></select></div>
<div class="field full"><label class="check"><input type="checkbox" id="consent" required aria-describedby="consent-err"> <span>{t['f_check'].format(r=r)}</span></label><span class="err" id="consent-err" aria-live="polite"></span></div>
<div class="field full"><button class="btn" type="submit">{t['f_submit']} {ARROW}</button><p class="note">{t['f_note']}</p></div></div><div id="recommendation" role="status"></div></form></div></section>''')
    faqs = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in t['faqs'])
    out.append(f'''<section class="section wrap faq" aria-labelledby="faq-h"><div class="faq-grid" data-reveal><div><p class="eyebrow">{t['faq_eyebrow']}</p><h2 id="faq-h">{t['faq_h2']}</h2></div><div>{faqs}</div></div>
<div class="cta-band" data-reveal><h2>{t['band_h2']}</h2><a class="btn" href="#prueba">{t['band_btn']} {ARROW}</a></div></section>''')
    out += ['</main>', footer(L, r), '</body>', '</html>']
    doc = '\n'.join(out)
    for k, v in t['ids'].items():
        doc = doc.replace(f'id="{k}"', f'id="{v}"').replace(f'href="#{k}"', f'href="#{v}"')
    return doc

PORTAL = {
 'es': ('Portal · modo demo', 'Tu espacio.', 'Perfil de socio ficticio. Gestiona tu plan y tus reservas sin iniciar sesión ni dar datos personales.',
   '<div class="dash-grid" id="member-kpis"></div><div class="workspace-grid"><article class="panel"><h2>Mis reservas</h2><div id="my-bookings"></div><a class="btn outline" href="{h}#horarios">Reservar clase</a></article><article class="panel"><h2>Mi membresía</h2><label for="member-plan">Plan de ejemplo</label><select id="member-plan"><option value="0">2 días · $69</option><option value="1">Ilimitado · $109</option><option value="2">Pareja · $129</option></select><p id="membership"></p><button class="btn" id="check-in" type="button">Simular entrada</button><p id="member-status" role="status" class="status"></p></article><article class="panel"><h2>Mi progreso</h2><p>Objetivo semanal de ejemplo: 3 visitas.</p><progress id="progress" max="3" value="0"></progress><p id="progress-label"></p><p class="note">No registra rendimiento físico ni datos médicos.</p></article><article class="panel"><h2>Mi entrenamiento</h2><p>Ejemplo de rutina: calentamiento, bloque técnico, trabajo principal y vuelta a la calma.</p><p class="note">En un gimnasio real, la rutina la asigna un entrenador cualificado.</p></article></div><button class="link-btn" id="reset" type="button">Restablecer los datos de esta demo</button>'),
 'en': ('Portal · demo mode', 'Your space.', 'Fictional member profile. Manage your plan and bookings without logging in or sharing personal details.',
   '<div class="dash-grid" id="member-kpis"></div><div class="workspace-grid"><article class="panel"><h2>My bookings</h2><div id="my-bookings"></div><a class="btn outline" href="{h}#horarios">Book a class</a></article><article class="panel"><h2>My membership</h2><label for="member-plan">Sample plan</label><select id="member-plan"><option value="0">2 days a week · $69</option><option value="1">Unlimited · $109</option><option value="2">Couples · $129</option></select><p id="membership"></p><button class="btn" id="check-in" type="button">Simulate check-in</button><p id="member-status" role="status" class="status"></p></article><article class="panel"><h2>My progress</h2><p>Sample weekly goal: 3 visits.</p><progress id="progress" max="3" value="0"></progress><p id="progress-label"></p><p class="note">Does not record physical performance or medical data.</p></article><article class="panel"><h2>My training</h2><p>Sample routine: warm-up, skill block, main work and cool-down.</p><p class="note">At a real gym, a qualified coach assigns your routine.</p></article></div><button class="link-btn" id="reset" type="button">Reset this demo\'s data</button>'),
}
ADMIN = {
 'es': ('Gestión · modo demo', 'Panel de FORJA.', 'Panel público de muestra: no contiene datos reales ni usa inicio de sesión. Los cambios se guardan solo en tu navegador.',
   '<div id="admin-kpis" class="dash-grid"></div><div class="workspace-grid"><article class="panel"><h2>Asistencia semanal</h2><div id="attendance-chart"></div></article><article class="panel"><h2>Aforo por clase</h2><label for="admin-day">Día</label><select id="admin-day"></select><div id="admin-classes"></div><p id="admin-status" class="status" role="status"></p></article></div><article class="panel"><div class="booking-head"><h2>Socios ficticios</h2><button class="btn outline sm" id="export" type="button">Exportar CSV</button></div><label for="member-filter">Filtrar por estado</label><select id="member-filter"><option value="all">Todos</option><option value="active">Activos</option><option value="due">Por renovar</option><option value="paused">Pausados</option></select><div id="members"></div></article><article class="panel"><h2>Reservas de esta sesión</h2><div id="admin-bookings"></div></article><button class="link-btn" id="reset" type="button">Restablecer los datos de esta demo</button>'),
 'en': ('Staff panel · demo mode', 'FORJA dashboard.', 'Public sample panel: it holds no real data and has no login. Changes are saved only in your browser.',
   '<div id="admin-kpis" class="dash-grid"></div><div class="workspace-grid"><article class="panel"><h2>Weekly attendance</h2><div id="attendance-chart"></div></article><article class="panel"><h2>Class capacity</h2><label for="admin-day">Day</label><select id="admin-day"></select><div id="admin-classes"></div><p id="admin-status" class="status" role="status"></p></article></div><article class="panel"><div class="booking-head"><h2>Sample members</h2><button class="btn outline sm" id="export" type="button">Export CSV</button></div><label for="member-filter">Filter by status</label><select id="member-filter"><option value="all">All</option><option value="active">Active</option><option value="due">Renewal due</option><option value="paused">Paused</option></select><div id="members"></div></article><article class="panel"><h2>Bookings this session</h2><div id="admin-bookings"></div></article><button class="link-btn" id="reset" type="button">Reset this demo\'s data</button>'),
}

def inner(L, kind):
    t = T[L]; r = '../' if L == 'es' else '../../'
    h = r if L == 'es' else r + 'en/'
    eb, h1, p, body = (PORTAL if kind == 'portal' else ADMIN)[L]
    other = (r + 'en/' + kind + '/') if L == 'es' else (r + kind + '/')
    title = t['portal_title'] if kind == 'portal' else t['admin_title']
    out = [head(L, r, title, t['desc'], robots='noindex'), f'<body data-view="{kind}">', header(L, r, kind, other),
           f'<main id="main"><section class="wrap workspace"><p class="eyebrow">{eb}</p><h1>{h1}</h1><p>{p}</p>{body.format(h=h).replace('#horarios', '#'+t['ids']['horarios'])}</section></main>', footer(L, r), '</body>', '</html>']
    return '\n'.join(out)

def w(path, s):
    full = os.path.join(ROOT, path); os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w').write(s + '\n')

w('index.html', home('es')); w('en/index.html', home('en'))
w('portal/index.html', inner('es', 'portal')); w('en/portal/index.html', inner('en', 'portal'))
w('admin/index.html', inner('es', 'admin')); w('en/admin/index.html', inner('en', 'admin'))
print('built')
