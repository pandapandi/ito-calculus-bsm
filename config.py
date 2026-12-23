import os
from dotenv import load_dotenv

load_dotenv()

UPSTOX_ACCESS_TOKEN = os.getenv("UPSTOX_ACCESS_TOKEN")

OPTION_CHAIN_URL = "https://api.upstox.com/v2/option/chain"
OPTION_CONTRACT_URL = "https://api.upstox.com/v2/option/contract"

INSTRUMENT_KEY = "NSE_INDEX|Nifty 50"

if not UPSTOX_ACCESS_TOKEN:
    raise ValueError(
        "UPSTOX_ACCESS_TOKEN not found. "
        "Please configure it in your .env file."
    )
    
RISK_FREE_RATE = 0.065

DIVIDEND_YIELD = 0.012