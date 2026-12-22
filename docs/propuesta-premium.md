# Propuesta premium (diciembre 2026)

Si se aprueba, reemplaza a la dirección «luz de mañana» descrita en `DESIGN.md` (que se actualiza al fusionar).

- **Idea:** la portada demuestra lo que vende la óptica. La tienda real está desenfocada y se ve nítida a través de unas gafas.
- **Portada:** un solo shader WebGL en `index.html`. Mapa de profundidad (`img/foco/profundidad.webp`, blanco cerca) con parallax de hasta 24 px, refracción leve en el cristal y zoom con el scroll (230svh en total).
- **Entrada:** cursor en computador, inclinación en Android, solo scroll en iPhone (allí el giroscopio exige un aviso de permiso).
- **Respaldo:** sin WebGL, sin JavaScript o con «reducir movimiento» queda una imagen fija (`portada.webp`, `portada-movil.webp`).
- **Color:** blanco, tinta `#0f1a28` y gris frío `#eef1f4`. El coral queda solo para la acción.
- **Tipografía:** Mona Sans en titulares; Atkinson Hyperlegible Next sigue en el texto.
- **Textos:** se conservan. Se quitan los titulillos, «Conocer más», el pie de foto del consultorio y los datos de contacto que aparecían dos veces.
- **Recursos:** `docs/herramientas/portada-recursos.py` los regenera desde las fotos originales.
- **Pasos:** cuatro monturas de la colección, con ojos, representan cada paso sobre un mismo estante (`img/pasos/`, `docs/herramientas/pasos-recursos.py`). Cada escena dura 3,2 s, se ve una vez al aparecer y se repite al pasar el mouse o tocarla. Los ojos siguen el cursor. Con «reducir movimiento» queda el cuadro final. Reemplaza a la foto `ajuste`.
- **Carrusel:** cambia cada 2,6 s (antes 6 s) con fundido de 420 ms. El selector son muestras del material; el aro de la activa marca el tiempo. Al elegir una montura se detiene el avance automático.
