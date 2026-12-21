# Matching converse for ordinary forward-only access

## Imported block-distinguishing theorem

The lower-bound ingredient is Problem 2.1 and Theorem 2.2 of [Allen, Caro, Chen, Gur and Lowe, *The power of time reversal in Hamiltonian property testing* (2026)](https://arxiv.org/html/2610.04996v1). Their oracle model (Eq. (16)) uses fixed native durations $`t_i\ge0`$, arbitrary known interleaved unitaries, arbitrary ancilla and final measurement.

Specialize their theorem to $`m\ge100`$ equal-size computational-basis blocks where $`m`$ divides $`d`$, and independent random block values

```math
h_j=\beta_j\theta_j,\qquad
\beta_j\sim\mathrm{Bernoulli}(p),\quad
\theta_j\sim\mathrm{Unif}[-\sigma,\sigma],
\qquad0\lt\sigma\le1/2.
```

For $`p=\Theta(1/m)`$, distinguishing zero from the random centered block Hamiltonian with average success at least $`3/5`$ requires ordinary forward evolution time $`\Omega(m/\sigma)`$. Centering is explicitly part of their Problem 2.1, not a new access operation: a uniform scalar shift introduces a physically irrelevant global phase under unconditional native queries even with arbitrary known interleaved operations and ancilla. Controlled unknown evolution is not supplied. The theorem is inherited; the reduction below is to a bounded-kurtosis promise.

## The spectral promise

Let $`M=\min\{K,\varepsilon^{-2}\}`$. Take $`m`$ to be the largest power of two at most $`\min\{K,d,1/(32\varepsilon^2)\}`$ if such a power exists. First suppose $`m\ge100`$. Then $`m`$ divides $`d=2^n`$ and we choose $`p=50/m\le1/2`$ and $`\sigma=\sqrt8\,\varepsilon\sqrt m\le1/2`$.

Let $`\Pi_j`$ project onto equal blocks of rank $`d/m`$, and

```math
\bar h=m^{-1}\sum_j h_j,\qquad
H=\sum_j (h_j-\bar h)\Pi_j.
```

Use reference $`H_0=0`$. The construction satisfies $`\mathrm{Tr}(H)=0`$ and $`\|H\|_{\mathrm{op}}\le2\sigma\le1`$. For every nonzero realization, writing $`x_j=h_j-\bar h`$ yields

```math
\kappa(H)=m\frac{\sum_j x_j^4}{(\sum_j x_j^2)^2}\le m\le K.
```

This follows from expanding the square of the sum of nonnegative squares and holds for every nonzero realization, regardless of sparsity.

With probability at least $`1-e^{-25}-2^{-100}`$ there is both an index $`i`$ with $`|h_i|\ge\sigma/2`$ and an index $`j`$ with $`h_j=0`$. Indeed, the first event is absent with probability $`(1-p/2)^m\le e^{-25}`$, while the probability no block is inactive is $`p^m\le2^{-100}`$. On this joint event,

```math
\begin{aligned}
\|H\|_{2,d}^2
&=m^{-1}\sum_j(h_j-\bar h)^2\\
&\ge m^{-1}\big[(h_i-\bar h)^2+\bar h^2\big]\\
&\ge h_i^2/(2m)\ge\sigma^2/(8m)=\varepsilon^2.
\end{aligned}
```

The two-square bound follows by minimizing over the common mean. Thus with very high probability the alternative belongs to the promised far case; the null always belongs to near. There is no need to condition the random ensemble, which would risk invalidating the imported theorem. A correct certification algorithm with success $`2/3`$ on both promises distinguishes the original equiprobable null/alternative mixture with success at least

```math
\tfrac12\cdot\tfrac23+\tfrac12(1-e^{-25}-2^{-100})\cdot\tfrac23\gt\tfrac35.
```

We pessimistically assign zero success on unpromised alternatives. The imported theorem then yields

```math
T=\Omega(m/\sigma)=\Omega(\sqrt m/\varepsilon)
=\Omega(\sqrt M/\varepsilon).
```

For the last equality the power-of-two rounding loses at most two and the $`1/(32\varepsilon^2)`$ cap at most 32; since $`K\le d`$ the dimension cap is redundant. This gives $`m\ge M/64`$.

Independently sampled schedules with a common worst-case duration cap also obey the converse: if all deterministic schedules are below the distinguishing threshold, all of their average success probabilities are below $`3/5`$, and so is their mixture. The converse does not claim the corresponding bound on retrospective expected time across stopped trials.

## Bounded-size fallback

If the largest admissible power of two is below 100, or does not exist, $`M`$ is bounded by an absolute constant (4096 suffices). Use $`H=0`$ versus $`H=\varepsilon Z_1`$, with $`H_0=0`$. The nonzero spectrum consists of balanced $`\pm\varepsilon`$, so it satisfies the promised kurtosis bound, Frobenius separation and operator-norm bound.

A telescoping unitary hybrid argument bounds the output pure-state vector difference by $`\sum_i \varepsilon t_i=\varepsilon T`$, since each replaced call changes its operator by at most $`\varepsilon t_i`$. Trace distance is bounded above by that vector difference. Equal-prior discrimination with success $`2/3`$ requires trace distance at least $`1/3`$, so $`T\ge1/(3\varepsilon)`$. Arbitrary known controls, ancillas and independent random schedules with a worst-case time cap do not invalidate this inequality.

For bounded $`M`$, this is $`\Omega(\sqrt M/\varepsilon)`$ with an absolute constant. Together these cases show the optimal time law over all admissible dimensions and precisions in the model.
