
import requests
import pandas as pd

from config import (
    UPSTOX_ACCESS_TOKEN,
    OPTION_CHAIN_URL,
    INSTRUMENT_KEY
)


def fetch_option_chain(expiry_date):

    headers = {
        "Accept": "application/json",
        "Authorization": f"Bearer {UPSTOX_ACCESS_TOKEN}"
    }

    params = {
        "instrument_key": INSTRUMENT_KEY,
        "expiry_date": expiry_date
    }

    response = requests.get(
        OPTION_CHAIN_URL,
        headers=headers,
        params=params,
        timeout=15
    )

    response.raise_for_status()

    result = response.json()

    if "data" not in result:
        raise ValueError("Option-chain data missing from API response.")

    records = result["data"]

    if not records:
        raise ValueError("No option-chain records returned.")

    spot_price = next(
        (
            item.get("underlying_spot_price")
            for item in records
            if item.get("underlying_spot_price") is not None
        ),
        None
    )

    if spot_price is None:
        raise ValueError("Underlying spot price unavailable.")

    rows = []

    for item in records:

        call = item.get("call_options") or {}
        put = item.get("put_options") or {}

        call_market = call.get("market_data") or {}
        put_market = put.get("market_data") or {}

        call_greeks = call.get("option_greeks") or {}
        put_greeks = put.get("option_greeks") or {}

        row = {
            "expiry": item.get("expiry"),
            "strike": item.get("strike_price"),
            "spot": item.get("underlying_spot_price"),

            # Call market data
            "call_ltp": call_market.get("ltp"),
            "call_bid": call_market.get("bid_price"),
            "call_ask": call_market.get("ask_price"),
            "call_volume": call_market.get("volume"),
            "call_oi": call_market.get("oi"),

            # Put market data
            "put_ltp": put_market.get("ltp"),
            "put_bid": put_market.get("bid_price"),
            "put_ask": put_market.get("ask_price"),
            "put_volume": put_market.get("volume"),
            "put_oi": put_market.get("oi"),

            # API-provided implied volatility for comparison
            "call_api_iv": call_greeks.get("iv"),
            "put_api_iv": put_greeks.get("iv")
        }

        rows.append(row)

    df = pd.DataFrame(rows)

    numeric_columns = [
        "strike", "spot",
        "call_ltp", "call_bid", "call_ask",
        "call_volume", "call_oi",
        "put_ltp", "put_bid", "put_ask",
        "put_volume", "put_oi",
        "call_api_iv", "put_api_iv"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column], errors="coerce"
        )

    df = df.sort_values("strike").reset_index(drop=True)

    return df, float(spot_price)

from config import (
    UPSTOX_ACCESS_TOKEN,
    OPTION_CHAIN_URL,
    OPTION_CONTRACT_URL,
    INSTRUMENT_KEY
)


def fetch_available_expiries():

    headers = {
        "Accept": "application/json",
        "Authorization": f"Bearer {UPSTOX_ACCESS_TOKEN}"
    }

    params = {
        "instrument_key": INSTRUMENT_KEY
    }

    response = requests.get(
        OPTION_CONTRACT_URL,
        headers=headers,
        params=params,
        timeout=15
    )

    response.raise_for_status()

    result = response.json()

    if "data" not in result:
        raise ValueError("Option-contract data missing from API response.")

    contracts = result["data"]

    if not contracts:
        raise ValueError("No option contracts returned.")

    expiry_dates = sorted(
        {
            contract["expiry"]
            for contract in contracts
            if contract.get("expiry")
        },
        key=pd.to_datetime
    )

    if not expiry_dates:
        raise ValueError("No expiry dates found.")

    return expiry_dates
