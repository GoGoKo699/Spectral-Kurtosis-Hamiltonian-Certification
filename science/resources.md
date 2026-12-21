# Resources and locality

## Implemented cost

Let $`g=1-a^2`$, $`M=\min(K,\varepsilon^{-2})`$, $`\tau=\sqrt g/(8\varepsilon\sqrt M)`$, and let $`R,r`$ be as in the [upper-bound proof](upper-bound.md).

| Resource | Bound or convention |
| --- | --- |
| Native total forward time | At most $`R\tau=O_a(\sqrt M\,\log(1/\delta)/\varepsilon)`$. |
| Native time per experiment | At most $`\tau`$. |
| Independent product experiments | $`R=O_a(M\log(1/\delta))`$. |
| Native calls, zero reference | One per experiment. |
| Native calls, general reference | $`Rr=O_a(M\varepsilon^{-2}\log(1/\delta))`$ under the stated first-order product formula. |
| Known reference pulses | At most $`Rr`$; if physically realized their summed duration is the same as native time. |
| Quantum system | The abstract tester needs only the $`n`$-qubit input system, no added coherent register or persistent quantum data between experiments. Known-model synthesis workspace is separate. |
| Preparation and readout | Random product Pauli eigenstates and same-axis local terminal measurements; $`O(n)`$ elementary operations per experiment. |
| Classical work | Sample axes/signs, count mismatches, compute bounded score, average; $`O(n)`$ elementary processing per experiment (excluding precision-dependent arithmetic). |
| Timing | Finite randomized mixture of fixed native schedules if using the midpoint grid. |

The theorem is about native evolution time. Known-reference pulses are possible because the reference model is specified, not because the unknown port is reversible. For a generic matrix description of $`H_0`$ their compilation into gates can be expensive. No dimension-independent compilation or unconditional end-to-end quantum advantage is claimed. For a physically supplied model, the known-pulse durations total the same budget as the native durations; for an efficiently simulable model they can instead be compiled by an explicit method. The first-order formula is not optimal in native call count; no matching call-count or gate-count converse is asserted.

The exact score involves a single dyadic term. Rounding negligible $`2^{-X}`$ terms to error smaller than the remaining mean-bias margin avoids unnecessary precision when many sites change. The required precision for timing and decision threshold is given by the grid and separation of the proof.

Preparation and readout are trusted. Additional errors fit only to the extent that their score bias is within the mean-error margin; a fixed independent per-qubit error is not necessarily such a guarantee at large system size. We do not claim autonomous calibration without the known model controls.

## Local Hamiltonians

Suppose $`H,H_0`$ are of Pauli degree at most $`k`$, with $`1\le k\le n`$, not necessarily geometrically local. The residual has the same degree bound. The normalized quantum hypercontractive inequality used by [Bluhm et al., Sec. 3](https://arxiv.org/html/2603.29809v1) gives

```math
\|E\|_{4,d}^4\le9^k\|E\|_{2,d}^4.
```

Take $`K=\min(d,9^k)`$. The result now gives

```math
T=O_a\left(\min\left\{\frac{3^k}{\varepsilon},\frac1{\varepsilon^2}\right\}
\log\frac1\delta\right),
```

with the dimension cap possibly reducing it further, and constant relative tolerance rather than an exponentially shrinking near threshold.

For the reverse inequality, apply the hard block construction with $`K=2^k`$: each block may be indexed by the first $`\ell\le k`$ computational bits, with $`m=2^\ell`$, tensoring identity on the remaining qubits. The centered block Hamiltonian is diagonal on those $`\ell`$ sites and therefore has Pauli degree at most $`k`$. The bounded-size fallback is a one-site Pauli Hamiltonian. The resulting worst-case bound at constant error is

```math
T^*_{k\text{-local}}=\Omega\left(
\min\left\{\frac{2^{k/2}}{\varepsilon},\frac1{\varepsilon^2}\right\}\right).
```

This establishes an intrinsic exponential dependence on locality before the inverse-square crossover. It does not match the exponential base of the upper bound, which remains open.

## Literature and novelty boundary

- [Bluhm et al., *Certifying and learning local quantum Hamiltonians*](https://arxiv.org/html/2603.29809v1), Theorem 13: their tolerant algorithm has time bound $`O(9^{2k}\log(1/\delta)/\varepsilon)`$ and near threshold $`\varepsilon/(8\cdot3^k)`$. The spectral fourth-moment bound is inherited; our explicit improvement concerns evolution time and constant relative tolerance.
- [Allen et al., *The power of time reversal in Hamiltonian property testing*](https://arxiv.org/html/2610.04996v1), Theorem 2.2: inherited centered-block lower bound. Theorem 4.1 gives the unrestricted sharp forward-only certification law in normalized Schatten norms. The present kurtosis-promise interpolation recovers its general normalized-Frobenius endpoint at $`K=d`$.
- [Sinha and Tong, *Improved Hamiltonian learning and sparsity testing through Bell sampling*](https://arxiv.org/html/2509.07937v1), Theorem 3, already give tolerant arbitrary-spectrum emptiness testing at the inverse-square endpoint. Tolerance alone is therefore not new.
- [Gao et al., *Quantum Hamiltonian Certification*](https://arxiv.org/abs/2505.13217v1), Theorem 4.4, give tolerant inverse-precision scaling with a controlled unknown port that also supports negative times. This access model is different.
- [Lee and Shin, *Optimal certification of constant-local Hamiltonians*](https://arxiv.org/html/2512.09778v1), earlier inverse-precision intolerant constant-locality certification using spectral-gap conditions and twirling.
- [Flammia et al., *Autonomous Hamiltonian certification and changepoint detection*](https://arxiv.org/abs/2603.26655), product probes in the separate setting without a trusted external reference device.
- [Flammia and Liu, *Direct Fidelity Estimation from Few Pauli Measurements*](https://arxiv.org/abs/1104.4695): the identity-process fidelity is estimable via Pauli parity. The exact product score here can also be understood as the conditional expectation of a parity estimator: include each site independently with probability $`3/4`$ after observing all mismatches. For $`X`$ mismatches its expected parity is $`(-1/2)^X`$. The score is not a new general fidelity-estimation primitive.

The contribution is a matched evolution-time law for a spectral-concentration promise with a constructive tolerant tester. Its core spectral-response and block-hardness tools are established antecedents. See [the fuller comparisons](../references/RELATED_WORK.md) for distinctions in access and guarantees.
