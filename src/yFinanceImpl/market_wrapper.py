import yfinance as yf
from typing import Any, Dict, Optional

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


class MarketWrapper:
    """Lightweight wrapper around yfinance.Market exposing market data
    as plain functions returning JSON-serializable structures where possible.
    
    Available markets: 
    - US, GB (stocks)
    - ASIA, EUROPE (regional)
    - RATES, COMMODITIES, CURRENCIES, CRYPTOCURRENCIES (asset classes)
    """

    AVAILABLE_MARKETS = [
        'US', 'GB', 
        'ASIA', 'EUROPE',
        'RATES', 'COMMODITIES', 'CURRENCIES', 'CRYPTOCURRENCIES'
    ]

    def __init__(self, market: str, session: Optional[Any] = None, timeout: int = 100):
        """
        Initialize MarketWrapper with a market name.
        
        Args:
            market: One of the available markets
            session: Optional yfinance session object
            timeout: Request timeout in seconds (default: 10)
        """
        if market.upper() not in self.AVAILABLE_MARKETS:
            raise ValueError(
                f"Market '{market}' not recognized. Available: {', '.join(self.AVAILABLE_MARKETS)}"
            )
        
        self.market_name = market.upper()
        try:
            self.market = yf.Market(self.market_name, session=session, timeout=timeout)
        except Exception as e:
            raise ValueError(f"Error initializing Market '{market}': {e}")

    def status(self) -> Any:
        """
        Get the current market status (open/closed, trading halts, etc.).
        Returns status data in dict format.
        """
        try:
            status_data = self.market.status
            return _to_dict(status_data)
        except Exception as e:
            raise ValueError(f"Error getting market status for '{self.market_name}': {e}")

    def summary(self) -> Any:
        """
        Get the market summary (quotes, indices, trends, etc.).
        Returns summary data in dict format.
        """
        try:
            summary_data = self.market.summary
            return _to_dict(summary_data)
        except Exception as e:
            raise ValueError(f"Error getting market summary for '{self.market_name}': {e}")

    def info(self) -> Dict[str, Any]:
        """
        Get combined market info (status + summary).
        Returns a dict with 'status' and 'summary' keys.
        """
        try:
            return {
                'market': self.market_name,
                'status': self.status(),
                'summary': self.summary()
            }
        except Exception as e:
            raise ValueError(f"Error getting market info for '{self.market_name}': {e}")

    def quotes(self) -> Any:
        """Get market quotes (if available as separate method/property)."""
        try:
            if hasattr(self.market, 'quotes'):
                quotes_data = self.market.quotes
                return _to_dict(quotes_data)
            return {}
        except Exception as e:
            raise ValueError(f"Error getting market quotes: {e}")

    def indices(self) -> Any:
        """Get market indices data (if available)."""
        try:
            if hasattr(self.market, 'indices'):
                indices_data = self.market.indices
                return _to_dict(indices_data)
            return {}
        except Exception as e:
            raise ValueError(f"Error getting market indices: {e}")

    def call(self, name: str, *args, **kwargs) -> Any:
        """
        Call an arbitrary method or access a property on the underlying Market object.
        
        Args:
            name: Attribute or method name
            *args, **kwargs: Arguments to pass if calling a method
        
        Returns:
            Result converted to dict if possible
        """
        if not hasattr(self.market, name):
            raise AttributeError(f"Market '{self.market_name}' has no attribute '{name}'")
        
        attr = getattr(self.market, name)
        res = attr(*args, **kwargs) if callable(attr) else attr
        return _to_dict(res)

    @staticmethod
    def get_available_markets() -> list:
        """Return list of available market names."""
        return MarketWrapper.AVAILABLE_MARKETS

    @staticmethod
    def validate_market(market: str) -> bool:
        """Check if a market name is valid."""
        return market.upper() in MarketWrapper.AVAILABLE_MARKETS
