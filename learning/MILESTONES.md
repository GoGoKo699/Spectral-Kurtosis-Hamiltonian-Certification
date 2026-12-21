# Project understanding map: 30 milestones

This project-defined map consists of exactly **30 milestones**: 12 background/preliminaries and 18 narrative/innovation. The first phase builds from the quantum register, Hamiltonian and spectral moments to the complete operational promise. The second phase develops the randomized interrogation, exact product-Pauli score, resource analysis, and matching lower bound. Together they explain what the spectral cutoff changes about forward-only certification.

The single educational anchor is John Watrous's *The Theory of Quantum Information* (Cambridge University Press, 2018). The [Watrous bridge](WATROUS_BRIDGE.md) explains its sections and maps them to the project. The scientific pages retain authority over all theorem statements and proofs. Each milestone is defined by a question, a target, its dependencies, connection and source pointers.

## Phase I — Background/preliminaries

### M01 Registers and tensor factors

**Central question.** What physical system is being certified?

**Understanding target.** Identify the n-qubit register, its dimension d = 2^n, and the distinction between a tensor factor of the device and a separate trial.

**Prerequisites.** None.

**Conceptual connection.** A global matrix may act on many physical qubits even when its input preparation and final readout are local.

**Canonical sources.** [Model and theorem](../science/model.md); [Watrous §§1.1.1–1.1.2, 2.1.2](WATROUS_BRIDGE.md#targeted-reading).

### M02 Hermitian generators and unitary evolution

**Central question.** How does a Hamiltonian determine a quantum experiment?

**Understanding target.** Connect a Hermitian matrix to its unitary time evolution; distinguish the unknown generator H from the known target H0 and the residual E = H − H0.

**Prerequisites.** M01.

**Conceptual connection.** The protocol compares the dynamics of two operators without requiring full reconstruction of either.

**Canonical sources.** [Model and theorem](../science/model.md); [Watrous §§1.1.2, 2.2.1](WATROUS_BRIDGE.md#targeted-reading).

### M03 Trace and spectral averaging

**Central question.** What does it mean to average over the full spectrum?

**Understanding target.** Understand normalized trace as the arithmetic mean of eigenvalues, including multiplicity, and the trace of a power as the corresponding average of powered eigenvalues.

**Prerequisites.** M01–M02.

**Conceptual connection.** The error statistics depend on all eigenvalues, not on a single input state or the largest singular value.

**Canonical sources.** [Model and theorem](../science/model.md); [Watrous §§1.1.2–1.1.3](WATROUS_BRIDGE.md#targeted-reading).

### M04 Norms and error magnitude

**Central question.** How large is a Hamiltonian error?

**Understanding target.** Distinguish the largest absolute eigenvalue from the root mean square of the spectrum. Relate the latter to the normalized Hilbert–Schmidt norm.

**Prerequisites.** M02–M03.

**Conceptual connection.** Some large eigenvalue errors have small root-mean-square size when their support is small.

**Canonical sources.** [Model and theorem](../science/model.md); [Watrous §1.1.3](WATROUS_BRIDGE.md#targeted-reading).

### M05 Tracelessness and global phase

**Central question.** Can an undetectable energy shift count as error?

**Understanding target.** Explain how adding a scalar identity changes a unitary by a global phase without changing the channel, and how tracelessness fixes that ambiguity.

**Prerequisites.** M02–M04.

**Conceptual connection.** Observable certification needs a distance between identifiable generators, not an arbitrary energy origin.

**Canonical sources.** [Model and theorem](../science/model.md); [Watrous §§1.1.2, 2.2.1](WATROUS_BRIDGE.md#targeted-reading).

### M06 Second and fourth moments

**Central question.** What distinguishes errors of equal Hilbert–Schmidt magnitude?

**Understanding target.** Define the second moment m2, fourth moment m4, and kurtosis κ = m4/m2² when the error is nonzero; connect κ to spectral concentration.

**Prerequisites.** M03–M05.

**Conceptual connection.** A balanced ± spectrum has κ = 1, whereas a sparse signed spectrum can have large κ.

**Canonical sources.** [Model and theorem](../science/model.md); [Worked examples](../science/worked-examples.md); [Watrous §§1.1.3, 1.2.2](WATROUS_BRIDGE.md#targeted-reading).

### M07 Unitary channels and known controls

**Central question.** What access is actually available to the tester?

**Understanding target.** Separate a forward unknown-evolution call from a known unitary operation. Recognize that a mathematical inverse of the unknown unitary is not supplied by the model.

**Prerequisites.** M02, M05.

**Conceptual connection.** Access restrictions are separate from matrix-norm restrictions and are essential to the converse.

**Canonical sources.** [Model and theorem](../science/model.md); [Resources](../science/resources.md); [Watrous §2.2.1](WATROUS_BRIDGE.md#targeted-reading).

### M08 Pauli operator bases

**Central question.** How can product measurements interrogate a global operator?

**Understanding target.** Expand a unitary in normalized orthogonal tensor-product Pauli operators and interpret its identity coefficient as normalized trace.

**Prerequisites.** M01–M03.

**Conceptual connection.** Local randomized eigenstate choices can reveal the weight of the entire nonidentity component without listing its exponentially many coefficients.

**Canonical sources.** [Upper bound](../science/upper-bound.md); [Watrous §§1.1.2, 4.1.2](WATROUS_BRIDGE.md#targeted-reading).

### M09 Matched preparation and readout

**Central question.** What classical data can a single experiment provide?

**Understanding target.** Describe preparation in independently chosen signed single-qubit Pauli eigenstates, evolution under a unitary, and measurement in the same bases.

**Prerequisites.** M01, M07–M08.

**Conceptual connection.** The full record of mismatches contains more information than a binary whole-register return event.

**Canonical sources.** [Upper bound](../science/upper-bound.md); [Worked examples](../science/worked-examples.md); [Watrous §§2.1.2, 2.3.1–2.3.2](WATROUS_BRIDGE.md#targeted-reading).

### M10 Expectation variance and repeated trials

**Central question.** How does a statistic become a reliable decision?

**Understanding target.** Distinguish a random variable, its mean, second moment and variance. Understand why a bounded score whose variance is proportional to its mean admits efficient repeated-trial estimation.

**Prerequisites.** M03, M09.

**Conceptual connection.** Resolving a small mean difference can cost fewer shots than a generic fixed-variance estimator would need.

**Canonical sources.** [Upper bound](../science/upper-bound.md); [Watrous §1.2.2](WATROUS_BRIDGE.md#targeted-reading).

### M11 Quantum discrimination and query costs

**Central question.** What resource is a lower bound allowed to count?

**Understanding target.** Understand a decision test with known interleaved controls, ancillary registers and ordinary positive-duration unknown evolution. Distinguish total unknown time from shot count, circuit depth and precision.

**Prerequisites.** M07, M09–M10.

**Conceptual connection.** A lower bound robust to such controls constrains the resource even for testers much more general than the explicit product protocol.

**Canonical sources.** [Lower bound](../science/lower-bound.md); [Resources](../science/resources.md); [Watrous §§3.3.1–3.3.3](WATROUS_BRIDGE.md#targeted-reading).

### M12 The complete certification promise

**Central question.** What does the project ask the experiment to decide?

**Understanding target.** State the near promise, normalized Hilbert–Schmidt error at most a ε, and the far promise, error at least ε with κ at most K; fixed a in [0,1). Identify bounded norm, tracelessness and the ordinary forward-access scope.

**Prerequisites.** M01–M11.

**Conceptual connection.** The result is a tolerant binary worst-case test, not Hamiltonian tomography or distance estimation on the unspecified gap.

**Canonical sources.** [Model and theorem](../science/model.md); [Resources](../science/resources.md); [Watrous §§1.1.3, 3.3.1](WATROUS_BRIDGE.md#targeted-reading).

## Phase II — Narrative/innovation

### M13 Residual dynamics without an unknown inverse

**Central question.** How can we make the known model cancel from evolution?

**Understanding target.** Understand the product formula using short forward H pulses and corresponding inverse H0 pulses to approximate ideal evolution generated by E.

**Prerequisites.** M02, M07, M12.

**Conceptual connection.** The ideal residual channel is an analysis tool; the physical protocol must pay for approximating it without calling the unknown inverse.

**Canonical sources.** [Upper bound](../science/upper-bound.md); [Resources](../science/resources.md).

### M14 Normalized trace loss

**Central question.** What global-phase-invariant signal detects residual evolution?

**Understanding target.** Express the target loss as one minus squared normalized trace, and expand the square as a mean over pairs of eigenvalues.

**Prerequisites.** M03–M05, M13.

**Conceptual connection.** Eigenvalue differences, rather than absolute phases, determine the signal.

**Canonical sources.** [Upper bound](../science/upper-bound.md).

### M15 Random interrogation time

**Central question.** Why sample a time instead of using only one duration?

**Understanding target.** Understand that a uniform random time interval turns the phase factors for two eigenvalues into a sinc response.

**Prerequisites.** M10, M14.

**Conceptual connection.** Averaging mitigates blind interrogation durations where a nonzero frequency happens to return to phase unity.

**Canonical sources.** [Upper bound](../science/upper-bound.md).

### M16 Spectral differences and moment bounds

**Central question.** How does the error's kurtosis control the observable pair differences?

**Understanding target.** Relate the second moment of the difference of independent centered eigenvalues to 2m2, and its fourth moment to 2m4 + 6m2².

**Prerequisites.** M05–M06, M14–M15.

**Conceptual connection.** The far-side bound on m4 controls how rarely the pair difference can carry the signal.

**Canonical sources.** [Upper bound](../science/upper-bound.md).

### M17 The concentrated-spectrum regime

**Central question.** How can a fourth-moment promise create a useful signal gap?

**Understanding target.** Explain how the lower bound on the sinc loss and a second/fourth-moment Cauchy argument yield a far-side signal of order 1/K when K is below the inverse-square precision scale.

**Prerequisites.** M15–M16.

**Conceptual connection.** The bound is uniform over spectrally concentrated far errors satisfying the promise, not only a sparse-spectrum example.

**Canonical sources.** [Upper bound](../science/upper-bound.md).

### M18 The bounded-spectrum regime

**Central question.** What stops the reference-time scale shrinking indefinitely?

**Understanding target.** Understand how the fixed operator-norm bound controls large-frequency contributions when K exceeds the inverse-square precision scale.

**Prerequisites.** M04, M15–M17.

**Conceptual connection.** Using M = min(K, ε⁻²) gives a single interrogation scale in both regimes.

**Canonical sources.** [Upper bound](../science/upper-bound.md).

### M19 The fixed relative tolerance

**Central question.** Why is the same protocol valid for any fixed gap ratio a below one?

**Understanding target.** Distinguish the near-side quadratic signal upper bound from the far-side lower bound. Understand why choosing a sufficiently small constant interrogation prefactor depending on a separates them.

**Prerequisites.** M12, M16–M18.

**Conceptual connection.** The near case need not satisfy a kurtosis promise; the tolerated near radius is a fixed fraction of ε rather than shrinking with K.

**Canonical sources.** [Upper bound](../science/upper-bound.md).

### M20 Sign averaging removes cross terms

**Central question.** Why do randomized Pauli eigenstate signs simplify the detector?

**Understanding target.** Explain why averaging the signed input states removes interference between distinct Pauli error components in the measured mismatch statistics.

**Prerequisites.** M08–M09, M14.

**Conceptual connection.** This gives a classical mixture of Pauli mismatch patterns weighted by squared operator coefficients, without implementing a Pauli-basis tomography.

**Canonical sources.** [Upper bound](../science/upper-bound.md).

### M21 An exact nonidentity score

**Central question.** Which function of the mismatch count recovers trace loss?

**Understanding target.** Use S = 1 − (−1/2)^X, where X counts mismatches; recognize that a nonidentity Pauli factor anticommutes with two of the three axes and therefore has average factor zero in the signed transform.

**Prerequisites.** M09, M20.

**Conceptual connection.** Only the identity coefficient survives the average of (−1/2)^X, so the score has mean exactly the normalized-trace loss.

**Canonical sources.** [Upper bound](../science/upper-bound.md); [Worked examples](../science/worked-examples.md).

### M22 Variance matched to the signal

**Central question.** Why do small trace losses not force a quadratic penalty in shot count?

**Understanding target.** Recognize that S lies between 0 and 3/2, so S² is at most (3/2)S. Connect this estimator property to Bernstein concentration at the order-1/M promise gap.

**Prerequisites.** M10, M19–M21.

**Conceptual connection.** The number of shots is order M at constant error, not order M²; the detector's exact moment structure is load-bearing.

**Canonical sources.** [Upper bound](../science/upper-bound.md).

### M23 Digital approximation and resource accounting

**Central question.** How accurately must the physical pulse sequence approximate ideal residual evolution?

**Understanding target.** Relate the approximation error in the measured score to the promise separation. Distinguish unknown evolution time, duration and number of known pulses, shot count, readout and model-synthesis costs.

**Prerequisites.** M13, M19, M21–M22.

**Conceptual connection.** The native-time claim does not imply inexpensive universal compilation of the known target.

**Canonical sources.** [Resources](../science/resources.md); [Upper bound](../science/upper-bound.md).

### M24 From detector to upper time bound

**Central question.** How do interrogation duration and shot complexity combine?

**Understanding target.** Combine M shots at characteristic duration proportional to 1/(ε√M), with constants depending on a, to obtain positive unknown time of order √M/ε at constant error.

**Prerequisites.** M17–M19, M22–M23.

**Conceptual connection.** The sharp two-regime upper law follows from both promise-dependent choice of interrogation scale and a variance-efficient classical score; the schedule itself can be prechosen.

**Canonical sources.** [Model and theorem](../science/model.md); [Upper bound](../science/upper-bound.md); [Resources](../science/resources.md).

### M25 A hard block spectrum

**Central question.** What unknown Hamiltonian family is difficult for any admissible detector?

**Understanding target.** Understand how independently activated random block energies, repeated with equal multiplicity and centered by a scalar, produce an adversarial family of admissible instances for the fixed H0 = 0 case.

**Prerequisites.** M04–M06, M11–M12.

**Conceptual connection.** This reduction borrows the cited forward-time testing theorem rather than assuming product probes are optimal.

**Canonical sources.** [Lower bound](../science/lower-bound.md).

### M26 Verifying the hard promise

**Central question.** Why do the hard Hamiltonians actually satisfy the far promise?

**Understanding target.** Check that the block count is chosen within d, K and the inverse-square cutoff, that centering bounds the norm, that separated block values force the second moment to be at least ε² with high probability, and that kurtosis is bounded by the block count.

**Prerequisites.** M16–M18, M25.

**Conceptual connection.** The random hard distribution must satisfy the promised class with high probability before its testing lower bound can constrain the certification task.

**Canonical sources.** [Lower bound](../science/lower-bound.md).

### M27 From imported lower bound to the crossover

**Central question.** How does the block lower bound match the detector?

**Understanding target.** Explain the scaling reduction to order √K/ε or order ε⁻², with the block-count and precision cutoffs and a separate bounded-block argument.

**Prerequisites.** M11, M24–M26.

**Conceptual connection.** The converse and explicit construction agree for worst-case total ordinary forward-evolution time, without assuming the same architecture or measurement strategy.

**Canonical sources.** [Lower bound](../science/lower-bound.md); [Model and theorem](../science/model.md).

### M28 Read the law through spectra

**Central question.** Which error profiles make the two regimes intuitive?

**Understanding target.** Compare a spectrally balanced error and a concentrated error at matched normalized Hilbert–Schmidt size; calculate the moments and identify the crossover scale.

**Prerequisites.** M06, M17–M18, M24, M27.

**Conceptual connection.** Moment concentration predicts the relevant detection difficulty; the finite examples illustrate the theorem rather than replace its converse.

**Canonical sources.** [Worked examples](../science/worked-examples.md); [Model and theorem](../science/model.md).

### M29 Locality and scientific boundaries

**Central question.** What does the result imply for local Hamiltonian errors, and what does it not establish?

**Understanding target.** Relate the stated hypercontractive kurtosis bound for k-local errors to a sufficient interrogation time. Distinguish the resulting upper bound from the distinct local hard-family lower bound and its open gap in locality dependence.

**Prerequisites.** M06, M23–M24, M27–M28.

**Conceptual connection.** The theorem controls spectral kurtosis; locality is a way to bound it, not a claim that every local error saturates the general law.

**Canonical sources.** [Model and theorem](../science/model.md); [Resources](../science/resources.md); [Lower bound](../science/lower-bound.md).

### M30 The full positive-time certification story

**Central question.** What is established by combining the model, the construction, and the converse?

**Understanding target.** State the matching Θ_a(min(√K/ε, ε⁻²)) worst-case unknown-time resource law for the given promise, fixed relative tolerance and constant error, and distinguish this from gate cost or every-target lower bounds.

**Prerequisites.** M12–M29.

**Conceptual connection.** A spectrally resolved promise plus realizable readout changes the precision cost of Hamiltonian certification while preserving a rigorous operational boundary.

**Canonical sources.** [Model and theorem](../science/model.md); [Upper bound](../science/upper-bound.md); [Lower bound](../science/lower-bound.md); [Resources](../science/resources.md); [Worked examples](../science/worked-examples.md).
