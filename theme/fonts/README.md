# Bundled fonts

Latin subsets of two variable fonts, downloaded once from Google Fonts and committed
so the theme makes no third-party requests.

| Files | Family | Weights | Licence |
|---|---|---|---|
| `source-sans-3-normal.woff2`, `source-sans-3-italic.woff2` | Source Sans 3 | 200–900 | SIL OFL 1.1 |
| `jetbrains-mono-normal.woff2`, `jetbrains-mono-italic.woff2` | JetBrains Mono | 100–800 | SIL OFL 1.1 |

Both licences are in `OFL.txt`, with the copyright line for each family at the top:

- Source Sans 3, © 2010–2024 Adobe (<https://github.com/adobe-fonts/source-sans>)
- JetBrains Mono, © 2020 The JetBrains Mono Project Authors
  (<https://github.com/JetBrains/JetBrainsMono>)

To refresh them, request the CSS with a modern browser user agent and keep the block
whose `unicode-range` starts at `U+0000-00FF`:

```sh
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 \
  (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"

curl -sA "$UA" "https://fonts.googleapis.com/css2?family=Source+Sans+3:ital,wght@0,200..900;1,200..900&display=swap"
curl -sA "$UA" "https://fonts.googleapis.com/css2?family=JetBrains+Mono:ital,wght@0,100..800;1,100..800&display=swap"
```

Only the body font is preloaded (`source-sans-3-normal.woff2`); the italic and the mono
faces are fetched when a page first needs them.
