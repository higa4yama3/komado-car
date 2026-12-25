# KOMADO

English ｜ [日本語](README.ja.md) ｜ [Español](README.es.md)

**[See the page](https://higa4yama3.github.io/komado-car/)**

A concept for a five-seat crossover in which only the rear side windows dip lower. This is a one-page site where you change the height of the window and compare what you can see from the back seat. The page itself is in Japanese.

Komado is a fictional car. The name means "small window" (小窓) in Japanese. It has no connection with any real manufacturer or sales plan.

## How it is made

```mermaid
flowchart TD
    A["Aesthetics, things that feel off, photographs"] --> B["Design hypothesis"]
    B --> C["Design"]
    C --> D["Python / Blender"]
    D --> E["3D model"]
    E --> F["Stills, sections, reflections, short clips"]
    F --> G["Human choices and red-pen notes"]
    G --> B
    G --> H["Record of what was kept, dropped, and why"]
    H --> A
    E --> I["Quality checks"]
    I --> C
    E --> J["Film"]
```

This repository contains the page and the finished images and video. It does not include the 3D model.

## Editing the page

1. Edit the text in [text.md](text.md).
2. Run `python3 scripts/build.py`. It rebuilds `docs/index.html`.
3. Open `docs/index.html` in a browser and look at it.
4. Run `python3 scripts/check.py`. It looks for anything that should not be published.

You only need Python 3. There is nothing else to install.

| Path | Contents |
| --- | --- |
| [text.md](text.md) | The words on the page. This is the only file you need to edit |
| [template.html](template.html) | Layout and behaviour |
| `docs/` | What gets published. `index.html` is generated, so do not edit it by hand |

## License

[MIT License](LICENSE). It covers the text, images and video as well as the code.

Company and model names that appear on the page are mentioned for comparison and are trademarks of their respective owners.
