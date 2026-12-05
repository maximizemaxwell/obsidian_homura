
---
cssclasses:
  - homura-academic
---

# Academic Environments

*Semantic colors for mathematical reasoning.*

## Foundation

> [!homura-def] [Def] Unitary Operator
> **An operator is unitary if its adjoint equals its inverse.**
>
> $$
> U^\dagger U=UU^\dagger=I
> $$

> [!homura-asm] [Asm]
> Let $\mathcal H$ be a finite-dimensional Hilbert space.

## Result

> [!homura-thm] [Thm] Inner Product Preservation
> $$
> \langle Ux,Uy\rangle=\langle x,y\rangle
> $$

> [!homura-cor] [Cor] Norm Preservation
> $$
> \|Ux\|=\|x\|
> $$

## Reasoning

> [!homura-pf]+ [Pf]
> $$
> \begin{aligned}
> \langle Ux,Uy\rangle
> &=\langle x,U^\dagger Uy\rangle\\
> &=\langle x,y\rangle.
> \end{aligned}
> $$
>
> $\square$

> [!homura-int] [Int]
> Unitary evolution preserves the geometry of quantum states.

> [!homura-rmk]- [Rmk] Additional Remarks
> Every unitary operator is invertible.
