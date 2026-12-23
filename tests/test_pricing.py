
import pytest
from pricing import black_scholes_price


def test_known_call_price():
    price = black_scholes_price(
        S=100,
        K=100,
        T=1,
        r=0.05,
        sigma=0.20,
        option_type="call"
    )

    assert price == pytest.approx(10.4506, abs=0.0001)


def test_known_put_price():
    price = black_scholes_price(
        S=100,
        K=100,
        T=1,
        r=0.05,
        sigma=0.20,
        option_type="put"
    )

    assert price == pytest.approx(5.5735, abs=0.0001)


def test_put_call_parity_with_dividend():
    S, K, T = 100, 100, 1
    r, q, sigma = 0.05, 0.02, 0.20

    call = black_scholes_price(
        S, K, T, r, sigma, "call", q
    )

    put = black_scholes_price(
        S, K, T, r, sigma, "put", q
    )

    expected_difference = (
        S * __import__("math").exp(-q * T)
        - K * __import__("math").exp(-r * T)
    )

    assert call - put == pytest.approx(expected_difference)


def test_option_value_at_expiry():
    assert black_scholes_price(
        110, 100, 0, 0.05, 0.20, "call"
    ) == 10

    assert black_scholes_price(
        90, 100, 0, 0.05, 0.20, "put"
    ) == 10


def test_invalid_option_type():
    with pytest.raises(ValueError):
        black_scholes_price(
            100, 100, 1, 0.05, 0.20, "invalid"
        )



def test_call_price_increases_with_volatility():
    low_vol = black_scholes_price(
        100, 100, 1, 0.05, 0.10, "call"
    )

    high_vol = black_scholes_price(
        100, 100, 1, 0.05, 0.30, "call"
    )

    assert high_vol > low_vol


def test_put_price_increases_with_volatility():
    low_vol = black_scholes_price(
        100, 100, 1, 0.05, 0.10, "put"
    )

    high_vol = black_scholes_price(
        100, 100, 1, 0.05, 0.30, "put"
    )

    assert high_vol > low_vol


def test_call_price_increases_with_spot():
    low_spot = black_scholes_price(
        95, 100, 1, 0.05, 0.20, "call"
    )

    high_spot = black_scholes_price(
        105, 100, 1, 0.05, 0.20, "call"
    )

    assert high_spot > low_spot


def test_put_price_decreases_with_spot():
    low_spot = black_scholes_price(
        95, 100, 1, 0.05, 0.20, "put"
    )

    high_spot = black_scholes_price(
        105, 100, 1, 0.05, 0.20, "put"
    )

    assert low_spot > high_spot


def test_call_price_bounds():
    S, K, T = 100, 100, 1
    r, q, sigma = 0.05, 0.02, 0.20

    call = black_scholes_price(
        S, K, T, r, sigma, "call", q
    )

    lower_bound = max(
        S * __import__("math").exp(-q * T)
        - K * __import__("math").exp(-r * T),
        0
    )

    upper_bound = S * __import__("math").exp(-q * T)

    assert lower_bound <= call <= upper_bound


def test_put_price_bounds():
    S, K, T = 100, 100, 1
    r, q, sigma = 0.05, 0.02, 0.20

    put = black_scholes_price(
        S, K, T, r, sigma, "put", q
    )

    lower_bound = max(
        K * __import__("math").exp(-r * T)
        - S * __import__("math").exp(-q * T),
        0
    )

    upper_bound = K * __import__("math").exp(-r * T)

    assert lower_bound <= put <= upper_bound




from volatility import calculate_implied_volatility


def test_call_implied_volatility_recovery():
    actual_vol = 0.22

    market_price = black_scholes_price(
        100, 100, 0.5, 0.05, actual_vol, "call", 0.02
    )

    calculated_vol = calculate_implied_volatility(
        market_price, 100, 100, 0.5, 0.05, "call", 0.02
    )

    assert calculated_vol == pytest.approx(actual_vol, abs=1e-8)


def test_put_implied_volatility_recovery():
    actual_vol = 0.30

    market_price = black_scholes_price(
        100, 105, 0.5, 0.05, actual_vol, "put", 0.02
    )

    calculated_vol = calculate_implied_volatility(
        market_price, 100, 105, 0.5, 0.05, "put", 0.02
    )

    assert calculated_vol == pytest.approx(actual_vol, abs=1e-8)


def test_invalid_market_price():
    with pytest.raises(ValueError):
        calculate_implied_volatility(
            200, 100, 100, 1, 0.05, "call"
        )


def test_invalid_expiry():
    with pytest.raises(ValueError):
        calculate_implied_volatility(
            10, 100, 100, 0, 0.05, "call"
        )
