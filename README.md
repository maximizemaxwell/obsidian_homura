# Homura

Homura is an MIT-licensed Obsidian theme for everyday notes and academic writing. It pairs a dark violet palette with a light rose palette and adds optional academic callouts for definitions, proofs, theorems, and related material. The core theme uses local font stacks and works without community plugins.

## Dark and Light

| Dark · Homura | Light · Madoka |
| --- | --- |
| [![Dark palette with violet headings and rose theorem text](screenshots/dark.png)](screenshots/dark.png) | [![Light palette with pale rose surfaces and dark text](screenshots/light.png)](screenshots/light.png) |

## Installation

Once Homura is listed in Community Themes, open **Settings → Appearance → Themes → Manage**, search for **Homura**, and install it. Choose **Dark** or **Light** under **Base color scheme**.

For manual installation, copy the release's `manifest.json` and `theme.css` into `.obsidian/themes/Homura/` inside your vault, then select **Homura** under **Settings → Appearance → Themes**. The manifest declares Obsidian 1.10.6 as the minimum app version. The screenshots show desktop Obsidian. The minimum app version and mobile behavior have not been verified. [Installation and development setup](docs/INSTALLATION.md) · [Compatibility and manual checks](docs/COMPATIBILITY.md)

## Academic environments

Use any of the 23 academic environments with Obsidian's native callout syntax. The `homura-*` identifier selects its academic family. The bracketed abbreviation in the title is optional text.

| Family | Semantic color | Environments |
| --- | --- | --- |
| Foundation | Violet | Definition, Axiom, Assumption, Notation, Convention, Exercise |
| Reasoning | Neutral | Proof, Derivation, Calculation, Remark, Intuition, Example, Counterexample, Solution, Explanation |
| Result | Rose | Theorem, Lemma, Proposition, Corollary, Claim, Conjecture, Answer, Result |

```markdown
> [!homura-def] [Def] Hilbert space
> **A Hilbert space is a complete inner product space.**
```

| Highlighting mode | Where the academic color applies |
| --- | --- |
| Title only | The callout title. |
| Statement (default) | The title, bold, italic, or highlighted statements, and display equations directly in the callout body. Plain prose and ordinary inline math stay neutral. |
| Full block | The title and body, including ordinary prose, table data cells, and equations. Headings, links, code, embeds, and nested callouts retain their own styling. |

Statement is active by default. The optional Style Settings plugin exposes all three modes under **Homura → Academic highlighting**. Academic body highlighting uses CSS `@scope`, which requires a supporting renderer such as Chromium 118 or later on desktop. [Callout identifiers and examples](docs/ACADEMIC_ENVIRONMENTS.md)

[![Academic callouts with violet foundation, rose result, and neutral proof text](screenshots/academic.png)](screenshots/academic.png)

## Markdown, mathematics, and code

Everyday Markdown uses neutral bold, lavender italics, gold highlighting, muted strikethrough, violet internal links, and blue external links. Homura styles tables, list markers, and fenced code. It adds horizontal scrolling around wide display equations while MathJax handles typesetting. Code colors depend on the tokens supplied by Obsidian's renderer. [Color system and contrast checks](docs/COLOR_SYSTEM.md)

| Markdown | Mathematics | Code |
| --- | --- | --- |
| [![Markdown tables, native callouts, and links](screenshots/markdown.png)](screenshots/markdown.png) | [![Display equations for quantum mechanics, entropy, and analysis](screenshots/mathematics.png)](screenshots/mathematics.png) | [![Python syntax colors in the showcase vault](screenshots/code.png)](screenshots/code.png) |

## Typography and layout

Headings and prose prefer locally installed **STIX Two Text**, followed by **Libertinus Serif**. Reading View, editor prose, and the print stylesheet also include **Noto Serif**, **Georgia**, and **Liberation Serif**. **STIX Two Math** is a fallback for directly typed mathematical characters when installed. Notes prefer **Iosevka** and **JetBrains Mono** for code, and the interface stack starts with **Inter** and **Pretendard**. [Font stacks and rendering details](docs/DESIGN.md)

With Obsidian's **Readable line length** enabled, standard notes use a 780 px width. Add `homura-academic` to a note's `cssclasses` property for an 850 px layout with looser leading and more space around headings, paragraphs, display equations, and academic callouts. The callouts also work in standard notes.

```yaml
---
cssclasses:
  - homura-academic
---
```

[![Korean prose, mathematical Unicode, and the heading hierarchy](screenshots/typography.png)](screenshots/typography.png)

## Examples and development

The [showcase notes](examples/showcase/) are the source material for the screenshots. Copy the full [examples folder](examples/) into a test vault to keep the examples and their local attachments together.

Edit the CSS modules in `src/` and rebuild the bundled stylesheet with Bash and GNU Coreutils.

```bash
./scripts/build.sh
./scripts/build.sh --check
python3 tests/check-contrast.py
```

[Changelog](CHANGELOG.md) · [Publishing guide](docs/PUBLISHING.md) · [MIT license](LICENSE)
