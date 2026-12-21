# Worked spectral examples

## Spread Pauli mode

Let $`H_0=0`$, $`E=\varepsilon Z_1`$. Half of its eigenvalues are $`+\varepsilon`$ and half $`-\varepsilon`$:

```math
\|E\|_{2,d}=\varepsilon,\qquad\kappa(E)=1,\qquad q(t)=\sin^2(\varepsilon t).
```

A pulse of duration proportional to $`1/\varepsilon`$ produces constant rejection probability. The uniform-time score algorithm has the same scaling without knowing the Pauli mode or its eigenbasis. Arbitrary unitary changes of basis leave the spectral response invariant.

## Sparse spectral shift

Let $`P`$ be a projector of rank $`r`$ and $`f=r/d\in(0,1)`$. A traceless residual $`E=\alpha(P-fI)`$ has eigenvalues $`\alpha(1-f)`$ on fraction $`f`$ and $`-\alpha f`$ on fraction $`1-f`$. Thus

```math
\begin{aligned}
\|E\|_{2,d}^2&=\alpha^2 f(1-f),\\
\kappa(E)&=\frac{(1-f)^3+f^3}{f(1-f)},\\
q(t)&=4f(1-f)\sin^2(\alpha t/2).
\end{aligned}
```

For small $`f`$ the kurtosis is of order $`1/f`$, and the best single-time Bell rejection is of order $`f`$. If the Frobenius distance is $`\varepsilon`$, then $`\alpha=\varepsilon/\sqrt{f(1-f)}`$. Durations of order $`1/\alpha`$ and order $`1/f`$ independent trials entail time of order $`1/(\varepsilon\sqrt f)`$, which is the scaling $`\sqrt{\kappa(E)}/\varepsilon`$. To realize this example with zero reference, require $`|\alpha|\max(f,1-f)\le1`$ in the bounded-Hamiltonian model. The example illustrates the tradeoff but is not by itself a coherent-query converse; the random-block reduction supplies that.

## Fixed positive tolerance

Take $`a=1/2`$, $`K=16`$, $`\varepsilon=1/10`$, and dimension $`d\ge16`$. Then

```math
M=16,\quad g=3/4,\quad
\tau=\frac{\sqrt{3/4}}{8(1/10)\sqrt{16}}\approx0.2706,
\quad b=1/4096.
```

The near threshold in normalized Frobenius norm is 0.05; the far threshold is 0.1 with the supplied kurtosis cap 16. Its ideal near mean score is at most $`a^2 b=1/16384`$, the far mean at least $`(a^2+3g/4)b=13/65536`$. The implementation-tolerant decision threshold is $`(a^2+g/2)b=5/32768`$. These constants are conservative worst-case estimates, not optimized for this instance.

## Exact score on small mismatch patterns

A product shot with zero changed signs contributes 0, one mismatch contributes $`3/2`$, two contribute $`3/4`$, three contribute $`9/8`$, and scores approach one as mismatches increase. For a single Pauli-string term of weight one, a change occurs with probability $`2/3`$ and the expected score is one. For weight two, the mismatch number is binomial with parameters 2 and $`2/3`$, giving the same expected score. The generating-function proof works at arbitrary weight.
