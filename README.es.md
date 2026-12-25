# KOMADO

[English](README.md) ｜ [日本語](README.ja.md) ｜ Español

**[Ver la página](https://higa4yama3.github.io/komado-car/)**

Un concepto de crossover de cinco plazas en el que solo las ventanillas traseras bajan más. Es un sitio de una sola página donde se cambia la altura de la ventanilla y se compara lo que se ve desde el asiento trasero. La página está en japonés.

Komado es un coche ficticio. El nombre significa «ventana pequeña» (小窓) en japonés. No tiene relación con ningún fabricante ni plan de ventas real.

## Cómo se hace

```mermaid
flowchart TD
    A["Estética, extrañeza, fotografías"] --> B["Hipótesis de diseño"]
    B --> C["Diseño"]
    C --> D["Python / Blender"]
    D --> E["Modelo 3D"]
    E --> F["Imágenes fijas, secciones, reflejos, vídeos cortos"]
    F --> G["Elecciones y correcciones humanas"]
    G --> B
    G --> H["Registro de lo elegido, lo descartado y sus motivos"]
    H --> A
    E --> I["Control de calidad"]
    I --> C
    E --> J["Obra audiovisual"]
```

Este repositorio contiene la página y las imágenes y el vídeo terminados. No incluye el modelo 3D.

## Cómo editar la página

1. Edita el texto en [text.md](text.md).
2. Ejecuta `python3 scripts/build.py`. Vuelve a generar `docs/index.html`.
3. Abre `docs/index.html` en el navegador y revísalo.
4. Ejecuta `python3 scripts/check.py`. Busca cualquier cosa que no deba publicarse.

Solo hace falta Python 3. No hay que instalar nada más.

| Ruta | Contenido |
| --- | --- |
| [text.md](text.md) | Los textos de la página. Es el único archivo que hay que editar |
| [template.html](template.html) | Diseño visual y comportamiento |
| `docs/` | Lo que se publica. `index.html` se genera solo, así que no lo edites a mano |

## Licencia

[Licencia MIT](LICENSE). Se aplica al código y también a los textos, las imágenes y el vídeo.

Los nombres de empresas y modelos que aparecen en la página se citan como comparación y son marcas de sus respectivos titulares.
