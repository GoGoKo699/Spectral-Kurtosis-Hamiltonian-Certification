# Verification

Reproduce the finite regression checks with Python 3.10 or later:

```sh
python -m pip install -r verification/requirements.txt
python verification/verify.py
```

The script fixes its pseudorandom seed and performs deterministic basis/outcome enumeration in the product-score tests. Its checks cover:

- **Matched product-Pauli readout:** exhaustive three-axis and input/output bit-string averaging for each tested one-, two-, and three-qubit unitary. It compares the mismatch histogram to the Pauli-expansion binomial mixture, the score mean to Bell rejection, and the second moment to its analytic bound. Test cases include Pauli operators, coherent rotations, QR-generated unitaries, weak coherent errors, and a global phase.
- **Moment-controlled rejection:** finite kernel points and centered spectra (balanced, sparse, smooth and weak), both sides of the proposed evolution-time crossover, and tolerance ratios from zero to 0.99. Each rejection probability is evaluated via the exact uniform-time integral, not Monte Carlo time sampling. These checks exercise the stated near/far margins; they do not establish the integral inequalities for all spectra.
- **Centered equal-block lower-bound reduction:** explicit boundary spectra and a reproducible sample of the hard ensemble. The checks confirm the normalized second/fourth moments, the adequate far-norm promise whenever the sufficient event holds, the operator norm and the invariance under block replication. The event's analytic probability bound and the imported lower-bound theorem are **not** verified by simulation.
- **Known-target cancellation:** small noncommuting Hermitian pairs and several Trotter slice counts, compared with exact diagonalization. The checks cover the commutator bound, the induced score perturbation bound, and exact-null cancellation up to floating-point error.

These are numerical sanity checks, not substitutes for the proofs in `science/`. The script uses dense matrices only at small sizes, makes no hardware claims, and does not simulate a large-scale implementation of the certification algorithm.
