---
cssclasses:
  - homura-academic
tags:
  - homura/test
---

# Stress Test

Use a narrow split pane. Compare the first and last terms of the aligned display, the label at the end of the code fence, and cursor selection near the source delimiters.

> [!homura-thm]+ [Thm] Wide aligned expression
> **Preserve alignment and both edges of the display.**
>
> $$
> \begin{aligned}
> \langle \Psi \mid (A_1 \otimes A_2 \otimes A_3 \otimes A_4) \mid \Phi \rangle
> &= \sum_{i,j,k,\ell=1}^{n}\sum_{p,q,r,s=1}^{n}
> \bar\Psi_{ijk\ell}\,(A_1)_{ip}(A_2)_{jq}(A_3)_{kr}(A_4)_{\ell s}\,
> \Phi_{pqrs}\,e^{i(\theta_i+\theta_j+\theta_k+\theta_\ell)}
> \quad\text{(first row end)}\\
> &\quad + \int_0^1 \sum_{m=1}^{n}
> \langle \Psi \mid B_m(t)^\dagger B_m(t) \mid \Phi\rangle\,
> \mathrm dt \quad\text{(second row end)}.
> \end{aligned}
> $$
>
> Supporting prose remains neutral in Statement: 한글과 English가 한 문단에 들어 있습니다. 이 줄에서 한글 입력과 선택을 확인합니다.
>
> > [!warning]- Native Warning within a long result
> > Check folding and the native style after changing highlighting mode.

```python
result = {"label": "This deliberately long source line checks that the horizontal viewport can reach the last character of a wide fenced block in Reading View, while Live Preview and Source Mode retain the editor's own wrapping, selection, scrolling, and cursor behavior.", "end_marker": "END OF LONG SOURCE LINE"}
```

| Case | Long value |
| --- | --- |
| Matrix | $\begin{pmatrix}1&i\\-i&0\end{pmatrix}$ |
| Tensor product | $\mathbb C^2\otimes\mathbb C^2\otimes\mathbb C^2\otimes\mathbb C^2$ |
| Code | `ρᵤᵥ = ∑ᵢ ψᵢᵤ * conj(ψᵢᵥ)` |
