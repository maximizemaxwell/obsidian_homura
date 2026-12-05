---
cssclasses:
  - homura-academic
---

# Quantum information and quantum chaos

> [!homura-def] [Def] Density operator
> **A density operator satisfies $\rho\succeq 0$ and $\mathrm{Tr}\,\rho=1$.**
>
> A normalized pure state $\lvert\psi\rangle$ yields $\rho=\lvert\psi\rangle\langle\psi\rvert$.

## Two-qubit states

The Bell state is
$$
  \lvert\Phi^+\rangle=
  \tfrac{1}{\sqrt 2}
  \left(\lvert 0\rangle\otimes\lvert 0\rangle+
        \lvert 1\rangle\otimes\lvert 1\rangle\right).
$$

> [!homura-calc] [Calc] Partial trace
> $$
> \begin{aligned}
>   \rho_A &= \mathrm{Tr}_B\!\left(\lvert\Phi^+\rangle\langle\Phi^+\rvert\right)\\
>          &= \tfrac{1}{2}\begin{pmatrix}1&0\\0&1\end{pmatrix}.
> \end{aligned}
> $$

> [!homura-res] [Res] Entanglement entropy
> **$\rho_A$ is maximally mixed.** Using base-two logarithms,
> $$
> S(\rho_A)=-\mathrm{Tr}(\rho_A\log_2\rho_A)
> =-\sum_{j=1}^2 \lambda_j\log_2\lambda_j = 1.
> $$

## Operator growth

For Hermitian $H$, $W(t)=e^{iHt}We^{-iHt}$ and $[W(t),V]=W(t)V-VW(t)$.

> [!homura-not] [Not] Squared commutator
> $$
> C(t)=\mathrm{Tr}\!\left(\rho\, [W(t),V]^\dagger[W(t),V]\right).
> $$
>
> Its nonnegativity follows from the positivity of $\rho$. See [[Mathematics]] for adjoint and inner product conventions.

| Symbol | Meaning |
| --- | --- |
| $\rho$ | Density operator |
| $\otimes$ | Tensor product |
| $[W,V]$ | Commutator |
| `C(t)` | Squared commutator as a function of time |
