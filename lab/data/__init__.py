"""Data layer: the canonical dataset and the loaders that feed it."""

from .dataset import CLOSE, OHLCV, Dataset, FundamentalRecord
from .loaders import (DATA_DIR, MARKET_FILE, MARKET_LABEL, MARKET_MANIFEST,
                      MARKET_SYMBOL, RISK_FREE_FILE, RISK_FREE_LABEL, RISK_FREE_SYMBOL,
                      attach_fundamentals, attach_market, attach_risk_free,
                      catalog, check_market_manifest, fetch_fred,
                      fetch_yfinance, frame_to_dataset,
                      fundamentals_catalog, load_fundamentals,
                      load_market_series, load_prices, load_risk_free_series,
                      write_market_manifest)

__all__ = [
    "CLOSE", "OHLCV", "Dataset", "FundamentalRecord",
    "DATA_DIR", "MARKET_FILE", "MARKET_LABEL", "MARKET_MANIFEST",
    "MARKET_SYMBOL",
    "RISK_FREE_FILE", "RISK_FREE_LABEL", "RISK_FREE_SYMBOL",
    "attach_fundamentals", "attach_market", "attach_risk_free", "catalog",
    "check_market_manifest", "fetch_fred", "fetch_yfinance", "frame_to_dataset", "fundamentals_catalog",
    "load_fundamentals", "load_market_series", "load_prices",
    "load_risk_free_series", "write_market_manifest",
]
