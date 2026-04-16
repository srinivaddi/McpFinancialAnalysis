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


class FundsDataWrapper:
    """Lightweight wrapper around yfinance.FundsData exposing fund and ETF data
    as plain functions returning JSON-serializable structures where possible.
    
    Covers ETF and Mutual Funds data including:
    - Asset class allocations
    - Holdings (equity, bonds)
    - Bond ratings and sector weightings
    - Fund overview and operations
    - Top holdings
    """

    def __init__(self, ticker: str, session: Optional[Any] = None, timeout: int = 100):
        """
        Initialize FundsDataWrapper with a ticker symbol.
        
        Args:
            ticker: Fund/ETF ticker symbol (e.g., 'SPY', 'QQQ')
            session: Optional yfinance session object
            timeout: Request timeout in seconds (default: 10)
        """
        self.ticker_symbol = ticker.upper()
        try:
            # self.ticker = yf.Ticker(ticker, session=session, timeout=timeout)
            self.ticker = yf.Ticker(ticker, session=session)
        except Exception as e:
            raise ValueError(f"Error initializing Ticker '{ticker}': {e}")

    # ===== FUND METADATA =====

    def quote_type(self) -> str:
        """
        Get the quote type of the fund (e.g., 'ETF', 'MUTUALFUND').
        Returns the quote type as a string.
        """
        try:
            funds = self.ticker.funds_data
            if funds is None:
                return ""
            return funds.quote_type()
        except Exception as e:
            raise ValueError(f"Error getting quote type for '{self.ticker_symbol}': {e}")

    def get_description(self) -> str:
        """
        Get the description of the fund.
        Returns description as a string.
        """
        try:
            funds = self.ticker.funds_data
            if funds is None:
                return ""
            return funds.description
        except Exception as e:
            raise ValueError(f"Error getting description for '{self.ticker_symbol}': {e}")

    # ===== FUND OVERVIEW & OPERATIONS =====

    def get_fund_overview(self, as_dict: bool = True) -> Any:
        """
        Get the fund overview (name, type, manager, etc.).
        Returns dict with fund overview information.
        """
        try:
            funds = self.ticker.funds_data
            if funds is None or (hasattr(funds, 'fund_overview') and funds.fund_overview is None):
                return {} if as_dict else None
            overview = funds.fund_overview
            return _to_dict(overview) if as_dict else overview
        except Exception as e:
            raise ValueError(f"Error getting fund overview for '{self.ticker_symbol}': {e}")

    def get_fund_operations(self, as_dict: bool = True) -> Any:
        """
        Get the fund operations data (expense ratio, management fee, etc.).
        Returns DataFrame with fund operations information.
        """
        try:
            funds = self.ticker.funds_data
            if funds is None or (hasattr(funds, 'fund_operations') and funds.fund_operations is None):
                return {} if as_dict else None
            operations = funds.fund_operations
            if operations is None or (hasattr(operations, 'empty') and operations.empty):
                return {} if as_dict else None
            return _to_dict(operations) if as_dict else operations
        except Exception as e:
            raise ValueError(f"Error getting fund operations for '{self.ticker_symbol}': {e}")

    # ===== ASSET ALLOCATION =====

    def get_asset_classes(self, as_dict: bool = True) -> Any:
        """
        Get the asset class allocation of the fund.
        Returns dict with asset classes and their percentages.
        """
        try:
            funds = self.ticker.funds_data
            if funds is None or (hasattr(funds, 'asset_classes') and funds.asset_classes is None):
                return {} if as_dict else None
            asset_classes = funds.asset_classes
            return _to_dict(asset_classes) if as_dict else asset_classes
        except Exception as e:
            raise ValueError(f"Error getting asset classes for '{self.ticker_symbol}': {e}")

    def get_sector_weightings(self, as_dict: bool = True) -> Any:
        """
        Get the sector weightings of the fund.
        Returns dict with sectors and their weightings.
        """
        try:
            funds = self.ticker.funds_data
            if funds is None or (hasattr(funds, 'sector_weightings') and funds.sector_weightings is None):
                return {} if as_dict else None
            weightings = funds.sector_weightings
            return _to_dict(weightings) if as_dict else weightings
        except Exception as e:
            raise ValueError(f"Error getting sector weightings for '{self.ticker_symbol}': {e}")

    # ===== HOLDINGS DATA =====

    def get_top_holdings(self, as_dict: bool = True) -> Any:
        """
        Get the top holdings of the fund.
        Returns DataFrame with top holding securities and their weights.
        """
        try:
            funds = self.ticker.funds_data
            if funds is None or (hasattr(funds, 'top_holdings') and funds.top_holdings is None):
                return {} if as_dict else None
            holdings = funds.top_holdings
            if holdings is None or (hasattr(holdings, 'empty') and holdings.empty):
                return {} if as_dict else None
            return _to_dict(holdings) if as_dict else holdings
        except Exception as e:
            raise ValueError(f"Error getting top holdings for '{self.ticker_symbol}': {e}")

    def get_equity_holdings(self, as_dict: bool = True) -> Any:
        """
        Get the equity (stock) holdings of the fund.
        Returns DataFrame with equity holdings data.
        """
        try:
            funds = self.ticker.funds_data
            if funds is None or (hasattr(funds, 'equity_holdings') and funds.equity_holdings is None):
                return {} if as_dict else None
            holdings = funds.equity_holdings
            if holdings is None or (hasattr(holdings, 'empty') and holdings.empty):
                return {} if as_dict else None
            return _to_dict(holdings) if as_dict else holdings
        except Exception as e:
            raise ValueError(f"Error getting equity holdings for '{self.ticker_symbol}': {e}")

    def get_bond_holdings(self, as_dict: bool = True) -> Any:
        """
        Get the bond holdings of the fund.
        Returns DataFrame with bond holdings data.
        """
        try:
            funds = self.ticker.funds_data
            if funds is None or (hasattr(funds, 'bond_holdings') and funds.bond_holdings is None):
                return {} if as_dict else None
            holdings = funds.bond_holdings
            if holdings is None or (hasattr(holdings, 'empty') and holdings.empty):
                return {} if as_dict else None
            return _to_dict(holdings) if as_dict else holdings
        except Exception as e:
            raise ValueError(f"Error getting bond holdings for '{self.ticker_symbol}': {e}")

    # ===== BOND INFORMATION =====

    def get_bond_ratings(self, as_dict: bool = True) -> Any:
        """
        Get the bond ratings distribution of the fund.
        Returns dict with bond rating categories and their percentages.
        """
        try:
            funds = self.ticker.funds_data
            if funds is None or (hasattr(funds, 'bond_ratings') and funds.bond_ratings is None):
                return {} if as_dict else None
            ratings = funds.bond_ratings
            return _to_dict(ratings) if as_dict else ratings
        except Exception as e:
            raise ValueError(f"Error getting bond ratings for '{self.ticker_symbol}': {e}")

    # ===== GENERIC CALL METHOD =====

    def call(self, name: str, *args, **kwargs) -> Any:
        """
        Call an arbitrary method or access a property on the underlying FundsData object.
        
        Args:
            name: Attribute or method name
            *args, **kwargs: Arguments to pass if calling a method
        
        Returns:
            Result converted to dict if possible
        """
        funds = self.ticker.funds_data
        if funds is None:
            raise ValueError(f"No funds data available for '{self.ticker_symbol}'")
        
        if not hasattr(funds, name):
            raise AttributeError(f"FundsData for '{self.ticker_symbol}' has no attribute '{name}'")
        
        attr = getattr(funds, name)
        res = attr(*args, **kwargs) if callable(attr) else attr
        return _to_dict(res)
