# Web de Gramunt Abogados

Web estática (HTML, CSS y un JavaScript pequeño), sin dependencias. Se sube tal cual a cualquier alojamiento (el actual de WordPress, Netlify, Cloudflare Pages, etc.).

## Verla en local

```bash
cd web-gramunt
python3 -m http.server 8000
```

Y abre `http://localhost:8000`. Abrir el `index.html` con doble clic también funciona, pero el navegador bloquea las fuentes locales.

## Estructura

| Archivo | Qué es |
| --- | --- |
| `index.html` | Portada: despacho, áreas, Segunda Oportunidad, artículos, contacto |
| `articulos/` | Índice y artículos (generados, no editar a mano) |
| `tools/build-articulos.py` | Fuente de los artículos: se publica uno nuevo aquí |
| `styles.css`, `tokens.css`, `base.css` | Diseño |
| `main.js` | Fondo animado, pestañas de áreas, aparición al hacer scroll, formulario |
| `fonts/` | Newsreader y Hanken Grotesk servidas desde el propio dominio (licencia OFL) |
| `sitemap.xml`, `robots.txt`, `llms.txt`, `articulos/feed.xml` | Para Google y para los asistentes de IA |

## Publicar un artículo

1. Añade un bloque al principio de la lista `ARTICULOS` en `tools/build-articulos.py` (slug, fecha, área, título, descripción, entradilla, cuerpo en HTML y fuentes).
2. Ejecuta `python3 tools/build-articulos.py`.
3. Añade la fila nueva al bloque «¿Qué ha cambiado en la ley?» de `index.html` (las tres más recientes).

Cada artículo sale con autor colegiado, fecha, fuente oficial enlazada y datos estructurados (`Article`, `BreadcrumbList`), y entra en el sitemap, el feed y `llms.txt`.

## Pendiente antes de publicar

- Nombre del segundo letrado (marcado con borde discontinuo en «¿Quién llevará su asunto?»).
- Horario de atención (en «¿Dónde nos encuentra?»).
- Número de colegiado de Manuel, NIF y páginas de aviso legal, privacidad y cookies (LSSI y RGPD).
- Conectar el formulario: poner la URL del servicio de envío en `data-endpoint` del `<form>` (por ejemplo Formspree o el propio hosting). Hasta entonces avisa de que no se ha enviado nada.
- Revisar los textos de las áreas añadidas (Sucesiones, Consumo, Contencioso-administrativo) y los tres artículos.
- Confirmar el código postal 08010 y añadir el piso.
