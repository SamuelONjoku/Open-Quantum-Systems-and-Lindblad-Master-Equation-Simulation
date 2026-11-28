# Validation Report: Open Quantum Systems and Lindblad Master Equation Simulation

## 1. Project Overview

This project implements numerical simulations of a two-level quantum system (qubit) interacting with its environment.

The system is modeled using the Lindblad master equation to investigate:

- Unitary quantum evolution.
- Amplitude damping and energy relaxation.
- Pure dephasing and quantum decoherence.

The simulation uses Python, NumPy, SciPy, and Matplotlib.

## 2. Mathematical Model

The Lindblad master equation is

\[
\frac{d\rho}{dt}
=-\frac{i}{\hbar}[H,\rho]
+\sum_k\left(
L_k\rho L_k^\dagger
-\frac{1}{2}\{L_k^\dagger L_k,\rho\}
\right).
\]

Here, \(\rho\) is the density matrix, \(H\) is the system Hamiltonian, and \(L_k\) are Lindblad jump operators.

The qubit Hamiltonian is

\[
H=\frac{\hbar\omega}{2}\sigma_z.
\]

The initial quantum state is

\[
|\psi(0)\rangle=\frac{|0\rangle+|1\rangle}{\sqrt{2}},
\]

with density matrix

\[
\rho(0)=\frac{1}{2}
\begin{pmatrix}
1&1\\
1&1
\end{pmatrix}.
\]

### Environmental models

**Amplitude damping**

\[
L_{\mathrm{AD}}=\sqrt{\gamma}\,\sigma_-.
\]

**Pure dephasing**

\[
L_{\phi}=\sqrt{\frac{\gamma_\phi}{2}}\,\sigma_z.
\]

The pure-dephasing convention gives coherence decay proportional to \(e^{-\gamma_\phi t}\).

## 3. Simulation Parameters

| Parameter | Value |
|---|---:|
| Reduced Planck constant, \(\hbar\) | 1.0 |
| Qubit frequency, \(\omega\) | 1.0 |
| Relaxation rate, \(\gamma\) | 0.2 |
| Dephasing rate, \(\gamma_\phi\) | 0.1 |
| Simulation duration | 20.0 |
| Number of time points | 1001 |
| Numerical integration method | DOP853 |
| Relative tolerance | \(10^{-9}\) |
| Absolute tolerance | \(10^{-11}\) |

All quantities are expressed in dimensionless natural units.

## 4. Numerical Results

The final-state observables are:

| Model | Population \(|0\rangle\) | Population \(|1\rangle\) | Coherence magnitude |
|---|---:|---:|---:|
| Unitary | 0.50000000 | 0.50000000 | 0.50000000 |
| Amplitude damping | 0.99084218 | 0.00915782 | 0.06766764 |
| Pure dephasing | 0.50000000 | 0.50000000 | 0.06766764 |

The final density-matrix trace is 1.00000000 for all three models.

## 5. Analytical Benchmarks

For the initial equal superposition, the excited-state population under amplitude damping is

\[
\rho_{11}(t)=\frac{1}{2}e^{-\gamma t}.
\]

The coherence magnitude is

\[
|\rho_{01}(t)|=\frac{1}{2}e^{-\gamma t/2}.
\]

Under pure dephasing, the populations remain constant and the coherence magnitude follows

\[
|\rho_{01}(t)|=\frac{1}{2}e^{-\gamma_\phi t}.
\]

The numerical simulations agree with these analytical expressions to the specified numerical tolerance.

## 6. Validation Tests

All 17 validation checks passed.

| Validation category | Result |
|---|---|
| Trace preservation | PASS |
| Hermiticity | PASS |
| Positive semidefinite density matrices | PASS |
| Unitary ground-state population | PASS |
| Unitary excited-state population | PASS |
| Unitary coherence magnitude | PASS |
| Analytical amplitude-damping decay | PASS |
| Ground-state population increase under damping | PASS |
| Analytical pure-dephasing coherence decay | PASS |
| Ground-state population conservation under dephasing | PASS |
| Excited-state population conservation under dephasing | PASS |

The checks are applied across all three physical models where relevant.

## 7. Generated Figures

### Population Dynamics

![Population dynamics](figures/population_dynamics.png)

### Quantum Coherence

![Quantum coherence](figures/quantum_coherence.png)

## 8. Scientific Interpretation

The simulations demonstrate three distinct dynamical regimes.

1. Unitary evolution preserves the populations and coherence magnitude of the isolated qubit.
2. Amplitude damping transfers population from the excited state to the ground state and reduces quantum coherence.
3. Pure dephasing reduces quantum coherence without changing the populations.

The results illustrate the distinction between energy relaxation and decoherence in open quantum systems.

## 9. Limitations and Future Work

The present implementation considers a single two-level system with constant environmental rates and Markovian Lindblad dynamics.

Future extensions will include:

- Multiple interacting quantum systems.
- Time-dependent Hamiltonians and dissipators.
- Thermal excitation and finite-temperature environments.
- Bloch-vector visualization.
- Quantum entropy and purity calculations.
- Floquet-driven open quantum systems.
- Dissipative stabilization and time-crystalline dynamics.

## 10. Reproducibility

Activate the project environment and run:

```bash
python src/lindblad_simulation.py
```

Run the validation suite using:

```bash
python -m tests.test_lindblad
```

## 11. Software Dependencies

- Python 3.12
- NumPy
- SciPy
- Matplotlib

## 12. Author

Samuel O. Njoku

Independent Researcher in Theoretical Chemistry

ORCID: https://orcid.org/0000-0002-0149-6269