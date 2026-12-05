
# Scientific Programming

*Mathematical formalization and scientific computing.*

## Lean 4

Formal verification with `Mathlib`.

```lean
import Mathlib

variable (P Q : Prop)

theorem conjunction_comm :
    P ∧ Q ↔ Q ∧ P := by
  constructor
  · intro h
    exact ⟨h.2, h.1⟩
  · intro h
    exact ⟨h.2, h.1⟩

example (x : ℝ) : 0 ≤ x ^ 2 := by
  positivity
```

## Typst

Scientific writing with STIX typography.

```typst
#set text(font: "STIX Two Text")
#show math.equation: set text(font: "STIX Two Math")

= Quantum Information

A density operator satisfies

$ rho >= 0, quad tr(rho) = 1 $

The von Neumann entropy is

$ S(rho) = -tr(rho log rho) $
```

## Python

```python
import numpy as np

def density_matrix(psi):
    """Construct a pure-state density matrix."""
    psi = np.asarray(psi, dtype=complex)
    psi /= np.linalg.norm(psi)
    return np.outer(psi, psi.conj())

rho = density_matrix([1, 1j])

print("Purity:", np.trace(rho @ rho))
```
