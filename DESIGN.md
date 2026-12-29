---
name: Stay Social
description: Minimalista en grises y negros; el color viene solo de las fotos.
colors:
  negro: "#0a0a0a"
  texto: "#6b6b6b"
  gris: "#bdbdbd"
  linea: "#e3e3e3"
  claro: "#f4f4f4"
  blanco: "#ffffff"
typography:
  display:
    fontFamily: "Hanken Grotesk, Arial, sans-serif"
    fontSize: "3.5rem"
    fontWeight: 600
    lineHeight: 1.1
    letterSpacing: "-0.03em"
  body:
    fontFamily: "Hanken Grotesk, Arial, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.5
rounded:
  sm: "6px"
components:
  button-primary:
    backgroundColor: "{colors.negro}"
    textColor: "{colors.blanco}"
    rounded: "{rounded.sm}"
    padding: "14px 22px"
  button-primary-hover:
    backgroundColor: "#3d3d3d"
---

## Overview
Stripe fija el nivel de ejecución; el lenguaje es propio. Blanco, grises y negro, con líneas finas que marcan la columna. El color viene solo de las fotos.

## Colors
Blanco: fondo general. Claro: Servicios. Negro: Contacto, pie y botón principal. Texto gris para la segunda parte de los titulares y los párrafos.

## Typography
Una sola familia. Los titulares empiezan en negro (600) con la idea y siguen en gris (450) con el detalle.

## Layout
Columna de 1264 px con guías verticales. Trabajo es un carrusel de tarjetas de 272 px. Servicios es una cuadrícula 7/5 y 4/4/4. Bajo 900 px aparece la barra fija de WhatsApp.

## Elevation & Depth
Bordes de 1 px. Sombra solo en el menú desplegable de WhatsApp.

## Shapes
Esquinas de 6 px.

## Components
Cada tarjeta de servicio muestra el servicio con una pieza visual: visor 360, encuadres, calendario, navegador con teléfono y flujo.

## Do's and Don'ts
- No usar color de acento ni fotos a todo el ancho.
- La esfera de líneas es la única pieza gráfica de la portada.
- Todo movimiento se apaga con movimiento reducido.

## Demos interactivos y páginas de proyecto
- `demo-seq.js` y `demo-ebm.js` montan cada demo en `[data-dm]`; `demo.css` guarda sus estilos. Los colores de producto viven solo dentro de `.dm`. En la portada no hay demos: cada tarjeta lleva el logo de la empresa (`assets/logos/`).
- Controles fuera del producto (selectores, botones, interruptores): negro y gris del sitio. Cada demo lleva una indicación con el ícono de toque.
- Arrastrar solo con mouse; en pantallas táctiles se usan flechas.

## Iconos
- `icons.py`: trazo redondo. Caja de 92 px sin fondo, con borde e ícono del color de la tinta, para separar tipos de proyecto (recorridos 360°, productos digitales) e íconos de 24 px por giro (Airbnb, hotel, cabañas, departamento, plataforma, app).
- Animación en CSS, ciclos de 3 a 5 s; se apagan con `prefers-reduced-motion`.

## Transición entre páginas
- `trans.js` (en el head) nombra las piezas compartidas: título, panel y demo de la tarjeta pasan al encabezado del proyecto y regresan. 0.62 s. Sin soporte del navegador: entrada simple; con `prefers-reduced-motion`: ninguna.

## Azul
- `--azul` #0b66c6: solo para el botón de regresar dentro de los proyectos (borde y texto).

## Modos
- Oscuro por defecto; `[data-tema=claro]` en `<html>` cambia a claro y se guarda en el navegador. Todos los colores del sitio salen de las variables al inicio de `site.css`.
- `--negro` es la tinta (se invierte) e `--inv` el color encima de ella. Los demos de Sequire siguen el modo del sitio; las pantallas de EverBetterMe conservan sus colores.
