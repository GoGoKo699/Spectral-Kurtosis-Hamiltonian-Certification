# Upper bound

## Spectral rejection response

For $`V=e^{-itE}`$, the Bell rejection probability is $`q(t)=1-|\mathrm{Tr}(V)/d|^2`$. It would arise by applying $`V`$ to half of a maximally entangled state and testing for return; the algorithm instead measures product states. Let $`D=\lambda-\lambda'`$ for independent uniform eigenvalues of the residual (with multiplicity), and $`s=\|E\|_{2,d}^2`$. Tracelessness gives

```math
\mathbb E[D^2]=2s,\qquad
\mathbb E[D^4]=2\|E\|_{4,d}^{4}+6s^2.
```

Then $`q(t)=\mathbb E[1-\cos(tD)]`$. Uniformly averaging the interrogation time over $`[0,\tau]`$ gives

```math
Q=\frac1\tau\int_0^\tau q(t)\,dt
=\mathbb E[1-\mathrm{sinc}(\tau D)],\qquad
\mathrm{sinc}(x)=\frac{\sin x}{x},\quad\mathrm{sinc}(0)=1.
```

For every real $`x`$,

```math
\frac{x^2}{6(1+x^2)}\le1-\mathrm{sinc}(x)\le\frac{x^2}{6}.
```

For the upper bound integrate $`1-\cos(ux)\le u^2x^2/2`$ over $`0\le u\le1`$. For the lower bound integrate the Taylor inequality $`\cos y\le1-y^2/2+y^4/24`$ (obtained by integrating the fourth derivative bound $`\cos y\le1`$ four times from zero for nonnegative $`y`$, then using evenness). For $`|x|\le2`$ this gives $`1-\mathrm{sinc}(x)\ge x^2/6-x^4/120\ge x^2/[6(1+x^2)]`$, since $`(1-x^2/20)(1+x^2)\ge1`$. For $`|x|\ge2`$ the lower bound follows from $`1-\mathrm{sinc}(x)\ge1-1/|x|\ge1/2`$.

## Choose the time scale

Define

```math
g=1-a^2,\quad M=\min\{K,\varepsilon^{-2}\},\quad
\tau=\frac{\sqrt g}{8\varepsilon\sqrt M},\quad
b=\frac{\tau^2\varepsilon^2}{3}=\frac{g}{192M}.
```

**Near:** The upper sinc estimate gives $`Q\le\tau^2 s/3\le a^2 b`$.

**Far, $`M=K`$:** The fourth moment satisfies $`\mathbb E[D^4]\le2(K+3)s^2`$. For $`Y=\tau^2D^2`$, Cauchy–Schwarz applied to $`\sqrt{Y/(1+Y)}`$ and $`\sqrt{Y(1+Y)}`$ gives

```math
\mathbb E\left[\frac{Y}{1+Y}\right]\ge
\frac{(\mathbb EY)^2}{\mathbb EY+\mathbb EY^2}.
```

Consequently

```math
Q\ge\frac{\tau^2s}{3(1+\tau^2(K+3)s)}
\ge\frac{b}{1+\tau^2(K+3)\varepsilon^2}
\ge\frac{b}{1+g/16}.
```

The middle inequality uses monotonicity for $`s\ge\varepsilon^2`$; the last uses $`K+3\le4K`$.

**Far, $`M=\varepsilon^{-2}`$:** Then $`\tau=\sqrt g/8`$. Since $`\|E\|_{\mathrm{op}}\le2`$, the spectral difference satisfies $`|D|\le4`$. The uniform sinc bound gives

```math
Q\ge\frac{\tau^2s}{3(1+16\tau^2)}\ge\frac{b}{1+g/4}.
```

Both far bounds are at least $`(1-g/4)b`$. Thus

```math
Q_{\mathrm{near}}\le a^2b,\qquad
Q_{\mathrm{far}}\ge(a^2+3g/4)b.
```

The time scale produces a positive separation even when the fixed relative tolerance ratio is close to one.

## Exact weighted product readout

Expand any unitary as

```math
V=\sum_{P\in\{I,X,Y,Z\}^{\otimes n}} v_P P,\qquad
v_P=d^{-1}\mathrm{Tr}(PV),\qquad \sum_P|v_P|^2=1.
```

Independently on each qubit choose a uniform Pauli axis in $`\{X,Y,Z\}`$ and sign in $`\{+1,-1\}`$. Prepare the product of the chosen eigenstates, apply $`V`$, and measure in the same axes. Denote the number of changed signs by $`X`$. This product readout is related to Pauli fidelity estimation (see the [literature](resources.md)); the exact score identity used here follows directly.

For fixed axes, any Pauli string maps a prepared basis vector to an output basis vector with a deterministic flip pattern given by anticommutation at the sites. For two strings with different flip patterns the measured outputs are orthogonal; for two different strings $`P,P'`$ with equal pattern, the product of their amplitudes (up to conjugation) is the expectation of $`P^\dagger P'`$ in the input. Averaging over the uniform input signs thus gives normalized trace $`d^{-1}\mathrm{Tr}(P^\dagger P')=0`$. Only the diagonal contributions survive.

For a string of weight $`w(P)`$ each nonidentity site flips with probability $`2/3`$ independently over axis choices. Therefore

```math
\mathbb E[z^X]=\sum_P |v_P|^2(1/3+2z/3)^{w(P)}.
```

Substitute $`z=-1/2`$ (the weight-zero term is one). The exact score is

```math
S(X)=1-(-1/2)^X,\qquad
\mathbb E[S(X)]=1-|v_I|^2.
```

This nonnegative score lies in $`[0,3/2]`$. For $`V=e^{-itE}`$ its mean is exactly the Bell rejection $`q(t)`$, not merely a constant-factor approximation. This distinction is needed for arbitrary fixed $`a\lt1`$. No ancillary qubits, entangled preparations, Bell measurements or coherent records are needed.

## Finite implementation and concentration

Sample independent times uniformly from $`[0,\tau]`$. Alternatively sample from a uniform midpoint grid: $`|q(t)-q(t')|\le4|t-t'|`$ by the spectral difference representation, so $`L`$ equal grid bins change the mean by at most $`2\tau/L`$. Choose a power-of-two $`L\ge\max\{1,100\tau/(gb)\}`$.

For a nonzero reference, implement

```math
V_t=(e^{+iH_0t/r}e^{-iHt/r})^r.
```

The first-order product formula gives operator error from $`e^{-itE}`$ at most $`t^2\|[H_0,H]\|_{\mathrm{op}}/(2r)\le t^2/r`$ (e.g. [Allen et al., Eq. (59)](https://arxiv.org/html/2610.04996v1)). Choose $`r=\max\{1,\lceil100\tau^2/(gb)\rceil\}`$. Each native query lasts $`t/r\ge0`$; their summed duration is exactly $`t`$. The known-reference pulses are allowed separately, to aggregate operator error at most $`gb/100`$ per trial (e.g. each pulse to error $`gb/(100r)`$). For the zero reference use one native call.

Operator error $`\eta`$ changes measurement total variation by at most $`\eta`$ by the pure-state vector and trace distance inequalities. Since the score lies in $`[0,3/2]`$, its mean changes by at most $`3\eta/2`$. Hence midpoint bias plus the product-formula and known-reference errors is at most $`2gb/100 +3gb/100\lt gb/8`$. The trusted preparation/readout assumption is explicit; additional errors fit only if their score bias respects the remaining margin.

The implemented score mean $`\mu`$ satisfies

```math
\mu_{\mathrm{near}}\le(a^2+g/8)b,\qquad
\mu_{\mathrm{far}}\ge(a^2+5g/8)b.
```

Average $`R`$ independent scores, deciding far if the sample mean is at least $`\theta=(a^2+g/2)b`$. For $`0\le S\le3/2`$ the variance is at most $`(3/2)\mu`$. Bernstein concentration bounds each one-sided tail at deviation $`u`$ by

```math
\exp\left(-\frac{R u^2}{3\mu+u}\right).
```

On the near side, $`u=\theta-\mu\ge3gb/8`$ and $`3\mu+u=2\mu+\theta\le3b`$; the exponent is at least $`R g^2 b/100`$. On the far side $`u=\mu-\theta\ge gb/8`$ and $`(\mu-\theta)^2/(4\mu-\theta)`$ is increasing for $`\mu\ge\theta`$. Its minimum on the far range is attained at $`\mu=(a^2+5g/8)b\le b`$, where the exponent is at least $`R g^2 b/256`$. Therefore take

```math
R=\left\lceil\frac{256}{g^2b}\log\frac2\delta\right\rceil.
```

The error is at most $`\delta`$ with no stopping-time assumption or postselection. All independent randomized schedules may be drawn before using the oracle. The total native duration is deterministically at most $`R\tau`$, giving

```math
O_a\left(\frac{\sqrt M}{\varepsilon}\log\frac1\delta\right)
=O_a\left(\min\left\{\frac{\sqrt K}{\varepsilon},\frac1{\varepsilon^2}\right\}\log\frac1\delta\right).
```

The dependence on $`a`$ is not asserted optimal as $`a`$ tends to one.
