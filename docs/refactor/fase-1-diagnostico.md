# Fase 1 · Diagnóstico unificado

Rama `refactor/diseno`, sobre el commit `7560654` (sitio publicado). Sin cambios de código.
Superficie: `index.html` (única página). Modo: **Persuade** (el visitante decide y agenda).

## Cómo se hizo

| Skill | Qué cubrió | Evidencia |
|---|---|---|
| impeccable critique | Diseño, heurísticas de Nielsen, personas, especificidad | Revisión del código + navegador a 1280 y 390 px, claro y oscuro |
| impeccable audit | Accesibilidad, rendimiento, tematización, responsive, integridad | Medición en el navegador (contraste, objetivos táctiles, puntos de referencia) |
| improve-animations | Las 8 categorías del catálogo de Emil Kowalski | Inventario completo del CSS/JS de movimiento |
| break-ui | Nav, hero, colección, marcas, formulario + contacto, ubicación | Peor caso a 320, 390 y 1280 px; datos reales extremos en el formulario |
| fix-layout-shift (audit only) | Carga y post-interacción | PerformanceObserver a 390 y 1280 px |

**Limitaciones (declaradas):**
- ⚠️ Critique en modo degradado (`single-context`): el skill pide dos sub-agentes aislados; se hizo en un solo contexto.
- El detector `impeccable detect` no corrió: el lanzador necesita descargar y ejecutar un binario y no lo hice sin permiso. Todo se verificó a mano en el navegador.
- fix-layout-shift: medido sin red lenta. El arnés con Playwright + ffmpeg (que pide el skill) requiere instalar paquetes; quedó pendiente de permiso. Lo que no se midió con red lenta está marcado como *inferido*.

## Puntajes

**Critique (heurísticas, Persuade; 7 y 10 = n/a):** 22/32 (69 %, *Aceptable*, al borde de *Bueno*)

| # | Heurística | Puntaje | Clave |
|---|---|---|---|
| 1 | Visibilidad del estado | 3 | El formulario avisa del error; nada indica qué número abre WhatsApp en el botón flotante |
| 2 | Lenguaje del usuario | 3 | Tuteo cercano; "refracción" y "agudeza" sin explicar |
| 3 | Control y libertad | 3 | Menú cierra con Esc/clic fuera |
| 4 | Consistencia | 2 | Cinco rótulos distintos para la misma acción (P1-3) |
| 5 | Prevención de errores | 3 | Nombre obligatorio; sin límite de longitud |
| 6 | Reconocer en vez de recordar | 3 | Dirección/horario repetidos donde se necesitan |
| 7 | Flexibilidad | n/a | Sitio de una página |
| 8 | Estética y minimalismo | 2 | Ritmo monótono, página larga, bloques redundantes |
| 9 | Recuperación de errores | 3 | Mensaje claro junto al campo |
| 10 | Ayuda | n/a | No aplica |

**Audit técnico:** 12/20 (*Aceptable*): Accesibilidad 2 · Rendimiento 3 · Tematización 2 · Responsive 3 · Integridad 2.

**Movimiento:** inventario = revelado `.rv` (≈20 bloques, 0,8 s), presión de botón (scale .97), hover del botón flotante (scale 1.06), ocultar/mostrar del flotante, `scroll-behavior: smooth`. No hay keyframes ni librerías.

**Layout shift:** CLS = 0 en carga a 390 y 1280 px (medido, red rápida). Imágenes con `width/height` + `aspect-ratio`, fuentes del sistema, mapa con tamaño reservado → sin saltos *inferidos* en red lenta.

## Veredicto de especificidad

**Intercambiable.** El sistema es una plantilla de "tienda de tecnología premium" (la meta original lo decía: "inspirado en Apple"). Fuente del sistema, negro/gris/blanco, titulares apretados en 600 y el patrón *titulillo coral + H2 + párrafo* repetido seis veces. Cambiando textos y fotos, serviría igual para un banco o una app. Nada visual habla de una óptica de familia en Manizales; en modo oscuro (el de muchos celulares) la página se vuelve una vitrina negra, lo contrario de "cercana" y "para todo público".

## Lista priorizada (sin duplicados)

Fuente: **C** critique · **A** audit · **M** improve-animations · **B** break-ui · **S** fix-layout-shift.

### P0 · Bloqueante
Ninguno. El flujo principal (entender → escribir por WhatsApp) funciona en todos los tamaños probados.

### P1 · Mayor
| ID | Fuente | Dónde | Problema | Arreglo |
|---|---|---|---|---|
| P1-1 | C | Todo el sitio | Identidad intercambiable (plantilla tech, negro por defecto en modo oscuro). No transmite familia, cercanía ni salud visual | Nueva dirección visual (abajo): clara y cálida, tipografía con carácter y pensada para baja visión |
| P1-2 | C, A, B | Tipografía | Todo en `px` (23 de 23 declaraciones): ignora el tamaño de letra que el usuario configuró en su navegador. Nav, pie, etiquetas y notas a 13 px para una audiencia con adultos mayores y baja visión | Escala en `rem` con base ≥ 18 px; mínimo 15–16 px para texto funcional |
| P1-3 | C | CTAs | La misma acción tiene cinco rótulos: "Agendar cita", "Agendar mi cita", "Agendar examen", "Pedir cita por WhatsApp", "Escríbenos por WhatsApp", y no dicen que abren WhatsApp hasta el final | Una acción, un rótulo y un ícono (requiere tu aprobación de textos) |
| P1-4 | C | Embudo en celular | El formulario de cita está a ~8 pantallas del inicio; el hero no ofrece llamar ni WhatsApp directo, solo un ancla | Hero con acción directa (WhatsApp/llamar) y datos clave (dirección, horario) visibles sin bajar |
| P1-5 | B | Ubicación, 320–360 px | "Calle 21 # 23-48" se parte en "23-" / "48": la dirección se lee mal | Guion no separable (U+2011) y grupo `nowrap`, tamaño que quepa a 320 px |
| P1-6 | M, A | `.rv` en ≈20 bloques | Todo aparece con fade + subida de 28 px durante 0,8 s, incluidos formulario, datos de contacto y horario. Retrasa justo el contenido de la tarea y, si el JS falla, esos bloques quedan invisibles | Quitar el revelado del contenido funcional; si queda alguno, que sea con `@starting-style`/progresivo y ≤ 500 ms con `cubic-bezier(0.23, 1, 0.32, 1)` |
| P1-7 | C | Confianza | No hay personas reales, nombre del optómetra, años de servicio, reseñas ni fotos verificadas; el pie "Nuestro consultorio en Manizales" no está confirmado | Pedir al dueño fotos reales y datos (no inventar). Diseñar huecos para ellos |

### P2 · Menor
| ID | Fuente | Dónde | Problema | Arreglo |
|---|---|---|---|---|
| P2-1 | C | Ritmo | Seis secciones con la misma anatomía y fondos negro/gris alternos: lectura monótona y página larga (~9 000 px en celular) | Variar composición; fusionar "Salud visual" (3 viñetas genéricas) con Examen; unir Contacto + Ubicación |
| P2-2 | C | Promo | "10 % de descuento" es una línea gris de 14 px bajo los botones | Darle presencia junto a la acción principal |
| P2-3 | A | Semántica | Falta `<main>`; el contenido no tiene punto de referencia principal | Envolver secciones en `<main>` |
| P2-4 | A, M | Botón flotante | Oculto con `opacity:0` + `pointer-events:none` pero sigue alcanzable con Tab y para lectores de pantalla | `visibility:hidden` (transicionado) o `inert` mientras está oculto |
| P2-5 | A | Formulario | Los campos son un relleno gris translúcido sin borde: el límite del campo tiene ≈1,2:1 contra la tarjeta (WCAG 1.4.11 pide 3:1) | Borde o relleno con contraste ≥ 3:1 |
| P2-6 | A | Tematización | Tokens a medias: colores fijos sueltos (#5e5e63, #424245, #c7c7cc, degradado del hero, azul de Salud), `style=""` en línea en 5 sitios, reglas duplicadas (`.hero .txt` dos veces) | Tokens únicos de color, espacio, radios, curvas y duraciones (Fase 2) |
| P2-7 | B | Nav a 320 px | El nombre se parte en dos líneas y "Agendar cita" se parte dentro de la píldora | `white-space:nowrap` en marca y botón; versión corta del nombre o del botón bajo 360 px |
| P2-8 | A | Objetivos táctiles en celular | Enlaces del pie (15 px de alto, separados por "·") y de contacto (20 px) | Filas de ≥ 44 px o enlaces como botones |
| P2-9 | M | Hover | `:hover` con escala (flotante 1.06) y cambios de color sin `@media (hover:hover) and (pointer:fine)`: quedan "pegados" tras tocar en el celular | Encerrar los hover en esa media query |
| P2-10 | M | Menú móvil | El panel aparece/desaparece de golpe (sin relación espacial con el botón) | Transición corta: opacidad + `translateY(-8px)` → 0, 180 ms, `cubic-bezier(0.23, 1, 0.32, 1)`, interrumpible |
| P2-11 | B | Horario a 320 px | "6:00 / p. m." partido en dos líneas | Espacios no separables en "a. m."/"p. m." (mismo texto, solo formato) |

### P3 · Pulido
| ID | Fuente | Dónde | Problema | Arreglo |
|---|---|---|---|---|
| P3-1 | S | Formulario | El mensaje de error empuja el botón de WhatsApp 29 px justo después del toque | Reservar la línea del error (min-height) |
| P3-2 | B | Marcas a 320 px | "Jean Monnier" (122 px) desborda el relleno de su casilla (93 px útiles) | Tamaño fluido del wordmark o casillas de 1 columna más anchas |
| P3-3 | B | Formulario | Sin `maxlength` en nombre ni mensaje | `maxlength` razonable (80 / 500) |
| P3-4 | M | Tokens de movimiento | Una sola curva (`--ease`) para todo y duraciones sueltas (.2s, .3s, .8s) | Tokens `--ease-out`, `--ease-in-out`, `--dur-*` |
| P3-5 | C | Jerga | "Refracción", "agudeza visual" sin aclarar para un público general | Microcopia de una línea (requiere aprobación de textos) |

## Lo que ya funciona (no tocar)
- Formulario → WhatsApp: con nombre largo, tildes, emoji, `&`, `#` y saltos de línea el mensaje sale bien codificado; nombre solo con espacios queda bloqueado.
- Sin desbordes horizontales a 320, 390 y 1280 px; CLS 0.
- Imágenes WebP con `srcset`/`sizes`, recorte propio para celular, mapa con `loading="lazy"`.
- `prefers-reduced-motion` respetado; foco visible coral de 3 px; `alt` correctos; etiquetas en el formulario.
- Contraste de texto ≥ 4,5:1 en claro y oscuro en los textos revisados (medidos en el navegador o calculados de los tokens) (el blanco sobre coral queda justo: 4,63:1).

## Propuesta de dirección visual

**"La óptica del barrio, con luz de mañana."** Una óptica de familia que se siente clara, cálida y fácil de leer, como entrar a una tienda bien iluminada en el centro de Manizales. Sin vitrina negra de tecnología.

- **Color.** Base clara y cálida (papel crema, no blanco clínico ni negro), **coral** como único color de acción (compromiso del dueño) y un **azul tinta profundo** como color de confianza (ya está en las gafas del hero y en Salud visual). Tema claro fijo en esta etapa: el modo oscuro automático pasa a decisión tuya.
- **Tipografía.** Texto en **Atkinson Hyperlegible Next**, diseñada por el Braille Institute para personas con baja visión: es la elección más honesta posible para una óptica. Titulares con una serif suave y cálida (p. ej. **Fraunces**) para la cercanía familiar. Ambas OFL, servidas desde el propio repo (sin Google Fonts), en `rem` con base 18 px.
- **Composición.** Menos secciones y más útiles: hero con acción directa + promo + datos clave; servicios (examen, monturas, sol, contacto) en un bloque; marcas; cómo te atendemos; agenda + ubicación juntas. Ritmo variado, no seis bloques iguales.
- **Imagen.** La fotografía sigue siendo protagonista, pero priorizando las fotos reales del negocio; las de banco/IA, solo como apoyo y sin presentarlas como propias.
- **Movimiento.** Poco y con propósito: presión de botones, menú y flotante. Nada de revelar contenido funcional al hacer scroll.
- **Tokens compartidos** para color, espacio, radios, curvas y duraciones (Fase 2).
