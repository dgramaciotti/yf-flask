import logging
import yfinance as yf
import pandas as pd
from datetime import date, timedelta

DEFAULT_TICKERS = ['GOOG', 'AAPL', 'MSFT', 'NVDA', 'META']
DEFAULT_DAY_RANGE = 30

def fetch_yf_data(tickers: list[str], range: int) -> pd.DataFrame | None:
    end_date = date.today()
    start_date = end_date - timedelta(days=range)
    try:
        return yf.download(
            tickers=tickers,
            start=start_date,
            end=end_date,
            interval="1d",
            auto_adjust=True,
            progress=False,
            group_by="ticker",
        )
        
    except Exception as e:
        logging.exception(f"An error occurred while fetching data: {e}")
        return None


def export_to_json(df: pd.DataFrame) -> str:
    normalized_prices = normalize_prices(df)
    return normalized_prices.to_json(orient='index', date_format='iso')

def normalize_prices(df: pd.DataFrame) -> pd.DataFrame:
    close_prices = df.xs(key='Close', axis=1, level=1)
    normalized_prices = ((close_prices / close_prices.iloc[0]) - 1) * 100
    normalized_prices = normalized_prices.dropna()
    return normalized_prices