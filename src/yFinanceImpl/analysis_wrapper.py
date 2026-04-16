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


class AnalysisWrapper:
    """Lightweight wrapper around yfinance.Ticker analysis and holdings data
    exposing analysis and holdings data as plain functions returning 
    JSON-serializable structures where possible.
    
    Covers two main categories:
    - Analysis: recommendations, earnings estimates, eps trends, revenue estimates, etc.
    - Holdings: insider transactions, major holders, institutional holders, etc.
    """

    def __init__(self, ticker: str, session: Optional[Any] = None, timeout: int = 100):
        """
        Initialize AnalysisWrapper with a ticker symbol.
        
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

    # ===== ANALYSIS: RECOMMENDATIONS & SENTIMENT =====

    def get_recommendations(self, as_dict: bool = True) -> Any:
        """
        Get analyst recommendations (Buy, Hold, Sell, etc.).
        Returns DataFrame with columns: period, strongBuy, buy, hold, sell, strongSell.
        """
        try:
            recommendations = self.ticker.recommendations
            if recommendations is None or recommendations.empty:
                return {} if as_dict else None
            return _to_dict(recommendations) if as_dict else recommendations
        except Exception as e:
            raise ValueError(f"Error getting recommendations for '{self.ticker_symbol}': {e}")

    def get_recommendations_summary(self, as_dict: bool = True) -> Any:
        """
        Get summary of analyst recommendations (aggregated).
        Returns aggregated recommendation summary.
        """
        try:
            rec_summary = self.ticker.recommendations_summary
            if rec_summary is None or rec_summary.empty:
                return {} if as_dict else None
            return _to_dict(rec_summary) if as_dict else rec_summary
        except Exception as e:
            raise ValueError(f"Error getting recommendations summary for '{self.ticker_symbol}': {e}")

    def get_upgrades_downgrades(self, as_dict: bool = True) -> Any:
        """
        Get grade upgrades and downgrades history.
        Returns DataFrame with columns: firm, toGrade, fromGrade, action.
        Index: date of grade change.
        """
        try:
            upgrades = self.ticker.upgrades_downgrades
            if upgrades is None or upgrades.empty:
                return {} if as_dict else None
            return _to_dict(upgrades) if as_dict else upgrades
        except Exception as e:
            raise ValueError(f"Error getting upgrades/downgrades for '{self.ticker_symbol}': {e}")

    # ===== ANALYSIS: SUSTAINABILITY =====

    def get_sustainability(self, as_dict: bool = True) -> Any:
        """
        Get sustainability and ESG (Environmental, Social, Governance) scores.
        Returns sustainability metrics.
        """
        try:
            sustainability = self.ticker.sustainability
            if sustainability is None or sustainability.empty:
                return {} if as_dict else None
            return _to_dict(sustainability) if as_dict else sustainability
        except Exception as e:
            raise ValueError(f"Error getting sustainability for '{self.ticker_symbol}': {e}")

    # ===== ANALYSIS: PRICE TARGETS & EARNINGS ESTIMATES =====

    def get_analyst_price_targets(self) -> Dict[str, Any]:
        """
        Get analyst price targets.
        Returns dict with keys: current, low, high, mean, median.
        """
        try:
            price_targets = self.ticker.analyst_price_targets
            if price_targets is None:
                return {}
            return _to_dict(price_targets) if isinstance(price_targets, dict) else price_targets
        except Exception as e:
            raise ValueError(f"Error getting analyst price targets for '{self.ticker_symbol}': {e}")

    def get_earnings_estimate(self, as_dict: bool = True) -> Any:
        """
        Get earnings estimates (0q, +1q, 0y, +1y, etc.).
        Returns DataFrame with columns: numberOfAnalysts, avg, low, high, yearAgoEps, growth.
        """
        try:
            earnings_est = self.ticker.earnings_estimate
            if earnings_est is None or earnings_est.empty:
                return {} if as_dict else None
            return _to_dict(earnings_est) if as_dict else earnings_est
        except Exception as e:
            raise ValueError(f"Error getting earnings estimate for '{self.ticker_symbol}': {e}")

    def get_revenue_estimate(self, as_dict: bool = True) -> Any:
        """
        Get revenue (sales) estimates (0q, +1q, 0y, +1y, etc.).
        Returns DataFrame with columns: numberOfAnalysts, avg, low, high, yearAgoRevenue, growth.
        """
        try:
            revenue_est = self.ticker.revenue_estimate
            if revenue_est is None or revenue_est.empty:
                return {} if as_dict else None
            return _to_dict(revenue_est) if as_dict else revenue_est
        except Exception as e:
            raise ValueError(f"Error getting revenue estimate for '{self.ticker_symbol}': {e}")

    # ===== ANALYSIS: EARNINGS HISTORY & TRENDS =====

    def get_earnings_history(self, as_dict: bool = True) -> Any:
        """
        Get past earnings history.
        Returns DataFrame with columns: epsEstimate, epsActual, epsDifference, surprisePercent.
        Index: pd.DatetimeIndex of earnings dates.
        """
        try:
            earnings_hist = self.ticker.earnings_history
            if earnings_hist is None or earnings_hist.empty:
                return {} if as_dict else None
            return _to_dict(earnings_hist) if as_dict else earnings_hist
        except Exception as e:
            raise ValueError(f"Error getting earnings history for '{self.ticker_symbol}': {e}")

    def get_eps_trend(self, as_dict: bool = True) -> Any:
        """
        Get EPS (earnings per share) trends over time.
        Returns DataFrame with columns: current, 7daysAgo, 30daysAgo, 60daysAgo, 90daysAgo.
        Index: 0q, +1q, 0y, +1y, etc.
        """
        try:
            eps_trend = self.ticker.eps_trend
            if eps_trend is None or eps_trend.empty:
                return {} if as_dict else None
            return _to_dict(eps_trend) if as_dict else eps_trend
        except Exception as e:
            raise ValueError(f"Error getting EPS trend for '{self.ticker_symbol}': {e}")

    def get_eps_revisions(self, as_dict: bool = True) -> Any:
        """
        Get EPS estimate revision counts.
        Returns DataFrame with columns: upLast7days, upLast30days, downLast7days, downLast30days.
        Index: 0q, +1q, 0y, +1y, etc.
        """
        try:
            eps_rev = self.ticker.eps_revisions
            if eps_rev is None or eps_rev.empty:
                return {} if as_dict else None
            return _to_dict(eps_rev) if as_dict else eps_rev
        except Exception as e:
            raise ValueError(f"Error getting EPS revisions for '{self.ticker_symbol}': {e}")

    # ===== ANALYSIS: GROWTH ESTIMATES =====

    def get_growth_estimates(self, as_dict: bool = True) -> Any:
        """
        Get growth rate estimates.
        Returns DataFrame with columns: stock, industry, sector, index.
        Index: 0q, +1q, 0y, +1y, +5y, -5y, etc.
        """
        try:
            growth_est = self.ticker.growth_estimates
            if growth_est is None or growth_est.empty:
                return {} if as_dict else None
            return _to_dict(growth_est) if as_dict else growth_est
        except Exception as e:
            raise ValueError(f"Error getting growth estimates for '{self.ticker_symbol}': {e}")

    # ===== HOLDINGS: INSIDERS =====

    def get_insider_purchases(self, as_dict: bool = True) -> Any:
        """
        Get insider purchase transactions.
        Returns DataFrame with insider purchase data.
        """
        try:
            insider_purch = self.ticker.insider_purchases
            if insider_purch is None or insider_purch.empty:
                return {} if as_dict else None
            return _to_dict(insider_purch) if as_dict else insider_purch
        except Exception as e:
            raise ValueError(f"Error getting insider purchases for '{self.ticker_symbol}': {e}")

    def get_insider_transactions(self, as_dict: bool = True) -> Any:
        """
        Get all insider transactions (buy/sell/etc.).
        Returns DataFrame with insider transaction data.
        """
        try:
            insider_trans = self.ticker.insider_transactions
            if insider_trans is None or insider_trans.empty:
                return {} if as_dict else None
            return _to_dict(insider_trans) if as_dict else insider_trans
        except Exception as e:
            raise ValueError(f"Error getting insider transactions for '{self.ticker_symbol}': {e}")

    def get_insider_roster_holders(self, as_dict: bool = True) -> Any:
        """
        Get list of insider roster holders (company officers, directors, etc.).
        Returns DataFrame with insider roster data.
        """
        try:
            insider_roster = self.ticker.insider_roster_holders
            if insider_roster is None or insider_roster.empty:
                return {} if as_dict else None
            return _to_dict(insider_roster) if as_dict else insider_roster
        except Exception as e:
            raise ValueError(f"Error getting insider roster holders for '{self.ticker_symbol}': {e}")

    # ===== HOLDINGS: MAJOR HOLDERS =====

    def get_major_holders(self, as_dict: bool = True) -> Any:
        """
        Get major shareholders breakdown (individuals, institutions, insiders, etc.).
        Returns DataFrame with major holder percentages.
        """
        try:
            major_holders = self.ticker.major_holders
            if major_holders is None or major_holders.empty:
                return {} if as_dict else None
            return _to_dict(major_holders) if as_dict else major_holders
        except Exception as e:
            raise ValueError(f"Error getting major holders for '{self.ticker_symbol}': {e}")

    def get_institutional_holders(self, as_dict: bool = True) -> Any:
        """
        Get institutional shareholders (mutual funds, pensions, etc.).
        Returns DataFrame with institutional holder data.
        """
        try:
            inst_holders = self.ticker.institutional_holders
            if inst_holders is None or inst_holders.empty:
                return {} if as_dict else None
            return _to_dict(inst_holders) if as_dict else inst_holders
        except Exception as e:
            raise ValueError(f"Error getting institutional holders for '{self.ticker_symbol}': {e}")

    def get_mutualfund_holders(self, as_dict: bool = True) -> Any:
        """
        Get mutual fund holders of the stock.
        Returns DataFrame with mutual fund holder data.
        """
        try:
            mf_holders = self.ticker.mutualfund_holders
            if mf_holders is None or mf_holders.empty:
                return {} if as_dict else None
            return _to_dict(mf_holders) if as_dict else mf_holders
        except Exception as e:
            raise ValueError(f"Error getting mutual fund holders for '{self.ticker_symbol}': {e}")

    # ===== HOLDINGS: FUNDS =====

    def get_funds_data(self) -> Any:
        """
        Get funds holdings data (FundsData object).
        Returns funds data structure.
        """
        try:
            funds = self.ticker.funds_data
            if funds is None:
                return {}
            return _to_dict(funds)
        except Exception as e:
            raise ValueError(f"Error getting funds data for '{self.ticker_symbol}': {e}")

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
