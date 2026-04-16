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


class FinancialsWrapper:
    """Lightweight wrapper around yfinance Ticker financials exposing financial statements
    as plain functions returning JSON-serializable structures where possible.
    
    Supports:
    - Income Statements (annual, quarterly, ttm)
    - Balance Sheets
    - Cash Flow Statements (annual, quarterly, ttm)
    - Earnings
    - SEC Filings
    - Earnings Dates
    """

    def __init__(self, symbol: str):
        """
        Initialize FinancialsWrapper with a ticker symbol.
        
        Args:
            symbol: Stock ticker symbol (e.g., 'MSFT', 'AAPL')
        """
        self.symbol = symbol
        try:
            self.ticker = yf.Ticker(symbol)
        except Exception as e:
            raise ValueError(f"Error initializing Ticker '{symbol}': {e}")

    # Income Statement methods
    def income_stmt(self, as_dict: bool = True, pretty: bool = False, freq: str = 'yearly') -> Any:
        """
        Get income statement (annual by default).
        
        Args:
            as_dict: Return as dict (default True)
            pretty: Pretty print output
            freq: Frequency ('yearly', 'quarterly', 'trailing')
        """
        try:
            stmt = self.ticker.get_income_stmt(as_dict=as_dict, pretty=pretty, freq=freq)
            return _to_dict(stmt)
        except Exception as e:
            raise ValueError(f"Error getting income statement: {e}")

    def quarterly_income_stmt(self, as_dict: bool = True) -> Any:
        """Get quarterly income statement."""
        try:
            stmt = self.ticker.get_income_stmt(as_dict=as_dict, freq='quarterly')
            return _to_dict(stmt)
        except Exception as e:
            raise ValueError(f"Error getting quarterly income statement: {e}")

    def ttm_income_stmt(self) -> Any:
        """Get trailing twelve months (TTM) income statement."""
        try:
            if hasattr(self.ticker, 'get_income_stmt'):
                # Try to get most recent data
                stmt = self.ticker.get_income_stmt(as_dict=True, freq='yearly')
                return _to_dict(stmt)
            return {}
        except Exception as e:
            raise ValueError(f"Error getting TTM income statement: {e}")

    # Balance Sheet methods
    def balance_sheet(self, as_dict: bool = True, pretty: bool = False, freq: str = 'yearly') -> Any:
        """
        Get balance sheet (annual by default).
        
        Args:
            as_dict: Return as dict (default True)
            pretty: Pretty print output
            freq: Frequency ('yearly', 'quarterly', 'trailing')
        """
        try:
            sheet = self.ticker.get_balance_sheet(as_dict=as_dict, pretty=pretty, freq=freq)
            return _to_dict(sheet)
        except Exception as e:
            raise ValueError(f"Error getting balance sheet: {e}")

    def quarterly_balance_sheet(self, as_dict: bool = True) -> Any:
        """Get quarterly balance sheet."""
        try:
            sheet = self.ticker.get_balance_sheet(as_dict=as_dict, freq='quarterly')
            return _to_dict(sheet)
        except Exception as e:
            raise ValueError(f"Error getting quarterly balance sheet: {e}")

    # Cash Flow methods
    def cashflow(self, as_dict: bool = True, pretty: bool = False, freq: str = 'yearly') -> Any:
        """
        Get cash flow statement (annual by default).
        
        Args:
            as_dict: Return as dict (default True)
            pretty: Pretty print output
            freq: Frequency ('yearly', 'quarterly', 'trailing')
        """
        try:
            cf = self.ticker.get_cashflow(as_dict=as_dict, pretty=pretty, freq=freq)
            return _to_dict(cf)
        except Exception as e:
            raise ValueError(f"Error getting cashflow: {e}")

    def quarterly_cashflow(self, as_dict: bool = True) -> Any:
        """Get quarterly cash flow statement."""
        try:
            cf = self.ticker.get_cashflow(as_dict=as_dict, freq='quarterly')
            return _to_dict(cf)
        except Exception as e:
            raise ValueError(f"Error getting quarterly cashflow: {e}")

    def ttm_cashflow(self) -> Any:
        """Get trailing twelve months (TTM) cash flow statement."""
        try:
            cf = self.ticker.get_cashflow(as_dict=True, freq='yearly')
            return _to_dict(cf)
        except Exception as e:
            raise ValueError(f"Error getting TTM cashflow: {e}")

    # Earnings methods
    def earnings(self, as_dict: bool = True, freq: str = 'yearly') -> Any:
        """
        Get earnings data.
        
        Args:
            as_dict: Return as dict (default True)
            freq: Frequency ('yearly', 'quarterly', 'trailing')
        """
        try:
            earnings = self.ticker.get_earnings(as_dict=as_dict, freq=freq)
            return _to_dict(earnings)
        except Exception as e:
            raise ValueError(f"Error getting earnings: {e}")

    def quarterly_earnings(self, as_dict: bool = True) -> Any:
        """Get quarterly earnings."""
        try:
            earnings = self.ticker.get_earnings(as_dict=as_dict, freq='quarterly')
            return _to_dict(earnings)
        except Exception as e:
            raise ValueError(f"Error getting quarterly earnings: {e}")

    def earnings_dates(self, limit: Optional[int] = 5, offset: int = 0) -> Any:
        """
        Get earnings event dates.
        
        Args:
            limit: Maximum number of results
            offset: Offset for pagination
        """
        try:
            dates = self.ticker.get_earnings_dates(limit=limit, offset=offset)
            return _to_dict(dates)
        except Exception as e:
            raise ValueError(f"Error getting earnings dates: {e}")

    # SEC Filings
    def sec_filings(self) -> Any:
        """Get SEC filings."""
        try:
            filings = self.ticker.get_sec_filings()
            return _to_dict(filings)
        except Exception as e:
            raise ValueError(f"Error getting SEC filings: {e}")

    # All financials combined
    def all_financials(self) -> Dict[str, Any]:
        """Get all financial statements combined."""
        try:
            return {
                'income_stmt': self.income_stmt(),
                'quarterly_income_stmt': self.quarterly_income_stmt(),
                'balance_sheet': self.balance_sheet(),
                'quarterly_balance_sheet': self.quarterly_balance_sheet(),
                'cashflow': self.cashflow(),
                'quarterly_cashflow': self.quarterly_cashflow(),
                'earnings': self.earnings(),
                'quarterly_earnings': self.quarterly_earnings(),
                'earnings_dates': self.earnings_dates(),
                'sec_filings': self.sec_filings()
            }
        except Exception as e:
            raise ValueError(f"Error getting all financials: {e}")

    def call(self, name: str, *args, **kwargs) -> Any:
        """
        Call an arbitrary method on the underlying Ticker object.
        
        Args:
            name: Method name
            *args, **kwargs: Arguments to pass
        
        Returns:
            Result converted to dict if possible
        """
        if not hasattr(self.ticker, name):
            raise AttributeError(f"Ticker '{self.symbol}' has no method/attribute '{name}'")
        
        attr = getattr(self.ticker, name)
        res = attr(*args, **kwargs) if callable(attr) else attr
        return _to_dict(res)
