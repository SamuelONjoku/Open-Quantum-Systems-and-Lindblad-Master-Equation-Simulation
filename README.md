# Open Quantum Systems and Lindblad Master Equation Simulation

**Numerical investigation of quantum dissipation, decoherence, and density-matrix evolution using the Lindblad master equation.**

## Overview

This project investigates the dynamics of an open quantum system using a two-level quantum system (qubit) coupled to an environment.

The Lindblad master equation is implemented numerically to investigate three physical regimes:

1. Unitary evolution of an isolated quantum system.
2. Amplitude damping and energy relaxation.
3. Pure dephasing and quantum decoherence.

The objective is to understand how environmental interactions affect quantum populations and coherences.

## Theoretical Framework

The system evolves according to the Lindblad master equation:

\[
\frac{d\rho}{dt}
=-\frac{i}{\hbar}[H,\rho]
+\sum_k\left(
L_k\rho L_k^\dagger
-\frac{1}{2}\{L_k^\dagger L_k,\rho\}
\right).
\]

Here:

- \(\rho\) is the density matrix.
- \(H\) is the system Hamiltonian.
- \(L_k\) are Lindblad jump operators.
- The commutator describes coherent quantum evolution.
- The dissipative terms describe environmental interactions.

The qubit Hamiltonian is

\[
H=\frac{\hbar\omega}{2}\sigma_z.
\]

The initial state is an equal superposition:

\[
|\psi(0)\rangle
=\frac{|0\rangle+|1\rangle}{\sqrt{2}}.
\]

## Physical Models

### 1. Unitary Evolution

An isolated qubit evolves without environmental dissipation.

### 2. Amplitude Damping

The jump operator is

\[
L_{\mathrm{AD}}=\sqrt{\gamma}\,\sigma_-.
\]

This model describes energy relaxation and spontaneous emission.

### 3. Pure Dephasing

The jump operator is

\[
L_{\phi}=\sqrt{\frac{\gamma_\phi}{2}}\,\sigma_z.
\]

This model describes loss of quantum coherence without energy relaxation.

## Simulation Parameters

| Parameter | Value |
|---|---:|
| Reduced Planck constant | 1.0 |
| Qubit frequency | 1.0 |
| Relaxation rate | 0.2 |
| Dephasing rate | 0.1 |
| Simulation duration | 20.0 |
| Time points | 1001 |
| Integration method | DOP853 |

All quantities are expressed in dimensionless natural units.

## Numerical Results

Final-state observables:

| Model | Population \(|0\rangle\) | Population \(|1\rangle\) | Coherence |
|---|---:|---:|---:|
| Unitary | 0.50000000 | 0.50000000 | 0.50000000 |
| Amplitude damping | 0.99084218 | 0.00915782 | 0.06766764 |
| Pure dephasing | 0.50000000 | 0.50000000 | 0.06766764 |

The density-matrix trace remains equal to 1.00000000 for all three models.

## Simulation Visualizations

### Population Dynamics

![Population Dynamics](figures/population_dynamics.png)

### Quantum Coherence

![Quantum Coherence](figures/quantum_coherence.png)

## Numerical Methods

The project uses:

- Density-matrix representation of quantum states.
- Matrix commutators and Lindblad dissipators.
- Numerical integration using SciPy's `solve_ivp`.
- The high-order DOP853 integration method.
- NumPy for complex matrix operations.
- Matplotlib for scientific visualization.

## Validation

The simulation was tested for:

- Trace preservation.
- Density-matrix Hermiticity.
- Positive semidefiniteness.
- Unitary evolution.
- Analytical amplitude-damping agreement.
- Analytical pure-dephasing agreement.
- Population conservation under pure dephasing.

**All 17 validation checks passed.**

See [VALIDATION.md](VALIDATION.md) for the complete validation report and analytical benchmarks.

## Project Structure

```text
Open-Quantum-Systems-and-Lindblad-Master-Equation-Simulation/
│
├── figures/
│   ├── population_dynamics.png
│   └── quantum_coherence.png
│
├── src/
│   └── lindblad_simulation.py
│
├── tests/
│   └── test_lindblad.py
│
├── README.md
├── VALIDATION.md
├── requirements.txt
└── .gitignore
```

## Installation and Execution

Clone the repository:

```bash
git clone https://github.com/SamuelONjoku/Open-Quantum-Systems-and-Lindblad-Master-Equation-Simulation.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the simulation:

```bash
python src/lindblad_simulation.py
```

Run validation tests:

```bash
python -m tests.test_lindblad
```

## Scientific Significance and Future Work

Understanding open quantum systems is essential for investigating quantum dissipation, decoherence, and the stability of quantum states.

This project provides a computational foundation for future investigations involving:

- Interacting open quantum systems.
- Time-dependent Lindblad dynamics.
- Quantum thermal environments.
- Quantum entropy and purity.
- Floquet-driven open quantum systems.
- Dissipative stabilization of nonequilibrium quantum phases.
- Open-system time-crystalline behavior.

## Author

**Samuel O. Njoku**

Independent Researcher in Theoretical Chemistry

Research Interests: Theoretical Chemistry, Quantum Dynamics, Open Quantum Systems, Time Crystals, and Quantum Computing.

ORCID: [0000-0002-0149-6269](https://orcid.org/0000-0002-0149-6269)

---

*This repository is an independent computational research project.*