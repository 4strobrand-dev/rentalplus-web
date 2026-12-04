# Revisión de rentalplus.org — 03-12-2026

Páginas revisadas: Inicio, Nosotros, Larga duración (`tradicional.php`), Planes (`planes.php`), Turístico, Contacto. En escritorio y en móvil (375 px).

## Prioridad alta

1. **Quitar todo lo turístico (decidido 03-12-2026).** RentalPlus solo comunica larga duración. Cambios exactos (ver «Cambios para quitar lo turístico» más abajo).
2. **Sin llamada a la acción clara.** En Inicio no hay ningún botón tipo «Calcula cuánto puedes ganar» o «Quiero que gestionen mi piso». El único «Contáctanos» está al final. Falta también un botón de WhatsApp (no hay ninguno en toda la web).
3. **Los precios están escondidos.** El 9 % (Estándar) y el 11 % (Premium) aparecen en letra pequeña al pie de `planes.php`. Es el dato que más convence: tiene que ir arriba, en cada tarjeta del plan.
4. **Formulario de contacto sin casilla de privacidad.** Solo pide nombre, email y asunto. En España (RGPD) hace falta una casilla de aceptación con enlace a la política de privacidad. Además conviene pedir el teléfono y la ciudad del inmueble.
5. **El widget de Google Translate tapa el título en móvil.** El recuadro «Seleccionar idioma» queda flotando encima del titular («GEST… INTEGRAL») y del texto al hacer scroll.

## SEO (por qué no aparece en Google)

- Todas las páginas se llaman igual: `<title>RentalPlus</title>`. Cada una necesita su título, p. ej. «Gestión de alquiler de larga duración en Madrid | RentalPlus».
- La meta descripción está vacía en todas las páginas.
- No hay ningún `<h1>`. El titular del inicio es un `<h2>` repetido 5 veces (el carrusel), lo que confunde a Google.
- La página está marcada como inglés (`lang="en"`) cuando está en español.
- No existen `robots.txt` ni `sitemap.xml` (dan error 404).
- `www.rentalplus.org` y `rentalplus.org` muestran la misma web sin redirigir: contenido duplicado.
- No hay etiquetas Open Graph: al compartir el enlace en WhatsApp o redes no sale imagen ni descripción bonita.
- Sin datos estructurados (schema `RealEstateAgent` / `LocalBusiness` con dirección y teléfono de Madrid).
- Ninguna imagen tiene texto alternativo (`alt`), ni siquiera el logo.
- No hay blog ni contenido que posicione búsquedas como «cuánto cobra una gestora de alquileres» o «seguro de impago de alquiler».

## Contenido y confianza

- **Faltas y erratas:** «buscado siempre» (buscando), «contaste» (constante), «documetación», «ESTANDAR» (estándar), «cual es» (cuál es), «visíta su web» (visita), «Será un placer ayudarte!» (falta ¡), «con en problema ya resuelto», «Gestionamos de forma eficiente los cobro».
- **Mezcla de español de España y de Latinoamérica:** «arriendos» en Nosotros frente a «alquiler» en el resto. Si el público es España, usar siempre «alquiler».
- **Copyright © 2023.** Da sensación de web abandonada; poner el año actual (o automático).
- **Faltan pruebas de confianza:** no hay testimonios, número de inmuebles gestionados, reseñas de Google, logos de aseguradoras ni fotos de la oficina. Lo de «más de 20 años y más de 20 países» se apoya en Realtyplus: conviene enlazar al grupo.
- **La tarjeta de Inpulse** (agencia de marketing) aparece en Inicio al mismo nivel que los servicios. Saca al visitante de la web; mejor dejarla solo en el pie.
- **El texto de Inicio es genérico** («te damos la tranquilidad que mereces»). Mejor contar en 3 pasos qué pasa cuando un propietario contrata, y destacar lo diferencial: cobro garantizado los primeros días del mes, seguro antiocupación, defensa jurídica.
- **Nosotros** no tiene fotos del equipo ni dirección física de la oficina de Madrid.

## Diseño y móvil

- El texto justificado en móvil deja huecos grandes entre palabras; mejor alineado a la izquierda.
- El vídeo de YouTube ocupa toda la pantalla justo después del titular y empuja el mensaje hacia abajo.
- La sección «Compara lo que RentalPlus hace por ti» es una tabla larga; en móvil conviene resumirla en 4-5 puntos con iconos.

## Técnico

- Se carga **jQuery dos veces** (una desde Google y otra local): sobra una.
- Muchos scripts que no parecen usarse en todas las páginas (owl, slick, isotope, accordions).
- Las imágenes están en JPG/PNG; pasarlas a WebP y añadir `loading="lazy"` a las que están más abajo.
- El enlace «Login» lleva a `gestion.rentalplus.org`: está bien, pero en el menú confunde a un propietario nuevo. Mejor «Área de clientes» y en un lugar menos protagonista.

## Cambios para quitar lo turístico

| Dónde | Qué hay hoy | Cambio |
|---|---|---|
| Menú de todas las páginas (`index`, `nosotros`, `tradicional`, `planes`, `contacto`, línea 75) | Enlace «Turístico» → `turistico.php` | Borrar el enlace. Opcional: renombrar «Larga duración» a «Servicios». |
| `index.php` línea 128 | «…gestión de alquiler (tanto de larga duración como temporal o turístico) y nuestros seguros…» | «Con nuestra gestión completa de alquiler de larga duración y nuestros seguros especializados, podrás alquilar tu vivienda con total confianza y seguridad.» |
| `index.php` línea 148 | «…a través de nuestros servicios de Gestión de Larga Duración, o bien de Gestión Turística, te proporcionamos…» | «Rentalplus analiza cuál es la mejor forma de alquilar tu inmueble y, con nuestra gestión de larga duración, te damos todo lo que necesitas para obtener la mejor rentabilidad sin problemas:» |
| `index.php` líneas 161-164 | Tarjeta «Línea turística» (imagen `cuadro_2.jpg`) | Sustituir por una tarjeta «Nuestros planes» → `planes.php`: «Estándar (9 %) o Premium (11 %), con cobro garantizado y seguro antiocupación.» |
| `turistico.php` | Página completa | Redirigir con 301 a `tradicional.php` (no borrarla sin más, para que los enlaces viejos y Google no den error 404). |

Redirección en `.htaccess` (si el hosting es Apache):

```
Redirect 301 /turistico.php https://rentalplus.org/tradicional.php
```

## Siguiente paso sugerido

1. Aplicar los cambios de la tabla anterior (quitar lo turístico).
2. Arreglar lo rápido: títulos, descripciones, `lang="es"`, h1, erratas, año, casilla RGPD, WhatsApp, precios visibles.
3. Rehacer el Inicio con propuesta de valor + CTA + pruebas de confianza.
