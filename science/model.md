# Certification model and main result

Let the system have $`n\ge1`$ qubits, $`d=2^n`$. An unknown Hamiltonian $`H`$ and a specified reference $`H_0`$ are Hermitian and traceless, with $`\|H\|_{\mathrm{op}},\|H_0\|_{\mathrm{op}}\le1`$. Let $`E=H-H_0`$. Define

```math
\|E\|_{p,d}=\left(\frac{\mathrm{Tr}|E|^p}{d}\right)^{1/p},\qquad
\kappa(E)=\frac{\|E\|_{4,d}^4}{\|E\|_{2,d}^4}\quad(E\ne0).
```

The normalized Frobenius norm is $`\|E\|_{2,d}`$. Spectral kurtosis satisfies $`1\le\kappa(E)\le d`$ and measures concentration of squared eigenvalue magnitudes. Traceless representatives avoid global-phase ambiguity; no scalar shift is identifiable from ordinary unitary-channel access.

## Task and access

Given $`0\lt\varepsilon\le1`$, $`1\le K\le d`$, and fixed $`0\le a\lt1`$, distinguish with probability at least $`2/3`$:

- **Near:** $`\|E\|_{2,d}\le a\varepsilon`$.
- **Far:** $`\|E\|_{2,d}\ge\varepsilon`$ and $`\kappa(E)\le K`$.

There is no kurtosis assumption in the near case. The algorithm may respond arbitrarily outside these promises. The upper bound $`K`$ is supplied; it is not estimated. The case $`a=0`$ is exact-target certification.

Each native query is ordinary, unconditional evolution $`U_H(t)=e^{-itH}`$ for a chosen $`t\ge0`$. We charge the sum of all native durations, not the largest duration or count of distinct times. No controlled unknown evolution or negative native time is supplied. Known gates, preparation and measurement, including implementation of $`e^{+itH_0}`$, are separate resources.

For the converse, allow arbitrary coherent ancilla, initial state, interleaved known controls and final measurement. The native schedule is a fixed sequence of nonnegative durations, possibly randomized independently of the unknown before experiments; intermediate measurements and conditional known operations can be deferred. This is the fixed-duration model of Eq. (16) of [Allen et al.](https://arxiv.org/html/2610.04996v1). The lower bound is not asserted for controlled native evolution or outcome-dependent native durations. Our algorithm draws schedules in advance, uses fresh product inputs, and retains only classical records.

## Main theorem

At constant error the optimal WORST-CASE total forward evolution time (over allowed known references and admissible unknown Hamiltonians) is

```math
T^*(\varepsilon,K,d;a)=\Theta_a\left(
\min\left\{\frac{\sqrt K}{\varepsilon},\frac1{\varepsilon^2}\right\}\right).
```

The upper bound holds for every reference; the converse already holds for $`H_0=0`$. For failure probability $`\delta\in(0,1/2)`$ the upper bound includes an additional $`\log(1/\delta)`$ factor. Matching dependence on confidence or on a tolerance ratio tending to one is not claimed.

This interpolates between inverse-precision time for spectrally spread residuals ($`K=O(1)`$) and inverse-square time for arbitrary spectra when dimension and $`K`$ permit it. The operative crossover is $`K\varepsilon^2`$ of order one. The promise is invariant under spectral basis rotations and applies equally to nonlocal residuals.

- [Constructive upper bound](upper-bound.md)
- [Matching converse](lower-bound.md)
- [Resources and locality](resources.md)
- [Worked examples](worked-examples.md)
