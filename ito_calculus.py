
import numpy as np


def simulate_gbm(
    S0: float,
    mu: float,
    sigma: float,
    T: float,
    steps: int = 252,
    simulations: int = 1000,
    seed: int = 42
):
    """
    Simulate asset price paths using Geometric Brownian Motion.

    Returns:
        times: Time grid
        paths: Simulated asset price paths
    """

    if S0 <= 0:
        raise ValueError("Initial price must be positive.")

    if sigma < 0 or T <= 0:
        raise ValueError("Volatility must be non-negative and T positive.")

    if steps <= 0 or simulations <= 0:
        raise ValueError("Steps and simulations must be positive.")

    dt = T / steps

    rng = np.random.default_rng(seed)

    random_shocks = rng.standard_normal((steps, simulations))

    increments = (
        (mu - 0.5 * sigma**2) * dt
        + sigma * np.sqrt(dt) * random_shocks
    )

    log_returns = np.vstack([
        np.zeros(simulations),
        increments
    ])

    paths = S0 * np.exp(np.cumsum(log_returns, axis=0))

    times = np.linspace(0, T, steps + 1)

    return times, paths


def verify_ito_lemma(
    S0=100,
    mu=0.08,
    sigma=0.20,
    T=1,
    steps=252,
    seed=42
):
    """
    Numerically verify Ito's lemma for f(S) = S^2.

    Compares:
        Change in S^2
        First-order chain rule contribution
        Quadratic variation contribution
    """

    dt = T / steps
    rng = np.random.default_rng(seed)

    S = S0

    total_change = 0.0
    first_order_change = 0.0
    quadratic_variation = 0.0

    for _ in range(steps):

        dW = np.sqrt(dt) * rng.standard_normal()

        dS = mu * S * dt + sigma * S * dW

        new_S = S + dS

        total_change += new_S**2 - S**2

        first_order_change += 2 * S * dS

        quadratic_variation += dS**2

        S = new_S

    ito_change = first_order_change + quadratic_variation

    print("\n--- Ito's Lemma Verification ---")
    print("Actual change in S^2:", total_change)
    print("First-order contribution:", first_order_change)
    print("Quadratic variation contribution:", quadratic_variation)
    print("Ito approximation:", ito_change)
    print("Verification error:", abs(total_change - ito_change))

  




if __name__ == "__main__":

    times, paths = simulate_gbm(
        S0=26000,
        mu=0.08,
        sigma=0.18,
        T=1,
        steps=252,
        simulations=1000
    )

    print("Number of simulated paths:", paths.shape[1])
    print("Number of time points:", paths.shape[0])
    print("Initial price:", paths[0, 0])
    print("Example terminal price:", paths[-1, 0])
    print("Average terminal price:", np.mean(paths[-1]))
    verify_ito_lemma()
