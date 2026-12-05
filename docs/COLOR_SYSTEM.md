# Color system

The primitive palette lives in `src/core/palette.css`. Homura dark uses a black-violet canvas and silver foreground. Madoka light uses pale rose surfaces and deeper text. The violet, rose, blue, gold, crimson, and green primitives are shared by both the general and academic layers.

| `--homura-` token suffix | Dark · Homura | Light · Madoka |
| --- | --- | --- |
| `background-primary` | `#15131C` | `#FAF6FA` |
| `background-secondary` | `#1B1724` | `#F1EBF4` |
| `background-tertiary` | `#242030` | `#E8DFED` |
| `text-normal` | `#E0DCE9` | `#302938` |
| `text-muted` | `#A79BB9` | `#706579` |
| `border` | `#393044` | `#DCD0E0` |
| `violet` | `#B49AD9` | `#69419A` |
| `rose` | `#F0A9C5` | `#AD386D` |
| `blue` | `#8AB9E5` | `#386C9C` |
| `gold` | `#E5C180` | `#946B24` |
| `crimson` | `#D77E91` | `#A23850` |
| `green` | `#A8CDB7` | `#376B4D` |

## Semantic roles

| Role | Color |
| --- | --- |
| Prose and bold | Neutral foreground. Bold adds weight. |
| Italic / bold italic | Muted lavender / neutral foreground |
| Highlight / strikethrough | Gold / muted neutral |
| Foundation / Reasoning / Result | Violet / neutral / rose |
| Internal / external / unresolved links | Violet / blue / muted neutral |
| Inline code / error | Blue / crimson |

Semantic tokens in `src/core/tokens.css` bridge primitives to native variables such as `--text-accent`, `--text-highlight-bg`, and `--interactive-accent`. Markdown and workspace modules map those roles to components. Academic roles are defined separately in `src/academic/semantic-colors.css`. The six heading colors remain a violet-to-neutral hierarchy.

Dark code uses violet keywords, blue functions, lavender types, rose tactics, green strings, gold numbers, muted lavender comments, pale violet operators, and crimson errors. The dark code surface is `#100E16`. Light code numbers and the gold highlight foreground are mixed with neutral ink for contrast.

## Contrast checks

Run `python3 tests/check-contrast.py` to check 15 text and background pairs in each palette using the WCAG 2.2 AA threshold of 4.5:1 for normal text. The check reads the CSS tokens and composites the gold highlight over the note background. [WCAG contrast criterion](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum)

| Pair | Dark | Light |
| --- | ---: | ---: |
| Body and neutral bold | 13.65:1 | 13.09:1 |
| Gold highlight | 9.66:1 | 4.92:1 |
| Foundation / internal link | 7.50:1 | 6.95:1 |
| Result | 9.80:1 | 5.51:1 |
| External link | 8.89:1 | 5.17:1 |
| Inline code | 9.26:1 | 4.73:1 |
| Code comment | 4.53:1 | 5.01:1 |

The remaining combinations, including selections, interactions, and native or third-party callout fills, depend on their actual rendered backgrounds and need separate visual review.
