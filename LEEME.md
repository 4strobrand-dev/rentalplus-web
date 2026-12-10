# Web RentalPlus — rediseño (diciembre 2026)

Rediseño completo de rentalplus.org, con las referencias que se compartieron: hero grande con foto, barra tipo buscador, tarjetas de ventajas, pasos, cifras, FAQ y CTA final.
Inicio con banner a pantalla completa (foto aérea de Madrid al atardecer, menú transparente, titular grande en mayúsculas, franja naranja y el logo de Realtyplus bajo «Con el respaldo del grupo»).
**Estilo v3 (menos genérico):** fondo claro con toques melocotón, personajes 3D ilustrados (Gemini), tarjetas con círculos de icono de colores, método en 5 pasos numerados, «¿Por qué elegir RentalPlus?» con ilustración y franja naranja de llamada a la acción. Las páginas interiores tienen un banner claro con el texto a la izquierda y una ilustración 3D a la derecha.
Todas las fotos e ilustraciones son nuevas, generadas con Gemini. Cada foto tiene una escena y unos colores distintos (fondo azul marino, calle de Madrid, puerta verde, fondo terracota, parque, armario de llaves) para que no parezcan la misma; las versiones anteriores están en `fotos-gemini/anteriores/`.
En Planes se ven las 5 cosas principales y los extras del Premium; el resto se despliega con «Ver los 13 servicios más incluidos».
**Dos idiomas:** español en la raíz e inglés en `en/`, con un selector ES / EN en la cabecera. Las traducciones están en `textos-en.json` y `build.py` avisa si falta alguna.
**Planes sin precio:** el precio y los servicios dependen del país, y ya no se menciona el cobro a principios de mes.
Colores: azul marino `#13294B` + el naranja del logo `#F76F31`, sobre fondo claro.
**Se eliminó todo lo turístico**: la página Turístico, la tarjeta del Inicio y las frases que lo mencionaban.

## Carpetas

| Carpeta / archivo | Qué es |
|---|---|
| `build.py` | Genera la web. Aquí están todos los textos y los datos de contacto. |
| `assets/` | Estilos (`css/style.css`), interacciones (`js/main.js`), fotos y logos (`img/`). |
| `sitio/` | **La web lista para subir.** Se genera con `build.py`; no la edites a mano. |
| `textos-en.json` | Traducciones al inglés (texto en español → texto en inglés). |
| `INSTRUCCIONES-TECNOLOGIA.md` | Instrucciones de subida para el equipo de Tecnología. |
| `ver.py` | Vista previa en local: http://localhost:8791 |
| `fotos-gemini/` | Fotos nuevas generadas con Gemini, en tamaño completo (las de la web son versiones WebP ligeras en `assets/img/`). |
| `ilustraciones/` | Ilustraciones 3D en tamaño completo (las de la web son `assets/img/il-*.webp`, con fondo transparente). |
| `original/` | Copia de las imágenes de la web antigua (ya no se usan). |
| `revision-rentalplus-org.md` | Revisión de la web actual. |

```bash
python3 build.py
```

```bash
python3 ver.py
```

## Páginas

Se mantienen los mismos nombres que en la web actual para no romper enlaces ni perder posiciones en Google:

- `index.php`: Inicio
- `tradicional.php`: Servicios (larga duración)
- `planes.php`: Planes
- `nosotros.php`: Nosotros
- `contacto.php`: Contacto
- `privacidad.php` y `aviso-legal.php`: nuevas y **sin texto todavía**
- `turistico.php`: ya no existe; el `.htaccess` la redirige a `tradicional.php`

Ya incluye título y descripción propios en cada página, `lang="es"`, un h1 por página, Open Graph, datos estructurados (empresa + FAQ), `sitemap.xml`, `robots.txt`, redirección de www a sin www, imágenes WebP con carga diferida, casilla de privacidad en el formulario y año automático en el pie.

## Para subirla

1. Copia **todo el contenido de `sitio/`** a la raíz del hosting, sustituyendo los archivos actuales.
2. **No borres `assets/php/enviar.php` del servidor.** El formulario sigue usándolo: envía nombre, email, asunto y mensaje, y el teléfono, la ciudad y el tipo de inmueble van dentro del mensaje.
3. Si ya existe un `.htaccess` en el servidor, junta su contenido con el nuevo en lugar de sustituirlo.
4. Haz una prueba del formulario cuando esté subida.

## Pendiente

- [ ] **WhatsApp:** pon el número en `WHATSAPP` dentro de `build.py`. Mientras esté vacío, no aparece el botón.
- [ ] **Textos legales:** política de privacidad y aviso legal, en español y en inglés.
- [ ] **Reseñas reales:** no se pusieron testimonios inventados. Cuando haya reseñas de Google, se añade una sección.
- [ ] Decidir si el enlace «Área de clientes» se queda en el menú.

## Demo en GitHub

- Repositorio público: https://github.com/4strobrand-dev/rentalplus-web
- Vista previa (GitHub Pages): https://4strobrand-dev.github.io/rentalplus-web/
- `github-demo/` es la copia que se subió: las páginas en `.html` con `noindex`, para que Google no la confunda con rentalplus.org. En la demo el formulario no envía.
