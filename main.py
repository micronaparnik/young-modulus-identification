import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize


def generate_synthetic_data(E_true: float, noise_std: float = 5e6, n: int = 80):
    rng = np.random.default_rng(42)
    strain = np.linspace(0.0, 0.002, n)
    stress_clean = E_true * strain
    stress_noisy = stress_clean + rng.normal(0.0, noise_std, size=n)
    return strain, stress_noisy, stress_clean


def loss(E: float, strain: np.ndarray, stress_exp: np.ndarray) -> float:
    stress_model = E * strain
    return float(np.mean((stress_exp - stress_model) ** 2))


def fit_E(strain: np.ndarray, stress_exp: np.ndarray, E0: float = 100e9) -> float:
    res = minimize(
        fun=lambda x: loss(x[0], strain, stress_exp),
        x0=np.array([E0], dtype=float),
        bounds=[(1e6, 1e12)],
        method="L-BFGS-B",
    )
    return float(res.x[0])


def main():
    E_true = 210e9
    strain, stress_exp, stress_clean = generate_synthetic_data(E_true)

    E_fit = fit_E(strain, stress_exp)

    print(f"E_true = {E_true/1e9:.2f} GPa")
    print(f"E_fit  = {E_fit/1e9:.2f} GPa")

    plt.figure()
    plt.scatter(strain, stress_exp / 1e6, label="synthetic data")
    plt.plot(strain, stress_clean / 1e6, label="true model")
    plt.plot(strain, (E_fit * strain) / 1e6, label="fitted model")
    plt.xlabel("strain [-]")
    plt.ylabel("stress [MPa]")
    plt.legend()
    plt.tight_layout()
    plt.savefig("results/stress_strain_fit.png")


if __name__ == "__main__":
    main()