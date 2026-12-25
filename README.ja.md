# コマド（KOMADO）

[English](README.md) ｜ 日本語 ｜ [Español](README.es.md)

**[ページを見る](https://higa4yama3.github.io/komado-car/)**

後席の窓だけを低くした、5人乗りクロスオーバーのコンセプト。窓の高さを動かして、後席からの眺めを見比べられる 1 ページのサイト。

コマドは架空のクルマです。名前は「小窓」から。実在のメーカーや販売計画とは関係ありません。

## 作り方

```mermaid
flowchart TD
    A["美学・違和感・写真"] --> B["デザインの仮説"]
    B --> C["設計"]
    C --> D["Python / Blender"]
    D --> E["3Dモデル"]
    E --> F["静止画・断面・反射・短い動画"]
    F --> G["人間の選択と赤入れ"]
    G --> B
    G --> H["採用・棄却・理由の蓄積"]
    H --> A
    E --> I["品質検査"]
    I --> C
    E --> J["映像作品"]
```

このリポジトリに入っているのは、ページと、できあがった画像と動画。3Dモデルは含まない。

## ページの直し方

1. [text.md](text.md) の文を書き換える。
2. `python3 scripts/build.py` を打つ。`docs/index.html` が作り直される。
3. `docs/index.html` をブラウザで開いて見る。
4. `python3 scripts/check.py` を打つ。公開してはいけない物が混ざっていないかを調べる。

Python 3 だけで動く。ほかに入れる物は無い。

| 場所 | 中身 |
| --- | --- |
| [text.md](text.md) | ページの文章。直すのはここだけ |
| [template.html](template.html) | 見た目と動き |
| `docs/` | 公開する物。`index.html` は自動で作るので、直接は直さない |

## ライセンス

[MIT License](LICENSE)。コードだけでなく、文章、画像、動画にも適用する。

ページに出てくる他社の社名と車名は、比較のために挙げたもので、各社の商標です。
