# Design and architecture

Homura has two layers of presentation. The general layer styles Obsidian's interface and ordinary Markdown in both palettes. The optional academic layer uses violet for foundations, neutral for reasoning, and rose for results. General bold stays neutral so that weight conveys emphasis and color conveys the logical category of an academic environment.

## Source layout

| Location | Responsibility |
| --- | --- |
| `src/core/palette.css` | Dark and light primitive colors, including the retained heading and syntax shades |
| `src/core/tokens.css` | Semantic design tokens and their shared Obsidian variable bindings |
| `src/core/{typography,spacing}.css` | Local font stacks, body sizing, spacing and readable width |
| `src/markdown/` | Common theme bindings and rules for rendered Markdown, math wrappers, and syntax colors |
| `src/editor/` | Mode-specific CodeMirror selectors for heading markers, Live Preview widgets, and rendered list bullets |
| `src/academic/` | Namespaced callout geometry, semantic colors, highlighting modes, and the opt-in document layout |
| `src/workspace/` | UI components and Obsidian's native Properties widget |
| `src/settings.css` | Optional Style Settings schema, in a normal CSS comment |

Use documented Obsidian variables first. Component rules implement details the variables cannot express, such as the H1 separator, nested bullet shapes, and academic callout titles. `scripts/build.sh` concatenates the modules in explicit order. The installed CSS and manifest are the only theme files Obsidian needs. [Obsidian theme guidelines](https://docs.obsidian.md/themes/guidelines)

## Rendering and scope

- In Reading View and rendered portions of Live Preview, CSS targets Obsidian's HTML. Source Mode uses CodeMirror's native tokens and markers. The theme does not add parser hooks, hide source markers, or replace folding and editing controls.
- Display math scrolls in Obsidian's own wrapper. Its grid track fits either the viewport or the expression's intrinsic width, leaving MathJax's inner glyphs, fonts, and alignment rules intact. The rendered Live Preview widget has its own selector. Fences scroll in Reading View, while the editor inherits CodeMirror's native wrapping and scrolling.
- Academic callout roots use the reserved `homura-` namespace. Direct-child selectors handle chrome and the title. CSS `@scope` boundaries stop statement rules at each nested callout and note embed. In Full block, a low-specificity rule restores neutral inherited text at those boundaries, leaving native component styling in control. Descendant links and code use their general theme styles. [CSS scope boundaries](https://developer.chrome.com/docs/css-ui/at-scope)
- General notes have a 780px readable width. `homura-academic` opts into 850px, slightly looser serif leading, and more room between headings, paragraphs, display formulas, and academic blocks. Both widths honor Obsidian's **Readable line length** setting.
- STIX Two Text and Libertinus Serif lead the heading and prose stacks. The prose stack adds Noto Serif, Georgia, Liberation Serif, and STIX Two Math, a fallback for directly typed Unicode math when installed. On screen, the stack then consults Obsidian's text font override and theme stack. The theme's heading and body stack includes Noto Serif KR and Noto Serif CJK KR. In print, the prose stack falls back to Obsidian's print font. MathJax selects its own fonts for typeset equations. [STIX Two typefaces](https://www.tiro.com/fonts/stix-two)
- The note monospace stack starts with Iosevka and JetBrains Mono, followed by Obsidian's monospace font override and local fallbacks. The interface stack starts with Inter, Pretendard, and Noto Sans KR.

The theme adds 1px to Obsidian's configured base text size to give 17px with the native 16px default.
