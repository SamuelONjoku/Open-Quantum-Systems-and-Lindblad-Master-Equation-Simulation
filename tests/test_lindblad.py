
"""
Validation tests for the Lindblad master equation simulation.

Tests:
1. Trace preservation
2. Hermiticity
3. Positivity of density matrices
4. Unitary evolution
5. Amplitude damping
6. Pure dephasing
7. Analytical agreement
"""

import runpy
import numpy as np

# Load and execute the simulation script.
simulation = runpy.run_path("src/lindblad_simulation.py")

results = simulation["results"]
times = simulation["times"]
GAMMA = simulation["GAMMA"]
GAMMA_PHI = simulation["GAMMA_PHI"]
T_MAX = simulation["T_MAX"]

tolerance = 1e-9


def validate(condition, message):
    if not condition:
        raise AssertionError(message)

    print(f"PASS: {message}")


# --------------------------------------------------
# 1. Trace preservation
# --------------------------------------------------

for model, states in results.items():

    traces = np.trace(states, axis1=1, axis2=2)

    validate(
        np.max(np.abs(traces - 1.0)) < tolerance,
        f"Trace preservation: {model}"
    )


# --------------------------------------------------
# 2. Hermiticity
# --------------------------------------------------

for model, states in results.items():

    hermitian_errors = np.max(
        np.abs(states - states.conj().transpose(0, 2, 1))
    )

    validate(
        hermitian_errors < tolerance,
        f"Hermiticity: {model}"
    )


# --------------------------------------------------
# 3. Positivity
# --------------------------------------------------

for model, states in results.items():

    eigenvalues = np.linalg.eigvalsh(states)

    validate(
        np.min(eigenvalues) >= -tolerance,
        f"Positive semidefinite density matrices: {model}"
    )


# --------------------------------------------------
# 4. Unitary evolution
# --------------------------------------------------

unitary = results["unitary"]

validate(
    np.allclose(unitary[:, 0, 0], 0.5, atol=tolerance),
    "Unitary ground-state population remains constant"
)

validate(
    np.allclose(unitary[:, 1, 1], 0.5, atol=tolerance),
    "Unitary excited-state population remains constant"
)

validate(
    np.allclose(np.abs(unitary[:, 0, 1]), 0.5, atol=tolerance),
    "Unitary coherence magnitude remains constant"
)


# --------------------------------------------------
# 5. Amplitude damping
# --------------------------------------------------

damping = results["amplitude_damping"]

expected_excited_population = (
    0.5 * np.exp(-GAMMA * times)
)

validate(
    np.allclose(
        damping[:, 1, 1].real,
        expected_excited_population,
        atol=tolerance
    ),
    "Amplitude damping agrees with analytical excited-state decay"
)

validate(
    damping[-1, 0, 0].real > damping[0, 0, 0].real,
    "Amplitude damping increases ground-state population"
)


# --------------------------------------------------
# 6. Pure dephasing
# --------------------------------------------------

dephasing = results["pure_dephasing"]

expected_coherence = (
    0.5 * np.exp(-GAMMA_PHI * times)
)

validate(
    np.allclose(
        np.abs(dephasing[:, 0, 1]),
        expected_coherence,
        atol=tolerance
    ),
    "Pure dephasing agrees with analytical coherence decay"
)

validate(
    np.allclose(
        dephasing[:, 0, 0].real,
        0.5,
        atol=tolerance
    ),
    "Pure dephasing preserves ground-state population"
)

validate(
    np.allclose(
        dephasing[:, 1, 1].real,
        0.5,
        atol=tolerance
    ),
    "Pure dephasing preserves excited-state population"
)


# --------------------------------------------------
# 7. Final validation
# --------------------------------------------------

print("\n" + "=" * 55)
print("ALL LINDBLAD VALIDATION TESTS PASSED!")
print("=" * 55)
