---
title: Markdown Showcase
tags:
  - homura/demo
  - research
aliases:
  - Academic Markdown
status: in progress
reviewed: false
rating: 4
review-date: 2026-12-05
---

# H1 — Research notebook

Compare the thin rule below this heading in Reading View, Live Preview and Source Mode.

## H2 — Research log

**Bold**, *italic*, ***bold italic***, ==gold highlight==, ~~superseded estimate~~ and `inline_code`.

한글 본문과 English body text를 함께 표시합니다. An emphasized phrase with inline math is *the norm $\lVert \psi\rVert$*. Keep the raw Unicode in `ψ : ℂ → ℂ`.

### H3 — Cross-references

- Internal note: [[Mathematics]] and [[Quantum Information|Quantum notes]].
- External resource: [Obsidian Help](https://obsidian.md/help).
- Unresolved wikilink: [[Homura Unwritten Note]].
- Inline tags: #homura/demo and #math/linear-algebra.

#### H4 — Lists and tasks

- First-level bullet
    - Second-level bullet
        - Third-level bullet
- Another first-level bullet

3. Starting number in Reading View
4. Numbering after the first entry
    1. Nested numbered entry
    2. Another numbered entry

- [ ] Check the spectral gap.
- [x] Record the normalization convention.
    - [ ] Compare the finite-size estimates.

##### H5 — Tables and quotations

| Quantity | Analytic expression | Implementation |
| --- | ---: | --- |
| Norm squared | $\langle \psi \mid \psi\rangle$ | `vdot(psi, psi)` |
| Trace | $\mathrm{Tr}(\rho)$ | `trace(rho)` |
| Imaginary unit | $i^2=-1$ | `1j` |

> A blockquote stays distinct from both ordinary prose and callouts.
>
> A second paragraph with *emphasis*.

> [!note] Native note callout
> Its icon and shaded background should remain visible.

> [!example] Native example callout
> Compare this with the academic `[!homura-eg]` environment in [[Mathematics]].

###### H6 — Review

Switch between light and dark modes and compare markers, dimmed links, table rows, tags and focus outlines.
