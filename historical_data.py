from pathlib import Path

import pandas as pd


DEFAULT_FILE_PATH = Path("data") / "jun14_option_chain_data.xlsx"

REQUIRED_COLUMNS = [
    "timestamp",
    "strike_price",
    "c_oi",
    "cg_iv",
    "p_oi",
    "pg_iv",
]


def load_historical_data(file_path=DEFAULT_FILE_PATH):
    """
    Load historical option-chain data from Excel.

    Returns a cleaned DataFrame. The Excel file is read only when
    this function is called, not when this module is imported.
    """
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Historical data file not found: {file_path.resolve()}"
        )

    df = pd.read_excel(file_path)

    # Standardise column names to avoid issues with capitalisation/spaces.
    df.columns = df.columns.str.strip().str.lower()

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Historical Excel file is missing columns: {missing_columns}"
        )

    # Parse timestamps and remove rows with invalid timestamps.
    df["timestamp"] = pd.to_datetime(
        df["timestamp"],
        errors="coerce"
    )
    df = df.dropna(subset=["timestamp"]).copy()

    # Convert option-chain fields to numeric values.
    numeric_columns = [
        "strike_price",
        "c_oi",
        "cg_iv",
        "p_oi",
        "pg_iv",
    ]

    if "pcr" in df.columns:
        numeric_columns.append("pcr")

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    # Keep rows with valid strike prices.
    df = df.dropna(subset=["strike_price"])

    # If PCR is absent, calculate it from put OI / call OI.
    if "pcr" not in df.columns:
        df["pcr"] = df["p_oi"].div(
            df["c_oi"].replace(0, float("nan"))
        )

    return df.sort_values(
        ["timestamp", "strike_price"]
    ).reset_index(drop=True)


def get_available_timestamps(df):
    """Return unique valid timestamps in chronological order."""
    if "timestamp" not in df.columns:
        raise ValueError("DataFrame must contain a timestamp column.")

    return sorted(df["timestamp"].dropna().unique())


def get_historical_snapshot(df, selected_timestamp):
    """
    Return all option-chain rows for one selected timestamp.
    """
    selected_timestamp = pd.Timestamp(selected_timestamp)

    snapshot = df.loc[
        df["timestamp"] == selected_timestamp
    ].copy()

    if snapshot.empty:
        raise ValueError(
            f"No historical records found for {selected_timestamp}."
        )

    return snapshot.sort_values(
        "strike_price"
    ).reset_index(drop=True)