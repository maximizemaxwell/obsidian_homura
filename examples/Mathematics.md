---
cssclasses:
  - homura-academic
---

# Mathematical environments

## Foundations

> [!homura-def] [Def] Hilbert space
> **A Hilbert space is a complete inner product space.** Completeness is with respect to the induced norm.
>
> An *inner product* determines the ==induced norm== $\lVert x\rVert=\sqrt{\langle x,x\rangle}$. Here is ~~a discarded convention~~ and `⟪x, y⟫`.
>
> - Inner products in this note are linear in the second argument.
>     - In physics notation, $\langle x\mid y\rangle$ is the corresponding pairing.
>
> ```python
> def norm_squared(vector):
>     return sum(abs(value) ** 2 for value in vector)
> ```

> [!homura-ax] [Ax] Positivity
> **$\langle x,x\rangle\geq 0$**, with equality exactly when $x=0$.

> [!homura-asm] [Asm] Finite dimension
> *Assume* that $V$ has finite dimension $n$.

> [!homura-not] [Not] Operator adjoint
> Write $A^\dagger=\overline{A}^{\,\mathsf{T}}$.

> [!homura-conv] [Conv] Logarithms
> Unless specified, ==$\log$ is the natural logarithm==.

> [!homura-ex] [Ex] Tensor-product norm
> Show that $\|x\otimes y\|=\|x\|\,\|y\|$ for simple tensors.

## Reasoning

> [!homura-pf] [Pf] Cauchy–Schwarz
> If $y=0$, the inequality holds. Otherwise choose $\lambda=\langle y,x\rangle/\|y\|^2$ and expand $\|x-\lambda y\|^2\ge 0$.
>
> □

> [!homura-der] [Der] Aligned equations
> $$
> \begin{aligned}
> \langle x-\lambda y,x-\lambda y\rangle
>   &= \lVert x\rVert^2-\lambda\langle x,y\rangle
>      -\bar{\lambda}\langle y,x\rangle +|\lambda|^2\lVert y\rVert^2\\
>   &=\lVert x\rVert^2-\frac{|\langle x,y\rangle|^2}{\lVert y\rVert^2}.
> \end{aligned}
> $$

> [!homura-calc] [Calc] Complex matrix adjoint
> $$
> A=\begin{pmatrix} 1 & i \\ 2-i & 0 \end{pmatrix},
> \qquad A^\dagger=\begin{pmatrix}1&2+i\\-i&0\end{pmatrix}.
> $$

> [!homura-rmk] [Rmk] Equality
> Equality holds **exactly** for linearly dependent $x$ and $y$.

> [!homura-int] [Int] Projection
> The residual $x-\lambda y$ lies in the orthogonal complement of $y$.

> [!homura-eg] [Eg] Standard basis
> Let $e_1=(1,0)$ and $e_2=(0,1)$ in $\mathbb C^2$.

> [!homura-cex] [CEx] A nonpositive form
> The bilinear form $B(x,y)=-xy$ on $\mathbb R$ has $B(1,1)=-1$.

> [!homura-sol]- [Sol] Tensor-product norm
> Apply $\langle x\otimes y,x\otimes y\rangle=\langle x,x\rangle\langle y,y\rangle$ and take square roots.

> [!homura-exp] [Exp] A long expansion with summation and integration
> Narrow the pane and scroll the equation horizontally to its final term.
>
> $$
> \sum_{j=1}^{n}\int_{0}^{1} \overline{f_j(t)}\,g_j(t)\,\mathrm dt
> =
> \int_0^1 \overline{f_1(t)}\,g_1(t)\,\mathrm dt
> + \int_0^1 \overline{f_2(t)}\,g_2(t)\,\mathrm dt
> + \int_0^1 \overline{f_3(t)}\,g_3(t)\,\mathrm dt
> + \int_0^1 \overline{f_4(t)}\,g_4(t)\,\mathrm dt
> + \int_0^1 \overline{f_5(t)}\,g_5(t)\,\mathrm dt
> + \dotsb
> + \int_0^1 \overline{f_n(t)}\,g_n(t)\,\mathrm dt .
> $$

## Results

> [!homura-thm] [Thm] Cauchy–Schwarz inequality
> **For all $x,y\in V$,**
>
> $$
> |\langle x,y\rangle|^2 \leq \lVert x\rVert^2\lVert y\rVert^2.
> $$
>
> The bound depends only on the two norms.
>
> > [!homura-rmk] [Rmk] Nested reasoning
> > This remark uses its own semantic color.
> >
> > > [!tip] Native nested callout
> > > Native title, background, and *ordinary emphasis* remain available.

> [!homura-lem] [Lem] Orthogonal decomposition
> **$x=\lambda y + (x-\lambda y)$** when $y\ne0$ and $\lambda$ is chosen by projection.

> [!homura-prop] [Prop] Unitary operators
> *Unitary operators preserve inner products.*

> [!homura-cor] [Cor] Expectation bound
> **$|\langle \psi,A\psi\rangle|\leq\lVert A\psi\rVert$** for unit $\psi$.

> [!homura-clm] [Clm] Real expectation values
> **Self-adjoint operators** have real expectation values.

> [!homura-conj] [Conj] Spectral statistics
> For this model, conjecture that the unfolded spacings approach the distribution of the symmetry class.

> [!homura-ans] [Ans] Tensor-product norm
> **$\lVert x\otimes y\rVert=\lVert x\rVert\,\lVert y\rVert$.**

> [!homura-res] [Res] Summary
> ==Cauchy–Schwarz bounds every matrix element by a product of norms.==
