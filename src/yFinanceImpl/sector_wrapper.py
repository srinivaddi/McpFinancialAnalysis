import yfinance as yf
from typing import Any, Dict, Optional, List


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


class SectorWrapper:
    """Lightweight wrapper around yfinance.Sector exposing sector data
    as plain functions returning JSON-serializable structures where possible.
    """

    SECTOR_KEYS = [
        'technology', 'healthcare', 'financials', 'industrials',
        'consumer_discretionary', 'consumer_staples', 'energy',
        'materials', 'real_estate', 'communication_services', 'utilities'
    ]

    def __init__(self, sector_key: str, session: Optional[Any] = None):
        """
        Initialize SectorWrapper with a sector key.
        
        Args:
            sector_key: One of the available sector keys (e.g., 'technology', 'healthcare')
            session: Optional yfinance session object
        """
        self.sector_key = sector_key.lower()
        try:
            self.sector = yf.Sector(self.sector_key, session=session)
        except Exception as e:
            raise ValueError(f"Error initializing Sector '{sector_key}': {e}")

    # ===== COMMON INFORMATION =====

    def get_key(self) -> str:
        """Get the sector key."""
        try:
            return self.sector.key
        except Exception as e:
            raise ValueError(f"Error getting sector key: {e}")

    def get_name(self) -> str:
        """Get the sector name."""
        try:
            return self.sector.name
        except Exception as e:
            raise ValueError(f"Error getting sector name: {e}")

    def get_symbol(self) -> str:
        """Get the sector symbol."""
        try:
            return self.sector.symbol
        except Exception as e:
            raise ValueError(f"Error getting sector symbol: {e}")

    def get_ticker(self) -> Any:
        """
        Get the sector as a Ticker object.
        Returns a yfinance Ticker object representing the sector.
        """
        try:
            ticker = self.sector.ticker
            if ticker is None:
                return None
            # Return ticker object info as dict
            return _to_dict(ticker.info) if hasattr(ticker, 'info') else ticker
        except Exception as e:
            raise ValueError(f"Error getting sector ticker: {e}")

    def get_overview(self, as_dict: bool = True) -> Any:
        """
        Get the sector overview data.
        Returns overview information as dict.
        """
        try:
            overview = self.sector.overview
            if overview is None or (hasattr(overview, 'empty') and overview.empty):
                return {} if as_dict else None
            return _to_dict(overview) if as_dict else overview
        except Exception as e:
            raise ValueError(f"Error getting sector overview: {e}")

    def get_top_companies(self, as_dict: bool = True) -> Any:
        """
        Get the top companies in the sector.
        Returns DataFrame with top companies data.
        """
        try:
            companies = self.sector.top_companies
            if companies is None or (hasattr(companies, 'empty') and companies.empty):
                return {} if as_dict else None
            return _to_dict(companies) if as_dict else companies
        except Exception as e:
            raise ValueError(f"Error getting top companies: {e}")

    def get_research_reports(self, as_dict: bool = True) -> Any:
        """
        Get research reports for the sector.
        Returns research report data.
        """
        try:
            reports = self.sector.research_reports
            if reports is None or (hasattr(reports, 'empty') and reports.empty):
                return {} if as_dict else None
            return _to_dict(reports) if as_dict else reports
        except Exception as e:
            raise ValueError(f"Error getting research reports: {e}")

    # ===== SECTOR-SPECIFIC INFORMATION =====

    def get_top_etfs(self, as_dict: bool = True) -> Any:
        """
        Get top ETFs tracking the sector.
        Returns DataFrame with top ETF data.
        """
        try:
            etfs = self.sector.top_etfs
            if etfs is None or (hasattr(etfs, 'empty') and etfs.empty):
                return {} if as_dict else None
            return _to_dict(etfs) if as_dict else etfs
        except Exception as e:
            raise ValueError(f"Error getting top ETFs: {e}")

    def get_top_mutual_funds(self, as_dict: bool = True) -> Any:
        """
        Get top mutual funds tracking the sector.
        Returns DataFrame with top mutual fund data.
        """
        try:
            mf = self.sector.top_mutual_funds
            if mf is None or (hasattr(mf, 'empty') and mf.empty):
                return {} if as_dict else None
            return _to_dict(mf) if as_dict else mf
        except Exception as e:
            raise ValueError(f"Error getting top mutual funds: {e}")

    def get_industries(self, as_dict: bool = True) -> Any:
        """
        Get industries within the sector.
        Returns dict/DataFrame with industries data.
        """
        try:
            industries = self.sector.industries
            if industries is None:
                return {} if as_dict else None
            return _to_dict(industries) if as_dict else industries
        except Exception as e:
            raise ValueError(f"Error getting industries: {e}")

    # ===== GENERIC CALL METHOD =====

    def call(self, name: str, *args, **kwargs) -> Any:
        """
        Call an arbitrary method or access a property on the underlying Sector object.
        
        Args:
            name: Attribute or method name
            *args, **kwargs: Arguments to pass if calling a method
        
        Returns:
            Result converted to dict if possible
        """
        if not hasattr(self.sector, name):
            raise AttributeError(f"Sector '{self.sector_key}' has no attribute '{name}'")
        
        attr = getattr(self.sector, name)
        res = attr(*args, **kwargs) if callable(attr) else attr
        return _to_dict(res)

    @staticmethod
    def get_available_sectors() -> List[str]:
        """Return list of available sector keys."""
        return SectorWrapper.SECTOR_KEYS

    @staticmethod
    def validate_sector(sector_key: str) -> bool:
        """Check if a sector key is valid."""
        return sector_key.lower() in SectorWrapper.SECTOR_KEYS


class IndustryWrapper:
    """Lightweight wrapper around yfinance.Industry exposing industry data
    as plain functions returning JSON-serializable structures where possible.
    """

    def __init__(self, industry_key: str, session: Optional[Any] = None):
        """
        Initialize IndustryWrapper with an industry key.
        
        Args:
            industry_key: Industry key (e.g., 'software-infrastructure', 'biotechnology')
            session: Optional yfinance session object
        """
        self.industry_key = industry_key.lower()
        try:
            self.industry = yf.Industry(self.industry_key, session=session)
        except Exception as e:
            raise ValueError(f"Error initializing Industry '{industry_key}': {e}")

    # ===== COMMON INFORMATION =====

    def get_key(self) -> str:
        """Get the industry key."""
        try:
            return self.industry.key
        except Exception as e:
            raise ValueError(f"Error getting industry key: {e}")

    def get_name(self) -> str:
        """Get the industry name."""
        try:
            return self.industry.name
        except Exception as e:
            raise ValueError(f"Error getting industry name: {e}")

    def get_symbol(self) -> str:
        """Get the industry symbol."""
        try:
            return self.industry.symbol
        except Exception as e:
            raise ValueError(f"Error getting industry symbol: {e}")

    def get_ticker(self) -> Any:
        """
        Get the industry as a Ticker object.
        Returns a yfinance Ticker object representing the industry.
        """
        try:
            ticker = self.industry.ticker
            if ticker is None:
                return None
            return _to_dict(ticker.info) if hasattr(ticker, 'info') else ticker
        except Exception as e:
            raise ValueError(f"Error getting industry ticker: {e}")

    def get_overview(self, as_dict: bool = True) -> Any:
        """
        Get the industry overview data.
        Returns overview information as dict.
        """
        try:
            overview = self.industry.overview
            if overview is None or (hasattr(overview, 'empty') and overview.empty):
                return {} if as_dict else None
            return _to_dict(overview) if as_dict else overview
        except Exception as e:
            raise ValueError(f"Error getting industry overview: {e}")

    def get_top_companies(self, as_dict: bool = True) -> Any:
        """
        Get the top companies in the industry.
        Returns DataFrame with top companies data.
        """
        try:
            companies = self.industry.top_companies
            if companies is None or (hasattr(companies, 'empty') and companies.empty):
                return {} if as_dict else None
            return _to_dict(companies) if as_dict else companies
        except Exception as e:
            raise ValueError(f"Error getting top companies: {e}")

    def get_research_reports(self, as_dict: bool = True) -> Any:
        """
        Get research reports for the industry.
        Returns research report data.
        """
        try:
            reports = self.industry.research_reports
            if reports is None or (hasattr(reports, 'empty') and reports.empty):
                return {} if as_dict else None
            return _to_dict(reports) if as_dict else reports
        except Exception as e:
            raise ValueError(f"Error getting research reports: {e}")

    # ===== INDUSTRY-SPECIFIC INFORMATION =====

    def get_sector_key(self) -> str:
        """Get the parent sector key."""
        try:
            return self.industry.sector_key
        except Exception as e:
            raise ValueError(f"Error getting sector key: {e}")

    def get_sector_name(self) -> str:
        """Get the parent sector name."""
        try:
            return self.industry.sector_name
        except Exception as e:
            raise ValueError(f"Error getting sector name: {e}")

    def get_top_performing_companies(self, as_dict: bool = True) -> Any:
        """
        Get top performing companies in the industry.
        Returns DataFrame with top performing company data.
        """
        try:
            companies = self.industry.top_performing_companies
            if companies is None or (hasattr(companies, 'empty') and companies.empty):
                return {} if as_dict else None
            return _to_dict(companies) if as_dict else companies
        except Exception as e:
            raise ValueError(f"Error getting top performing companies: {e}")

    def get_top_growth_companies(self, as_dict: bool = True) -> Any:
        """
        Get top growth companies in the industry.
        Returns DataFrame with top growth company data.
        """
        try:
            companies = self.industry.top_growth_companies
            if companies is None or (hasattr(companies, 'empty') and companies.empty):
                return {} if as_dict else None
            return _to_dict(companies) if as_dict else companies
        except Exception as e:
            raise ValueError(f"Error getting top growth companies: {e}")

    # ===== GENERIC CALL METHOD =====

    def call(self, name: str, *args, **kwargs) -> Any:
        """
        Call an arbitrary method or access a property on the underlying Industry object.
        
        Args:
            name: Attribute or method name
            *args, **kwargs: Arguments to pass if calling a method
        
        Returns:
            Result converted to dict if possible
        """
        if not hasattr(self.industry, name):
            raise AttributeError(f"Industry '{self.industry_key}' has no attribute '{name}'")
        
        attr = getattr(self.industry, name)
        res = attr(*args, **kwargs) if callable(attr) else attr
        return _to_dict(res)
