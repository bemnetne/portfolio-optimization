from pathlib import Path

import pandas as pd
import yfinance as yf

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"
PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

def download_asset(ticker, start_date, end_date):
    """
    Download historical price data for a single asset.
    """
    df = yf.download(
        ticker,
        start=start_date,
        end=end_date,
        progress=False,
        auto_adjust=False,
    )
    print(df.columns)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    df.reset_index(inplace=True)

    return df


def save_asset(df, ticker):
    """Save an asset DataFrame as a CSV file."""
    filepath = RAW_DATA_DIR / f"{ticker}.csv"
    df.to_csv(filepath, index=False)


def load_asset(ticker):
    """Load a previously saved asset CSV."""
    filepath = RAW_DATA_DIR / f"{ticker}.csv"
    return pd.read_csv(filepath, parse_dates=["Date"])

def load_processed_asset(ticker):
    """Load a previously saved asset CSV."""
    filepath = PROCESSED_DATA_DIR / f"{ticker}.csv"
    return pd.read_csv(filepath, parse_dates=["Date"])


def download_all_assets(tickers, start_date, end_date):
    """
    Download and save multiple assets.

    Returns
    -------
    dict
        Dictionary containing each downloaded DataFrame.
    """

    asset_data = {}

    for ticker in tickers:

        print(f"Downloading {ticker}...")

        df = download_asset(
            ticker=ticker,
            start_date=start_date,
            end_date=end_date,
        )

        save_asset(df, ticker)

        asset_data[ticker] = df

    print("Finished downloading all assets.")

    return asset_data

def combine_assets(asset_data):
    """
    Combine all assets into a single DataFrame with an Asset column.
    """
    frames = []

    for ticker, df in asset_data.items():
        temp = df.copy()
        temp["Asset"] = ticker
        frames.append(temp)

    return pd.concat(frames, ignore_index=True)


PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"
PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)


def save_processed_asset(df, ticker):
    filepath = PROCESSED_DATA_DIR / f"{ticker}_processed.csv"
    df.to_csv(filepath)

from joblib import load

MODEL_DIR = PROJECT_ROOT / "models"


def load_scaler(filename="scaler.pkl"):
    """
    Load a previously saved scaler.
    """

    filepath = MODEL_DIR / filename

    return load(filepath)