
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from data_fetcher import fetch_option_chain
from pricing import calculate_time_to_expiry
from volatility import imp_vol
from config import RISK_FREE_RATE, DIVIDEND_YIELD


st.set_page_config(
    page_title="NIFTY 50 Options Analytics",
    page_icon="📈",
    layout="wide"
)

st.title("NIFTY 50 Options Analytics")
st.caption("Live Options Data | Black–Scholes–Merton | Implied Volatility")

st.divider()

expiry_date = st.date_input("Select Expiry Date")

if st.button("Fetch Option Chain"):

    try:
        with st.spinner("Fetching option chain..."):
            df, spot = fetch_option_chain(
                expiry_date.strftime("%Y-%m-%d")
            )

        T = calculate_time_to_expiry(
            expiry_date.strftime("%Y-%m-%d")
        )

        if T <= 0:
            st.error("Selected expiry has already passed.")
            st.stop()

        # Calculate midpoint prices
        df["call_mid"] = (df["call_bid"] + df["call_ask"]) / 2
        df["put_mid"] = (df["put_bid"] + df["put_ask"]) / 2

        # Calculate implied volatility safely
        def safe_imp_vol(row, option_type):
            market_price = row[f"{option_type}_mid"]

            if pd.isna(market_price) or market_price <= 0:
                return float("nan")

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
            except (ValueError, RuntimeError):
                return float("nan")

        df["call_our_iv"] = df.apply(
            lambda row: safe_imp_vol(row, "call"), axis=1
        )

        df["put_our_iv"] = df.apply(
            lambda row: safe_imp_vol(row, "put"), axis=1
        )

        # Market overview
        st.subheader("Market Overview")

        col1, col2, col3 = st.columns(3)

        atm_index = (df["strike"] - spot).abs().idxmin()
        atm = df.loc[atm_index]

        col1.metric("NIFTY Spot", f"{spot:,.2f}")
        col2.metric("ATM Strike", f"{atm['strike']:,.0f}")
        col3.metric("Total Strikes", len(df))

        st.divider()

        # ATM volatility
        st.subheader("ATM Implied Volatility")

        col1, col2 = st.columns(2)

        col1.metric(
            "Call IV",
            f"{atm['call_our_iv'] * 100:.2f}%"
            if pd.notna(atm["call_our_iv"]) else "N/A"
        )

        col2.metric(
            "Put IV",
            f"{atm['put_our_iv'] * 100:.2f}%"
            if pd.notna(atm["put_our_iv"]) else "N/A"
        )

        
        st.divider()
        st.subheader("Option Chain")
        st.dataframe(df, use_container_width=True)
        
        
        # Prepare chart data
        chart_df = df[
            ["strike", "call_our_iv", "put_our_iv"]
        ].dropna(subset=["call_our_iv", "put_our_iv"], how="all").copy()

        chart_df["call_our_iv"] *= 100
        chart_df["put_our_iv"] *= 100
        chart_df["moneyness"] = chart_df["strike"] / spot

        st.divider()

        # Volatility smile
        st.subheader("Volatility Smile")

        fig1, ax1 = plt.subplots(figsize=(11, 5))

        ax1.plot(
            chart_df["strike"],
            chart_df["call_our_iv"],
            label="Call IV"
        )

        ax1.plot(
            chart_df["strike"],
            chart_df["put_our_iv"],
            label="Put IV"
        )

        ax1.axvline(spot, linestyle="--", label="Spot Price")
        ax1.set_xlabel("Strike Price")
        ax1.set_ylabel("Implied Volatility (%)")
        ax1.set_title("NIFTY 50 Volatility vs Strikes")
        ax1.legend()
        ax1.grid(alpha=0.3)

        st.pyplot(fig1)
        plt.close(fig1)

        # Volatility smirk / skew
        # st.subheader("Volatility Smirk")

        # fig2, ax2 = plt.subplots(figsize=(11, 5))

        # ax2.plot(
        #     chart_df["moneyness"] * 100,
        #     chart_df["call_our_iv"],
        #     label="Call IV"
        # )

        # ax2.plot(
        #     chart_df["moneyness"] * 100,
        #     chart_df["put_our_iv"],
        #     label="Put IV"
        # )

        # ax2.axvline(100, linestyle="--", label="ATM")
        # ax2.set_xlabel("Strike / Spot (%)")
        # ax2.set_ylabel("Implied Volatility (%)")
        # ax2.set_title("NIFTY 50 Volatility Smirk / Skew")
        # ax2.legend()
        # ax2.grid(alpha=0.3)

        # st.pyplot(fig2)
        # plt.close(fig2)

        # Option chain

    except Exception as e:
        st.error(f"Error: {e}")
