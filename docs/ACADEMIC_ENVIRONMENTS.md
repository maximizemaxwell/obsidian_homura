# Academic environments

Use Obsidian's `> [!type]` syntax. The identifier selects the family and the bracketed label in the title is ordinary text. For example, `[Def]` in a normal paragraph is just text. [Obsidian callouts](https://obsidian.md/help/callouts)

```markdown
> [!homura-def] [Def] Hilbert space
> **A Hilbert space is a complete inner product space.**
>
> Here is supporting prose.

> [!homura-thm]+ [Thm] Cauchy–Schwarz
> $$
> |\langle x,y\rangle| \leq \|x\|\,\|y\|
> $$

> [!homura-pf] [Pf]
> Expand a squared norm and use nonnegativity.
>
> □
```

| Family | Label | Identifier |
| --- | --- | --- |
| Foundation | Def / Definition | `homura-def` |
| Foundation | Ax / Axiom | `homura-ax` |
| Foundation | Asm / Assumption | `homura-asm` |
| Foundation | Not / Notation | `homura-not` |
| Foundation | Conv / Convention | `homura-conv` |
| Foundation | Ex / Exercise | `homura-ex` |
| Reasoning | Pf / Proof | `homura-pf` |
| Reasoning | Der / Derivation | `homura-der` |
| Reasoning | Calc / Calculation | `homura-calc` |
| Reasoning | Rmk / Remark | `homura-rmk` |
| Reasoning | Int / Intuition | `homura-int` |
| Reasoning | Eg / Example | `homura-eg` |
| Reasoning | CEx / Counterexample | `homura-cex` |
| Reasoning | Sol / Solution | `homura-sol` |
| Reasoning | Exp / Explanation | `homura-exp` |
| Result | Thm / Theorem | `homura-thm` |
| Result | Lem / Lemma | `homura-lem` |
| Result | Prop / Proposition | `homura-prop` |
| Result | Cor / Corollary | `homura-cor` |
| Result | Clm / Claim | `homura-clm` |
| Result | Conj / Conjecture | `homura-conj` |
| Result | Ans / Answer | `homura-ans` |
| Result | Res / Result | `homura-res` |

## Highlighting modes

| Mode | Academic color applies to |
| --- | --- |
| Title only | The title. Prose and equations use the normal foreground. |
| Statement (default) | The title, text explicitly marked with bold, italics, or highlight, and each display formula directly in the callout body. Plain prose and ordinary inline math stay neutral. |
| Full block | The title, ordinary prose, table data cells, marked statements, and equations. Headings, links, code, embeds, and nested callouts keep their own styling. |

Statement requires no plugin. To switch modes with the optional Style Settings plugin, open **Style Settings → Homura → Academic highlighting**. CSS recognizes a primary display formula by its position directly under the callout body. In Statement mode, a display formula nested inside a list or separate blockquote does not count as a primary formula. [Style Settings reference](https://github.com/community-archive/obsidian-style-settings)

## Optional page layout

```yaml
---
cssclasses:
  - homura-academic
---
```

With **Readable line length** enabled, the layout widens the note from 780 px to 850 px. It increases line height from 1.75 to 1.85 and adds space for headings, paragraphs, display equations, and academic callouts. The callouts also work in ordinary notes without the property. [Academic Showcase](../examples/Academic%20Showcase.md) · [Markdown Showcase](../examples/Markdown%20Showcase.md)

Version 0.2.0 reserves `homura-` callout identifiers. Short type IDs from the development prototype, such as `def`, remain valid custom callouts in Obsidian and use its normal fallback presentation. Existing notes are neither rewritten nor migrated. When Homura is disabled, Obsidian keeps the native custom callout content and a different Markdown reader may show the same content as a blockquote.
