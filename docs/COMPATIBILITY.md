# Compatibility

The manifest targets Obsidian 1.10.6 or later. Homura is developed for desktop Obsidian on Linux. Academic body highlighting uses CSS `@scope` and requires a rendering engine that supports it. For desktop that means Chromium 118+ (for example, an Electron 28+ installer). On engines without it, the general theme and academic callout titles still have their styles. Mobile and the declared minimum app version have not been tested. [CSS engine support](https://developer.chrome.com/docs/css-ui/at-scope)

| Surface | Presentation |
| --- | --- |
| Reading View | Native rendered Markdown, scoped academic callouts, display-math wrapper, and horizontally scrollable fenced code |
| Live Preview | CodeMirror tokens for editable text and rendered Markdown for widgets such as inactive callouts. Inline source becomes visible on active lines as Obsidian normally allows. |
| Source Mode | Native Markdown punctuation, editing, wrapping, and folds. Highlighting modes color rendered callout content. |
| Style Settings absent | Statement mode on supported engines |
| Style Settings enabled | Three configurable highlight modes. Plugin control and persistence require an app test. |

The theme is CSS-only. Obsidian controls its syntax and behaviors, including YAML properties, tags, links, wikilinks, footnotes, block references, local image and file embeds, native callouts, tasks, lists, tables, math, folding, selection, keyboard navigation, and Vim. Lean and Typst use whichever token categories the app's Reading View and editor engines supply. Missing grammars fall back to plain code, and error or tactic colors require matching tokens. [Obsidian code variables](https://github.com/obsidianmd/obsidian-developer-docs/blob/main/en/Reference/CSS%20variables/Editor/Code.md)

## Regression checklist

Copy the [examples folder](../examples/) into an isolated Vault, including both local attachment fixtures. Repeat for Light and Dark.

1. Open [Compatibility Test](../examples/Compatibility%20Test.md) in Reading View, Live Preview, and Source Mode. Check all six headings, typography, footnotes and backreferences, block and wiki links, note and PDF embeds, images, tasks, nested lists, and frontmatter properties. Fold a heading, a code fence, and the collapsible callouts with Obsidian's usual controls.
2. With Style Settings disabled, compare neutral prose, a marked sentence, and a direct display equation in [Academic Showcase](../examples/Academic%20Showcase.md). Enable Style Settings and repeat in each mode. Check native Warning and academic callouts in both nesting directions, including their fold toggles, links, and code colors. Switch to the Default theme and confirm that all content is still present.
3. In [Mathematics](../examples/Mathematics.md) and [Quantum Information](../examples/Quantum%20Information.md), review complex numbers, matrices, Dirac notation, tensor products, adjoints, sums, integrals, aligned equations, entropy, and commutators. Narrow a split pane in [Stress Test](../examples/Stress%20Test.md) and scroll the display math in both Reading View and Live Preview. Confirm equations remain aligned and both ends are reachable.
4. Use the long line in [Lean and Typst](../examples/Lean%20and%20Typst.md) to check Reading View scrolling and the native editor's wrap and selection. Compare Korean IME composition, selection, cursor placement, Vim normal/insert/visual modes, and keyboard focus against the Default theme. Check the nine language fences for available token distinctions.
5. Compare [Markdown Showcase](../examples/Markdown%20Showcase.md) and a note with `homura-academic`. Toggle **Readable line length** and verify each note's intended width, spacing, and behavior in a narrow split.

Local checks covered the generated CSS, installation into a temporary Vault, example structure, and 30 representative foreground/background pairs. The sandbox stopped Electron during Obsidian 1.15.1 startup, so rendered appearance, math scroll behavior, Mode and plugin interactions, and the input checklist remain unverified in Obsidian. The static contrast results are not an app-wide accessibility audit.
