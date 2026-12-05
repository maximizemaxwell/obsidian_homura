---
aliases:
  - Homura regression note
tags:
  - homura/test
status: in progress
verified: false
revision: 2
review-date: 2026-12-05
related: "[[Academic Showcase]]"
---

# H1 — Compatibility Test

Run in Reading View, Live Preview, and Source Mode with Light and Dark. Compare the academic sections with Style Settings disabled, then with each of its three modes selected. Leave this note without the `homura-academic` layout class to verify that academic callouts still work.

## H2 — Inline syntax

**Bold** and __alternate bold__, *italic* and _alternate italic_, ***bold italic***, ==highlight==, ~~strikethrough~~, `inline code`, escaped \*asterisks\*, and a literal \# marker. Korean IME sample: 한글 입력과 English mixed text. Unicode math: ∀ ε > 0, ∃ δ > 0, ℂ ⊗ ℂ, ψ†, ⟨φ ∣ ψ⟩.

A footnote reference.[^source] An inline footnote.^[This note is rendered by Obsidian.] This sentence contains an Obsidian %%hidden comment%%.

### H3 — Links and embeds

[External link](https://obsidian.md/help) · [[Markdown Showcase|Wiki alias]] · [[Mathematics#Results]] · [[Missing Homura Test Note]] · [relative Markdown link](Markdown%20Showcase.md) · #homura/test

This paragraph is a block-reference target. It should remain addressable after switching themes. ^compatibility-target

- Block link: [[Compatibility Test#^compatibility-target|go to target]]
- Note embed:

  ![[Markdown Showcase#H6 — Review]]

- Block embed:

  ![[Compatibility Test#^compatibility-target]]

- Local image embed:

  ![[homura-fixture.png|240]]

- Local PDF embed:

  ![[homura-fixture.pdf#page=1]]

- Local file link: [[homura-fixture.pdf|open the test attachment]]

#### H4 — Lists and tasks

- Filled bullet
    - Hollow bullet
        - Dash bullet
- Second bullet

3. Custom starting number
4. Next number
    1. Nested number

- [ ] Pending item
    - [x] Completed child
- [x] Completed item

##### H5 — Native quotes, calls, and tables

> Ordinary blockquote with *emphasis*.

> [!note] Native note
> **Bold** stays neutral. The native icon and background stay visible.

> [!warning]- Native warning folded initially
> Expand with the native folding control. Compare keyboard behavior with the Default theme.
>
> > [!homura-res] [Res] Result inside Warning
> > **A nested Homura result has its own color.**

| Quantity | Formula | Code |
| --- | --- | --- |
| Norm | $\langle \psi \mid \psi\rangle$ | `vdot(psi, psi)` |
| Tensor | $\mathbb C^2 \otimes \mathbb C^2$ | `kron(a, b)` |

------

###### H6 — Fences and long displays

Inline math $A^\dagger=\bar A^{\mathsf T}$ and a long display to scroll in a narrow pane.

$$
\sum_{k=1}^{n}\int_0^1\overline{f_k(t)}g_k(t)\,\mathrm dt =
\int_0^1\overline{f_1(t)}g_1(t)\,\mathrm dt+
\int_0^1\overline{f_2(t)}g_2(t)\,\mathrm dt+
\int_0^1\overline{f_3(t)}g_3(t)\,\mathrm dt+
\int_0^1\overline{f_4(t)}g_4(t)\,\mathrm dt+
\dotsb+
\int_0^1\overline{f_n(t)}g_n(t)\,\mathrm dt
$$

```python
print("This line stays a single source line with a long string for comparing wrap, horizontal scrolling, caret positioning, text selection, and input across Reading View, Live Preview, and Source Mode. The end marker is here: END.")
```

## All reserved callout identifiers

> [!homura-def] [Def] Definition
> **A norm measures vector size.**
>
> > [!warning]+ Nested native Warning
> > Its own warning title, icon, and fill should remain visible.
> >
> > > [!homura-thm] [Thm] Nested result
> > > **Its statement color belongs to the result family.**

> [!homura-ax] [Ax] Axiom
> **Norms are nonnegative.**

> [!homura-asm] [Asm] Assumption
> **Assume finite dimension.**

> [!homura-not] [Not] Notation
> **Write** $\lVert x\rVert$.

> [!homura-conv] [Conv] Convention
> **Use natural logarithms.**

> [!homura-ex] [Ex] Exercise
> **Normalize** $(3,4)$.

> [!homura-pf] [Pf] Proof
> **Expand** the norm squared.

> [!homura-der] [Der] Derivation
> **Group** the cross terms.

> [!homura-calc] [Calc] Calculation
> **Evaluate** $3^2+4^2$.

> [!homura-rmk] [Rmk] Remark
> **Check** the zero-vector case.

> [!homura-int] [Int] Intuition
> **Interpret** the norm as length.

> [!homura-eg] [Eg] Example
> **Use** the standard basis.

> [!homura-cex] [CEx] Counterexample
> **The zero form** is degenerate.

> [!homura-sol]- [Sol] Solution
> **Divide** by $5$.

> [!homura-exp] [Exp] Explanation
> **Compare** the two terms.

> [!homura-thm] [Thm] Theorem
> **Cauchy–Schwarz holds.**
>
> $$
> |\langle x,y\rangle| \le \lVert x\rVert\lVert y\rVert
> $$

> [!homura-lem] [Lem] Lemma
> **Projection is linear.**

> [!homura-prop] [Prop] Proposition
> **Unitary maps preserve norms.**

> [!homura-cor] [Cor] Corollary
> **Pure states have zero entropy.**

> [!homura-clm] [Clm] Claim
> **This density matrix is positive.**

> [!homura-conj] [Conj] Conjecture
> **The limit exists.**

> [!homura-ans] [Ans] Answer
> **The result is** $(3/5,4/5)$.

> [!homura-res] [Res] Result
> **The norm is $1$.**

The literal notation [Def] or [Thm] in this sentence stays ordinary text.

[^source]: Compare this footnote, its backreference, and the linked heading after switching to Obsidian's default theme.
