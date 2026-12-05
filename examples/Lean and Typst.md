# Lean 4, Typst, and research code

Compare syntax colors in Reading View and Live Preview. Fences use conventional language labels. The rendered tokens depend on which grammars Obsidian loads.

## Lean 4

```lean
import Mathlib

-- Greek identifiers, arrows, binders, and type notation.
theorem swap_add (α β : ℂ) : α + β = β + α := by
  exact add_comm α β

example (p q : Prop) : p ∧ q → q ∧ p := by
  intro ⟨hp, hq⟩
  exact ⟨hq, hp⟩

def pairing (ψ φ : ℂ) : ℂ := star ψ * φ
```

## Typst

```typst
#set text(size: 11pt)
#let entropy(rho) = $-tr(#rho log_2 #rho)$

= Entropy
For a density operator $rho$, write #entropy([$rho$]).
```

## Python

```python
from math import log2

def entropy(probabilities: list[float]) -> float:
    return -sum(p * log2(p) for p in probabilities if p > 0)

label = "A deliberately wide diagnostic line for checking that a narrow pane scrolls horizontally and still shows the final marker; this string continues past the normal reading width even without a narrow pane. END OF LINE"
```

## R

```r
spacing <- c(0.3, 0.8, 1.4, 1.1)
summary(spacing)
stopifnot(all(spacing >= 0))
```

## Rust

```rust
fn norm_squared(state: &[f64]) -> f64 {
    state.iter().map(|x| x * x).sum()
}
```

## LaTeX

```latex
\begin{aligned}
[A,B] &= AB-BA, \\
[A,B]^\dagger &= B^\dagger A^\dagger-A^\dagger B^\dagger .
\end{aligned}
```

## Bash

```bash
#!/usr/bin/env bash
printf '%s\n' "homura"
```

## JSON

```json
{
  "dimension": 2,
  "normalized": true,
  "probabilities": [0.5, 0.5],
  "label": "Bell pair"
}
```

## Markdown

```markdown
# Literal heading

**Literal bold**, *literal italic* and ~~literal strikethrough~~.

> [!homura-def] [Def] A callout shown as source
> Its tokens belong to the fenced code block.
```
