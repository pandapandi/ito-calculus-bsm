# Itô Calculus & Black–Scholes–Merton: NIFTY 50 Options Pricing Engine

A Python-based quantitative finance project combining stochastic calculus, option pricing theory, and live NIFTY 50 options data to analyse implied volatility across option strikes.

## Overview

This project explores the mathematical foundations of derivative pricing through Itô calculus and Geometric Brownian Motion (GBM), and applies the Black–Scholes–Merton (BSM) framework to NIFTY 50 options.

The project also includes a Streamlit dashboard that fetches live option-chain data through the Upstox API, calculates implied volatility from market option prices, and visualises the volatility smile across call and put options.

## Key Features

### 1. Stochastic Calculus and Itô's Lemma
- Explore Geometric Brownian Motion as a model for asset price dynamics.
- Implement GBM simulations using Python.
- Study and numerically verify Itô's Lemma through discrete simulations.

### 2. Black–Scholes–Merton Option Pricing
- Implement the Black–Scholes–Merton pricing model for European call and put options.
- Incorporate continuous dividend yield.
- Calculate time to expiry using an ACT/365 convention.

### 3. Implied Volatility Calculation
- Implement an implied volatility solver using Brent's root-finding method.
- Extract implied volatility from observed market option prices.
- Use bid-ask midpoint prices as an approximation of market option prices.

### 4. NIFTY 50 Options Analytics Dashboard
- Fetch NIFTY 50 option-chain data using the Upstox API.
- Select an option expiry date.
- Display underlying spot price, ATM strike, and available option strikes.
- Calculate call and put implied volatility.
- Visualise call and put implied volatility against strike price.
- Display the option chain alongside the volatility analysis.

## Project Structure

```text
ito-calculus-bsm/
│
├── app.py                 # Streamlit analytics dashboard
├── config.py              # API configuration and model parameters
├── data_fetcher.py        # Upstox option-chain data retrieval
├── ito_calculus.py        # Itô calculus and GBM simulations
├── main.py                # Main project execution
├── pricing.py             # Black–Scholes–Merton pricing
├── volatility.py          # Implied volatility calculation
├── historical_data.py     # Historical data utilities
│
├── data/                  # Local data directory
├── tests/                 # Unit and functional tests
│
├── requirements.txt       # Python dependencies
└── README.md
```

## Technology Stack

- **Language:** Python
- **Numerical Computing:** NumPy, SciPy
- **Data Analysis:** Pandas
- **Visualisation:** Matplotlib
- **Dashboard:** Streamlit
- **Market Data:** Upstox API
- **Testing:** Pytest

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/pandapandi/ito-calculus-bsm.git
cd ito-calculus-bsm
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API credentials

Create a `.env` file in the project root:

```text
UPSTOX_ACCESS_TOKEN=your_upstox_access_token
```

The application reads the access token from the environment. Never commit your `.env` file or expose your API credentials.

### 5. Run the dashboard

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to access the dashboard.

## Model Assumptions and Limitations

- The option pricing engine uses the Black–Scholes–Merton framework.
- The underlying is modelled using Geometric Brownian Motion.
- The model assumes continuous dividend yield.
- The risk-free rate and dividend yield are configurable model inputs, not automatically inferred market rates.
- Bid-ask midpoint prices are used as approximations of market prices; they may not represent executable prices.
- Implied volatility calculations depend on the availability and validity of market quotes.
- The model is intended for quantitative analysis and educational purposes, not as a trading recommendation.

## Testing

The project includes tests for option pricing, market data retrieval, and historical data utilities.

Run the test suite using:

```bash
pytest
```

## Learning Outcomes

This project brings together mathematical finance and practical implementation:

- Stochastic processes and Brownian motion
- Itô's Lemma and Geometric Brownian Motion
- Derivation and implementation of the Black–Scholes–Merton model
- Numerical root-finding techniques
- Implied volatility extraction
- Options market data analysis
- Python-based financial analytics and dashboard development

---

**Author:** [pandapandi](https://github.com/pandapandi)

**Repository:** https://github.com/pandapandi/ito-calculus-bsm
