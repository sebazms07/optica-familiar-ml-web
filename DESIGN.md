---
name: Óptica Familiar ML
description: Óptica de familia en el centro de Manizales; sitio de una página que lleva a agendar cita por WhatsApp.
northStar: "La óptica del barrio, con luz de mañana"
theme: light-only
colors:
  paper: "#faf6ef"
  paper-2: "#f2ebdf"
  card: "#fffdf9"
  sand: "#ebe3d6"
  ink: "#16283d"
  ink-2: "#3f4a57"
  ink-3: "#5d6570"
  line: "#e3d9c9"
  field-line: "#9c917f"
  coral: "#c4502f"
  coral-hover: "#a9431f"
  coral-text: "#a8401f"
  coral-soft: "#f7e3da"
  coral-signal: "#ea7054"
  navy: "#14263d"
  navy-text: "#d6dde6"
  navy-accent: "#f5a28c"
  whatsapp: "#25d366"
typography:
  text: "Atkinson Hyperlegible Next (variable 200–800, autoalojada)"
  display: "Fraunces (variable, opsz 9–144, 300–700, autoalojada)"
  scale:
    display: "clamp(2.75rem, 1.9rem + 4.2vw, 4.75rem)"
    h2: "clamp(2.125rem, 1.55rem + 2.6vw, 3.5rem)"
    statement: "clamp(1.625rem, 1.2rem + 1.9vw, 2.5rem)"
    h3: "1.5rem"
    lead: "clamp(1.1875rem, 1.1rem + .4vw, 1.375rem)"
    body: "1.125rem (18px)"
    small: "1rem (mínimo para texto funcional)"
spacing: [".25rem", ".5rem", ".75rem", "1rem", "1.5rem", "2rem", "3rem", "4rem", "6rem"]
section: "clamp(4.5rem, 3rem + 6vw, 8rem)"
radii: { field: ".75rem", tile: "1rem", card: "1.5rem", pill: "999px" }
motion:
  ease-out: "cubic-bezier(0.23, 1, 0.32, 1)"
  ease-in-out: "cubic-bezier(0.77, 0, 0.175, 1)"
  ease-drawer: "cubic-bezier(0.32, 0.72, 0, 1)"
  durations: { press: "160ms", fast: "200ms", base: "300ms" }
---

# Óptica Familiar ML — sistema de diseño

## North Star: la óptica del barrio, con luz de mañana

Es un local del centro de Manizales a primera hora: papel cálido, madera y la luz que entra por la vitrina. El sitio tiene que sentirse **cercano y confiable**, no como una plantilla tecnológica.

- La confianza la dan el azul tinta y una tipografía con carácter.
- La acción la marca un solo color: el coral.

Esta dirección reemplaza a la anterior, «La óptica de barrio premium», que era blanco y negro al estilo de Apple y tenía modo oscuro. De ella solo se conserva el coral.

## Color

Solo hay tema claro (`color-scheme: light`).

| Rol | Token | Uso |
|---|---|---|
| Lienzo | `--paper` | Fondo general |
| Banda alterna | `--paper-2` | Colección y Agenda, para dar ritmo |
| Superficie | `--card` | Tarjetas y formulario |
| Hero | `--sand` | Fondo del hero; empata con la foto |
| Titulares | `--ink` | Azul tinta: títulos, texto fuerte y enlaces de la nav |
| Lectura | `--ink-2` | Párrafos |
| Metadatos | `--ink-3` | Notas, etiquetas y «Opcional» (≥4.9:1 sobre `--paper-2`) |
| Acción | `--coral` | **Único** relleno de botones (blanco 4.63:1) |
| Texto coral | `--coral-text` | Enlaces, titulillos y errores (5.7:1 sobre papel) |
| Destacado | `--coral-soft` | Promo, números de pasos y selección de texto |
| Señal | `--coral-signal` | Anillo de foco e ícono de marca |
| Banda de confianza | `--navy` | Salud visual y pie |
| Borde de campo | `--field-line` | 3.05:1 sobre `--card` (WCAG 1.4.11) |

Reglas:
- El coral nunca es decorativo: o se puede tocar, o es un aviso.
- El verde de WhatsApp solo se usa en el botón flotante.
- Las fichas de marcas son siempre blanco puro, para respetar los logos.

## Tipografía

- **Texto:** Atkinson Hyperlegible Next, pensada para baja visión.
  - Cuerpo de 18 px.
  - Mínimo de 16 px en texto funcional.
- **Titulares:** Fraunces, peso 500, eje óptico automático y tracking entre -0.015em y -0.025em.
- **Archivos:** las dos fuentes son OFL y se sirven desde `fonts/`.
  - Subconjunto latino, unos 100 KB en total.
  - Con `font-display: swap` y `preload`.
  - Las fuentes de respaldo están ajustadas para que el cambio de fuente no mueva el texto: `size-adjust` de 98.4 % sobre Arial y de 87 % sobre Georgia.
- **Medidas:** todo en `rem`; los titulares usan `clamp()`.
- **Saltos de línea:** `text-wrap: balance` en títulos y `pretty` en párrafos.
- **Titulillos (`.k`):** se conservan porque son texto aprobado.
  - Estilo: coral, 16 px y peso 700, sin mayúsculas sostenidas.
  - Falta decidir si se mantienen.

## Espacio y forma

- **Escala de espacio:** pasos de 4 px (`--s-1` … `--s-9`).
- **Secciones:** márgenes fluidos con `--section` y contenedor de 72rem.
- **Ritmo de bandas:** papel → papel-2 (colección) → azul (salud) → papel → papel-2 (agenda) → papel → azul (pie).
- **Radios:**
  - Campo: .75rem.
  - Ficha: 1rem.
  - Tarjeta e imagen: 1.5rem.
  - Botones: píldora.
- **Sombras:** las tarjetas no llevan sombra; se separan con un borde `--line`. La sombra se reserva para lo que flota: el botón de WhatsApp y el menú móvil.

## Componentes

- **Botón primario:** píldora coral, mínimo 48 px de alto, texto blanco en 700.
- **Botón fantasma:** texto coral; se subraya al pasar el puntero.
- **Nav:**
  - Fija, con fondo de papel opaco y enlaces de 44 px de alto.
  - Por debajo de 860 px pasa a menú desplegable, con filas de 56 px.
  - Se compacta a 480 px o menos, y a 360 px o menos se oculta el ícono de gafas.
- **Campos:** fondo blanco, borde de 1.5 px en `--field-line` y 52 px de alto. Al enfocarlos, el borde pasa a tinta y aparece el anillo coral.
- **Error de campo:** su espacio está reservado (dos líneas en celular) y el texto se inyecta al validar, así que el botón no salta.
- **Lista de contacto:** etiquetas en `--ink-3` y enlaces de 44 px de alto.
- **Pie:** las redes van como píldoras de 44 px.
- **Datos sin cortes:** los fragmentos de la dirección y el horario usan `.nowrap` para no partirse.

## Movimiento (Fase 4)

Regla general: casi nada se mueve. Lo que se mueve tiene un motivo concreto.

| Elemento | Movimiento | Motivo |
|---|---|---|
| Botones | Presión `scale(.97)` en 160 ms; color al pasar el puntero en 200 ms | Confirma el toque |
| Menú móvil | Entra con opacidad y 0.5rem hacia abajo en 200 ms `--ease-out`; sale en 150 ms; con Escape cierra al instante | Muestra de dónde sale el panel |
| Error del nombre | Fundido de 150 ms en un espacio ya reservado | Indica el cambio de estado sin mover nada |
| Botón flotante de WhatsApp | Opacidad y 0.75rem, ambos en 200 ms `--ease-out` | Aparece y desaparece como un solo objeto |
| Gafas del hero y línea de pasos | Ligados al scroll (ver la sección de momentos de scroll) | Son los dos momentos aprobados |

**Se quitó:**
- El revelado al hacer scroll en 16 bloques. Retrasaba el formulario y los datos de contacto, y sin JavaScript los dejaba invisibles.
- El zoom del botón flotante al pasar el puntero.

**Reglas:**
- El hover solo existe bajo `@media (hover:hover) and (pointer:fine)`.
- Todas las animaciones son transiciones CSS, así que se pueden interrumpir y retoman desde donde van.
- Solo se animan `transform` y `opacity`.
- Con `prefers-reduced-motion` se quitan los desplazamientos y el zoom; se conservan los fundidos.

## Momentos de scroll (Fase 3)

Son dos, y ninguno secuestra el scroll.

**1. Gafas del hero.** Al bajar, la foto de las gafas baja más despacio que el texto y se acerca.

- Valores: escala de 1.04 a 1.34 y desplazamiento de hasta el 14 % de la altura de la foto. Están calculados para que el borde de la foto nunca quede a la vista.
- En celular, el avance se mide sobre la foto y esta se recorta en su propia caja.
- En escritorio, el zoom crece hacia la derecha (origen a la izquierda) para no taparle el texto.
- Con movimiento reducido se desactiva, porque el parallax y el zoom pueden marear.

**2. Línea de los pasos.** En «Contigo hasta el último ajuste», una línea coral une los cuatro pasos a medida que se baja.

- Cada número se rellena de coral cuando la línea lo alcanza, con el punto de referencia al 62 % de la altura de la pantalla.
- No fija la sección ni cambia la velocidad del scroll.
- Anima solo `transform`, en un único `requestAnimationFrame`, y solo mientras la lista está a la vista.
- Sin JavaScript, la lista se ve igual que antes.
- Con movimiento reducido se conserva, porque es el visitante quien lo mueve con el scroll.
- Se descartó un hero fijado con secuencia de cuadros: retrasaría el botón de agendar varias pantallas en celular.

## Cierre (Fase 5)

- **Celular:** sin el destello gris al tocar y con `touch-action: manipulation`. Los botones no se seleccionan al dejar presionado y los enlaces responden con `:active`. El hero usa `svh`, y los márgenes respetan la muesca (`viewport-fit=cover` con `env(safe-area-inset-*)`).
- **Robustez:**
  - El botón flotante oculto queda `inert` y con `aria-hidden`.
  - Soporte para `forced-colors`.
  - Con el texto al 200 % no hay desbordes: la nav pasa a varias líneas, los botones y títulos se ajustan, y las marcas quedan en una sola columna.
- **Hero en celular y tableta (<1200 px):** las gafas quedan de fondo, arriba, con una altura de `min(100vw, 52svh)`, y se funden con `--sand`. El título, el texto, el botón y el 10 % se apoyan abajo, dentro de la primera pantalla (`min-height: 100svh - nav`). En celular horizontal, la foto mide el 58 % de la altura.
- **Carrusel de la colección:** seis fotos, una montura cada una (misma pared crema, estante de roble y luz de mañana). Cambia solo cada 6 s con fundido de 900 ms (`--ease-in-out`) y un acercamiento lineal hasta `scale(1.05)`. La barra de la montura activa marca el tiempo. Se pausa con el mouse encima, con el foco dentro, fuera de pantalla, con la pestaña oculta o con el botón de pausa. Con "reducir movimiento" no avanza solo. Se puede deslizar con el dedo o usar las flechas del teclado.
- **Nav:** por debajo de 400 px se oculta el ícono de gafas, y por debajo de 360 px se compactan los márgenes y el botón.
- **Carga:** la imagen del hero es lo que más tarda en pintarse y se carga con `fetchpriority=high`. Las fuentes van precargadas y los logos de marcas se cargan solo al acercarse a ellos.
- Capturas de antes y después en `../capturas/` (fuera del repositorio).
