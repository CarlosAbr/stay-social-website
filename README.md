# Sitio web de Stay Social

Sitio estático en español e inglés, sin dependencias para publicarse.

## Publicar

El sitio vive en `docs/`. En GitHub Pages: Settings > Pages > Deploy from a branch > `main` y `/docs`. Cada push a `main` lo actualiza.

También puedes subir el contenido de `docs/` a cualquier otro hosting.

| Página | Español | Inglés |
| --- | --- | --- |
| Inicio | `index.html` | `en.html` |
| Sequire | `sequire.html` | `sequire-en.html` |
| EverBetterMe | `everbetterme.html` | `everbetterme-en.html` |

## Editar

No edites los HTML de `docs/`: se generan con `build.py`.

```bash
pip install pillow
python3 build.py
```

- `build.py`: textos de la portada y estructura de las páginas
  (la lista `PORTADA` define qué recorridos se ven en la portada)
- `prueba.py`: proyectos ficticios para pruebas. `PRUEBA=1 SALIDA=prueba python3 build.py` genera una versión con ellos en `prueba/`, que no se sube
- `projects.py`: textos de Sequire y EverBetterMe
- `icons.py`: íconos animados
- `site.css`, `project.css`, `demo.css`: estilos generales, de las páginas de proyecto y de los demos
- `site.js`, `trans.js`: menús y video; transición entre páginas
- `demo-seq.js`, `demo-ebm.js`: demos interactivos
- `DESIGN.md`, `PRODUCT.md`: sistema de diseño y contexto

## Pruebas

Usan Playwright y Google Chrome. Se corren desde la raíz.

```bash
pip install playwright
mkdir -p capturas
python3 tests/testdm.py
python3 tests/testnav.py
python3 tests/testvt.py
```

## Pendiente antes del lanzamiento

- Cambiar `docs/video/promo.mp4` y `docs/video/promo-poster.webp`, que son de muestra
- Confirmar el permiso para mostrar Sequire y EverBetterMe, y el crédito del equipo
- Agregar los identificadores de Hotjar y Google Ads
