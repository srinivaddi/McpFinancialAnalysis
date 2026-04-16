import yfinance as yf
from typing import Any, Dict, Optional, Union
from datetime import datetime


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


class PriceHistoryWrapper:
    """Lightweight wrapper around yfinance.PriceHistory exposing price history data
    as plain functions returning JSON-serializable structures where possible.
    
    Covers:
    - Historical price data (OHLCV with various intervals)
    - Splits and capital gains
    - Dividends and corporate actions
    - Price history metadata
    """

    def __init__(self, ticker: str, session: Optional[Any] = None, timeout: int = 100):
        """
        Initialize PriceHistoryWrapper with a ticker symbol.
        
        Args:
            ticker: Stock ticker symbol (e.g., 'AAPL', 'GOOGL')
            session: Optional yfinance session object
            timeout: Request timeout in seconds (default: 10)
        """
        self.ticker_symbol = ticker.upper()
        try:
            # self.ticker = yf.Ticker(ticker, session=session, timeout=timeout)
            self.ticker = yf.Ticker(ticker, session=session)
        except Exception as e:
            raise ValueError(f"Error initializing Ticker '{ticker}': {e}")

    # ===== PRICE HISTORY DATA =====

    def history(
        self,
        period: Optional[str] = None,
        interval: str = '1d',
        start: Optional[Union[str, datetime]] = None,
        end: Optional[Union[str, datetime]] = None,
        prepost: bool = False,
        actions: bool = True,
        auto_adjust: bool = True,
        back_adjust: bool = False,
        repair: bool = False,
        keepna: bool = False,
        rounding: bool = False,
        as_dict: bool = True
    ) -> Any:
        """
        Get historical price data for the ticker.
        
        Args:
            period: Valid periods: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max (default: 1mo)
            interval: Valid intervals: 1m, 2m, 5m, 15m, 30m, 60m, 90m, 1h, 1d, 5d, 1wk, 1mo, 3mo
            start: Download start date string (YYYY-MM-DD) or datetime, inclusive
            end: Download end date string (YYYY-MM-DD) or datetime, exclusive
            prepost: Include Pre and Post market data
            actions: Include dividends and stock splits
            auto_adjust: Adjust all OHLC automatically
            back_adjust: Back-adjusted data to mimic true historical prices
            repair: Fix price errors in Yahoo data
            keepna: Keep NaN rows returned by Yahoo
            rounding: Round values to 2 decimal places
            as_dict: Return as dict instead of DataFrame
        
        Returns:
            Historical price data as DataFrame or dict
        """
        try:
            price_hist = self.ticker.history(
                period=period,
                interval=interval,
                start=start,
                end=end,
                prepost=prepost,
                actions=actions,
                auto_adjust=auto_adjust,
                back_adjust=back_adjust,
                repair=repair,
                keepna=keepna,
                rounding=rounding
            )
            if price_hist is None or (hasattr(price_hist, 'empty') and price_hist.empty):
                return {} if as_dict else None
            return _to_dict(price_hist) if as_dict else price_hist
        except Exception as e:
            raise ValueError(f"Error getting history for '{self.ticker_symbol}': {e}")

    # ===== CORPORATE ACTIONS =====

    def get_dividends(self, period: str = 'max', as_dict: bool = True) -> Any:
        """
        Get dividend history for the ticker.
        
        Args:
            period: Valid periods: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max (default: max)
            as_dict: Return as dict instead of Series
        
        Returns:
            Dividends Series or dict with dividend dates and amounts
        """
        try:
            dividends = self.ticker.dividends(period=period)
            if dividends is None or (hasattr(dividends, 'empty') and dividends.empty):
                return {} if as_dict else None
            return _to_dict(dividends) if as_dict else dividends
        except Exception as e:
            raise ValueError(f"Error getting dividends for '{self.ticker_symbol}': {e}")

    def get_splits(self, period: str = 'max', as_dict: bool = True) -> Any:
        """
        Get stock splits history for the ticker.
        
        Args:
            period: Valid periods: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max (default: max)
            as_dict: Return as dict instead of Series
        
        Returns:
            Stock splits Series or dict with split dates and ratios
        """
        try:
            splits = self.ticker.splits(period=period)
            if splits is None or (hasattr(splits, 'empty') and splits.empty):
                return {} if as_dict else None
            return _to_dict(splits) if as_dict else splits
        except Exception as e:
            raise ValueError(f"Error getting splits for '{self.ticker_symbol}': {e}")

    def get_actions(self, period: str = 'max', as_dict: bool = True) -> Any:
        """
        Get all corporate actions (dividends and splits) for the ticker.
        
        Args:
            period: Valid periods: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max (default: max)
            as_dict: Return as dict instead of Series
        
        Returns:
            Combined actions Series or dict with all corporate actions
        """
        try:
            actions = self.ticker.actions(period=period)
            if actions is None or (hasattr(actions, 'empty') and actions.empty):
                return {} if as_dict else None
            return _to_dict(actions) if as_dict else actions
        except Exception as e:
            raise ValueError(f"Error getting actions for '{self.ticker_symbol}': {e}")

    def get_capital_gains(self, period: str = 'max', as_dict: bool = True) -> Any:
        """
        Get capital gains distributions for the ticker.
        
        Args:
            period: Valid periods: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max (default: max)
            as_dict: Return as dict instead of Series
        
        Returns:
            Capital gains Series or dict with distribution dates and amounts
        """
        try:
            gains = self.ticker.capital_gains(period=period)
            if gains is None or (hasattr(gains, 'empty') and gains.empty):
                return {} if as_dict else None
            return _to_dict(gains) if as_dict else gains
        except Exception as e:
            raise ValueError(f"Error getting capital gains for '{self.ticker_symbol}': {e}")

    # ===== METADATA =====

    def get_history_metadata(self) -> Dict[str, Any]:
        """
        Get metadata about the price history.
        
        Returns:
            Dict with history metadata (exchange, currency, etc.)
        """
        try:
            metadata = self.ticker.get_history_metadata()
            if metadata is None:
                return {}
            return _to_dict(metadata) if isinstance(metadata, dict) else metadata
        except Exception as e:
            raise ValueError(f"Error getting history metadata for '{self.ticker_symbol}': {e}")

    # ===== CONVENIENCE METHODS (shortcuts for common parameters) =====

    def get_last_trading_day(self, as_dict: bool = True) -> Any:
        """Get last trading day historical data."""
        try:
            data = self.history(period='1d', as_dict=as_dict)
            return data
        except Exception as e:
            raise ValueError(f"Error getting last trading day for '{self.ticker_symbol}': {e}")

    def get_last_week(self, as_dict: bool = True) -> Any:
        """Get last 5 trading days (1 week) historical data."""
        try:
            data = self.history(period='5d', as_dict=as_dict)
            return data
        except Exception as e:
            raise ValueError(f"Error getting last week data for '{self.ticker_symbol}': {e}")

    def get_last_month(self, as_dict: bool = True) -> Any:
        """Get last month historical data."""
        try:
            data = self.history(period='1mo', as_dict=as_dict)
            return data
        except Exception as e:
            raise ValueError(f"Error getting last month data for '{self.ticker_symbol}': {e}")

    def get_last_quarter(self, as_dict: bool = True) -> Any:
        """Get last 3 months historical data."""
        try:
            data = self.history(period='3mo', as_dict=as_dict)
            return data
        except Exception as e:
            raise ValueError(f"Error getting last quarter data for '{self.ticker_symbol}': {e}")

    def get_last_year(self, as_dict: bool = True) -> Any:
        """Get last year historical data."""
        try:
            data = self.history(period='1y', as_dict=as_dict)
            return data
        except Exception as e:
            raise ValueError(f"Error getting last year data for '{self.ticker_symbol}': {e}")

    def get_five_years(self, as_dict: bool = True) -> Any:
        """Get last 5 years historical data."""
        try:
            data = self.history(period='5y', as_dict=as_dict)
            return data
        except Exception as e:
            raise ValueError(f"Error getting 5yr data for '{self.ticker_symbol}': {e}")

    def get_ten_years(self, as_dict: bool = True) -> Any:
        """Get last 10 years historical data."""
        try:
            data = self.history(period='10y', as_dict=as_dict)
            return data
        except Exception as e:
            raise ValueError(f"Error getting 10yr data for '{self.ticker_symbol}': {e}")

    def get_all_time(self, as_dict: bool = True) -> Any:
        """Get all available historical data."""
        try:
            data = self.history(period='max', as_dict=as_dict)
            return data
        except Exception as e:
            raise ValueError(f"Error getting all-time data for '{self.ticker_symbol}': {e}")

    def get_intraday(self, period: str = '1mo', interval: str = '1h', as_dict: bool = True) -> Any:
        """
        Get intraday historical data.
        
        Args:
            period: Data period (default: 1mo)
            interval: Intraday interval - 1m, 2m, 5m, 15m, 30m, 60m, 90m, 1h (default: 1h)
            as_dict: Return as dict
        
        Returns:
            Intraday price data
        """
        try:
            data = self.history(period=period, interval=interval, as_dict=as_dict)
            return data
        except Exception as e:
            raise ValueError(f"Error getting intraday data for '{self.ticker_symbol}': {e}")

    # ===== GENERIC CALL METHOD =====

    def call(self, name: str, *args, **kwargs) -> Any:
        """
        Call an arbitrary method or access a property on the underlying Ticker object.
        
        Args:
            name: Attribute or method name
            *args, **kwargs: Arguments to pass if calling a method
        
        Returns:
            Result converted to dict if possible
        """
        if not hasattr(self.ticker, name):
            raise AttributeError(f"Ticker '{self.ticker_symbol}' has no attribute '{name}'")
        
        attr = getattr(self.ticker, name)
        res = attr(*args, **kwargs) if callable(attr) else attr
        return _to_dict(res)
