import yfinance as yf
from typing import Any, Dict

def _to_dict(obj: Any) -> Any:
    """Convert pandas DataFrame/Series to plain dict when possible."""
    try:
        # DataFrame/Series
        return obj.to_dict()
    except Exception:
        try:
            return dict(obj)
        except Exception:
            return obj


class TickerWrapper:
    """Lightweight wrapper around yfinance.Ticker exposing common methods
    as plain functions returning JSON-serializable structures where possible.
    """

    def __init__(self, symbol: str):
        self.symbol = symbol
        self.ticker = yf.Ticker(symbol)

    def history(self, *args, **kwargs) -> Any:
        # return _to_dict(self.ticker.history(*args, **kwargs))
        return self.ticker.history(*args, **kwargs)

    def get_stock_price(self) -> Any:
        """Return the latest available stock price (close or market price)."""
        hist = self.history(period='1d')
        try:
            if isinstance(hist, dict) and 'Close' in hist:
                col = hist['Close']
                if isinstance(col, dict):
                    return list(col.values())[-1]
            info = self.info()
            return info.get('regularMarketPrice')
        except Exception:
            info = self.info()
            return info.get('regularMarketPrice')

    def dividends(self, period: str = None) -> Any:
        try:
            if period:
                return _to_dict(self.ticker.dividends.loc[period])
            return _to_dict(self.ticker.dividends)
        except Exception:
            return _to_dict(self.ticker.dividends)

    def splits(self, period: str = None) -> Any:
        try:
            if period:
                return _to_dict(self.ticker.splits.loc[period])
            return _to_dict(self.ticker.splits)
        except Exception:
            return _to_dict(self.ticker.splits)

    def actions(self, period: str = None) -> Any:
        try:
            return _to_dict(self.ticker.actions)
        except Exception as e:
            raise ValueError(f"Error getting actions: {e}")

    def capital_gains(self, period: str = None) -> Any:
        try:
            return _to_dict(self.ticker.capital_gains)
        except Exception as e:
            raise ValueError(f"Error getting capital gains: {e}")

    def shares_full(self, start: str = None, end: str = None) -> Any:
        try:
            # yfinance exposes shares data in multiple ways; prefer `shares` if available
            if hasattr(self.ticker, 'shares'):
                return _to_dict(self.ticker.shares)
            return {}
        except Exception as e:
            raise ValueError(f"Error getting shares full: {e}")

    def info(self) -> Dict[str, Any]:
        try:
            return dict(self.ticker.info or {})
        except Exception as e:
            raise ValueError(f"Error getting info: {e}")

    def fast_info(self) -> Dict[str, Any]:
        try:
            return dict(self.ticker.fast_info or {})
        except Exception as e:
            raise ValueError(f"Error getting fast_info: {e}")

    def news(self, count: int = 10, tab: str = 'news') -> Any:
        try:
            # yfinance exposes news as `news` attribute
            n = getattr(self.ticker, 'news', None)
            if callable(n):
                res = n(count=count, tab=tab)
            else:
                res = n
            return _to_dict(res)
        except Exception as e:
            raise ValueError(f"Error getting news: {e}")

    def isin(self) -> Any:
        try:
            if hasattr(self.ticker, 'get_isin'):
                return self.ticker.get_isin()
            return self.ticker.isin
        except Exception as e:
            raise ValueError(f"Error getting ISIN: {e}")

    def calendar(self) -> Any:
        try:
            return _to_dict(self.ticker.calendar)
        except Exception as e:
            raise ValueError(f"Error getting calendar: {e}")

    def analyst_price_targets(self) -> Any:
        try:
            # try multiple possible exposures
            if hasattr(self.ticker, 'get_analyst_price_target'):
                # res = self.ticker.get_analyst_price_target()
                res = self.ticker.analyst_price_targets()
                return _to_dict(res)
            if hasattr(self.ticker, 'analyst_price_target'):
                # return _to_dict(self.ticker.analyst_price_target)
                return _to_dict(self.ticker.analyst_price_targets())
            # fallback to info keys
            info = self.info()
            keys = [
                'targetMeanPrice', 'targetMedianPrice', 'targetLowPrice', 'targetHighPrice', 'targetAvgPrice', 'targetPrice'
            ]
            return {k: info.get(k) for k in keys if info.get(k) is not None}
        except Exception as e:
            raise ValueError(f"Error getting analyst price targets: {e}")

    def quarterly_income_stmt(self) -> Any:
        try:
            # try the common attributes/methods
            for name in ('quarterly_income_stmt', 'quarterly_financials', 'financials'):
                if hasattr(self.ticker, name):
                    attr = getattr(self.ticker, name)
                    res = attr() if callable(attr) else attr
                    return _to_dict(res)
            return {}
        except Exception as e:
            raise ValueError(f"Error getting quarterly income statement: {e}")

    # Generic fallback to call arbitrary attribute/method on the underlying Ticker
    def call(self, name: str, *args, **kwargs) -> Any:
        if not hasattr(self.ticker, name):
            raise AttributeError(f"Ticker has no attribute {name}")
        attr = getattr(self.ticker, name)
        res = attr(*args, **kwargs) if callable(attr) else attr
        return _to_dict(res)
