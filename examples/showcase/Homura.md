
---
cssclasses:
  - homura-academic
---

# Homura

*Mathematics, Physics & Formalization*

Structure through typography. Meaning through color.

## Quantum Information

> [!homura-def] [Def] Quantum State
> **A density operator is a positive semidefinite operator with unit trace.**
>
> $$
> \rho\geq0,\qquad\operatorname{Tr}(\rho)=1
> $$

> [!homura-thm] [Thm] Spectral Decomposition
> $$
> \rho=\sum_i p_i|\psi_i\rangle\langle\psi_i|
> $$

> [!homura-pf] [Pf]
> By the spectral theorem, $\rho$ admits an orthonormal eigenbasis.
> Positivity implies $p_i\geq0$, and normalization gives $\sum_i p_i=1$.

## Mathematical Formalization

```lean
import Mathlib

example (x : ℝ) : 0 ≤ x ^ 2 := by
  positivity
```
