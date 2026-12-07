import re, io
P = 'C:/Users/aleja/xv-kenya-jiomara/index.html'
K = 'C:/Users/aleja/xv-kiara-nieto/index.html'
s = io.open(P, encoding='utf-8').read()
kl = io.open(K, encoding='utf-8').read().split('\n')

def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, (n, old[:90])
    s = s.replace(old, new)

def cut(start, end, new):
    """reemplaza desde el ancla start (única) hasta la primera aparición de end después de start (incluida)."""
    global s
    assert s.count(start) == 1, ('start', start[:80])
    a = s.index(start); b = s.index(end, a) + len(end)
    s = s[:a] + new + s[b:]

# ---------- HEAD ----------
rep('<title>XV Años · Romy · 28 Noviembre 2026</title>', '<title>Mis XV Años · Kenya Jiomara · 27 Diciembre 2026</title>')
s = re.sub(r'<meta property="og:url"[^>]*>\n', '', s)
s = re.sub(r'<meta name="twitter:url"[^>]*>\n', '', s)
s = s.replace('Mis XV Años · Romy · 28 Noviembre 2026', 'Mis XV Años · Kenya Jiomara · 27 Diciembre 2026')
s = s.replace('Sábado 28 de noviembre de 2026 · Estado de México', 'Domingo 27 de diciembre de 2026 · El Higo, Veracruz')
s = s.replace('https://xv-romy.vercel.app/og-image.jpg', 'https://xv-kenya-jiomara.vercel.app/og-image.jpg')
s = s.replace('Invitación de XV años de Romy', 'Invitación de XV años de Kenya Jiomara')
assert 'xv-romy.vercel.app/' not in s.split('<style')[0]

# ---------- PALETA: plata -> oro / rosa gold ----------
for a, b in [('#D9DAE4', '#D4AF37'), ('#ECECF0', '#F3DE9A'), ('#D2D3DF', '#B8902A'), ('#E4E4EC', '#F1DFA6')]:
    s = s.replace(a, b).replace(a.lower(), b)

# ---------- MÚSICA / VINILO ----------
rep('https://bsjoelxktbvlavfoozhk.supabase.co/storage/v1/object/public/fotos-clientes/audio/xv-romy/cancion.mp3', 'cancion.mp3')
rep('<div class="vinyl-label-text">O&amp;C<small>2026</small></div>', '')

# ---------- LOADER ----------
rep('<div class="loader-mono">Romy</div>', '<div class="loader-mono">Keny</div>')

# ---------- HERO ----------
rep('<img class="hero-bg" src="foto3.jpg" alt="Romy" loading="eager">', '<img class="hero-bg" src="hero.webp" alt="Kenya Jiomara" loading="eager">')
rep('<div class="hero-shimmer" aria-hidden="true"></div>',
    '<div class="hero-shimmer" aria-hidden="true"></div>\n    <canvas class="kj-stardust" aria-hidden="true"></canvas>\n'
    '    <canvas class="lp-caida" data-sprites="assets/caida-1.webp,assets/caida-2.webp,assets/caida-3.webp" aria-hidden="true"></canvas>\n'
    '    <div class="lp-flare" data-x="78%" data-y="16%" data-s="1"></div>\n    <div class="lp-niebla" aria-hidden="true"></div>')
rep('<div class="hero-eyebrow" data-anim="hero-eyebrow">Mis XV Años</div>',
    '<!-- LUGAR RESERVADO: moño azul marino (assets/mono-azul.webp, prompt de Gemini en la entrega) -->\n'
    '      <img class="kj-mono" src="assets/mono-azul.webp" alt="" aria-hidden="true" onerror="this.remove()">\n'
    '      <div class="hero-eyebrow" data-anim="hero-eyebrow">Mis XV Años</div>')
rep('<span class="hero-name-p" data-split="Romy"></span><span class="hero-and" style="display:none"></span><span class="hero-name-l" data-split=""></span>',
    '<span class="hero-name-p" data-split="Kenya"></span><span class="hero-and" style="display:none"></span><span class="hero-name-l" data-split="Jiomara"></span>')
rep('<span>28</span><span class="sep">·</span><span>Noviembre</span><span class="sep">·</span><span>2026</span>',
    '<span>27</span><span class="sep">·</span><span>Diciembre</span><span class="sep">·</span><span>2026</span>')
rep('<!-- ubicación omitida por solicitud del cliente -->', '<div class="kj-hero-city">El Higo · Veracruz</div>')

# ---------- VERSO = INTRO (literal) ----------
rep('<p class="verse-text">Hay momentos que se esperan toda una vida; hoy dejo atrás a la niña <em>— y con alas nuevas,</em> comienzo a volar.</p>',
    '<p class="verse-text">Hace 15 años nació una hermosa niña, enviada por Dios para ser cuidada y formada como el más grande tesoro de mamá y papá. Hay momentos en la vida que imaginamos, soñamos y esperamos; uno de esos momentos ha llegado y quiero compartirlo contigo.</p>')
rep('<div class="verse-sig">Danna Romina</div>', '<div class="verse-sig kj-sig">Keny</div>')

# ---------- FECHA ----------
rep('<div class="date-num" data-count-to="28">0</div>\n          <div class="date-lbl">Noviembre</div>',
    '<div class="date-num" data-count-to="27">0</div>\n          <div class="date-lbl">Diciembre</div>')
rep('<div class="date-lbl">Sábado</div>', '<div class="date-lbl">Domingo</div>')
rep('<div class="date-roman">XXVIII · XI · 2026</div>', '<div class="date-roman">XXVII · XII · MMXXVI</div>')

# ---------- HISTORIA -> RETRATO (foto que se degrada) ----------
cut('  <!-- HISTORIA -->', '</section>', '''  <!-- RETRATO -->
  <section class="section-surface kj-retrato" data-flora id="retrato">
    <img class="kj-adorno kj-ad-r" src="assets/adorno-mariposa-oro.webp" alt="" aria-hidden="true" onerror="this.remove()">
    <div class="container">
      <div class="eyebrow">La quinceañera</div>
      <h2>Kenya <em>Jiomara</em></h2>
      <figure class="kj-foto-fade"><img src="retrato.webp" alt="Kenya Jiomara" decoding="async"><div class="lp-flare" data-x="82%" data-y="12%" data-s=".8"></div></figure>
      <p class="kj-foto-cap">Gutiérrez Pérez</p>
    </div>
  </section>''')

# ---------- FAMILIA ----------
cut('      <div class="familia-grid"', '''    </div>
  </section>''', '''      <div class="familia-grid" style="grid-template-columns:1fr;max-width:560px;margin-left:auto;margin-right:auto">
        <div class="familia-group">
          <div class="familia-group-title">Con la bendición de</div>
          <div class="familia-names">Elide Correa</div>
        </div>
      </div>
      <div class="familia-special">
        <div class="familia-special-title">Mis padrinos</div>
        <div class="familia-special-name">Jesús Reséndiz <em>&amp;</em> Fabiola Leandro</div>
      </div>
      <div class="familia-special kj-corte">
        <div class="familia-special-title">Mis damas y chambelanes</div>
        <ul class="kj-corte-list">
          <li><span>Fatima Hernández</span><i>&amp;</i><span>Jorge Ugarte</span></li>
          <li><span>Amitai Castañeda</span><i>&amp;</i><span>Cristopher Pedraza</span></li>
          <li><span>Lucia Meza</span><i>&amp;</i><span>Jesús Ruiz</span></li>
          <li><span>Maite Carretero</span><i>&amp;</i><span>Kevin Reynosa</span></li>
          <li><span>Alexa Zumaya</span><i>&amp;</i><span>Jorge Benitez</span></li>
          <li><span>Valentina Preciado</span><i>&amp;</i><span>Carlos Enriquez</span></li>
        </ul>
      </div>
    </div>
  </section>''')

# ---------- UBICACIONES ----------
rep('<div class="locs-sub">Estado de México</div>', '<div class="locs-sub">El Higo · Veracruz</div>')
rep('''<div class="loc-type">Misa de acción de gracias</div>
          <div class="loc-name">Parroquia<br>San Isidro Labrador</div>
          <div class="loc-time">5:30 p.m.</div>
          <div class="loc-addr">Estado de México</div>
          <a class="loc-btn" href="https://maps.app.goo.gl/as5kJHjXnv9CsT128" target="_blank" rel="noopener">Cómo llegar</a>''',
'''<div class="loc-type">Misa en capilla</div>
          <div class="loc-name">Capilla</div>
          <div class="loc-time">4:30 p.m.</div>
          <div class="loc-addr">Calle Guadalupe Victoria, La Carolina<br>El Higo, Veracruz</div>
          <a class="loc-btn" href="https://www.google.com/maps/search/?api=1&amp;query=21.760131,-98.452641" target="_blank" rel="noopener">Ver ubicación</a>''')
rep('''<div class="loc-type">Recepción</div>
          <div class="loc-name">Salón de eventos<br>Fiesta Latina</div>
          <div class="loc-time">8:30 p.m.</div>
          <div class="loc-addr">Estado de México</div>
          <a class="loc-btn" href="https://maps.app.goo.gl/3gmkjwVN5x7Hyjei7" target="_blank" rel="noopener">Cómo llegar</a>''',
'''<div class="loc-type">Recepción</div>
          <div class="loc-name">Casino Higuense</div>
          <div class="loc-time">6:30 p.m.</div>
          <div class="loc-addr">Nicolás Bravo 5, Centro<br>El Higo, Veracruz</div>
          <a class="loc-btn" href="https://www.google.com/maps/place/Casino+Higuense,+92400,+Nicol%C3%A1s+Bravo+5,+Centro,+El+Higo,+Ver./data=!4m2!3m1!1s0x85d7acedd948a83d:0x3dfa16e3bb289a13" target="_blank" rel="noopener">Ver ubicación</a>''')
rep('<article class="loc-card" data-tilt>', '<article class="loc-card kj-filo" data-tilt>', 2)
rep('''      <div class="locs-grid">''', '''      <div class="kj-cand" aria-hidden="true"><img src="assets/candelabro.webp" alt=""><div class="lp-flare" data-x="50%" data-y="6%" data-s=".55"></div></div>
      <div class="locs-grid">''')

# ---------- ITINERARIO ----------
GLOW = '        <div class="itv3-glow" id="itvGlow"></div>' + chr(10)
cut(GLOW, '''      </div>
    </div>
  </section>''', GLOW + ''.join('''        <div class="itv3-item">
          <div class="itv3-gem%s"></div>
          <div class="itv3-time">%s</div>
          <div class="itv3-ev">%s</div>%s
        </div>
''' % (g, t, e, ('\n          <div class="itv3-sub">%s</div>' % sub) if sub else '') for g, t, e, sub in [
    ('', '4:30 pm', 'Misa en capilla', 'Capilla · La Carolina'),
    (' itv3-gem-navy', '6:30 pm', 'Recepción', 'Casino Higuense'),
    (' itv3-gem-mid', '7:00 pm', 'Entrada de XV', ''),
    ('', '7:10 pm', 'Brindis', ''),
    (' itv3-gem-navy', '7:30 pm', 'Vals', ''),
    (' itv3-gem-mid', '8:00 pm', 'Baile sorpresa', ''),
    ('', '12:00 am', 'Fin de la celebración', ''),
]) + '''      </div>
    </div>
  </section>''')
rep('<div class="itinerary-sub">una tarde para recordar</div>', '<div class="itinerary-sub">una noche para recordar</div>')

# ---------- DRESS CODE ----------
rep('<div class="dress-sub">Formal</div>', '<div class="dress-sub">Formal, semiformal</div>')
rep('<span class="dc-fig-sub">vestido largo</span>', '<span class="dc-fig-sub">vestido formal</span>')
rep('<p class="dc-reserved">El azul marino y el plateado quedan reservados para la quinceañera</p>', '''<div class="kj-colores">
        <p class="kj-col-h">Colores sugeridos</p>
        <div class="kj-bolitas"><span><i style="background:#01000a"></i>Negro</span><span><i style="background:#c1bebe"></i>Gris</span></div>
        <p class="kj-col-h">Colores a evitar</p>
        <div class="kj-bolitas"><span><i style="background:#1a2765"></i>Azul marino</span><span><i style="background:#c79e0a"></i>Dorado</span></div>
      </div>
      <p class="dc-reserved">El azul marino en todas sus tonalidades y el dorado quedan reservados para la quinceañera, y el rosa gold para sus damas de honor.</p>''')

# ---------- GALERÍA: rueda -> carrusel 3D (Kiara) ----------
gal_html = '\n'.join(kl[1135:1159])  # líneas 1136..1159
gal_html = gal_html.replace('<p class="kgal-label">Mis momentos</p>', '<p class="kgal-label">Mis recuerdos</p>')
cut('  <!-- GALLERY — RUEDA DE LA FORTUNA -->', '''<p class="wheel-hint">Desliza para ver más</p>
  </section>''',
    '  <!-- GALERÍA 3D (carrusel de boda-veronica-y-andres / xv-kiara-nieto) -->\n' + gal_html.replace('<section id="k-galeria" class="kgal"', '<section id="k-galeria" class="kgal" data-flora') + '''
  <!-- CANCIONES FAVORITAS -->
  <section class="section-surface kj-spotify" data-flora id="canciones">
    <img class="kj-adorno kj-ad-l" src="assets/adorno-mariposa-azul.webp" alt="" aria-hidden="true" onerror="this.remove()">
    <div class="container">
      <div class="eyebrow">La música de mi vida</div>
      <h2>Mis canciones <em>favoritas</em></h2>
      <p class="kj-txt">Dale play y acompáñame con las canciones que me hacen sonreír.</p>
      <div class="kj-sp-frame"><iframe title="Photograph · Ed Sheeran en Spotify" src="https://open.spotify.com/embed/track/4848TVqpmgFkCFk1Acyc3G?utm_source=generator&amp;theme=0" width="100%" height="152" frameborder="0" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" loading="lazy"></iframe></div>
    </div>
  </section>''')
# ---------- HOSPEDAJE (antes de la nota) ----------
rep('  <!-- KIDS POLICY -->', '''  <!-- HOSPEDAJE -->
  <section class="section-surface kj-hosp" data-flora id="hospedaje">
    <div class="container">
      <div class="eyebrow">Para tu estancia</div>
      <h2>Hospedaje <em>sugerido</em></h2>
      <div class="kj-hosp-grid">
        <article class="kj-card kj-filo"><p class="kj-card-k">Hotel</p><p class="kj-card-n">Hotel Del Ángel</p><p class="kj-card-a">Centro · El Higo, Veracruz</p><a class="loc-btn" href="https://www.google.com/maps/place/Hotel+Del+Angel,+Centro,+92400+El+Higo,+Ver./data=!4m2!3m1!1s0x85d7acefcee3a5b5:0xa7537328d769392f" target="_blank" rel="noopener">Ver ubicación</a></article>
        <article class="kj-card kj-filo"><p class="kj-card-k">Hotel boutique</p><p class="kj-card-n">Rustikal</p><p class="kj-card-a">Hotel boutique</p><a class="loc-btn" href="https://www.google.com/maps/place/Rustikal+hotel+boutique/data=!4m2!3m1!1s0x85d653662a43388b:0xdc3f4638da060b7c" target="_blank" rel="noopener">Ver ubicación</a></article>
      </div>
    </div>
  </section>

  <!-- KIDS POLICY -->''')

# ---------- PASES + NOTA A LOS PADRES (literales) ----------
cut('      <p class="kids-text">Este momento', '</p>\n', '''      <p class="kids-text">Este momento ha sido concebido para compartirse con quienes han formado parte esencial de mi historia. Por ello, esta invitación es intransferible. Agradecemos tu comprensión y tu compañía con los pases asignados en un día tan especial y único para mí.</p>
''')
rep('<p class="kids-text" style="margin-top:18px;font-family:var(--script);font-size:32px;color:var(--gold);line-height:1.2">Con cariño, Romy</p>',
    '''<div class="kj-nota-padres kj-filo">
        <p class="kj-card-k">Una petición especial</p>
        <p class="kids-text">Queremos pedirles de manera muy especial a todos los padres que, por favor, estén pendientes de sus niños durante la ceremonia de inicio en la celebración. Esto nos ayudará a mantener el orden y permitirá que la quinceañera pueda disfrutar y llevar a cabo su programa tal como está preparado. ¡Gracias por su comprensión y por acompañarnos en este día tan especial!</p>
      </div>
      <p class="kids-text kj-firma">Con cariño, Keny</p>''')

# ---------- REGALOS ----------
cut('''      <div class="gifts-head">''', '''      <div class="jv-stage">''', '''      <div class="gifts-head">
        <div class="eyebrow">Mesa de regalos</div>
        <h2>Un detalle <em>con</em> cariño</h2>
        <p class="gifts-sub">El mejor regalo en mis XV años es tu compañía, pero si deseas tener un detalle conmigo, agradezco que sea en efectivo para mis futuros sueños.</p>
      </div>
      <div class="kj-tabs" role="tablist">
        <button class="kj-tab on" type="button" role="tab" aria-selected="true" data-tab="lista">Ver lista de deseos</button>
        <button class="kj-tab" type="button" role="tab" aria-selected="false" data-tab="sobres">Lluvia de sobres</button>
        <button class="kj-tab" type="button" role="tab" aria-selected="false" data-tab="banco">Datos bancarios</button>
      </div>
      <div class="kj-pane on" data-pane="lista">
        <article class="kj-card kj-filo">
          <p class="kj-card-k">Liverpool</p>
          <p class="kj-card-n">Mis XV años Keny</p>
          <p class="kj-card-a">Número de evento <b>60093333</b></p>
          <div class="kj-btns"><a class="loc-btn" href="https://mesaderegalos.liverpool.com.mx/milistaderegalos/60093333" target="_blank" rel="noopener">Ver lista de deseos</a><button class="loc-btn kj-copy" type="button" data-copy="60093333">Copiar número</button></div>
        </article>
      </div>
      <div class="kj-pane" data-pane="banco">
        <article class="kj-card kj-filo">
          <p class="kj-card-k">Banco Azteca · Cuenta</p>
          <p class="kj-card-num">9546 1633 8136 47</p>
          <button class="loc-btn kj-copy" type="button" data-copy="95461633813647">Copiar</button>
        </article>
        <article class="kj-card kj-filo">
          <p class="kj-card-k">Tarjeta · SPEI</p>
          <p class="kj-card-num">4027 6600 5135 1924</p>
          <button class="loc-btn kj-copy" type="button" data-copy="4027660051351924">Copiar</button>
        </article>
      </div>
      <div class="kj-pane" data-pane="sobres">
      <div class="jv-lead">
        <p class="gifts-sub">Tu presencia es mi mayor alegría en esta noche tan especial; si gustas obsequiarme algo, será bienvenido en sobre que encontrarás en tu mesa asignada.</p>
      </div>
      <div class="jv-stage">''')
rep('''      <p class="jv-tap-hint" id="envGiftHint">Toca para abrir</p>
    </div>
''', '''      <p class="jv-tap-hint" id="envGiftHint">Toca para abrir</p>
    </div>
      </div>
''')
rep('<text x="30" y="37" text-anchor="middle" font-family="\'Pinyon Script\', cursive" font-size="24" fill="#F1DFA6">R</text>',
    '<text x="30" y="37" text-anchor="middle" font-family="\'Playfair Display\', serif" font-style="italic" font-size="21" fill="#F1DFA6">K</text>')
rep('<p class="jv-desc">El día de mi celebración habrá una urna donde podrás depositar tu sobre con mucho cariño.</p>',
    '<p class="jv-desc">Encontrarás tu sobre en tu mesa asignada.</p>')

# ---------- MENSAJE PARA LA XV ----------
rep('  <!-- ALBUM QR -->', '''  <!-- MENSAJE PARA LA XV -->
  <section class="section-surface kj-msg" data-flora id="mensaje">
    <img class="kj-adorno kj-ad-r" src="assets/adorno-flor.webp" alt="" aria-hidden="true" onerror="this.remove()">
    <div class="container">
      <div class="eyebrow">Unas palabras para mí</div>
      <h2>Mensaje <em>para</em> Keny</h2>
      <p class="kj-txt">Déjame un mensaje con tus buenos deseos; lo guardaré con mucho cariño.</p>
      <div class="kj-card kj-filo kj-msg-card">
        <label class="kj-lbl" for="kjMsgNom">Tu nombre</label>
        <input class="kj-in" id="kjMsgNom" type="text" maxlength="60" autocomplete="name">
        <label class="kj-lbl" for="kjMsgTxt">Tu mensaje</label>
        <textarea class="kj-in" id="kjMsgTxt" rows="4" maxlength="600"></textarea>
        <button class="loc-btn" id="kjMsgBtn" type="button">Enviar mensaje</button>
        <p class="kj-msg-ok" id="kjMsgOk" hidden>¡Gracias! Tu mensaje está en camino 💙</p>
      </div>
    </div>
  </section>

  <!-- ALBUM QR -->''')

# ---------- ÁLBUM ----------
rep('<!-- Álbum de Elysium: el QR abre /album → panel-invitados.vercel.app/subir/xv-romy -->', '<!-- Álbum de Elysium: el QR abre /album → panel-invitados.vercel.app/subir/xv-kenya-jiomara -->')
rep('data-fecha="2026-11-28"', 'data-fecha="2026-12-27"')

# ---------- RSVP ----------
rep('<strong>27 de noviembre de 2026</strong>', '<strong>20 de diciembre de 2026</strong>')
rep('Fecha límite · 27 Noviembre 2026', 'Fecha límite · 20 Diciembre 2026')
rep("font-family:'Pinyon Script',cursive;font-size:clamp(30px,7vw,44px)", "font-family:var(--display);font-style:italic;font-size:clamp(28px,7vw,40px)")
rep("var RSVP_URL  = 'https://xv-romy.vercel.app';", "var RSVP_URL  = 'https://xv-kenya-jiomara.vercel.app';")
rep('var DEADLINE  = new Date(2026, 10, 27, 23, 59, 59, 999); // 27 nov 2026', 'var DEADLINE  = new Date(2026, 11, 20, 23, 59, 59, 999); // 20 dic 2026')

# ---------- COUNTDOWN ----------
rep("const countTarget = new Date('2026-11-28T17:30:00-06:00').getTime();", "const countTarget = new Date('2026-12-27T16:30:00-06:00').getTime();")
rep("var T=new Date('2026-11-28T17:30:00-06:00').getTime(), C=289;", "var T=new Date('2026-12-27T16:30:00-06:00').getTime(), C=289;")

# ---------- FOOTER (foto final que se degrada) ----------
rep('<div class="footer-names">Romy</div>', '''<figure class="kj-foto-fade kj-final"><img src="final.webp" alt="Kenya Jiomara" decoding="async"></figure>
      <canvas class="lp-caida" data-sprites="assets/caida-1.webp,assets/caida-2.webp,assets/caida-3.webp" aria-hidden="true"></canvas>
      <div class="footer-names"><span class="lp-cascada">Keny</span></div>''')
rep('<div class="footer-date">28 · 11 · 2026 · Estado de México</div>', '<div class="footer-date">27 · 12 · 2026 · El Higo, Veracruz</div>')

# ---------- resto de "Romy" ----------
s = s.replace('<span class="mono-wm" aria-hidden="true">Romy</span>', '<span class="mono-wm" aria-hidden="true">Keny</span>')
s = s.replace('alt="Romy"', 'alt="Kenya Jiomara"')

# ---------- MARIPOSAS SVG -> PNG reales ----------
a = s.index('function bfly(){'); b = s.index("document.body.appendChild(el);", a)
s = s[:a] + '''function bfly(){
    var sz=30+Math.random()*22, el=document.createElement('div');
    el.className='bfly kj-bf';
    el.innerHTML='<img src="assets/'+(Math.random()<.55?'mariposa-oro':'mariposa-azul')+'.webp" alt="" width="'+sz+'" style="width:'+sz+'px;height:auto">';
    ''' + s[b:]

# ---------- MENÚ ----------
rep('<!-- LIGHTBOX -->', '''<!-- MENÚ -->
<button class="kj-menu-btn" id="kjMenuBtn" type="button" aria-label="Abrir menú" aria-expanded="false"><span class="kj-mb-l"><i></i><i></i><i></i></span><span class="kj-mb-t">Menú</span></button>
<nav class="kj-menu" id="kjMenu" aria-label="Secciones" hidden>
  <button class="kj-menu-x" id="kjMenuX" type="button" aria-label="Cerrar menú">&times;</button>
  <span class="kj-menu-filete" aria-hidden="true"></span>
  <a href="#retrato">La quinceañera</a><a href=".familia">Familia</a><a href=".locs">Ubicación</a><a href=".itinerary">Itinerario</a><a href=".dress">Vestimenta</a><a href="#k-galeria">Galería</a><a href="#canciones">Canciones</a><a href="#hospedaje">Hospedaje</a><a href="#regalos">Regalos</a><a href="#mensaje">Mensaje</a><a href=".rsvp">Confirmar asistencia</a>
</nav>

<!-- LIGHTBOX -->''')

# ---------- CSS + JS de la galería (Kiara) ----------
gal_css = '\n'.join(kl[374:439])
for a2, b2 in [('#f4a4c0', '#E8C56A'), ('rgba(142,36,83,.42)', 'rgba(3,6,40,.5)'), ('#140810', '#0a1240'), ('#FFF6F8', '#F6F1E4'),
               ('rgba(0,0,0,.62)', 'rgba(8,16,63,.62)'), ('rgba(0,0,0,.88)', 'rgba(8,16,63,.9)'), ('#000 100%', '#08103F 100%'), ('rgba(183,110,121,.7)', 'rgba(212,175,55,.75)')]:
    gal_css = gal_css.replace(a2, b2)
gal_js = '\n'.join(kl[1336:1521])
GAL = ['g01', 'g03', 'g02', 'g04', 'g07', 'g05', 'g06', 'g09', 'g08', 'g10', 'g11', 'g12', 'g13', 'g14', 'g15']

css = io.open('C:/Users/aleja/xv-kenya-jiomara/_src/kj.css', encoding='utf-8').read()
js = io.open('C:/Users/aleja/xv-kenya-jiomara/_src/kj.js', encoding='utf-8').read()
last_style = s.rindex('</style>')
s = s[:last_style] + '\n' + gal_css + '\n' + css + '\n' + s[last_style:]
rep('</head>', '<link rel="stylesheet" href="assets/luz-premium.css">\n</head>')
last_body = s.rindex('</body>')
s = s[:last_body] + '''<script>
''' + gal_js + '''
var GALERIA=[''' + ','.join("'%s.webp'" % g for g in GAL) + '''];
document.addEventListener('DOMContentLoaded',function(){try{initGaleria(GALERIA)}catch(e){console.error(e)}});
if(document.readyState!=='loading'){try{initGaleria(GALERIA)}catch(e){}}
</script>
<script>window.LP_CONFIG={flareMini:'assets/flare-mini.webp',niebla:'212,175,55'};</script>
<script src="assets/luz-premium.js"></script>
<script>
''' + js + '''
</script>
''' + s[last_body:]
# la rueda vieja ya no existe: initWheel sale sola (if(!ring) return)
io.open(P, 'w', encoding='utf-8', newline='\n').write(s)
print('ok', len(s))
