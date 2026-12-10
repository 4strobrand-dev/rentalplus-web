#!/usr/bin/env python3
"""Genera la web nueva de RentalPlus en sitio/.

Uso:  python3 build.py
Sube todo el contenido de sitio/ al hosting (mismo sitio que la web actual).
Las páginas mantienen los nombres .php de la web actual para no romper enlaces.
"""
import json, re, html as htmlmod, shutil, time
VERSION = str(int(time.time()))  # evita que el navegador use CSS/JS viejos
from pathlib import Path

RAIZ = Path(__file__).parent
SALIDA = RAIZ / "sitio"
DOMINIO = "https://rentalplus.org"

# --- Datos de contacto (cámbialos aquí y se actualizan en todas las páginas) ---
TELEFONO = "+34 911 107 727"
TEL_LINK = "+34911107727"
EMAIL = "info@rentalplus.org"
EMAIL_2 = "soporte@rentalplus.org"
DIRECCION = "C. del Aviador Zorita, 13, Oficina 402, 28020 Madrid"
WHATSAPP = ""  # PENDIENTE: número con prefijo y sin espacios, p. ej. "34600000000". Vacío = no se muestra el botón.
INSTAGRAM = "https://www.instagram.com/rentalplusglobal/"
FACEBOOK = "https://www.facebook.com/profile.php?id=61555298177255"
AREA_CLIENTES = "https://gestion.rentalplus.org/login"
YOUTUBE_ID = "McPVM36yEMo"

def idattr(a):
    return f' id="{a}"' if a else ""

def i(nombre, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="assets/img/iconos.svg?v={VERSION}#{nombre}"/></svg>'

NAV = [("index.php", "Inicio"), ("tradicional.php", "Servicios"), ("planes.php", "Planes"),
       ("nosotros.php", "Nosotros"), ("contacto.php", "Contacto")]

def cabecera(actual):
    activo = ' class="activo" aria-current="page"'
    links = "".join(f'<a href="{u}"{activo if u == actual else ""}>{t}</a>' for u, t in NAV)
    return f'''
<header class="header">
  <div class="wrap">
    <a class="logo" href="index.php" aria-label="RentalPlus, inicio"><img class="logo-osc" src="assets/img/logo-oscuro.png" alt="RentalPlus" width="900" height="137"><img class="logo-bla" src="assets/img/logo-blanco.png" alt="" width="900" height="137"></a>
    <nav class="nav" id="menu">{links}<a class="solo-movil" href="{AREA_CLIENTES}">Área de clientes</a></nav>
    <div class="header-cta">
      <div class="idioma" role="group" aria-label="Idioma / Language">__IDIOMA__</div>
      <a class="red" href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram">{i("instagram")}</a>
      <a class="red" href="{FACEBOOK}" target="_blank" rel="noopener" aria-label="Facebook">{i("facebook")}</a>
      <a class="area" href="{AREA_CLIENTES}">{i("lock")} Área de clientes</a>
      <a class="btn btn-primary" href="contacto.php#formulario">Valoración gratis {i("arrow")}</a>
      <button class="burger" aria-label="Abrir menú" aria-controls="menu" aria-expanded="false">{i("menu")}</button>
    </div>
  </div>
</header>'''

def pie():
    wa = (f'<a class="wa" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp">{i("whatsapp")}</a>'
          if WHATSAPP else "")
    return f'''
<footer class="footer">
  <div class="wrap">
    <div class="cols">
      <div>
        <img src="assets/img/logo-blanco.png" alt="RentalPlus" width="900" height="137" loading="lazy">
        <p>Gestión integral de alquileres de larga duración. Empresa del Grupo Inmobiliario Realtyplus.</p>
        <div class="redes">
          <a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram">{i("instagram")}</a>
          <a href="{FACEBOOK}" target="_blank" rel="noopener" aria-label="Facebook">{i("facebook")}</a>
        </div>
      </div>
      <div>
        <h4>Navegación</h4>
        <ul>{"".join(f'<li><a href="{u}">{t}</a></li>' for u, t in NAV)}</ul>
      </div>
      <div>
        <h4>Servicios</h4>
        <ul>
          <li><a href="tradicional.php">Gestión integral</a></li>
          <li><a href="tradicional.php#valoracion">Valoración gratuita</a></li>
          <li><a href="planes.php">Plan Estándar</a></li>
          <li><a href="planes.php">Plan Premium</a></li>
          <li><a href="{AREA_CLIENTES}">Área de clientes</a></li>
        </ul>
      </div>
      <div>
        <h4>Contacto</h4>
        <ul>
          <li class="contacto-li">{i("phone")}<a href="tel:{TEL_LINK}">{TELEFONO}</a></li>
          <li class="contacto-li">{i("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li class="contacto-li">{i("pin")}<span>{DIRECCION}</span></li>
        </ul>
      </div>
    </div>
    <div class="bottom">
      <span>© <span id="anio">2026</span> RentalPlus · Grupo Realtyplus</span>
      <div><a href="privacidad.php">Política de privacidad</a><a href="aviso-legal.php">Aviso legal</a></div>
    </div>
  </div>
</footer>
{wa}
<script src="assets/js/main.js?v={VERSION}" defer></script>'''

ESQUEMA = {
    "@context": "https://schema.org", "@type": "RealEstateAgent", "name": "RentalPlus",
    "url": DOMINIO, "logo": f"{DOMINIO}/assets/img/logo-oscuro.png", "telephone": TELEFONO, "email": EMAIL,
    "address": {"@type": "PostalAddress", "streetAddress": "C. del Aviador Zorita, 13, Oficina 402",
                "postalCode": "28020", "addressLocality": "Madrid", "addressCountry": "ES"},
    "parentOrganization": {"@type": "Organization", "name": "Realtyplus"},
    "sameAs": [INSTAGRAM, FACEBOOK],
}

def pagina(archivo, titulo, descripcion, cuerpo, imagen="banner.webp", extra_head=""):
    url = f"{DOMINIO}/" + ("" if archivo == "index.php" else archivo)
    html = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{descripcion}">
<link rel="canonical" href="{url}">
__HREFLANG__
<meta property="og:type" content="website">
<meta property="og:site_name" content="RentalPlus">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{descripcion}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMINIO}/assets/img/{imagen}">
<meta property="og:locale" content="es_ES">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#13294B">
<link rel="icon" type="image/png" href="assets/img/favicon.png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Poppins:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css?v={VERSION}">
<script type="application/ld+json">{json.dumps(ESQUEMA, ensure_ascii=False)}</script>
{extra_head}
</head>
<body class="{"inicio" if archivo == "index.php" else ""}">
{cabecera(archivo)}
<main>
{cuerpo}
</main>
{pie()}
</body>
</html>
'''
    alt = "" if archivo == "index.php" else archivo
    hreflang = (f'<link rel="alternate" hreflang="es" href="{DOMINIO}/{alt}">\n'
                f'<link rel="alternate" hreflang="en" href="{DOMINIO}/en/{alt}">\n'
                f'<link rel="alternate" hreflang="x-default" href="{DOMINIO}/{alt}">')
    html = html.replace("__HREFLANG__", hreflang)
    es = html.replace("__IDIOMA__", f'<a class="on" aria-current="true">ES</a><a href="en/{archivo}" lang="en" hreflang="en">EN</a>')
    (SALIDA / archivo).write_text(es, encoding="utf-8")
    en = html.replace("__IDIOMA__", f'<a href="../{archivo}" lang="es" hreflang="es">ES</a><a class="on" aria-current="true">EN</a>')
    (SALIDA / "en").mkdir(exist_ok=True)
    (SALIDA / "en" / archivo).write_text(a_ingles(en, alt), encoding="utf-8")

# ---------- Versión en inglés (sitio/en/) ----------
# Los textos están en textos-en.json: clave = texto en español, valor = texto en inglés.
TEXTOS_EN = {k: v for k, v in json.loads((RAIZ / "textos-en.json").read_text(encoding="utf-8")).items() if not k.startswith("_")}
FALTAN = set()
_LETRA = re.compile(r"[A-Za-zÁÉÍÓÚáéíóúñÑ]")

def _t(texto):
    limpio = htmlmod.unescape(texto.strip())
    if not limpio or (limpio not in TEXTOS_EN and not _LETRA.search(limpio)):
        return texto
    if limpio not in TEXTOS_EN:
        FALTAN.add(limpio); return texto
    ini = texto[:len(texto) - len(texto.lstrip())]; fin = texto[len(texto.rstrip()):]
    return ini + htmlmod.escape(TEXTOS_EN[limpio], quote=False) + fin

def _ld(o):
    if isinstance(o, dict): return {k: (v if k in ("@context", "@type", "url", "logo", "sameAs", "email", "telephone", "postalCode", "addressCountry") else _ld(v)) for k, v in o.items()}
    if isinstance(o, list): return [_ld(v) for v in o]
    if isinstance(o, str) and not o.startswith("http"):
        return TEXTOS_EN.get(o, o) if " " in o else o
    return o

def a_ingles(doc, alt):
    partes = re.split(r"(<script\b.*?</script>|<style\b.*?</style>)", doc, flags=re.S)
    for n, trozo in enumerate(partes):
        if trozo.startswith("<script") and 'application/ld+json' in trozo:
            cuerpo = trozo[trozo.index(">") + 1:-len("</script>")]
            partes[n] = trozo[:trozo.index(">") + 1] + json.dumps(_ld(json.loads(cuerpo)), ensure_ascii=False) + "</script>"
        elif not trozo.startswith(("<script", "<style")):
            trozo = re.sub(r">([^<]+)<", lambda m: ">" + _t(m.group(1)) + "<", trozo)
            trozo = re.sub(r'\b(alt|aria-label|title|placeholder|value)="([^"]*)"', lambda m: f'{m.group(1)}="{_t(m.group(2))}"', trozo)
            trozo = re.sub(r'(<meta (?:name|property)="(?:description|og:title|og:description)" content=")([^"]*)"', lambda m: m.group(1) + _t(m.group(2)) + '"', trozo)
            partes[n] = trozo
    doc = "".join(partes)
    doc = doc.replace('<html lang="es">', '<html lang="en">').replace('content="es_ES"', 'content="en_GB"')
    doc = doc.replace(f'<link rel="canonical" href="{DOMINIO}/{alt}">', f'<link rel="canonical" href="{DOMINIO}/en/{alt}">')
    doc = doc.replace(f'<meta property="og:url" content="{DOMINIO}/{alt}">', f'<meta property="og:url" content="{DOMINIO}/en/{alt}">')
    doc = re.sub(r'(src|href|action)="assets/', r'\1="../assets/', doc)
    return doc

# ---------- Bloques reutilizables ----------

def page_hero(titulo_html, texto, migas, ilustracion, boton=("Pedir valoración gratis", "contacto.php#formulario")):
    return f'''
<section class="ph">
  <span class="blob b1"></span><span class="blob b2"></span>
  <div class="wrap ph-in">
    <div class="ph-texto">
      <div class="migas"><a href="index.php">Inicio</a><span>/</span><span>{migas}</span></div>
      <h1>{titulo_html}</h1>
      <p>{texto}</p>
      <div class="ph-acciones">
        <a class="btn btn-primary btn-cuadrado" href="{boton[1]}">{boton[0]}</a>
        <a class="ph-tel" href="tel:{TEL_LINK}"><span>{i("phone")}</span>Llámanos al {TELEFONO}</a>
      </div>
    </div>
    <div class="ph-ilus"><img src="assets/img/{ilustracion}" alt="" fetchpriority="high"></div>
  </div>
</section>'''

def cta(titulo="¿Listo para alquilar sin preocupaciones?", texto="Te decimos gratis cuánto puedes cobrar de alquiler y qué plan te conviene."):
    return f'''
<section class="cta-naranja">
  <div class="wrap cta-in reveal">
    <div><h2>{titulo}</h2><p>{texto}</p></div>
    <div class="cta-botones">
      <a class="btn btn-blanco btn-cuadrado" href="contacto.php#formulario">Pedir valoración gratis {i("arrow")}</a>
      <a class="cta-tel" href="tel:{TEL_LINK}">{i("phone")} {TELEFONO}</a>
    </div>
  </div>
</section>'''

PASOS = [
    ("search", "Búsqueda del inquilino", "Publicamos tu vivienda y filtramos a los candidatos."),
    ("user-check", "Análisis y seguro de impago", "Verificamos solvencia y referencias, y aseguramos el cobro."),
    ("pen", "Contrato e inicio", "Contrato completo con firma digital, inventario y fianza."),
    ("euro", "Cobros e incidencias", "Cobramos cada mes, te liquidamos y resolvemos lo que surja."),
    ("key", "Fin del contrato", "Recibimos la vivienda, la revisamos y liquidamos la fianza."),
]

def bloque_pasos(titulo='Un método <span class="acento">simple</span> y <span class="acento">seguro</span>'):
    items = "".join(f'''
        <li class="reveal"><span class="n">{n}</span><div><h3>{t}</h3><p>{d}</p></div></li>''' for n, (ic, t, d) in enumerate(PASOS, 1))
    return f'''
<section class="metodo">
  <div class="wrap metodo-in">
    <div class="metodo-ilus reveal"><img src="assets/img/il-propietario.webp" alt="Propietario tranquilo mientras gestionamos su alquiler" loading="lazy" width="1100" height="1021"></div>
    <div>
      <span class="eyebrow">Cómo funciona</span>
      <h2>{titulo}</h2>
      <p class="lead" style="margin-top:12px">Nos ocupamos de todo el ciclo de vida del alquiler. Tú solo recibes tu renta y los avisos importantes.</p>
      <ol class="pasos-lista">{items}</ol>
      <div class="ph-acciones">
        <a class="btn btn-primary btn-cuadrado" href="contacto.php#formulario">Empezar ahora</a>
        <a class="btn btn-borde btn-cuadrado" href="planes.php">Ver planes</a>
      </div>
    </div>
  </div>
</section>'''

PLAN_ITEMS = [
    "Revisión de la documentación del inmueble",
    "Revisión y mejora del seguro del inmueble",
    "Evaluación del inquilino",
    "Garantías de impago",
    "Redacción y firma del contrato",
    "Inventario detallado del inmueble",
    "Gestión de suministros",
    "Gestión de la fianza",
    "Gestión de incidencias del inmueble",
    "Teléfono y app de atención al inquilino",
    "Cobro del alquiler y liquidación al propietario",
    "Gestión de incidencias en el cobro",
    "Revisión anual de la renta",
    "Recepción del inmueble y liquidación de la fianza al terminar",
    "App del propietario para seguir tu alquiler",
    "Asesoría legal continua",
    "Informes fiscales anuales",
    "Defensa jurídica ante impagos",
]
SOLO_PREMIUM = [
    "Seguro antiocupación",
    "Adelanto de rentas",
]

PLAN_PRINCIPALES = ["Evaluación del inquilino", "Garantías de impago", "Redacción y firma del contrato",
                    "Cobro del alquiler y liquidación al propietario", "Defensa jurídica ante impagos"]

def tarjetas_planes(completo=False):
    base = PLAN_PRINCIPALES if completo else ["Evaluación del inquilino y garantías de impago", "Contrato, inventario y fianza",
                                         "Cobro mensual y liquidación al propietario", "Incidencias, asesoría legal e informes fiscales"]
    resto = [t for t in PLAN_ITEMS if t not in PLAN_PRINCIPALES] if completo else []
    def lista(premium):
        li = "".join(f'<li>{i("check")}{t}</li>' for t in base)
        li += "".join(f'<li>{i("check")}<b>{t}</b></li>' if premium else f'<li class="no">{i("x")}{t}</li>' for t in SOLO_PREMIUM)
        return li
    def mas():
        if not resto: return ""
        li = "".join(f'<li>{i("check")}{t}</li>' for t in resto)
        return (f'<details class="plan-mas"><summary><span class="ver">Ver los {len(resto)} servicios más incluidos</span>'
                f'<span class="ocultar">Ver menos</span>{i("plus")}</summary><ul>{li}</ul></details>')
    return f'''
    <div class="planes">
      <div class="plan reveal">
        <h3>Plan Estándar</h3>
        <p>Toda la gestión del alquiler, sin preocupaciones.</p>
        <div class="precio-pais">{i("globe")}Precio según tu país</div>
        <ul>{lista(False)}</ul>
        {mas()}
        <a class="btn btn-ghost" href="contacto.php?plan=estandar#formulario">Contratar Estándar {i("arrow")}</a>
      </div>
      <div class="plan top reveal">
        <span class="tag">MÁS COMPLETO</span>
        <h3>Plan Premium</h3>
        <p>La máxima protección para tu alquiler.</p>
        <div class="precio-pais">{i("globe")}Precio según tu país</div>
        <ul>{lista(True)}</ul>
        {mas()}
        <a class="btn btn-primary" href="contacto.php?plan=premium#formulario">Contratar Premium {i("arrow")}</a>
      </div>
    </div>'''

# ---------- Páginas ----------

def inicio():
    ventajas = [
        ("user-check", "Inquilinos verificados", "Analizamos solvencia y referencias antes de firmar."),
        ("euro", "Cobros protegidos", "Garantías de impago en todos los planes y, con el Premium, adelanto de rentas."),
        ("shield", "Seguro antiocupación", "Tu vivienda protegida durante todo el alquiler."),
        ("scale", "Defensa jurídica", "Asesoría legal continua y defensa ante impagos."),
    ]
    servicios = [
        ("valoracion.webp", "chart", "Valoración gratuita", "Calculamos la renta adecuada según la zona, el estado del inmueble y la demanda real."),
        ("cobros.webp", "euro", "Cobros y liquidaciones", "El inquilino paga por nuestra plataforma segura y tú recibes tu liquidación cada mes."),
        ("reparaciones.webp", "wrench", "Reparaciones e incidencias", "Pintura, fontanería, electricidad… nosotros lo coordinamos y tú solo recibes el aviso."),
    ]
    faq = [
        ("¿Cuánto cuesta la gestión?", "El precio y los servicios de cada plan dependen del país donde esté tu vivienda. Cuéntanos tu caso y te enviamos una propuesta; la valoración del precio de alquiler es gratuita y sin compromiso."),
        ("¿Qué pasa si el inquilino no paga?", "Todos los planes incluyen garantías de impago y defensa jurídica. El Plan Premium suma seguro antiocupación y adelanto de rentas."),
        ("¿Cómo elegís al inquilino?", "Revisamos su documentación, su solvencia y sus referencias antes de proponértelo. Solo firmamos con inquilinos que pasan el análisis."),
        ("¿Puedo seguir mi alquiler?", "Sí. Tienes una app de propietario para ver cobros, liquidaciones e incidencias, y estarás siempre informado."),
        ("¿Dónde trabajáis?", "Nuestras oficinas centrales están en Madrid y, como parte del Grupo Realtyplus, contamos con equipos en varios países."),
    ]
    faq_schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

    cuerpo = f'''
<section class="banner">
  <img class="banner-foto" src="assets/img/banner.webp" alt="Edificio residencial en Madrid al atardecer" fetchpriority="high" width="2400" height="1340">
  <div class="wrap banner-in">
    <div class="banner-texto">
      <span class="banner-eyebrow">Gestión de alquileres de larga duración</span>
      <h1><span class="l1">Alquila tu vivienda</span> <span class="l2">y <span class="acento">olvídate</span> del resto</span></h1>
      <p>Inquilinos verificados, contrato digital, cobro cada mes y defensa jurídica. Nosotros nos ocupamos de todo.</p>
      <div class="banner-acciones">
        <a class="btn btn-primary btn-cuadrado" href="#valora">Valoración gratis</a>
        <a class="banner-link" href="planes.php">Ver planes {i("arrow")}</a>
      </div>
    </div>
    <div class="banner-pie">
      <div class="respaldo">
        <span class="respaldo-txt">Con el respaldo del grupo</span>
        <span class="respaldo-logo"><img src="assets/img/logo-realtyplus.png" alt="Realtyplus, servicios inmobiliarios" width="600" height="223"></span>
      </div>
      <ul>
        <li><b>+20</b> años de experiencia</li>
        <li><b>+20</b> países</li>
        <li>{i("pin")} Sede en Madrid</li>
        <li>{i("pen")} Contratos con firma digital</li>
      </ul>
    </div>
  </div>
</section>

<section class="valora-sec">
  <form class="valora" id="valora" aria-label="Pide una valoración gratuita">
    <label><span class="ico">{i("pin")}</span><span><small>Ciudad del inmueble</small><input name="ciudad" placeholder="Madrid" autocomplete="address-level2"></span></label>
    <label><span class="ico">{i("home")}</span><span><small>Tipo de inmueble</small>
      <select name="tipo"><option>Piso</option><option>Casa o chalet</option><option>Ático</option><option>Estudio</option><option>Otro</option></select></span></label>
    <label><span class="ico">{i("euro")}</span><span><small>Renta que esperas</small>
      <select name="renta"><option>Menos de 800 €</option><option selected>800 € – 1.200 €</option><option>1.200 € – 2.000 €</option><option>Más de 2.000 €</option><option>No lo sé</option></select></span></label>
    <button class="btn btn-primary" type="submit">{i("search")} Valorar gratis</button>
  </form>
  <p class="valora-nota">Valoración del precio de alquiler gratuita y sin compromiso.</p>
</section>

<section class="ventajas">
  <span class="blob b3"></span>
  <div class="wrap">
    <div class="sec-head center reveal">
      <h2>Tu alquiler, <span class="acento">protegido</span> de principio a fin</h2>
      <p class="lead">Todo lo que necesitas para alquilar con tranquilidad, en un solo servicio.</p>
    </div>
    <div class="grid-4">
      {"".join(f'<div class="tarjeta c{n} reveal"><span class="circ">{i(ic)}</span><h3>{t}</h3><p>{d}</p><span class="linea"></span></div>' for n, (ic, t, d) in enumerate(ventajas, 1))}
    </div>
  </div>
</section>

{bloque_pasos()}

<section class="porque">
  <div class="wrap grid-2">
    <div class="reveal">
      <h2>¿Por qué elegir <span class="acento">RentalPlus</span>?</h2>
      <p class="lead" style="margin-top:14px">Cuidamos tu patrimonio y buscamos siempre la máxima rentabilidad. Estarás siempre informado, pero con el problema ya resuelto.</p>
      <ul class="razones">
        <li><span class="cuad c1">{i("users")}</span>Un equipo experto del Grupo Realtyplus a tu lado</li>
        <li><span class="cuad c2">{i("smartphone")}</span>App del propietario para seguir cobros e incidencias</li>
        <li><span class="cuad c3">{i("pen")}</span>Contratos con firma digital desde cualquier lugar</li>
        <li><span class="cuad c4">{i("chart")}</span>Revisión anual de la renta e informes fiscales</li>
      </ul>
      <a class="btn btn-primary btn-cuadrado" href="nosotros.php">Conoce RentalPlus</a>
    </div>
    <div class="ilus-blob reveal"><span class="blob-fondo"></span><img src="assets/img/il-gestora.webp" alt="Gestora de RentalPlus revisando un alquiler" loading="lazy" width="1100" height="970"></div>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <div class="sec-head reveal">
      <div><span class="eyebrow">Nuestros servicios</span><h2>Todo lo que necesita tu alquiler</h2></div>
      <a class="link-arrow" href="tradicional.php">Ver todos los servicios {i("arrow")}</a>
    </div>
    <div class="grid-3">
      {"".join(f'<article class="card serv reveal"><img src="assets/img/{im}" alt="{t}" loading="lazy" width="558" height="398"><div class="body"><div class="ico-box">{i(ic)}</div><h3>{t}</h3><p>{d}</p></div></article>' for im, ic, t, d in servicios)}
    </div>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <div class="sec-head center reveal">
      <span class="eyebrow">Planes</span>
      <h2>Dos planes, a tu medida</h2>
      <p class="lead">Elige cuánto quieres despreocuparte. El precio y los servicios se adaptan a cada país.</p>
    </div>
    {tarjetas_planes()}
    <p class="nota" style="text-align:center"><a class="link-arrow" href="planes.php">Ver la comparativa completa {i("arrow")}</a></p>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <div class="sec-head center reveal"><span class="eyebrow">Preguntas frecuentes</span><h2>Lo que nos preguntan los propietarios</h2></div>
    <div class="faq reveal">
      {"".join(f'<details{" open" if n == 0 else ""}><summary>{q}{i("plus")}</summary><p>{a}</p></details>' for n, (q, a) in enumerate(faq))}
    </div>
  </div>
</section>

{cta()}
'''
    pagina("index.php", "RentalPlus | Gestión de alquiler de larga duración en Madrid",
           "Gestionamos tu alquiler de larga duración: inquilinos verificados, contrato, gestión de cobros y defensa jurídica. Valoración gratuita.",
           cuerpo, extra_head=f'<script type="application/ld+json">{json.dumps(faq_schema, ensure_ascii=False)}</script>')

def servicios():
    tarjetas = [
        ("valoracion.webp", "chart", "Valoración del precio de alquiler", "valoracion",
         "De forma gratuita calculamos la renta adecuada: características y estado del inmueble, ubicación, demanda, tendencias y alquileres recientes de viviendas similares en la zona."),
        ("documentos.webp", "file", "Documentación y contrato", "",
         "Revisamos la documentación del inmueble y del inquilino, mejoramos el seguro de la vivienda y redactamos un contrato de alquiler completo."),
        ("cobros.webp", "euro", "Sistema de cobros", "",
         "El inquilino paga a través de nuestra plataforma, con un sistema de seguridad encriptado. Tú recibes tu liquidación cada mes."),
        ("reparaciones.webp", "wrench", "Reparaciones e intervenciones", "",
         "Gestionamos las reparaciones que necesite tu vivienda para mantenerla en buen estado: pintura, fontanería, electricidad, carpintería, albañilería…"),
        ("firma-digital.webp", "pen", "Contratos con firma digital", "",
         "Firma desde cualquier parte del mundo con total seguridad. La firma digital garantiza la integridad y la autenticidad de cada documento."),
        ("casa-llaves.webp", "key", "Fin de contrato sin líos", "",
         "Recibimos la vivienda, hacemos una revisión exhaustiva y liquidamos la fianza sin contratiempos."),
    ]
    filas = [
        ("Revisión de la documentación del inmueble", False), ("Revisión y mejora del seguro de vivienda", False),
        ("Revisión de la documentación del inquilino", False), ("Análisis del inquilino y seguro de impago", True),
        ("Contrato de alquiler completo", False), ("Optimización del precio", False),
        ("Asesoría legal e informes fiscales", False), ("Inventario detallado del inmueble", False),
        ("Cambio de titular de suministros", False), ("Gestión de la fianza", False),
        ("Gestión del cobro", True), ("Gestión de incidencias en el cobro", False),
        ("Incidencias en el alquiler", True), ("Parte de incidencias al seguro", False),
        ("Intervenciones por incidencias", True), ("Revisión anual de la renta", False),
        ("Revisión al recibir el inmueble", False), ("Devolución de la fianza con liquidación", False),
        ("Seguro antiocupación", False),
    ]
    si, no = f'<span class="si">{i("check")}</span>', f'<span class="no">{i("x")}</span>'
    tabla = "".join(f'<tr><td>{t}</td><td>{si if p else no}</td><td class="rp">{si}</td></tr>' for t, p in filas)
    cuerpo = f'''
{page_hero('Gestión integral de tu <span class="acento">alquiler</span>', "Desde la búsqueda del inquilino hasta la devolución de la fianza: cuidamos tu patrimonio y simplificamos tu vida inmobiliaria.", "Servicios", "il-servicios.webp")}

<section>
  <div class="wrap grid-2">
    <div class="reveal">
      <span class="eyebrow">Metodología</span>
      <h2>Alquila sin tener que estar pendiente de nada</h2>
      <p class="lead" style="margin-top:16px">Cada alquiler tiene muchos trámites. Nosotros los hacemos por ti, en cada etapa.</p>
      <ul class="checks">
        <li><span class="tick">{i("check")}</span>Verificamos el estado del inmueble, buscamos inquilinos solventes y preparamos el contrato.</li>
        <li><span class="tick">{i("check")}</span>Gestionamos cobros, actualizaciones de renta, suministros, cambios de titularidad e incidencias.</li>
        <li><span class="tick">{i("check")}</span>Si hay un problema con los pagos, actuamos rápido y defendemos siempre tus intereses.</li>
        <li><span class="tick">{i("check")}</span>Al terminar, revisamos la vivienda y liquidamos la fianza sin contratiempos.</li>
      </ul>
      <a class="btn btn-primary" href="planes.php">Conocer los planes {i("arrow")}</a>
    </div>
    <div class="media reveal">
      <img src="assets/img/gestion.webp" alt="Gestión del alquiler con el propietario" loading="lazy">
      <div class="flot"><div class="ico-box">{i("smartphone")}</div><div><b>App del propietario</b><span>Sigue cobros e incidencias al momento</span></div></div>
    </div>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <div class="sec-head center reveal"><span class="eyebrow">Servicios</span><h2>Un servicio que va más allá de la gestión básica</h2></div>
    <div class="grid-3">
      {"".join(f'<article class="card serv reveal"{idattr(a)}><img src="assets/img/{im}" alt="{t}" loading="lazy"><div class="body"><div class="ico-box">{i(ic)}</div><h3>{t}</h3><p>{d}</p></div></article>' for im, ic, t, a, d in tarjetas)}
    </div>
  </div>
</section>

{bloque_pasos("El ciclo de vida del alquiler con RentalPlus")}

<section style="padding-top:0">
  <div class="wrap">
    <div class="sec-head center reveal"><span class="eyebrow">Comparativa</span><h2>Lo que RentalPlus hace por ti</h2></div>
    <div class="tabla reveal">
      <table>
        <thead><tr><th>Gestiones</th><th>Propietario sin agencia</th><th class="rp">RentalPlus</th></tr></thead>
        <tbody>{tabla}</tbody>
      </table>
    </div>
  </div>
</section>

{cta()}
'''
    pagina("tradicional.php", "Gestión de alquiler de larga duración | RentalPlus",
           "Valoración gratuita, inquilinos verificados, contrato con firma digital, cobros, reparaciones y fin de contrato. Toda la gestión de tu alquiler en Madrid.",
           cuerpo, "cocina.webp")

def planes():
    cuerpo = f'''
{page_hero('Planes a la medida de tus <span class="acento">necesidades</span>', "Dos planes según cuánto quieres despreocuparte. El precio y los servicios se adaptan a tu país.", "Planes", "il-planes.webp", ("Elegir mi plan", "#planes"))}

<section id="planes">
  <div class="wrap">
    {tarjetas_planes(completo=True)}
    <div class="nota">
      <p><b>Importante:</b> el precio, los servicios incluidos y las coberturas de cada plan varían según el país donde esté tu vivienda. Te confirmamos las condiciones exactas en tu propuesta personalizada.</p>
    </div>
  </div>
</section>

{bloque_pasos()}
{cta("¿No sabes qué plan elegir?", "Cuéntanos sobre tu vivienda y te recomendamos el plan que mejor encaja.")}
'''
    pagina("planes.php", "Planes de gestión de alquiler | RentalPlus",
           "Plan Estándar y Plan Premium: gestión completa del alquiler, garantías de impago, seguro antiocupación y adelanto de rentas. Compara qué incluye cada uno.",
           cuerpo, "piso-luminoso.webp")

def nosotros():
    valores = [
        ("users", "Equipo humano", "Un equipo profesional y una red comercial con sucursales y oficinas del Grupo."),
        ("globe", "Alcance internacional", "Esté donde esté tu propiedad, allí nos tienes a tu lado."),
        ("smartphone", "Tecnología", "Plataforma de cobros, firma digital y app del propietario."),
        ("shield", "Compromiso", "Defendemos siempre tus intereses y cuidamos tu patrimonio."),
    ]
    cuerpo = f'''
{page_hero('Somos tu mejor <span class="acento">aliado</span>', "RentalPlus es una empresa del Grupo Inmobiliario Realtyplus, especializada en la gestión de alquileres.", "Nosotros", "il-equipo.webp")}

<section>
  <div class="wrap grid-2">
    <div class="reveal">
      <span class="eyebrow">Nuestra empresa</span>
      <h2>¿Aún no conoces RentalPlus?</h2>
      <div class="prose" style="margin-top:18px">
        <p>RentalPlus forma parte del Grupo Inmobiliario Realtyplus, con más de 20 años de experiencia en servicios inmobiliarios y presencia en más de 20 países.</p>
        <p>Nuestro objetivo es ofrecerte un servicio excelente y alquilar tu propiedad con agilidad. Contamos con un gran equipo humano y una red comercial formada por las sucursales y oficinas del Grupo.</p>
        <p>Somos una empresa en crecimiento constante, en equipo, herramientas, tecnología y marketing. Todo, siempre a tu servicio.</p>
      </div>
      <div class="hero-actions"><a class="btn btn-primary" href="contacto.php#formulario">Habla con nosotros {i("arrow")}</a></div>
    </div>
    <div class="reveal">
      <button class="media" data-yt="{YOUTUBE_ID}" aria-label="Ver el vídeo de RentalPlus" style="border:0;background:none;cursor:pointer;padding:0;width:100%;display:block">
        <img src="https://i.ytimg.com/vi/{YOUTUBE_ID}/hqdefault.jpg" alt="Vídeo de presentación de RentalPlus" loading="lazy" style="aspect-ratio:16/9">
        <span class="flot" style="left:50%;top:50%;bottom:auto;transform:translate(-50%,-50%)"><span class="ico-box" style="background:var(--orange);color:#fff">{i("arrow")}</span><span><b>Ver vídeo</b><span>Conócenos en un minuto</span></span></span>
      </button>
    </div>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <div class="sec-head center reveal"><span class="eyebrow">Nuestra misión</span><h2>Ser tu aliado estratégico inmobiliario</h2></div>
    <div class="grid-4">
      {"".join(f'<div class="card reveal"><div class="ico-box navy">{i(ic)}</div><h3 style="margin:18px 0 6px">{t}</h3><p style="font-size:.92rem">{d}</p></div>' for ic, t, d in valores)}
    </div>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <div class="band reveal" style="padding:64px">
      <div class="cifras">
        <div class="cifra"><b><em>+</em>20</b><span>años de experiencia del Grupo Realtyplus</span></div>
        <div class="cifra"><b><em>+</em>20</b><span>países con presencia del grupo</span></div>
        <div class="cifra"><b>Madrid</b><span>oficinas centrales</span></div>
        <div class="cifra"><b>2</b><span>planes claros: Estándar y Premium</span></div>
      </div>
    </div>
  </div>
</section>

{cta()}
'''
    pagina("nosotros.php", "Sobre nosotros | RentalPlus, Grupo Realtyplus",
           "RentalPlus es la empresa de gestión de alquileres del Grupo Inmobiliario Realtyplus: más de 20 años de experiencia y presencia en más de 20 países.",
           cuerpo, "edificio.webp")

def contacto():
    mapa = "https://www.google.com/maps?q=C.+del+Aviador+Zorita+13,+28020+Madrid&output=embed"
    cuerpo = f'''
{page_hero('Será un placer <span class="acento">ayudarte</span>', "Cuéntanos sobre tu vivienda y te respondemos lo antes posible.", "Contacto", "il-contacto.webp", ("Ir al formulario", "#formulario"))}

<section>
  <div class="wrap contacto-grid">
    <div class="reveal">
      <span class="eyebrow">Contacto</span>
      <h2>Hablemos de tu alquiler</h2>
      <p class="lead" style="margin:14px 0 28px">Déjanos tus datos o usa cualquiera de estas vías.</p>
      <div class="datos">
        <a class="card dato" href="tel:{TEL_LINK}"><span class="ico-box">{i("phone")}</span><span><small>Teléfono</small><b>{TELEFONO}</b></span></a>
        <a class="card dato" href="mailto:{EMAIL}"><span class="ico-box">{i("mail")}</span><span><small>Correo general</small><b>{EMAIL}</b></span></a>
        <a class="card dato" href="mailto:{EMAIL_2}"><span class="ico-box navy">{i("mail")}</span><span><small>Soporte a clientes</small><b>{EMAIL_2}</b></span></a>
        <div class="card dato"><span class="ico-box navy">{i("pin")}</span><span><small>Oficina central</small><b>{DIRECCION}</b></span></div>
      </div>
      <div class="mapa" style="margin-top:20px"><iframe src="{mapa}" title="Mapa de la oficina de RentalPlus en Madrid" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
    </div>
    <form class="form reveal" id="contact" action="assets/php/enviar.php" method="post">
      <h3 id="formulario" style="font-size:1.5rem;margin-bottom:6px;scroll-margin-top:110px">Pide tu valoración gratuita</h3>
      <p style="margin-bottom:24px">Te contestamos en menos de 24 horas laborables.</p>
      <div class="fila">
        <div class="campo"><label for="f-nombre">Nombre completo</label><input id="f-nombre" name="nombre" required autocomplete="name"></div>
        <div class="campo"><label for="f-tel">Teléfono</label><input id="f-tel" name="telefono" type="tel" autocomplete="tel"></div>
      </div>
      <div class="campo"><label for="f-email">Correo electrónico</label><input id="f-email" name="email" type="email" required autocomplete="email"></div>
      <div class="fila">
        <div class="campo"><label for="f-ciudad">Ciudad del inmueble</label><input id="f-ciudad" name="ciudad" autocomplete="address-level2"></div>
        <div class="campo"><label for="f-tipo">Tipo de inmueble</label>
          <select id="f-tipo" name="tipo"><option value="">Elige uno</option><option>Piso</option><option>Casa o chalet</option><option>Ático</option><option>Estudio</option><option>Otro</option></select></div>
      </div>
      <div class="campo"><label for="f-asunto">Asunto</label><input id="f-asunto" name="asunto" required value="Quiero información sobre la gestión de mi alquiler"></div>
      <div class="campo"><label for="f-msg">Mensaje</label><textarea id="f-msg" name="mensaje" rows="5" required placeholder="Cuéntanos sobre tu vivienda"></textarea></div>
      <label class="acepto"><input type="checkbox" required> <span>He leído y acepto la <a href="privacidad.php" target="_blank">política de privacidad</a>.</span></label>
      <button class="btn btn-primary" type="submit" style="width:100%;justify-content:center">Enviar mensaje {i("arrow")}</button>
    </form>
  </div>
</section>
'''
    pagina("contacto.php", "Contacto | RentalPlus, gestión de alquileres en Madrid",
           f"Pide tu valoración gratuita. Llámanos al {TELEFONO}, escríbenos a {EMAIL} o visítanos en Madrid.",
           cuerpo, "gestion.webp")

def legal(archivo, titulo):
    cuerpo = f'''
{page_hero(titulo, "RentalPlus · Grupo Realtyplus", titulo, "il-gestora.webp")}
<section><div class="wrap prose">
  <!-- PENDIENTE: pegar aquí el texto legal que proporcione RentalPlus (responsable, finalidad, base legal, derechos, etc.). -->
  <p><b>Texto pendiente.</b> Esta página debe contener el texto legal oficial de RentalPlus.</p>
</div></section>'''
    pagina(archivo, f"{titulo} | RentalPlus", f"{titulo} de RentalPlus.", cuerpo, "edificio.webp")

def extras():
    paginas = ["", "tradicional.php", "planes.php", "nosotros.php", "contacto.php"]
    (SALIDA / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{DOMINIO}/{pre}{p}</loc></url>\n" for pre in ("", "en/") for p in paginas) + "</urlset>\n", encoding="utf-8")
    (SALIDA / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMINIO}/sitemap.xml\n", encoding="utf-8")
    (SALIDA / ".htaccess").write_text(
        "# Lo turístico ya no forma parte de RentalPlus: se redirige a la gestión de larga duración\n"
        "Redirect 301 /turistico.php https://rentalplus.org/tradicional.php\n\n"
        "# Siempre sin www\n"
        "RewriteEngine On\n"
        "RewriteCond %{HTTP_HOST} ^www\\.rentalplus\\.org$ [NC]\n"
        "RewriteRule ^(.*)$ https://rentalplus.org/$1 [R=301,L]\n\n"
        "# Caché de recursos estáticos\n"
        "<IfModule mod_expires.c>\n  ExpiresActive On\n  ExpiresByType image/webp \"access plus 1 year\"\n"
        "  ExpiresByType image/png \"access plus 1 year\"\n  ExpiresByType image/svg+xml \"access plus 1 year\"\n"
        "  ExpiresByType text/css \"access plus 1 month\"\n  ExpiresByType application/javascript \"access plus 1 month\"\n</IfModule>\n",
        encoding="utf-8")

if __name__ == "__main__":
    if SALIDA.exists():
        shutil.rmtree(SALIDA)
    (SALIDA / "assets").mkdir(parents=True)
    for carpeta in ("css", "js", "img"):
        shutil.copytree(RAIZ / "assets" / carpeta, SALIDA / "assets" / carpeta)
    inicio(); servicios(); planes(); nosotros(); contacto()
    legal("privacidad.php", "Política de privacidad"); legal("aviso-legal.php", "Aviso legal")
    extras()
    print("Listo:", sorted(p.name for p in SALIDA.iterdir()))
    if FALTAN:
        print("\nAVISO: faltan estas traducciones en textos-en.json (salen en español en /en/):")
        for t in sorted(FALTAN): print("  -", t)
