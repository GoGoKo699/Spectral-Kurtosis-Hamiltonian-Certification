# Spectral-Kurtosis Hamiltonian Certification

**How long must a quantum device run to certify its Hamiltonian when the unknown evolution cannot be reversed?** The concentration of the residual Hamiltonian’s eigenvalues controls the transition between inverse-precision and inverse-square evolution time.

Let known $`H_0`$ and unknown $`H`$ have operator norm at most one and zero traces. Write $`E=H-H_0`$, $`d=2^n`$, and define

```math
\|E\|_{2,\mathrm{norm}}^2=\frac1d\mathrm{Tr}(E^2),\qquad
\kappa(E)=\frac{d\,\mathrm{Tr}(E^4)}{\mathrm{Tr}(E^2)^2}.
```

For fixed relative tolerance $`a\in[0,1)`$, distinguish $`\|E\|_{2,\mathrm{norm}}\le a\varepsilon`$ from $`\|E\|_{2,\mathrm{norm}}\ge\varepsilon`$ with far-side $`\kappa(E)\le K`$. For $`1\le K\le d`$ and sufficiently small positive $`\varepsilon`$, the optimal worst-case **unknown forward evolution time** at constant error is

```math
\boxed{T_{\to}=\Theta_a\!\left(\min\left\{\frac{\sqrt K}{\varepsilon},\frac1{\varepsilon^2}\right\}\right).}
```

| Far-side kurtosis regime | Optimal unknown evolution time |
| --- | --- |
| Bounded $`K`$ | $`\Theta_a(1/\varepsilon)`$ |
| $`1\ll K\ll\varepsilon^{-2}`$ | $`\Theta_a(\sqrt K/\varepsilon)`$ |
| $`K\ge\varepsilon^{-2}`$ (if dimension allows) | $`\Theta_a(\varepsilon^{-2})`$ |

The lower bound covers arbitrary trusted interleaved controls and coherent ancillas with ordinary unconditional forward evolutions at fixed durations or independent randomized schedules. The upper bound uses product preparation and local readout.

## Run the test

1. Set $`M=\min(K,\varepsilon^{-2})`$ and draw a uniform time between zero and $`\tau=\Theta_a(1/(\varepsilon\sqrt M))`$.
2. Prepare independently random signed Pauli eigenstates. Alternate supplied evolution under $`H`$ with known evolution under $`-H_0`$ in fine slices to approximate $`e^{-itE}`$. No unknown inverse or controlled evolution is required.
3. Measure each wire in its preparation basis. With mismatch count $`X`$, record $`1-(-1/2)^X`$. Its mean is the Bell-return rejection probability without a Bell pair.
4. Average $`O_a(M)`$ independent scores and threshold according to the [upper-bound proof](science/upper-bound.md).

The kurtosis is a promise, not something certified by the test. Known model pulses and their synthesis, preparation, readout, and finite-accuracy simulation are additional costs; no universal gate-complexity advantage is asserted.

## Local Hamiltonians

For a $`k`$-local residual, the known quantum hypercontractive inequality gives $`\kappa(E)\le 9^k`$. Thus the time upper bound is $`O_a(\min\{3^k/\varepsilon,\varepsilon^{-2}\})`$. A diagonal hard family on at most $`k`$ sites yields $`\Omega(\min\{2^{k/2}/\varepsilon,\varepsilon^{-2}\})`$. The optimal exponential base in locality remains open. The bounds assume trusted ideal preparation and readout.

## Read and reproduce

| Route | Content |
| --- | --- |
| [Scientific account](science/README.md) | Model, proofs and examples |
| [Model and theorem](science/model.md) | Promises, access and quantifiers |
| [Upper bound](science/upper-bound.md) | Spectral moments and exact local score |
| [Lower bound](science/lower-bound.md) | Centered blocks and imported obstruction |
| [Resources](science/resources.md) | Target controls, shots, precision and time |
| [Worked examples](science/worked-examples.md) | Spectral concentration and locality |
| [Learning route](learning/README.md) | Educational anchor and 30 milestones |
| [Related work](references/RELATED_WORK.md) | Prior results and distinctions |
| [Verification](verification/README.md) | Numerical checks and scope |

```sh
python -m pip install -r verification/requirements.txt
python verification/verify.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
