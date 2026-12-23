
import math
from scipy.special import ndtr


def black_scholes_price(
    S: float,
    K: float,
    T: float,
    r: float,
    sigma: float,
    option_type: str = "call",
    q: float = 0.0
) -> float:
    """
    Calculate European option price using the
    Black-Scholes-Merton model with continuous dividend yield.

    Parameters:
        S: Current underlying spot price
        K: Strike price
        T: Time to expiry in years
        r: Continuously compounded annual risk-free rate
        sigma: Annualised volatility
        option_type: "call" or "put"
        q: Continuously compounded annual dividend yield

    Returns:
        Theoretical option price
    """

    if S <= 0 or K <= 0:
        raise ValueError("Spot price and strike must be positive.")

    if T < 0 or sigma < 0:
        raise ValueError("Time and volatility cannot be negative.")

    if not all(math.isfinite(x) for x in (S, K, T, r, sigma, q)):
        raise ValueError("All inputs must be finite numbers.")

    option_type = option_type.lower()

    if option_type not in ("call", "put"):
        raise ValueError("option_type must be 'call' or 'put'.")

    # At expiry, option value equals intrinsic value
    if T == 0:
        if option_type == "call":
            return max(S - K, 0.0)
        return max(K - S, 0.0)

    # Handle zero volatility separately
    if sigma == 0:
        forward_spot = S * math.exp(-q * T)
        discounted_strike = K * math.exp(-r * T)

        if option_type == "call":
            return max(forward_spot - discounted_strike, 0.0)

        return max(discounted_strike - forward_spot, 0.0)

    sqrt_T = math.sqrt(T)

    d1 = (
        math.log(S / K)
        + (r - q + 0.5 * sigma**2) * T
    ) / (sigma * sqrt_T)

    d2 = d1 - sigma * sqrt_T

    if option_type == "call":
        price = (
            S * math.exp(-q * T) * ndtr(d1)
            - K * math.exp(-r * T) * ndtr(d2)
        )
    else:
        price = (
            K * math.exp(-r * T) * ndtr(-d2)
            - S * math.exp(-q * T) * ndtr(-d1)
        )

    return float(price)


from datetime import datetime
from zoneinfo import ZoneInfo

def calculate_time_to_expiry(expiry_date):
    now = datetime.now(ZoneInfo("Asia/Kolkata"))

    expiry = datetime.strptime(
        expiry_date, "%Y-%m-%d"
    ).replace(
        hour=15, minute=30,
        tzinfo=ZoneInfo("Asia/Kolkata")
    )

    return max(
        (expiry - now).total_seconds() / (365 * 24 * 60 * 60),
        0.0
    )