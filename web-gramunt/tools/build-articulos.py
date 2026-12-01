"""Genera articulos/: el índice, cada artículo, feed.xml, sitemap.xml y llms.txt.

Para publicar un artículo nuevo: añada un diccionario a ARTICULOS (el más reciente
primero) y ejecute `python3 tools/build-articulos.py` desde la carpeta web-gramunt.
"""
import html
import json
import pathlib
from datetime import datetime, timezone
from email.utils import format_datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://www.gramunt-abogados.com"
AUTOR = "Manuel Gramunt"
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]

ARTICULOS = [
    {
        "slug": "desahucio-por-impago-real-decreto-ley-29-2026",
        "fecha": "2026-12-01",
        "area": "Arrendamientos",
        "titulo": "Desahucio por impago: la nueva enervación si el inquilino es vulnerable",
        "descripcion": "El Real Decreto-ley 29/2026 obliga a la Administración a pagar la deuda o a ofrecer vivienda cuando el inquilino demandado es vulnerable. Qué cambia para el propietario.",
        "entradilla": "Desde el 8 de octubre de 2026, si el inquilino demandado acredita vulnerabilidad económica, la Administración debe ofrecerle una vivienda o pagar al propietario.",
        "cuerpo": """
<p class="dropcap">El artículo 22 de la Ley de Enjuiciamiento Civil regula la enervación del desahucio: la posibilidad de que el inquilino demandado por impago pague lo que debe y conserve el contrato. El Real Decreto-ley 29/2026, de 6 de octubre, ha añadido un apartado 6 que crea una segunda vía, distinta de la ordinaria.</p>
<h2>La enervación de siempre</h2>
<p>El inquilino puede parar el desahucio si, dentro del plazo del requerimiento judicial, paga o consigna todo lo reclamado en la demanda y lo que deba en ese momento (artículo 22.4 LEC). No cabe si ya enervó antes, salvo que el cobro fallara por causa del propietario, ni cuando el propietario le requirió de pago de forma fehaciente al menos treinta días antes de demandar y la deuda seguía pendiente.</p>
<h2>La nueva enervación extraordinaria</h2>
<p>Cuando se acredita que el inquilino está en situación de vulnerabilidad económica y la Administración competente no le ofrece una alternativa habitacional adecuada, esa Administración queda obligada a enervar la acción: debe pagar o consignar todas las cantidades reclamadas, las devengadas hasta el pago y las costas del propietario (artículo 22.6 LEC).</p>
<ul>
<li>El juzgado comunica la vulnerabilidad a la Administración, que dispone de un plazo máximo e improrrogable de dos meses.</li>
<li>Durante esos dos meses el procedimiento, y en su caso el lanzamiento, quedan suspendidos.</li>
<li>Si la Administración paga o consigna a tiempo, se declara enervada la acción y el contrato sigue vigente.</li>
<li>Si no ofrece vivienda ni paga, queda subrogada automáticamente en la posición deudora del inquilino, no hay lanzamiento y el contrato se mantiene hasta su expiración mientras dure la vulnerabilidad.</li>
</ul>
<h2>Lo que conviene saber si es propietario</h2>
<p>Esta enervación es independiente de la ordinaria: no cuenta como enervación anterior y procede aunque usted haya enviado el requerimiento fehaciente de treinta días. A cambio, el pago lo asume la Administración, con intereses si se retrasa una vez acordado por el tribunal.</p>
<p>La norma excluye el supuesto previsto en el artículo 2.1 del propio Real Decreto-ley. Antes de demandar conviene revisar en qué situación encaja su contrato y documentar bien la deuda: de ello depende cuánto tardará en cobrar y quién le pagará.</p>
""",
        "fuentes": [("Artículo 22 de la Ley 1/2000, de Enjuiciamiento Civil (BOE consolidado)", "https://www.boe.es/buscar/act.php?id=BOE-A-2000-323")],
    },
    {
        "slug": "ley-segunda-oportunidad-que-deudas-se-cancelan",
        "fecha": "2026-12-01",
        "area": "Segunda Oportunidad",
        "titulo": "Qué deudas cancela la Ley de Segunda Oportunidad, y cuáles no",
        "descripcion": "La exoneración alcanza a casi todas las deudas de un particular o autónomo de buena fe. Hacienda y Seguridad Social, hasta 10.000 euros cada una. Lo que queda fuera.",
        "entradilla": "La regla es que se cancela todo lo que no se puede pagar. Las excepciones están tasadas en el artículo 489 del texto refundido de la Ley Concursal.",
        "cuerpo": """
<p class="dropcap">La exoneración del pasivo insatisfecho, conocida como Ley de Segunda Oportunidad, permite a una persona física de buena fe, sea particular o autónomo, liberarse de las deudas que no puede pagar. El texto refundido de la Ley Concursal, en la redacción dada por la Ley 16/2022, fija qué deudas se cancelan.</p>
<h2>La regla: todas las deudas insatisfechas</h2>
<p>La exoneración se extiende a la totalidad de las deudas que quedan sin pagar (artículo 489.1). En la práctica: préstamos personales, tarjetas de crédito, descubiertos, deudas con proveedores y avales prestados a terceros.</p>
<h2>Hacienda y Seguridad Social, con límite</h2>
<p>Las deudas con la Agencia Tributaria pueden exonerarse hasta 10.000 euros por deudor: los primeros 5.000 euros, íntegramente, y a partir de ahí el 50&nbsp;% hasta ese máximo. Las deudas con la Seguridad Social, por el mismo importe y en las mismas condiciones. Este beneficio sólo se concede en la primera exoneración (artículo 489.3).</p>
<h2>Lo que no se cancela</h2>
<ul>
<li>La responsabilidad civil extracontractual por muerte o daños personales, y las indemnizaciones por accidente de trabajo o enfermedad profesional.</li>
<li>La responsabilidad civil derivada de delito.</li>
<li>Las deudas por alimentos.</li>
<li>Los salarios de los últimos sesenta días de trabajo, con los límites legales, si no los asumió el Fondo de Garantía Salarial.</li>
<li>Las multas penales y las sanciones administrativas muy graves.</li>
<li>Las costas y gastos de la propia solicitud de exoneración.</li>
<li>Las deudas con garantía real, como la hipoteca, dentro del límite del privilegio especial.</li>
</ul>
<p>Además, el juez puede excluir otra deuda cuando cancelarla dejaría insolvente al acreedor (artículo 489.2).</p>
<h2>Resultados recientes del despacho</h2>
<p>En un mismo mes obtuvimos la exoneración de 97.636&nbsp;euros de deuda de un cliente y de 51.754&nbsp;euros de otro, y un acuerdo que redujo en más de 12.000&nbsp;euros la deuda de un tercero, que paga el resto según sus posibilidades. Por secreto profesional no publicamos sus nombres.</p>
""",
        "fuentes": [("Artículo 489 del Real Decreto Legislativo 1/2020, texto refundido de la Ley Concursal (BOE consolidado)", "https://www.boe.es/buscar/act.php?id=BOE-A-2020-4859")],
    },
    {
        "slug": "responsabilidad-administrador-deudas-sociales",
        "fecha": "2026-12-01",
        "area": "Mercantil",
        "titulo": "Cuándo responde el administrador de las deudas de su sociedad",
        "descripcion": "Si la sociedad incurre en causa de disolución y el administrador no actúa en dos meses, responde con su patrimonio de las deudas posteriores. Cómo evitarlo.",
        "entradilla": "El artículo 367 de la Ley de Sociedades de Capital da al administrador dos meses para reaccionar. Pasado ese plazo, responde personalmente.",
        "cuerpo": """
<p class="dropcap">Una sociedad limitada o anónima protege el patrimonio de sus socios, pero no siempre el de sus administradores. Cuando la sociedad entra en causa de disolución, por ejemplo porque sus pérdidas dejan el patrimonio neto por debajo de la mitad del capital social, la ley exige al administrador que actúe.</p>
<h2>Dos meses para convocar la junta</h2>
<p>El administrador debe convocar la junta general en el plazo de dos meses desde que concurre la causa de disolución, para que acuerde disolver la sociedad o remover la causa. Si la junta no se constituye o rechaza la disolución, debe solicitarla al juzgado en otros dos meses (artículo 367.1 de la Ley de Sociedades de Capital).</p>
<h2>Qué pasa si no lo hace</h2>
<p>Responde solidariamente, con su propio patrimonio, de las obligaciones sociales posteriores a la causa de disolución. Y la ley invierte la carga de la prueba: salvo prueba en contrario, las deudas que un acreedor reclama judicialmente se presumen posteriores (artículo 367.2).</p>
<h2>Cómo se evita</h2>
<p>El administrador no responde si, dentro de esos dos meses, comunica al juzgado que ha abierto negociaciones con los acreedores para alcanzar un plan de reestructuración, o solicita la declaración de concurso de la sociedad (artículo 367.3). Si el plan no llega a buen puerto, el plazo se reanuda cuando la comunicación deja de producir efectos.</p>
<h2>Si usted es acreedor</h2>
<p>La misma norma es la herramienta para cobrar de una sociedad sin bienes: si su crédito nació después de la causa de disolución y el administrador no actuó, puede reclamarle a él. Conviene reunir las cuentas anuales depositadas en el Registro Mercantil, que permiten fechar las pérdidas.</p>
""",
        "fuentes": [("Artículo 367 del Real Decreto Legislativo 1/2010, Ley de Sociedades de Capital (BOE consolidado)", "https://www.boe.es/buscar/act.php?id=BOE-A-2010-10544")],
    },
]


def fecha_es(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} de {MESES[int(m) - 1]} de {y}"


def head(title, desc, canonical, prefix, extra_ld, og_type="website"):
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="es_ES">
<meta property="og:site_name" content="Gramunt Abogados">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/img/og-gramunt.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{prefix}favicon.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="Artículos de Gramunt Abogados" href="{prefix}articulos/feed.xml">
<link rel="preload" href="{prefix}fonts/newsreader-latin-300-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{prefix}styles.css">
<script>document.documentElement.classList.add('js');</script>
<script type="application/ld+json">
{json.dumps(extra_ld, ensure_ascii=False, indent=2)}
</script>
</head>
<body>
<a class="skip" href="#main">Ir al contenido</a>
<div class="air" aria-hidden="true"></div>
<header class="mast">
  <div class="container mast__inner">
    <nav aria-label="Principal">
      <ul class="mast__links">
        <li><a href="{prefix}#despacho">Despacho</a></li>
        <li><a href="{prefix}#areas">Áreas</a></li>
        <li><a href="{prefix}#segunda-oportunidad">Segunda Oportunidad</a></li>
        <li><a href="{prefix}articulos/" aria-current="page">Artículos</a></li>
      </ul>
    </nav>
    <a class="wordmark" href="{prefix}" aria-label="Gramunt Abogados, inicio">Gramunt Abogados</a>
    <div class="mast__act">
      <a class="mast__tel" href="tel:+34933171400">93 317 14 00</a>
      <a class="btn btn--small" href="{prefix}#contacto">Contacto</a>
    </div>
  </div>
</header>
"""


def foot(prefix):
    return f"""<footer class="foot">
  <div class="container">
    <div class="foot__grid">
      <div>
        <p class="foot__mark">Gramunt Abogados</p>
        <p>Asesoramiento y defensa judicial en Barcelona desde 1989.</p>
      </div>
      <nav aria-labelledby="f-desp"><h2 id="f-desp">Despacho</h2><ul><li><a href="{prefix}#despacho">Quiénes somos</a></li><li><a href="{prefix}#contacto">Contacto</a></li><li><a href="{prefix}articulos/">Artículos</a></li></ul></nav>
      <nav aria-labelledby="f-areas"><h2 id="f-areas">Áreas</h2><ul><li><a href="{prefix}#area-segunda-oportunidad">Segunda Oportunidad</a></li><li><a href="{prefix}#area-concursal">Concursal</a></li><li><a href="{prefix}#area-mercantil">Mercantil</a></li><li><a href="{prefix}#area-civil">Civil</a></li></ul></nav>
      <div><h2>Contacto</h2><ul><li><a href="tel:+34933171400">93 317 14 00</a></li><li><a href="tel:+34654059526">654 059 526</a></li><li><a href="mailto:mgramunt@icab.es">mgramunt@icab.es</a></li></ul></div>
      <div><h2>Síganos</h2><ul><li><a href="https://www.linkedin.com/in/manuel-gramunt-85995710/" rel="noopener">LinkedIn</a></li><li><a href="https://www.facebook.com/gramuntabogados" rel="noopener">Facebook</a></li></ul></div>
    </div>
    <div class="foot__legal">
      <p>© 2026 Gramunt Abogados. Manuel Gramunt, abogado colegiado en el ICAB.</p>
      <p>Carrer de Casp, 37, 08010 Barcelona</p>
    </div>
  </div>
</footer>
<script src="{prefix}main.js" defer></script>
</body>
</html>
"""


PUBLISHER = {"@type": "LegalService", "@id": f"{SITE}/#despacho", "name": "Gramunt Abogados", "url": f"{SITE}/"}
AUTHOR = {"@type": "Person", "@id": f"{SITE}/#manuel-gramunt", "name": AUTOR, "jobTitle": "Abogado, fundador de Gramunt Abogados", "url": f"{SITE}/#despacho"}


def articulo(a):
    url = f"{SITE}/articulos/{a['slug']}.html"
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Article",
                "headline": a["titulo"],
                "description": a["descripcion"],
                "datePublished": a["fecha"],
                "dateModified": a["fecha"],
                "inLanguage": "es-ES",
                "articleSection": a["area"],
                "mainEntityOfPage": url,
                "image": f"{SITE}/img/og-gramunt.jpg",
                "author": AUTHOR,
                "publisher": PUBLISHER,
                "citation": [u for _, u in a["fuentes"]],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{SITE}/"},
                    {"@type": "ListItem", "position": 2, "name": "Artículos", "item": f"{SITE}/articulos/"},
                    {"@type": "ListItem", "position": 3, "name": a["titulo"], "item": url},
                ],
            },
        ],
    }
    fuentes = "".join(f'<li><a href="{u}" rel="noopener">{html.escape(t)}</a></li>' for t, u in a["fuentes"])
    return head(f"{a['titulo']} | Gramunt Abogados", a["descripcion"], url, "../", ld, "article") + f"""
<main id="main" class="paper">
  <div class="container">
    <nav class="crumbs" aria-label="Migas de pan"><ol><li><a href="../">Inicio</a></li><li><a href="./">Artículos</a></li><li aria-current="page">{html.escape(a['area'])}</li></ol></nav>
    <article class="art">
      <aside class="art__meta">
        <p><b>{AUTOR}</b>Abogado, colegiado en el ICAB desde 1989</p>
        <p><b><time datetime="{a['fecha']}">{fecha_es(a['fecha'])}</time></b>Publicado</p>
        <p><b>{html.escape(a['area'])}</b>Área</p>
        <a class="btn btn--small" href="../#contacto">Consultar su caso</a>
      </aside>
      <div class="art__body">
        <h1>{html.escape(a['titulo'])}</h1>
        <p class="lead">{html.escape(a['entradilla'])}</p>
        <div class="prose">
{a['cuerpo'].strip()}
          <h2>Fuentes</h2>
          <ul>{fuentes}</ul>
        </div>
        <p class="note">Este artículo explica la norma con carácter general y no sustituye al estudio de su caso concreto.</p>
        <div class="art__cta">
          <p>¿Le afecta? Lo revisamos con usted en una primera consulta.</p>
          <a class="btn btn--primary" href="../#contacto">Pedir una consulta</a>
        </div>
      </div>
    </article>
  </div>
</main>
""" + foot("../")


def indice():
    url = f"{SITE}/articulos/"
    ld = {
        "@context": "https://schema.org",
        "@type": "Blog",
        "name": "Artículos de Gramunt Abogados",
        "url": url,
        "inLanguage": "es-ES",
        "publisher": PUBLISHER,
        "blogPost": [{"@type": "BlogPosting", "headline": a["titulo"], "datePublished": a["fecha"], "url": f"{SITE}/articulos/{a['slug']}.html", "author": AUTHOR} for a in ARTICULOS],
    }
    filas = "\n".join(
        f"""        <li><a href="{a['slug']}.html">
          <time datetime="{a['fecha']}">{fecha_es(a['fecha'])}</time>
          <div><h3>{html.escape(a['titulo'])}</h3>{'<p>' + html.escape(a['descripcion']) + '</p>' if i == 0 else ''}</div>
          <span class="area">{html.escape(a['area'])}</span>
        </a></li>"""
        for i, a in enumerate(ARTICULOS)
    )
    return head("Artículos sobre derecho civil, mercantil y concursal | Gramunt Abogados", "Novedades legales explicadas por Gramunt Abogados, con el artículo citado: Segunda Oportunidad, concursal, mercantil, arrendamientos y más.", url, "../", ld) + f"""
<main id="main" class="paper">
  <div class="container">
    <nav class="crumbs" aria-label="Migas de pan"><ol><li><a href="../">Inicio</a></li><li aria-current="page">Artículos</li></ol></nav>
    <section class="sec--s" aria-labelledby="art-title">
      <div class="head">
        <h1 id="art-title" class="h1--index">¿Qué ha cambiado en la ley?</h1>
        <p class="lead">Lo explicamos cuando cambia, con el artículo citado y lo que significa para usted.</p>
      </div>
      <ul class="index">
{filas}
      </ul>
    </section>
  </div>
</main>
""" + foot("../")


def feed():
    items = "".join(
        f"""  <item><title>{html.escape(a['titulo'])}</title><link>{SITE}/articulos/{a['slug']}.html</link><guid>{SITE}/articulos/{a['slug']}.html</guid><pubDate>{format_datetime(datetime.fromisoformat(a['fecha']).replace(hour=9, tzinfo=timezone.utc))}</pubDate><description>{html.escape(a['descripcion'])}</description></item>\n"""
        for a in ARTICULOS
    )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
  <title>Artículos de Gramunt Abogados</title><link>{SITE}/articulos/</link><language>es-es</language>
  <description>Novedades legales explicadas por Gramunt Abogados, Barcelona.</description>
{items}</channel></rss>
"""


def sitemap():
    urls = [(f"{SITE}/", ARTICULOS[0]["fecha"]), (f"{SITE}/articulos/", ARTICULOS[0]["fecha"])]
    urls += [(f"{SITE}/articulos/{a['slug']}.html", a["fecha"]) for a in ARTICULOS]
    body = "".join(f"  <url><loc>{u}</loc><lastmod>{d}</lastmod></url>\n" for u, d in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}</urlset>\n'


def llms():
    arts = "\n".join(f"- [{a['titulo']}]({SITE}/articulos/{a['slug']}.html): {a['descripcion']}" for a in ARTICULOS)
    return f"""# Gramunt Abogados

> Bufete de abogados en Barcelona (Carrer de Casp, 37) fundado en 1989 por Manuel Gramunt, abogado colegiado en el Colegio de la Abogacía de Barcelona (ICAB) desde 1989 y licenciado en Derecho por la Universidad de Barcelona. Asesoramiento y defensa judicial en derecho civil, mercantil, concursal y Ley de Segunda Oportunidad.

## Áreas de práctica

- Ley de Segunda Oportunidad: exoneración de deudas o plan de pagos para particulares y autónomos.
- Defensa concursal: concurso de acreedores de empresas y autónomos, acuerdos extrajudiciales y paraconcursales.
- Derecho mercantil: responsabilidad de administradores, defensa del socio minoritario y del administrador social.
- Derecho civil: arrendamientos urbanos, contratación inmobiliaria y reclamaciones económicas.
- Sucesiones, consumo y contencioso-administrativo.

## Contacto

- Teléfonos: +34 933 171 400 y +34 654 059 526
- Correo: mgramunt@icab.es
- Dirección: Carrer de Casp, 37, 08010 Barcelona

## Artículos

{arts}
"""


def main():
    out = ROOT / "articulos"
    out.mkdir(exist_ok=True)
    for a in ARTICULOS:
        (out / f"{a['slug']}.html").write_text(articulo(a), encoding="utf-8")
    (out / "index.html").write_text(indice(), encoding="utf-8")
    (out / "feed.xml").write_text(feed(), encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    (ROOT / "llms.txt").write_text(llms(), encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    print(f"{len(ARTICULOS)} artículos, índice, feed, sitemap, llms.txt y robots.txt generados")


if __name__ == "__main__":
    main()
