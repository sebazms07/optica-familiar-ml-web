# Óptica Familiar ML — sistema de diseño

## Idea

El sitio demuestra lo que vende la óptica: ver con claridad. La tienda real aparece desenfocada y se ve nítida a través de unas gafas. La fotografía manda; el resto es blanco, tinta y un solo color de acción.

Reemplaza a «luz de mañana» (crema, Fraunces y tarjetas). Los tokens viven en `:root`, en `index.html`.

## Color (solo tema claro)

| Token | Valor | Uso |
|---|---|---|
| `--white` | `#fff` | Lienzo |
| `--mist` | `#eef1f4` | Banda alterna (examen, colección en celular) |
| `--ink` | `#0f1a28` | Titulares, portada, agenda y pie |
| `--ink-2` / `--ink-3` | `#3b4756` / `#5a6573` | Lectura / metadatos |
| `--on-dark` / `--on-dark-2` | `#f5f7f9` / `#c9d2dc` | Texto sobre tinta |
| `--coral` | `#c4502f` | Relleno de botones de acción |
| `--coral-signal` | `#ea7054` | Foco e ícono de marca |

El verde de WhatsApp solo se usa en el botón flotante y en el globo de chat del paso 1.

## Tipografía

- **Titulares:** Mona Sans (ancho 112, peso 400, tracking de -0.025 a -0.045em).
- **Texto:** Atkinson Hyperlegible Next, 18 px de base y mínimo de 16 px en texto funcional.
- Ambas son OFL y se sirven desde `fonts/`. No se usan titulillos sobre los títulos.

## Portada

- Un shader WebGL en `index.html` con seis texturas: foto nítida, dos desenfoques, profundidad (blanco cerca), montura y lente.
- Parallax de hasta 24 px con el cursor o la inclinación en Android. En iPhone solo responde al scroll, porque el giroscopio exige un aviso de permiso.
- Con el scroll (230svh) las gafas se acercan hasta que toda la tienda queda en foco.
- Solo dibuja mientras algo cambia y la portada está a la vista.
- **Respaldo:** sin WebGL, sin JavaScript o con «reducir movimiento» queda `portada.webp` o `portada-movil.webp`.
- Recursos en `img/foco/`; se regeneran con `docs/herramientas/portada-recursos.py`.

## Colección

- Seis fotos de la misma escena; cambia cada 2,6 s con fundido de 420 ms.
- El selector son muestras del material. El aro de la activa marca el tiempo.
- Elegir una montura, deslizar o usar las flechas detiene el avance automático. También hay botón de pausa. El puntero encima no lo detiene.

## Pasos

- Monturas de la colección con ojos representan cada paso, siempre sobre el mismo estante.
- Cada escena dura 3,2 s (la 2, 6,4 s: el aparato baja despacio, en unos 2 s), se ve una vez al aparecer y se repite con el mouse o al tocarla.
- En los pasos 3 y 4 los ojos hablan en globos blancos: «¿Cuál montura escojo?», «¡Qué bien veo!» y «¡Y qué bien me veo!».
- Con «reducir movimiento» o sin JavaScript queda el cuadro final.
- Los ojos llevan tres pestañas cortas en el borde de afuera y cejas finas que cuentan la emoción: atentas, preocupadas al ver borroso, curiosas al probar y contentas al final. Con gafas, las cejas van por encima del aro.
- En el paso 1 los ojos van sin gafas: las gafas llegan en el paso 3, después del examen.
- El paso 2 cuenta el antes y el después: los ojos solos, abiertos y de frente, con la escena y la cartilla borrosas; baja un foróptero dibujado (SVG dentro de `index.html`), giran sus discos de lentes, entran las lentes cruzadas y todo queda nítido. Los ojos caen en el mismo sitio que en las gafas. El examen nunca se representa con gafas puestas ni con la foto recortada del equipo: no combinaba.
- Recursos en `img/pasos/`; se regeneran con `docs/herramientas/pasos-recursos.py`.

## Reglas

- Objetivos táctiles de 44 px (40 px en el selector a 320 px de ancho), foco visible coral y contraste mínimo WCAG AA.
- Hover solo bajo `@media (hover:hover) and (pointer:fine)`.
- Nada de contenido funcional escondido detrás de una animación.
- Nada de ilustraciones sueltas: los personajes y los fondos salen de fotos. La única excepción es el foróptero del paso 2, dibujado con volumen y luz para que combine con las monturas.
