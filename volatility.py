
import math
from scipy.optimize import brentq
from pricing import black_scholes_price


def imp_vol(
    market_price: float,
    S: float,
    K: float,
    T: float,
    r: float,
    option_type: str,
    q: float = 0.0,
    tolerance: float = 1e-8
) -> float:
    """
    Calculate implied volatility by inverting BSM.

    Returns annualised volatility as a decimal.
    Example: 0.20 represents 20% volatility.
    """

    inputs = (market_price, S, K, T, r, q)

    if not all(math.isfinite(x) for x in inputs):
        raise ValueError("All inputs must be finite.")

    if market_price < 0 or S <= 0 or K <= 0:
        raise ValueError("Invalid market price, spot or strike.")

    if T <= 0:
        raise ValueError("Time to expiry must be positive.")

    if tolerance <= 0:
        raise ValueError("Tolerance must be positive.")

    option_type = option_type.lower()

    if option_type not in ("call", "put"):
        raise ValueError("Option type must be call or put.")

    discounted_spot = S * math.exp(-q * T)
    discounted_strike = K * math.exp(-r * T)

    if option_type == "call":
        lower_bound = max(discounted_spot - discounted_strike, 0)
        upper_bound = discounted_spot
    else:
        lower_bound = max(discounted_strike - discounted_spot, 0)
        upper_bound = discounted_strike

    if market_price < lower_bound - tolerance:
        raise ValueError("Market price is below the theoretical lower bound.")

    if market_price >= upper_bound - tolerance:
        raise ValueError(
            "Market price is at or too close to the upper bound; "
            "no reliable finite implied volatility exists."
        )

    if market_price <= lower_bound + tolerance:
        return 0.0

    def objective(sigma):
        theoretical_price = black_scholes_price(
            S=S,
            K=K,
            T=T,
            r=r,
            sigma=sigma,
            option_type=option_type,
            q=q
        )

        return theoretical_price - market_price

    low_vol = 1e-8
    high_vol = 2.0

    # Expand the upper volatility bracket if necessary.
    while objective(high_vol) < 0 and high_vol < 10:
        high_vol *= 2

    if objective(high_vol) < 0:
        raise ValueError(
            "Could not bracket implied volatility. "
            "Check the market premium and model inputs."
        )

    implied_vol = brentq(
        objective,
        low_vol,
        high_vol,
        xtol=1e-12,
        rtol=1e-12
    )

    return float(implied_vol)
