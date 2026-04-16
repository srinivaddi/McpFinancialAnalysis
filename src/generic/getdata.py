from abc import ABC, abstractmethod

class getdata(ABC):
    # Abstract base class for data retrieval. Defines the interface for fetching various types of financial data for a ticker.
    @abstractmethod
    def get_stock_price(self, ticker):
        pass  

    @abstractmethod
    def get_stock_info(self, ticker):
        pass 

    @abstractmethod
    def get_ticker_calendar(self, ticker):
        pass
    
    @abstractmethod
    def get_analyst_price_targets(self, ticker):
        pass

    @abstractmethod
    def get_quarterly_income_stmt(self, ticker, as_dict: bool = True):
        pass
    
    @abstractmethod
    def history(self, ticker, *args, **kwargs):
        pass

    @abstractmethod
    def get_dividends(self, ticker, period=None):
        pass

    @abstractmethod
    def get_splits(self, ticker, period=None):
        pass

    @abstractmethod
    def get_actions_wrapper(self, ticker):
        pass

    @abstractmethod
    def get_info_wrapper(self, ticker):
        pass

    @abstractmethod
    def get_fast_info_wrapper(self, ticker):
        pass

    @abstractmethod
    def get_news_wrapper(self, ticker, count: int = 10, tab: str = 'news'):
        pass

    @abstractmethod
    def get_isin_wrapper(self, ticker):
        pass

    @abstractmethod
    def call_ticker(self, ticker, name: str, *args, **kwargs):
        pass
    
    # Abstract base class for data retrieval. Defines the interface for fetching various types of financial data for a market.
    # @abstractmethod
    # def get_market_locations(self, market):
    #     pass

    @abstractmethod
    def get_market_status(self, market):
        pass

    @abstractmethod
    def get_market_summary(self, market):
        pass

    @abstractmethod
    def get_market_info(self, market):
        pass

    @abstractmethod
    def get_market_quotes(self, market):
        pass

    @abstractmethod
    def get_market_indices(self, market):
        pass

    @abstractmethod
    def call_market(self, market, name: str, *args, **kwargs):
        pass

    @abstractmethod
    def get_available_markets(self):
        pass

    @abstractmethod
    def is_valid_market(self, market: str):
        pass   

    # Calendar methods
    @abstractmethod
    def get_earnings_calendar(self, start=None, end=None, **kwargs):
        pass

    @abstractmethod
    def get_ipo_calendar(self, start=None, end=None, **kwargs):
        pass

    @abstractmethod
    def get_splits_calendar(self, start=None, end=None, **kwargs):
        pass

    @abstractmethod
    def get_economic_events_calendar(self, start=None, end=None, **kwargs):
        pass

    @abstractmethod
    def get_all_calendars(self, start=None, end=None):
        pass

    @abstractmethod
    def get_earnings(self, start=None, end=None):
        pass

    @abstractmethod
    def get_ipo(self, start=None, end=None):
        pass

    @abstractmethod
    def get_economic_events(self, start=None, end=None):
        pass

    @abstractmethod
    def call_calendar(self, name: str, start=None, end=None, *args, **kwargs):
        pass

    # Financials methods
    @abstractmethod
    def get_income_stmt(self, ticker, as_dict: bool = True, pretty: bool = False, freq: str = 'yearly'):
        pass

    @abstractmethod
    def get_quarterly_balance_sheet(self, ticker, as_dict: bool = True):
        pass

    @abstractmethod
    def get_balance_sheet(self, ticker, as_dict: bool = True, pretty: bool = False, freq: str = 'yearly'):
        pass

    @abstractmethod
    def get_cashflow(self, ticker, as_dict: bool = True, pretty: bool = False, freq: str = 'yearly'):
        pass

    @abstractmethod
    def get_quarterly_cashflow(self, ticker, as_dict: bool = True):
        pass

    @abstractmethod
    def get_ttm_cashflow(self, ticker):
        pass

    @abstractmethod
    def get_ttm_income_stmt(self, ticker):
        pass

    @abstractmethod
    def get_earnings_financial_data(self, ticker, as_dict: bool = True, freq: str = 'yearly'):
        pass

    @abstractmethod
    def get_quarterly_earnings(self, ticker, as_dict: bool = True):
        pass

    @abstractmethod
    def get_earnings_dates(self, ticker, limit=None, offset: int = 0):
        pass

    @abstractmethod
    def get_sec_filings(self, ticker):
        pass

    @abstractmethod
    def get_all_financials(self, ticker):
        pass

    @abstractmethod
    def call_financials(self, ticker, name: str, *args, **kwargs):
        pass

    # Analysis methods - Recommendations & Sentiment
    @abstractmethod
    def get_recommendations(self, ticker, as_dict: bool = True):
        pass

    @abstractmethod
    def get_recommendations_summary(self, ticker, as_dict: bool = True):
        pass

    @abstractmethod
    def get_upgrades_downgrades(self, ticker, as_dict: bool = True):
        pass

    # Analysis methods - Sustainability
    @abstractmethod
    def get_sustainability(self, ticker, as_dict: bool = True):
        pass

    # Analysis methods - Price Targets & Estimates
    @abstractmethod
    def get_analyst_price_targets_analysis(self, ticker):
        pass

    @abstractmethod
    def get_earnings_estimate(self, ticker, as_dict: bool = True):
        pass

    @abstractmethod
    def get_revenue_estimate(self, ticker, as_dict: bool = True):
        pass

    # Analysis methods - Earnings History & Trends
    @abstractmethod
    def get_earnings_history(self, ticker, as_dict: bool = True):
        pass

    @abstractmethod
    def get_eps_trend(self, ticker, as_dict: bool = True):
        pass

    @abstractmethod
    def get_eps_revisions(self, ticker, as_dict: bool = True):
        pass

    # Analysis methods - Growth Estimates
    @abstractmethod
    def get_growth_estimates(self, ticker, as_dict: bool = True):
        pass

    # Holdings methods - Insiders
    @abstractmethod
    def get_insider_purchases(self, ticker, as_dict: bool = True):
        pass

    @abstractmethod
    def get_insider_transactions(self, ticker, as_dict: bool = True):
        pass

    @abstractmethod
    def get_insider_roster_holders(self, ticker, as_dict: bool = True):
        pass

    # Holdings methods - Major Holders
    @abstractmethod
    def get_major_holders(self, ticker, as_dict: bool = True):
        pass

    @abstractmethod
    def get_institutional_holders(self, ticker, as_dict: bool = True):
        pass

    @abstractmethod
    def get_mutualfund_holders(self, ticker, as_dict: bool = True):
        pass

    # Holdings methods - Funds
    @abstractmethod
    def get_funds_data(self, ticker):
        pass

    @abstractmethod
    def call_analysis(self, ticker, name: str, *args, **kwargs):
        pass

    # Sector methods - Common Information
    @abstractmethod
    def get_sector_key(self, sector_key):
        pass

    @abstractmethod
    def get_sector_name(self, sector_key):
        pass

    @abstractmethod
    def get_sector_symbol(self, sector_key):
        pass

    @abstractmethod
    def get_sector_ticker(self, sector_key):
        pass

    @abstractmethod
    def get_sector_overview(self, sector_key, as_dict: bool = True):
        pass

    @abstractmethod
    def get_sector_top_companies(self, sector_key, as_dict: bool = True):
        pass

    @abstractmethod
    def get_sector_research_reports(self, sector_key, as_dict: bool = True):
        pass

    # Sector methods - Sector-Specific Information
    @abstractmethod
    def get_sector_top_etfs(self, sector_key, as_dict: bool = True):
        pass

    @abstractmethod
    def get_sector_top_mutual_funds(self, sector_key, as_dict: bool = True):
        pass

    @abstractmethod
    def get_sector_industries(self, sector_key, as_dict: bool = True):
        pass

    @abstractmethod
    def call_sector(self, sector_key, name: str, *args, **kwargs):
        pass

    @abstractmethod
    def get_available_sectors(self):
        pass

    @abstractmethod
    def is_valid_sector(self, sector_key: str):
        pass

    # Industry methods - Common Information
    @abstractmethod
    def get_industry_key(self, industry_key):
        pass

    @abstractmethod
    def get_industry_name(self, industry_key):
        pass

    @abstractmethod
    def get_industry_symbol(self, industry_key):
        pass

    @abstractmethod
    def get_industry_ticker(self, industry_key):
        pass

    @abstractmethod
    def get_industry_overview(self, industry_key, as_dict: bool = True):
        pass

    @abstractmethod
    def get_industry_top_companies(self, industry_key, as_dict: bool = True):
        pass

    @abstractmethod
    def get_industry_research_reports(self, industry_key, as_dict: bool = True):
        pass

    # Industry methods - Industry-Specific Information
    @abstractmethod
    def get_industry_sector_key(self, industry_key):
        pass

    @abstractmethod
    def get_industry_sector_name(self, industry_key):
        pass

    @abstractmethod
    def get_industry_top_performing_companies(self, industry_key, as_dict: bool = True):
        pass

    @abstractmethod
    def get_industry_top_growth_companies(self, industry_key, as_dict: bool = True):
        pass

    @abstractmethod
    def call_industry(self, industry_key, name: str, *args, **kwargs):
        pass

    # FundsData methods - Metadata
    @abstractmethod
    def get_funds_quote_type(self, ticker):
        pass

    @abstractmethod
    def get_funds_description(self, ticker):
        pass

    # FundsData methods - Overview & Operations
    @abstractmethod
    def get_funds_overview(self, ticker, as_dict: bool = True):
        pass

    @abstractmethod
    def get_funds_operations(self, ticker, as_dict: bool = True):
        pass

    # FundsData methods - Asset Allocation
    @abstractmethod
    def get_funds_asset_classes(self, ticker, as_dict: bool = True):
        pass

    @abstractmethod
    def get_funds_sector_weightings(self, ticker, as_dict: bool = True):
        pass

    # FundsData methods - Holdings
    @abstractmethod
    def get_funds_top_holdings(self, ticker, as_dict: bool = True):
        pass

    @abstractmethod
    def get_funds_equity_holdings(self, ticker, as_dict: bool = True):
        pass

    @abstractmethod
    def get_funds_bond_holdings(self, ticker, as_dict: bool = True):
        pass

    # FundsData methods - Bond Information
    @abstractmethod
    def get_funds_bond_ratings(self, ticker, as_dict: bool = True):
        pass

    @abstractmethod
    def call_funddata(self, ticker, name: str, *args, **kwargs):
        pass

    # PriceHistory methods - Price History Data
    @abstractmethod
    def get_price_history(self, ticker, period=None, interval='1d', start=None, end=None, 
                         prepost=False, actions=True, auto_adjust=True, back_adjust=False, 
                         repair=False, keepna=False, rounding=False, as_dict=True):
        pass

    # PriceHistory methods - Corporate Actions
    @abstractmethod
    def get_price_history_dividends(self, ticker, period='max', as_dict=True):
        pass

    @abstractmethod
    def get_price_history_splits(self, ticker, period='max', as_dict=True):
        pass

    @abstractmethod
    def get_price_history_actions(self, ticker, period='max', as_dict=True):
        pass

    @abstractmethod
    def get_price_history_capital_gains(self, ticker, period='max', as_dict=True):
        pass

    # PriceHistory methods - Metadata
    @abstractmethod
    def get_price_history_metadata(self, ticker):
        pass

    # PriceHistory methods - Convenience Methods
    @abstractmethod
    def get_price_last_trading_day(self, ticker, as_dict=True):
        pass

    @abstractmethod
    def get_price_last_week(self, ticker, as_dict=True):
        pass

    @abstractmethod
    def get_price_last_month(self, ticker, as_dict=True):
        pass

    @abstractmethod
    def get_price_last_quarter(self, ticker, as_dict=True):
        pass

    @abstractmethod
    def get_price_last_year(self, ticker, as_dict=True):
        pass

    @abstractmethod
    def get_price_five_years(self, ticker, as_dict=True):
        pass

    @abstractmethod
    def get_price_ten_years(self, ticker, as_dict=True):
        pass

    @abstractmethod
    def get_price_all_time(self, ticker, as_dict=True):
        pass

    @abstractmethod
    def get_price_intraday(self, ticker, period='1mo', interval='1h', as_dict=True):
        pass

    @abstractmethod
    def call_pricehistory(self, ticker, name: str, *args, **kwargs):
        pass
