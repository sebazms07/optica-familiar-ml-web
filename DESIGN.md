---
name: Óptica Familiar ML
description: Óptica de familia en el centro de Manizales; sitio de una página que lleva a agendar cita por WhatsApp.
colors:
  coral-accent: "#ea7054"
  coral-fill: "#c4502f"
  coral-fill-hover: "#ad4529"
  coral-text-light: "#b9482a"
  coral-text-dark: "#f0896f"
  ink: "#1d1d1f"
  ink-dark-mode: "#f5f5f7"
  ink-secondary-light: "#6e6e73"
  ink-secondary-dark: "#a1a1a6"
  canvas-light: "#ffffff"
  canvas-dark: "#000000"
  canvas-alt-light: "#f5f5f7"
  canvas-alt-dark: "#161617"
  cell-light: "#ffffff"
  cell-dark: "#1c1c1e"
  separator-light: "#d2d2d7"
  separator-dark: "#424245"
  night-navy: "#0c1626"
  hero-sand: "#e2ddd3"
  whatsapp-green: "#25d366"
typography:
  display:
    fontFamily: "-apple-system, BlinkMacSystemFont, SF Pro Display, Segoe UI, Roboto, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(48px, 6vw, 76px)"
    fontWeight: 600
    lineHeight: 1.02
    letterSpacing: "-0.035em"
  headline:
    fontFamily: "-apple-system, BlinkMacSystemFont, SF Pro Display, Segoe UI, Roboto, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(38px, 5.4vw, 64px)"
    fontWeight: 600
    lineHeight: 1.06
    letterSpacing: "-0.025em"
  statement:
    fontFamily: "-apple-system, BlinkMacSystemFont, SF Pro Display, Segoe UI, Roboto, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(26px, 3.4vw, 40px)"
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: "-0.02em"
  title:
    fontFamily: "-apple-system, BlinkMacSystemFont, SF Pro Display, Segoe UI, Roboto, Helvetica Neue, Arial, sans-serif"
    fontSize: "24px"
    fontWeight: 600
    lineHeight: 1.06
    letterSpacing: "-0.025em"
  lead:
    fontFamily: "-apple-system, BlinkMacSystemFont, SF Pro Display, Segoe UI, Roboto, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(19px, 1.9vw, 22px)"
    fontWeight: 400
    lineHeight: 1.4
  body:
    fontFamily: "-apple-system, BlinkMacSystemFont, SF Pro Display, Segoe UI, Roboto, Helvetica Neue, Arial, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.47
  eyebrow:
    fontFamily: "-apple-system, BlinkMacSystemFont, SF Pro Display, Segoe UI, Roboto, Helvetica Neue, Arial, sans-serif"
    fontSize: "17px"
    fontWeight: 600
    lineHeight: 1.47
  label:
    fontFamily: "-apple-system, BlinkMacSystemFont, SF Pro Display, Segoe UI, Roboto, Helvetica Neue, Arial, sans-serif"
    fontSize: "13px"
    fontWeight: 400
    lineHeight: 1.47
rounded:
  field: "12px"
  brand-tile: "18px"
  card: "24px"
  pill: "999px"
spacing:
  gutter: "22px"
  container: "1180px"
  section: "120px"
  split-gap: "72px"
  card-padding: "36px"
components:
  button-primary:
    backgroundColor: "{colors.coral-fill}"
    textColor: "{colors.canvas-light}"
    rounded: "{rounded.pill}"
    padding: "0 24px"
    height: "44px"
  button-primary-hover:
    backgroundColor: "{colors.coral-fill-hover}"
  button-ghost:
    textColor: "{colors.coral-text-light}"
    padding: "0 8px"
    height: "44px"
  input:
    rounded: "{rounded.field}"
    padding: "0 14px"
    height: "48px"
  card:
    backgroundColor: "{colors.cell-light}"
    rounded: "{rounded.card}"
    padding: "{spacing.card-padding}"
  brand-tile:
    backgroundColor: "{colors.canvas-light}"
    rounded: "{rounded.brand-tile}"
    height: "104px"
  whatsapp-float:
    backgroundColor: "{colors.whatsapp-green}"
    textColor: "{colors.canvas-light}"
    rounded: "{rounded.pill}"
    size: "56px"
---

# Design System: Óptica Familiar ML

<!-- Registro del sistema visual vigente en index.html (rama main, commit 7560654). Se escribió antes del refactor de diseño; la Fase 2 lo reemplazará con la dirección aprobada. -->

## Overview

**Creative North Star: "La óptica de barrio premium"**

Un negocio familiar del centro de Manizales vestido con los acabados de una marca grande. El sistema actual toma prestado el lenguaje de las tiendas de tecnología premium: tipografía del sistema muy apretada y en negrita, fotografía grande como protagonista, mucho aire entre secciones y un solo color de acento coral que marca cada acción. La cercanía la ponen el texto (tuteo, frases cortas) y las fotos de personas, no la forma.

La página es una sola columna narrativa: hero → frase de valor → examen → colección y marcas → salud visual → pasos de atención → agenda por WhatsApp → ubicación con mapa. Alterna fondos blancos/negros con grises de apoyo y un bloque azul noche para Salud visual. Sigue el tema claro u oscuro del teléfono automáticamente.

**Compromiso confirmado por el dueño:** el acento coral/naranja se conserva; todo lo demás puede cambiar en el refactor.

**Key Characteristics:**
- Tipografía del sistema (SF/Segoe/Roboto), seminegrita 600 y tracking negativo en titulares.
- Un único acento coral para botones, titulillos y enlaces.
- Fotografía a sangre o en tarjetas de 24px de radio.
- Claro/oscuro automático con `light-dark()`.
- Aparición por desplazamiento (fade + subida de 28px) en casi todos los bloques.

## Colors

Neutros de tienda premium (blanco, negro, grises fríos) con un solo acento coral cálido.

### Primary
- **Coral de acción** (#c4502f, hover #ad4529): relleno de todos los botones primarios ("Agendar cita", "Pedir cita por WhatsApp", "Cómo llegar").
- **Coral de señal** (#ea7054): anillo de foco, ícono de gafas de la marca, borde de error del formulario.
- **Coral de texto** (#b9482a en claro, #f0896f en oscuro): titulillos de sección ("Examen visual especializado"), enlaces y botón fantasma.

### Neutral
- **Tinta** (#1d1d1f / #f5f5f7 en oscuro): texto principal.
- **Tinta secundaria** (#6e6e73 / #a1a1a6): párrafos de apoyo, etiquetas, pie.
- **Lienzo** (#ffffff / #000000) y **Lienzo alterno** (#f5f5f7 / #161617): fondos que alternan por sección.
- **Celda** (#ffffff / #1c1c1e): tarjetas y formulario.
- **Separador** (#d2d2d7 / #424245): líneas de listas y contacto.
- **Azul noche** (#0c1626): fondo fijo de la sección Salud visual.
- **Arena** (#e2ddd3 → #f5f4ef): degradado fijo del hero, siempre claro.
- **Verde WhatsApp** (#25d366): exclusivo del botón flotante.

**The One Coral Rule.** El coral es el único color de acción; ningún otro tono compite por el clic (salvo el verde reconocible de WhatsApp en el botón flotante).

## Typography

**Display / Body Fonts:** pila del sistema (-apple-system, BlinkMacSystemFont, "SF Pro Display", "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif). No se cargan fuentes web. Los wordmarks de Vogue y Jean Monnier usan Didot/Bodoni 72/Georgia solo para imitar esas marcas.

### Hierarchy
- **Display** (600, clamp(48px, 6vw, 76px), 1.02, -0.035em): solo el H1 del hero.
- **Headline** (600, clamp(38px, 5.4vw, 64px), 1.06, -0.025em): H2 de cada sección.
- **Statement** (600, clamp(26px, 3.4vw, 40px), 1.2): frase de valor bajo el hero, en dos tonos.
- **Address** (600, clamp(40px, 7vw, 88px), 1.0, -0.035em): la dirección en Ubicación.
- **Title** (600, 24px): títulos de tarjetas.
- **Lead** (400, clamp(19px, 1.9vw, 22px), 1.4, máx. 620px): párrafo bajo cada H2.
- **Body** (400, 17px, 1.47): base.
- **Eyebrow** (600, 17px, coral de texto): titulillo sobre cada H2.
- **Label** (400, 13px): navegación de escritorio, pie, notas, etiquetas de contacto.

## Layout

- Contenedor de 1180px con 22px de margen lateral.
- Secciones con 120px de relleno vertical; algunas lo anulan en línea (`style="padding-top:0"`).
- Bloques "split" de dos columnas (1.15fr / 1fr, separación 72px) que pasan a una columna bajo 860px.
- Tarjetas de colección en 3 columnas (22px de separación) → 1 columna bajo 860px.
- Marcas: 6 columnas → 3 bajo 900px → 2 bajo 480px.
- Agenda: 5fr / 7fr → una columna bajo 900px.
- Puntos de quiebre observados: 480, 520, 760, 800, 860, 900, 1199/1200px (no hay escala compartida).
- Navegación fija superior de 52px con vidrio esmerilado; bajo 800px se convierte en menú hamburguesa.

## Elevation & Depth

Casi plano: la profundidad viene del contraste de fondos (lienzo vs. celda) y de la fotografía.

**Shadow Vocabulary:**
- `0 18px 30px rgba(0,0,0,.18)`: panel desplegable del menú móvil.
- `0 8px 24px rgba(0,0,0,.25)`: botón flotante de WhatsApp.
- `backdrop-filter: saturate(180%) blur(20px)` sobre `rgba(255,255,255,.72)` / `rgba(22,22,23,.72)`: barra de navegación.

## Shapes

- Píldora (999px): todos los botones.
- 24px: fotos en tarjeta, tarjetas, formulario, mapa.
- 18px: casillas de marcas.
- 12px: campos de formulario.
- Círculo: números de los pasos (36px, borde 1.5px) y botón flotante (56px).
- Bordes de 1px solo como separadores de listas.

## Components

**Botón primario.** Píldora coral rellena, texto blanco 500 de 17px, alto mínimo 44px (32px y 13px en la barra de navegación). Hover a #ad4529, `:active` escala .97, foco con anillo coral de 3px y 3px de separación.

**Botón fantasma.** Texto coral sin fondo, subrayado al pasar el puntero, suele terminar en "›".

**Tarjeta de colección.** Celda con radio 24px, foto 4:5 arriba (4:3 en móvil), título 24px y texto secundario 16px con 28px de relleno.

**Casilla de marca.** Fondo blanco fijo (también en modo oscuro), radio 18px, 104px de alto (88px en móvil), logo a todo color de 44px de alto (64px para ZEISS).

**Lista con separadores.** Filas de 16px de relleno con líneas de 1px; usada en Examen y Salud visual.

**Pasos numerados.** Contador en círculo de 36px + título 19px + descripción 16px.

**Campo de formulario.** Relleno gris translúcido, sin borde, radio 12px, alto 48px. Error: sombra interior coral de 2px y mensaje coral de 14px.

**Navegación.** Barra fija de vidrio con marca a la izquierda, enlaces de 13px y botón "Agendar cita". En móvil, botón hamburguesa de 44px que abre un panel con enlaces de 19px y filas de 52px.

**Botón flotante de WhatsApp.** Círculo verde de 56px abajo a la derecha; se oculta en el hero y en la sección de agenda.

**Revelado por desplazamiento.** Clase `.rv`: opacidad 0 y translateY(28px) → visible con 0.8s y la curva `cubic-bezier(.32,.72,0,1)`; se desactiva con "reducir movimiento".

## Do's and Don'ts

### Do:
- **Do** usar el coral (#c4502f relleno, #b9482a / #f0896f texto) como único color de acción.
- **Do** mantener botones en píldora con alto mínimo de 44px.
- **Do** dar a cada sección su titulillo coral + H2 + párrafo lead.
- **Do** respetar `prefers-reduced-motion` y el anillo de foco coral de 3px.

### Don't:
- **Don't** presentar como propias fotos que no son del negocio (ver PRODUCT.md, Evidence on Hand).
- **Don't** introducir un segundo color de acción que compita con el coral.
- **Don't** poner logos de marcas en gris o con baja opacidad: van a todo color sobre blanco.
- **Don't** bajar textos por debajo de 12px.
