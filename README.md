# Sitio web de Stay Social

Sitio estático en español e inglés, sin dependencias para publicarse.

## Publicar

Sube el contenido de `site/` a cualquier hosting. La página principal es `site/index.html`.

| Página | Español | Inglés |
| --- | --- | --- |
| Inicio | `index.html` | `en.html` |
| Sequire | `sequire.html` | `sequire-en.html` |
| EverBetterMe | `everbetterme.html` | `everbetterme-en.html` |

## Editar

No edites los HTML de `site/`: se generan con `build.py`.

```bash
pip install pillow
python3 build.py
```

- `build.py`: textos de la portada y estructura de las páginas
- `projects.py`: textos de Sequire y EverBetterMe
- `icons.py`: íconos animados
- `site.css`, `project.css`, `demo.css`: estilos generales, de las páginas de proyecto y de los demos
- `site.js`, `trans.js`: menús, carrusel y video; transición entre páginas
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

- Cambiar `site/video/promo.mp4` y `site/video/promo-poster.webp`, que son de muestra
- Confirmar el permiso para mostrar Sequire y EverBetterMe, y el crédito del equipo
- Agregar los identificadores de Hotjar y Google Ads
