#!/usr/bin/env python3
"""Deterministic, finite regression checks for spectral-kurtosis certification.

No optimization over strategies or numerical lower-bound proof is attempted.
All basis/outcome averages in check_product_score are enumerated, not sampled.
"""
from itertools import product
from math import comb, exp, sqrt

import numpy as np

SEED = 1921
ATOL = 3e-12
PAULIS = (
    np.eye(2, dtype=complex),
    np.array([[0, 1], [1, 0]], dtype=complex),
    np.array([[0, -1j], [1j, 0]], dtype=complex),
    np.diag([1, -1]).astype(complex),
)
BASES = tuple(np.linalg.eigh(p)[1] for p in PAULIS[1:])


def require(test, message):
    if not test:
        raise AssertionError(message)


def kron_all(matrices):
    out = np.ones((1, 1), dtype=complex)
    for matrix in matrices:
        out = np.kron(out, matrix)
    return out


def hermitian_evolution(h, t):
    eigenvalues, vectors = np.linalg.eigh(h)
    return (vectors * np.exp(-1j * t * eigenvalues)) @ vectors.conj().T


def random_hermitian(rng, d):
    a = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    a = (a + a.conj().T) / 2
    a -= np.trace(a) * np.eye(d) / d
    return a / np.linalg.norm(a, ord=2)


def random_unitary(rng, d):
    a = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    q, r = np.linalg.qr(a)
    return q * np.exp(-1j * np.angle(np.diag(r)))


def exact_mismatch_histogram(u, n):
    d = 1 << n
    mismatch = np.array([(i ^ j).bit_count() for i in range(d) for j in range(d)])
    hist = np.zeros(n + 1)
    for axes in product(range(3), repeat=n):
        basis = kron_all(BASES[j] for j in axes)
        transitions = abs(basis.conj().T @ u @ basis) ** 2
        hist += np.bincount(mismatch, weights=transitions.ravel(), minlength=n + 1)
    return hist / (d * 3**n)


def pauli_mixture_histogram(u, n):
    d = 1 << n
    hist = np.zeros(n + 1)
    nonid_mass = 0.0
    for labels in product(range(4), repeat=n):
        p = kron_all(PAULIS[j] for j in labels)
        mass = abs(np.trace(p @ u) / d) ** 2
        weight = sum(j != 0 for j in labels)
        if weight:
            nonid_mass += mass
        for mismatch in range(weight + 1):
            hist[mismatch] += mass * comb(weight, mismatch) * (2 / 3) ** mismatch * (1 / 3) ** (weight - mismatch)
    return hist, nonid_mass


def check_product_score(rng):
    count = 0
    worst_hist = 0.0
    worst_mean = 0.0
    worst_second = -np.inf
    for n in (1, 2, 3):
        d = 1 << n
        score = 1 - (-0.5) ** np.arange(n + 1)
        cases = [("identity phase", np.exp(0.37j) * np.eye(d))]
        # Every nonidentity Pauli weight, with coherent and deterministic cases.
        for weight in range(1, n + 1):
            labels = [1 + j % 3 for j in range(weight)] + [0] * (n - weight)
            p = kron_all(PAULIS[j] for j in labels)
            cases.append(("Pauli weight " + str(weight), p))
            cases.append(("coherent rotation weight " + str(weight), hermitian_evolution(p, 0.31)))
        for j in range(6):
            cases.append(("Haar-QR " + str(j), random_unitary(rng, d)))
            h = random_hermitian(rng, d)
            cases.append(("small coherent error " + str(j), hermitian_evolution(h, 10.0 ** (-1 - j % 4))))
        for name, u in cases:
            hist = exact_mismatch_histogram(u, n)
            expected_hist, nonid_mass = pauli_mixture_histogram(u, n)
            q_bell = 1 - abs(np.trace(u) / d) ** 2
            mean = float(hist @ score)
            second = float(hist @ (score**2))
            err_hist = float(np.max(np.abs(hist - expected_hist)))
            err_mean = max(abs(mean - q_bell), abs(mean - nonid_mass))
            require(abs(hist.sum() - 1) <= ATOL, f"normalization n={n}, {name}")
            require(err_hist <= ATOL, f"histogram n={n}, {name}")
            require(err_mean <= ATOL, f"score mean n={n}, {name}")
            require(second <= 1.5 * mean + ATOL, f"score second moment n={n}, {name}")
            worst_hist = max(worst_hist, err_hist)
            worst_mean = max(worst_mean, err_mean)
            worst_second = max(worst_second, second - 1.5 * mean)
            count += 1
    print(f"product score: {count} finite unitary cases, n=1..3; max histogram error={worst_hist:.3e}, max mean error={worst_mean:.3e}, max second-moment excess={max(0, worst_second):.3e}")


def one_minus_sinc(x):
    """sinc(x)=sin(x)/x; use series near zero to avoid cancellation."""
    x = np.asarray(x, dtype=float)
    with np.errstate(invalid="ignore", divide="ignore"):
        direct = 1 - np.sinc(x / np.pi)
    x2 = x * x
    return np.where(abs(x) < 1e-3, x2 / 6 - x2**2 / 120 + x2**3 / 5040, direct)


def average_rejection(spectrum, tau):
    delta = spectrum[:, None] - spectrum[None, :]
    return float(np.mean(one_minus_sinc(tau * delta)))


def moments(x):
    return float(np.mean(x**2)), float(np.mean(x**4))


def centered(x, norm=2.0):
    x = np.asarray(x, dtype=float)
    x = x - x.mean()
    return x * (norm / max(abs(x)))


def check_moment_gap(rng):
    # One-variable kernel regression: no claim to prove the inequality numerically.
    grid = np.unique(np.concatenate(([0.0, 2.0], np.linspace(0, 40, 10001), np.geomspace(1e-8, 1e5, 4000))))
    kernel = one_minus_sinc(grid)
    lower_kernel = grid**2 / (6 * (1 + grid**2))
    require(np.all(kernel + ATOL >= lower_kernel), "sinc kernel lower bound")

    cases = []
    for d in (2, 4, 8, 16, 32, 64, 128, 256):
        # Balanced spectrum, centered one-level spike, sparse opposite-sign spikes,
        # independent smooth spectra, and weak nonzero energies.
        cases.append(centered(np.repeat([-1, 1], d // 2)))
        for occupied in sorted({1, max(1, d // 8), d // 2}):
            v = np.zeros(d)
            v[:occupied] = 1
            cases.append(centered(v))
        for occupied in sorted({1, max(1, d // 8), d // 2}):
            v = np.zeros(d)
            v[:occupied] = 1
            v[-occupied:] = -1
            cases.append(centered(v))
        for _ in range(3):
            cases.append(centered(rng.normal(size=d), norm=rng.uniform(0.1, 2)))
        cases.append(centered(rng.normal(size=d), norm=1e-3))

    count_by_regime = {"moment": 0, "norm": 0}
    smallest_far_ratio = np.inf
    largest_near_ratio = 0.0
    smallest_gap_in_units_b = np.inf
    worst_moment_relation = 0.0
    for spectrum in cases:
        d = spectrum.size
        m2, m4 = moments(spectrum)
        kappa = max(1.0, m4 / m2**2)
        require(kappa <= d + ATOL, "spectral kurtosis range")
        delta = spectrum[:, None] - spectrum[None, :]
        require(abs(float(np.mean(delta**2)) - 2 * m2) <= ATOL * max(1, m2), "second-difference moment")
        moment_err = abs(float(np.mean(delta**4)) - (2 * m4 + 6 * m2**2))
        worst_moment_relation = max(worst_moment_relation, moment_err)
        require(moment_err <= ATOL * max(1, m4), "fourth-difference moment")
        epsilons = sorted({min(1 / 8, sqrt(m2) * factor) for factor in (0.3, 0.95, 1.0)})
        for epsilon in epsilons:
            possible_k = {min(d, kappa), min(d, 1.5 * kappa), float(d)}
            if kappa <= epsilon**-2 <= d:
                possible_k.add(epsilon**-2)
            for K in sorted(possible_k):
                M = min(K, epsilon**-2)
                require(K + ATOL >= kappa, "far class promise")
                for a in (0.0, 0.5, 0.9, 0.99):
                    g = 1 - a*a
                    tau = sqrt(g) / (8 * epsilon * sqrt(M))
                    b = g / (192 * M)
                    # Independent exact integral of the ideal rejection probability.
                    q_far = float(np.mean(one_minus_sinc(tau * delta)))
                    if K <= epsilon**-2:
                        regime = "moment"
                        lower = b / (1 + 4 * tau*tau * epsilon*epsilon * K)
                    else:
                        regime = "norm"
                        lower = b / (1 + 16 * tau*tau)
                    q_near = average_rejection(spectrum * (a * epsilon / sqrt(m2)), tau)
                    upper_near = a*a*b
                    tolerance = ATOL * max(b, q_far, 1e-15)
                    require(q_far + tolerance >= lower, "far rejection bound")
                    require(q_near <= upper_near + ATOL * max(b, 1e-15), "near rejection bound")
                    require(lower >= (a*a + 0.75*g)*b - ATOL*b, "uniform lower margin")
                    require(q_far > (a*a + 0.5*g)*b > q_near, "strict threshold")
                    smallest_far_ratio = min(smallest_far_ratio, q_far / lower)
                    if upper_near > 0:
                        largest_near_ratio = max(largest_near_ratio, q_near / upper_near)
                    smallest_gap_in_units_b = min(smallest_gap_in_units_b, (q_far - q_near) / b)
                    count_by_regime[regime] += 1
    require(all(v > 0 for v in count_by_regime.values()), "both crossover branches exercised")
    print(f"moment gap: {grid.size} sinc points; {count_by_regime['moment']} moment-limited + {count_by_regime['norm']} norm-limited far/near pairs; max difference-moment identity error={worst_moment_relation:.3e}")
    print(f"  min observed far / lower bound={smallest_far_ratio:.9f}; max observed near / upper bound={largest_near_ratio:.9f}; min separation / b={smallest_gap_in_units_b:.9f}")


def check_lower_reduction(rng):
    n_good = 0
    n_total = 0
    n_sampled = 0
    n_sampled_good = 0
    smallest_variance_ratio = np.inf
    largest_kappa_ratio = 0.0
    all_event_bounds = []
    for m in (128, 256, 512, 1024):
        epsilon = 1 / sqrt(64 * m)
        sigma = sqrt(8) * epsilon * sqrt(m)
        p = 50 / m
        require(sigma <= 0.5 and p <= 0.5, "hard-instance parameters")
        # Explicit boundary of the two-distinct-block argument, including all
        # other blocks at the midpoint (variance achieves epsilon^2).
        boundary = np.full(m, sigma / 4)
        boundary[:2] = (0, sigma / 2)
        spike = np.zeros(m)
        spike[0] = sigma
        weak_spike = spike / 4
        # A zero Hamiltonian, a weak spike and a constant nonzero value
        # are explicit outside-event controls.
        deterministic = [boundary, spike, np.zeros(m), weak_spike, np.full(m, sigma)]
        samples = list(deterministic)
        for _ in range(200):
            samples.append((rng.random(m) < p) * rng.uniform(-sigma, sigma, size=m))
        all_event_bounds.append(exp(-25) + p**m)
        for i, h in enumerate(samples):
            good = bool(np.any(abs(h) >= sigma / 2) and np.any(h == 0))
            if i >= len(deterministic):
                n_sampled += 1
                n_sampled_good += good
            spectrum = h - h.mean()
            m2, m4 = moments(spectrum)
            require(max(abs(spectrum)) <= 1 + ATOL, "centered norm")
            require(abs(spectrum.mean()) <= ATOL, "centering")
            if m2 > 0:
                kappa = m4 / m2**2
                require(kappa <= m + ATOL*m, "equal-block kurtosis")
                largest_kappa_ratio = max(largest_kappa_ratio, kappa / m)
                # Replicating all eigenvalues onto equal-dimensional blocks
                # leaves both normalized moments unchanged.
                replicated = np.repeat(spectrum, 2)
                m2r, m4r = moments(replicated)
                require(abs(m2r - m2) <= ATOL and abs(m4r - m4) <= ATOL, "equal-block replication")
            if good:
                require(m2 + ATOL*epsilon**2 >= epsilon**2, "good event implies the far norm")
                smallest_variance_ratio = min(smallest_variance_ratio, m2 / epsilon**2)
                n_good += 1
            n_total += 1
    print(f"lower reduction: {n_total} finite spectra ({n_good} satisfy sufficient event); minimum good m2 / epsilon^2={smallest_variance_ratio:.12f}; maximum observed kappa / m={largest_kappa_ratio:.9f}")
    require(n_good < n_total, "outside-event controls exercised")
    print(f"  sampled {n_sampled_good}/{n_sampled} sufficient events; analytic union-bound failure estimate <= {max(all_event_bounds):.3e}; counts are not a probability proof or lower-bound proof")


def check_trotter(rng):
    max_error_fraction = 0.0
    max_score_fraction = 0.0
    count = 0
    for d in (2, 4, 8):
        for _ in range(4):
            h = random_hermitian(rng, d)
            h0 = random_hermitian(rng, d)
            comm = np.linalg.norm(h @ h0 - h0 @ h, ord=2)
            for t in (0.1, 0.5, 2.0):
                ideal = hermitian_evolution(h - h0, t)
                q_ideal = 1 - abs(np.trace(ideal) / d)**2
                for r in (1, 4, 16, 64):
                    step = hermitian_evolution(h0, -t / r) @ hermitian_evolution(h, t / r)
                    approximate = np.linalg.matrix_power(step, r)
                    err = np.linalg.norm(approximate - ideal, ord=2)
                    allowed = t*t*comm/(2*r)
                    require(err <= allowed + ATOL, "Trotter commutator bound")
                    require(allowed <= t*t/r + ATOL, "unit-norm simplification")
                    q_approx = 1 - abs(np.trace(approximate) / d)**2
                    # Score expectation via Bell rejection. For one bounded score
                    # in [0,1.5], a general readout perturbation is at most 1.5*err.
                    require(abs(q_approx-q_ideal) <= 1.5*err + ATOL, "score error bound")
                    same = hermitian_evolution(h0, -t / r) @ hermitian_evolution(h0, t / r)
                    null_error = np.linalg.norm(np.linalg.matrix_power(same,r)-np.eye(d),ord=2)
                    require(null_error <= ATOL, "exact-null cancellation")
                    max_error_fraction = max(max_error_fraction, err / allowed)
                    if err > ATOL:
                        max_score_fraction = max(max_score_fraction, abs(q_approx-q_ideal)/(1.5*err))
                    count += 1
    print(f"Trotter bound: {count} noncommuting finite cases; max actual / commutator bound={max_error_fraction:.9f}; max score change / generic bound={max_score_fraction:.9f}")


def main():
    rng = np.random.default_rng(SEED)
    print(f"Finite regression checks (NumPy {np.__version__}; fixed RNG seed {SEED})")
    check_product_score(rng)
    check_moment_gap(rng)
    check_lower_reduction(rng)
    check_trotter(rng)
    print("PASS: all finite regression checks. Analytic theorems are established in science/, not by this script.")


if __name__ == "__main__":
    main()
