
from data_fetcher import fetch_option_chain
df, spot = fetch_option_chain("2027-01-05")

print("NIFTY SPOT:", spot)
print("Total strikes:", len(df))

print("\nOPTION CHAIN:")
print(df.head(10).to_string(index=False))


print("\nATM STRIKES:")
atm_index = (df["strike"] - spot).abs().idxmin()

print(
    df.iloc[max(0, atm_index-5):atm_index+6]
    .to_string(index=False)
)

df["call_mid"] = (df["call_bid"] + df["call_ask"]) / 2
df["put_mid"] = (df["put_bid"] + df["put_ask"]) / 2

print("\nATM MARKET PRICES:")
print(
    df.loc[
        (df["strike"] - spot).abs().idxmin(),
        ["strike", "call_mid", "put_mid",
         "call_api_iv", "put_api_iv"]
    ]
)

from pricing import calculate_time_to_expiry

T = calculate_time_to_expiry("2027-01-05")

print("TIME TO EXPIRY (YEARS):", T)


from volatility import imp_vol
from config import RISK_FREE_RATE, DIVIDEND_YIELD

atm = df.loc[(df["strike"] - spot).abs().idxmin()]

call_iv = imp_vol(
    market_price=atm["call_mid"],
    S=spot,
    K=atm["strike"],
    T=T,
    r=RISK_FREE_RATE,
    option_type="call",
    q=DIVIDEND_YIELD
)

put_iv = imp_vol(
    market_price=atm["put_mid"],
    S=spot,
    K=atm["strike"],
    T=T,
    r=RISK_FREE_RATE,
    option_type="put",
    q=DIVIDEND_YIELD
)

print("\nOUR IMPLIED VOLATILITY:")
print(f"Call IV: {call_iv * 100:.2f}%")
print(f"Put IV:  {put_iv * 100:.2f}%")

df["call_mid"] = (df["call_bid"] + df["call_ask"]) / 2
df["put_mid"] = (df["put_bid"] + df["put_ask"]) / 2

def safe_imp_vol(row, option_type):
    market_price = row[f"{option_type}_mid"]

    try:
        return imp_vol(
            market_price=market_price,
            S=spot,
            K=row["strike"],
            T=T,
            r=RISK_FREE_RATE,
            option_type=option_type,
            q=DIVIDEND_YIELD
        )
    except ValueError:
        return float("nan")

df["call_our_iv"] = df.apply(
    lambda row: safe_imp_vol(row, "call"), axis=1
)

df["put_our_iv"] = df.apply(
    lambda row: safe_imp_vol(row, "put"), axis=1
)

print("\nIV ACROSS ALL STRIKES:")
print(
    df[[
        "strike", "call_our_iv", "put_our_iv"
    ]].to_string(index=False)
)

import matplotlib.pyplot as plt

plt.figure(figsize=(12, 6))

plt.plot(
    df["strike"],
    df["call_our_iv"] * 100,
    label="Call IV"
)

plt.plot(
    df["strike"],
    df["put_our_iv"] * 100,
    label="Put IV"
)

plt.axvline(
    spot,
    linestyle="--",
    label="NIFTY Spot"
)

plt.xlabel("Strike Price")
plt.ylabel("Implied Volatility (%)")
plt.title("NIFTY 50 Implied Volatility Smile")
plt.legend()
plt.grid(True)
plt.show()

valid = (
    (df["call_bid"] > 0) &
    (df["call_ask"] >= df["call_bid"]) &
    (df["put_bid"] > 0) &
    (df["put_ask"] >= df["put_bid"])
)

clean_df = df.loc[valid].copy()

print("Original strikes:", len(df))
print("Valid quote strikes:", len(clean_df))