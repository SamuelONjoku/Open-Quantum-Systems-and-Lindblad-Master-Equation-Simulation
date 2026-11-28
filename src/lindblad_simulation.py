
"""
Open Quantum Systems and Lindblad Master Equation Simulation

Simulates a two-level quantum system under:
1. Unitary evolution
2. Amplitude damping
3. Pure dephasing
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# --------------------------------------------------
# 1. Physical parameters
# --------------------------------------------------

HBAR = 1.0
OMEGA = 1.0
GAMMA = 0.2
GAMMA_PHI = 0.1

T_MAX = 20.0
N_STEPS = 1001

times = np.linspace(0.0, T_MAX, N_STEPS)

# --------------------------------------------------
# 2. Quantum operators
# --------------------------------------------------

identity = np.eye(2, dtype=complex)

sigma_x = np.array([
    [0, 1],
    [1, 0]
], dtype=complex)

sigma_z = np.array([
    [1, 0],
    [0, -1]
], dtype=complex)

lowering = np.array([
    [0, 1],
    [0, 0]
], dtype=complex)

# Hamiltonian
H = 0.5 * HBAR * OMEGA * sigma_z

# --------------------------------------------------
# 3. Initial quantum state
# --------------------------------------------------

psi_initial = np.array([1, 1], dtype=complex) / np.sqrt(2)

rho_initial = np.outer(
    psi_initial,
    psi_initial.conj()
)

# --------------------------------------------------
# 4. Lindblad dissipator
# --------------------------------------------------

def dissipator(rho, operator):
    """
    Calculate the Lindblad dissipator:

    D[L](rho) = L rho L†
                - 1/2 {L†L, rho}
    """

    operator_dag = operator.conj().T

    first_term = operator @ rho @ operator_dag

    product = operator_dag @ operator

    anticommutator = product @ rho + rho @ product

    return first_term - 0.5 * anticommutator


# --------------------------------------------------
# 5. Master equation
# --------------------------------------------------

def lindblad_rhs(time, rho_flat, model):

    rho = rho_flat.reshape((2, 2))

    # Coherent evolution
    coherent = -1j / HBAR * (H @ rho - rho @ H)

    # Environmental contribution
    if model == "unitary":
        environmental = np.zeros((2, 2), dtype=complex)

    elif model == "amplitude_damping":
        L = np.sqrt(GAMMA) * lowering
        environmental = dissipator(rho, L)

    elif model == "pure_dephasing":
        L = np.sqrt(GAMMA_PHI / 2.0) * sigma_z
        environmental = dissipator(rho, L)

    else:
        raise ValueError("Unknown physical model.")

    return (coherent + environmental).flatten()


# --------------------------------------------------
# 6. Numerical evolution
# --------------------------------------------------

def simulate(model):

    solution = solve_ivp(
        fun=lambda t, y: lindblad_rhs(t, y, model),
        t_span=(0.0, T_MAX),
        y0=rho_initial.flatten(),
        t_eval=times,
        method="DOP853",
        rtol=1e-9,
        atol=1e-11
    )

    if not solution.success:
        raise RuntimeError(solution.message)

    density_matrices = solution.y.T.reshape((-1, 2, 2))

    return density_matrices


# --------------------------------------------------
# 7. Calculate observables
# --------------------------------------------------

def calculate_observables(density_matrices):

    populations_0 = np.real(density_matrices[:, 0, 0])

    populations_1 = np.real(density_matrices[:, 1, 1])

    coherences = np.abs(density_matrices[:, 0, 1])

    traces = np.real(
        np.trace(density_matrices, axis1=1, axis2=2)
    )

    return populations_0, populations_1, coherences, traces


# --------------------------------------------------
# 8. Run all three physical models
# --------------------------------------------------

models = [
    "unitary",
    "amplitude_damping",
    "pure_dephasing"
]

results = {}

for model in models:

    results[model] = simulate(model)


# --------------------------------------------------
# 9. Generate numerical output
# --------------------------------------------------

print("Open Quantum Systems and Lindblad Simulation")
print("-" * 55)

print(f"Qubit frequency: {OMEGA}")
print(f"Relaxation rate: {GAMMA}")
print(f"Dephasing rate: {GAMMA_PHI}")
print(f"Simulation duration: {T_MAX}")
print(f"Number of time points: {N_STEPS}")

print("\nFinal-state observables:")
print("-" * 55)

for model, density_matrices in results.items():

    p0, p1, coherence, traces = calculate_observables(
        density_matrices
    )

    print(f"\nModel: {model}")
    print(f"Population |0>: {p0[-1]:.8f}")
    print(f"Population |1>: {p1[-1]:.8f}")
    print(f"Coherence: {coherence[-1]:.8f}")
    print(f"Final trace: {traces[-1]:.8f}")


# --------------------------------------------------
# 10. Plot populations
# --------------------------------------------------

plt.figure(figsize=(10, 6))

for model, density_matrices in results.items():

    p0, p1, _, _ = calculate_observables(
        density_matrices
    )

    plt.plot(times, p0, label=f"P0 - {model}")
    plt.plot(times, p1, linestyle="--", label=f"P1 - {model}")

plt.xlabel("Time")
plt.ylabel("Population")
plt.title("Qubit Population Dynamics")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "figures/population_dynamics.png",
    dpi=300
)

plt.close()


# --------------------------------------------------
# 11. Plot quantum coherence
# --------------------------------------------------

plt.figure(figsize=(10, 6))

for model, density_matrices in results.items():

    _, _, coherence, _ = calculate_observables(
        density_matrices
    )

    plt.plot(times, coherence, label=model)

plt.xlabel("Time")
plt.ylabel("Magnitude of coherence")
plt.title("Quantum Coherence and Decoherence")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "figures/quantum_coherence.png",
    dpi=300
)

plt.close()

print("\nSimulation figures saved successfully.")
