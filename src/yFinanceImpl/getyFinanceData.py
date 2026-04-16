from generic.getdata import getdata
from yFinanceImpl.stock_wrappers import TickerWrapper
from yFinanceImpl.market_wrapper import MarketWrapper
from yFinanceImpl.calendar_wrapper import CalendarWrapper
from yFinanceImpl.financials_wrapper import FinancialsWrapper
from yFinanceImpl.analysis_wrapper import AnalysisWrapper
from yFinanceImpl.sector_wrapper import SectorWrapper, IndustryWrapper
from yFinanceImpl.funddata_wrapper import FundsDataWrapper
from yFinanceImpl.pricehistory_wrapper import PriceHistoryWrapper
from datetime import datetime

class getyFinanceData(getdata):
    # Concrete implementation of the getdata interface using yFinance to fetch financial data for stocks.
    def get_stock_price(self, ticker):
        return TickerWrapper(ticker).get_stock_price()
    
    def get_stock_info(self, ticker):
        return TickerWrapper(ticker).info()
    
    def get_ticker_calendar(self, ticker):
        return TickerWrapper(ticker).calendar()
    
    def get_analyst_price_targets(self, ticker  ):
        return TickerWrapper(ticker).analyst_price_targets()
    
    def get_quarterly_income_stmt(self, ticker, as_dict: bool = True):
        return FinancialsWrapper(ticker).quarterly_income_stmt(as_dict=as_dict)

    def history(self, ticker, *args, **kwargs):
        return TickerWrapper(ticker).history(*args, **kwargs)

    def get_dividends(self, ticker, period=None):
        return TickerWrapper(ticker).dividends(period)

    def get_splits(self, ticker, period=None):
        return TickerWrapper(ticker).splits(period)

    def get_actions_wrapper(self, ticker):
        return TickerWrapper(ticker).actions()

    def get_info_wrapper(self, ticker):
        return TickerWrapper(ticker).info()

    def get_fast_info_wrapper(self, ticker):
        return TickerWrapper(ticker).fast_info()

    def get_news_wrapper(self, ticker, count: int = 10, tab: str = 'news'):
        return TickerWrapper(ticker).news(count=count, tab=tab)

    def get_isin_wrapper(self, ticker):
        return TickerWrapper(ticker).isin()

    def call_ticker(self, ticker, name: str, *args, **kwargs):
        return TickerWrapper(ticker).call(name, *args, **kwargs)
    
    # Concrete implementation of the getdata interface using yFinance to fetch financial data for markets.
    # def get_market_locations(self, market):
    #     return get_market_locations(market)

    def get_market_status(self, market):
        return MarketWrapper(market).status()

    def get_market_summary(self, market):
        return MarketWrapper(market).summary()

    def get_market_info(self, market):
        return MarketWrapper(market).info()

    def get_market_quotes(self, market):
        return MarketWrapper(market).quotes()

    def get_market_indices(self, market):
        return MarketWrapper(market).indices()

    def call_market(self, market, name: str, *args, **kwargs):
        return MarketWrapper(market).call(name, *args, **kwargs)

    def get_available_markets(self):
        return MarketWrapper.get_available_markets()

    def is_valid_market(self, market: str):
        return MarketWrapper.validate_market(market)

    # Calendar methods
    def get_earnings_calendar(self, start=None, end=None, **kwargs):
        return CalendarWrapper(start=start, end=end).earnings_calendar(**kwargs)

    def get_ipo_calendar(self, start=None, end=None, **kwargs):
        return CalendarWrapper(start=start, end=end).ipo_calendar(**kwargs)

    def get_splits_calendar(self, start=None, end=None, **kwargs):
        return CalendarWrapper(start=start, end=end).splits_calendar(**kwargs)

    def get_economic_events_calendar(self, start=None, end=None, **kwargs):
        return CalendarWrapper(start=start, end=end).economic_events_calendar(**kwargs)

    def get_all_calendars(self, start=None, end=None):
        return CalendarWrapper(start=start, end=end).all_calendars()

    def get_earnings(self, start=None, end=None):
        return CalendarWrapper(start=start, end=end).get_earnings()

    def get_ipo(self, start=None, end=None):
        return CalendarWrapper(start=start, end=end).get_ipo()

    def get_economic_events(self, start=None, end=None):
        return CalendarWrapper(start=start, end=end).get_economic_events()

    def call_calendar(self, name: str, start=None, end=None, *args, **kwargs):
        return CalendarWrapper(start=start, end=end).call(name, *args, **kwargs)

    # Financials methods
    def get_income_stmt(self, ticker, as_dict: bool = True, pretty: bool = False, freq: str = 'yearly'):
        return FinancialsWrapper(ticker).income_stmt(as_dict=as_dict, pretty=pretty, freq=freq)

    def get_quarterly_balance_sheet(self, ticker, as_dict: bool = True):
        return FinancialsWrapper(ticker).quarterly_balance_sheet(as_dict=as_dict)

    def get_balance_sheet(self, ticker, as_dict: bool = True, pretty: bool = False, freq: str = 'yearly'):
        return FinancialsWrapper(ticker).balance_sheet(as_dict=as_dict, pretty=pretty, freq=freq)

    def get_cashflow(self, ticker, as_dict: bool = True, pretty: bool = False, freq: str = 'yearly'):
        return FinancialsWrapper(ticker).cashflow(as_dict=as_dict, pretty=pretty, freq=freq)

    def get_quarterly_cashflow(self, ticker, as_dict: bool = True):
        return FinancialsWrapper(ticker).quarterly_cashflow(as_dict=as_dict)

    def get_ttm_cashflow(self, ticker):
        return FinancialsWrapper(ticker).ttm_cashflow()

    def get_ttm_income_stmt(self, ticker):
        return FinancialsWrapper(ticker).ttm_income_stmt()

    def get_earnings_financial_data(self, ticker, as_dict: bool = True, freq: str = 'yearly'):
        return FinancialsWrapper(ticker).earnings(as_dict=as_dict, freq=freq)

    def get_quarterly_earnings(self, ticker, as_dict: bool = True):
        return FinancialsWrapper(ticker).quarterly_earnings(as_dict=as_dict)

    def get_earnings_dates(self, ticker, limit=None, offset: int = 0):
        return FinancialsWrapper(ticker).earnings_dates(limit=limit, offset=offset)

    def get_sec_filings(self, ticker):
        return FinancialsWrapper(ticker).sec_filings()

    def get_all_financials(self, ticker):
        return FinancialsWrapper(ticker).all_financials()

    def call_financials(self, ticker, name: str, *args, **kwargs):
        return FinancialsWrapper(ticker).call(name, *args, **kwargs)

    # Analysis methods - Recommendations & Sentiment
    def get_recommendations(self, ticker, as_dict: bool = True):
        return AnalysisWrapper(ticker).get_recommendations(as_dict=as_dict)

    def get_recommendations_summary(self, ticker, as_dict: bool = True):
        return AnalysisWrapper(ticker).get_recommendations_summary(as_dict=as_dict)

    def get_upgrades_downgrades(self, ticker, as_dict: bool = True):
        return AnalysisWrapper(ticker).get_upgrades_downgrades(as_dict=as_dict)

    # Analysis methods - Sustainability
    def get_sustainability(self, ticker, as_dict: bool = True):
        return AnalysisWrapper(ticker).get_sustainability(as_dict=as_dict)

    # Analysis methods - Price Targets & Estimates
    def get_analyst_price_targets_analysis(self, ticker):
        return AnalysisWrapper(ticker).get_analyst_price_targets()

    def get_earnings_estimate(self, ticker, as_dict: bool = True):
        return AnalysisWrapper(ticker).get_earnings_estimate(as_dict=as_dict)

    def get_revenue_estimate(self, ticker, as_dict: bool = True):
        return AnalysisWrapper(ticker).get_revenue_estimate(as_dict=as_dict)

    # Analysis methods - Earnings History & Trends
    def get_earnings_history(self, ticker, as_dict: bool = True):
        return AnalysisWrapper(ticker).get_earnings_history(as_dict=as_dict)

    def get_eps_trend(self, ticker, as_dict: bool = True):
        return AnalysisWrapper(ticker).get_eps_trend(as_dict=as_dict)

    def get_eps_revisions(self, ticker, as_dict: bool = True):
        return AnalysisWrapper(ticker).get_eps_revisions(as_dict=as_dict)

    # Analysis methods - Growth Estimates
    def get_growth_estimates(self, ticker, as_dict: bool = True):
        return AnalysisWrapper(ticker).get_growth_estimates(as_dict=as_dict)

    # Holdings methods - Insiders
    def get_insider_purchases(self, ticker, as_dict: bool = True):
        return AnalysisWrapper(ticker).get_insider_purchases(as_dict=as_dict)

    def get_insider_transactions(self, ticker, as_dict: bool = True):
        return AnalysisWrapper(ticker).get_insider_transactions(as_dict=as_dict)

    def get_insider_roster_holders(self, ticker, as_dict: bool = True):
        return AnalysisWrapper(ticker).get_insider_roster_holders(as_dict=as_dict)

    # Holdings methods - Major Holders
    def get_major_holders(self, ticker, as_dict: bool = True):
        return AnalysisWrapper(ticker).get_major_holders(as_dict=as_dict)

    def get_institutional_holders(self, ticker, as_dict: bool = True):
        return AnalysisWrapper(ticker).get_institutional_holders(as_dict=as_dict)

    def get_mutualfund_holders(self, ticker, as_dict: bool = True):
        return AnalysisWrapper(ticker).get_mutualfund_holders(as_dict=as_dict)

    # Holdings methods - Funds
    def get_funds_data(self, ticker):
        return AnalysisWrapper(ticker).get_funds_data()

    def call_analysis(self, ticker, name: str, *args, **kwargs):
        return AnalysisWrapper(ticker).call(name, *args, **kwargs)

    # Sector methods - Common Information
    def get_sector_key(self, sector_key):
        return SectorWrapper(sector_key).get_key()

    def get_sector_name(self, sector_key):
        return SectorWrapper(sector_key).get_name()

    def get_sector_symbol(self, sector_key):
        return SectorWrapper(sector_key).get_symbol()

    def get_sector_ticker(self, sector_key):
        return SectorWrapper(sector_key).get_ticker()

    def get_sector_overview(self, sector_key, as_dict: bool = True):
        return SectorWrapper(sector_key).get_overview(as_dict=as_dict)

    def get_sector_top_companies(self, sector_key, as_dict: bool = True):
        return SectorWrapper(sector_key).get_top_companies(as_dict=as_dict)

    def get_sector_research_reports(self, sector_key, as_dict: bool = True):
        return SectorWrapper(sector_key).get_research_reports(as_dict=as_dict)

    # Sector methods - Sector-Specific Information
    def get_sector_top_etfs(self, sector_key, as_dict: bool = True):
        return SectorWrapper(sector_key).get_top_etfs(as_dict=as_dict)

    def get_sector_top_mutual_funds(self, sector_key, as_dict: bool = True):
        return SectorWrapper(sector_key).get_top_mutual_funds(as_dict=as_dict)

    def get_sector_industries(self, sector_key, as_dict: bool = True):
        return SectorWrapper(sector_key).get_industries(as_dict=as_dict)

    def call_sector(self, sector_key, name: str, *args, **kwargs):
        return SectorWrapper(sector_key).call(name, *args, **kwargs)

    def get_available_sectors(self):
        return SectorWrapper.get_available_sectors()

    def is_valid_sector(self, sector_key: str):
        return SectorWrapper.validate_sector(sector_key)

    # Industry methods - Common Information
    def get_industry_key(self, industry_key):
        return IndustryWrapper(industry_key).get_key()

    def get_industry_name(self, industry_key):
        return IndustryWrapper(industry_key).get_name()

    def get_industry_symbol(self, industry_key):
        return IndustryWrapper(industry_key).get_symbol()

    def get_industry_ticker(self, industry_key):
        return IndustryWrapper(industry_key).get_ticker()

    def get_industry_overview(self, industry_key, as_dict: bool = True):
        return IndustryWrapper(industry_key).get_overview(as_dict=as_dict)

    def get_industry_top_companies(self, industry_key, as_dict: bool = True):
        return IndustryWrapper(industry_key).get_top_companies(as_dict=as_dict)

    def get_industry_research_reports(self, industry_key, as_dict: bool = True):
        return IndustryWrapper(industry_key).get_research_reports(as_dict=as_dict)

    # Industry methods - Industry-Specific Information
    def get_industry_sector_key(self, industry_key):
        return IndustryWrapper(industry_key).get_sector_key()

    def get_industry_sector_name(self, industry_key):
        return IndustryWrapper(industry_key).get_sector_name()

    def get_industry_top_performing_companies(self, industry_key, as_dict: bool = True):
        return IndustryWrapper(industry_key).get_top_performing_companies(as_dict=as_dict)

    def get_industry_top_growth_companies(self, industry_key, as_dict: bool = True):
        return IndustryWrapper(industry_key).get_top_growth_companies(as_dict=as_dict)

    def call_industry(self, industry_key, name: str, *args, **kwargs):
        return IndustryWrapper(industry_key).call(name, *args, **kwargs)

    # FundsData methods - Metadata
    def get_funds_quote_type(self, ticker):
        return FundsDataWrapper(ticker).quote_type()

    def get_funds_description(self, ticker):
        return FundsDataWrapper(ticker).get_description()

    # FundsData methods - Overview & Operations
    def get_funds_overview(self, ticker, as_dict: bool = True):
        return FundsDataWrapper(ticker).get_fund_overview(as_dict=as_dict)

    def get_funds_operations(self, ticker, as_dict: bool = True):
        return FundsDataWrapper(ticker).get_fund_operations(as_dict=as_dict)

    # FundsData methods - Asset Allocation
    def get_funds_asset_classes(self, ticker, as_dict: bool = True):
        return FundsDataWrapper(ticker).get_asset_classes(as_dict=as_dict)

    def get_funds_sector_weightings(self, ticker, as_dict: bool = True):
        return FundsDataWrapper(ticker).get_sector_weightings(as_dict=as_dict)

    # FundsData methods - Holdings
    def get_funds_top_holdings(self, ticker, as_dict: bool = True):
        return FundsDataWrapper(ticker).get_top_holdings(as_dict=as_dict)

    def get_funds_equity_holdings(self, ticker, as_dict: bool = True):
        return FundsDataWrapper(ticker).get_equity_holdings(as_dict=as_dict)

    def get_funds_bond_holdings(self, ticker, as_dict: bool = True):
        return FundsDataWrapper(ticker).get_bond_holdings(as_dict=as_dict)

    # FundsData methods - Bond Information
    def get_funds_bond_ratings(self, ticker, as_dict: bool = True):
        return FundsDataWrapper(ticker).get_bond_ratings(as_dict=as_dict)

    def call_funddata(self, ticker, name: str, *args, **kwargs):
        return FundsDataWrapper(ticker).call(name, *args, **kwargs)

    # PriceHistory methods - Price History Data
    def get_price_history(self, ticker, period=None, interval='1d', start=None, end=None, 
                         prepost=False, actions=True, auto_adjust=True, back_adjust=False, 
                         repair=False, keepna=False, rounding=False, as_dict=True):
        return PriceHistoryWrapper(ticker).history(
            period=period, interval=interval, start=start, end=end,
            prepost=prepost, actions=actions, auto_adjust=auto_adjust, back_adjust=back_adjust,
            repair=repair, keepna=keepna, rounding=rounding, as_dict=as_dict
        )

    # PriceHistory methods - Corporate Actions
    def get_price_history_dividends(self, ticker, period='max', as_dict=True):
        return PriceHistoryWrapper(ticker).get_dividends(period=period, as_dict=as_dict)

    def get_price_history_splits(self, ticker, period='max', as_dict=True):
        return PriceHistoryWrapper(ticker).get_splits(period=period, as_dict=as_dict)

    def get_price_history_actions(self, ticker, period='max', as_dict=True):
        return PriceHistoryWrapper(ticker).get_actions(period=period, as_dict=as_dict)

    def get_price_history_capital_gains(self, ticker, period='max', as_dict=True):
        return PriceHistoryWrapper(ticker).get_capital_gains(period=period, as_dict=as_dict)

    # PriceHistory methods - Metadata
    def get_price_history_metadata(self, ticker):
        return PriceHistoryWrapper(ticker).get_history_metadata()

    # PriceHistory methods - Convenience Methods
    def get_price_last_trading_day(self, ticker, as_dict=True):
        return PriceHistoryWrapper(ticker).get_last_trading_day(as_dict=as_dict)

    def get_price_last_week(self, ticker, as_dict=True):
        return PriceHistoryWrapper(ticker).get_last_week(as_dict=as_dict)

    def get_price_last_month(self, ticker, as_dict=True):
        return PriceHistoryWrapper(ticker).get_last_month(as_dict=as_dict)

    def get_price_last_quarter(self, ticker, as_dict=True):
        return PriceHistoryWrapper(ticker).get_last_quarter(as_dict=as_dict)

    def get_price_last_year(self, ticker, as_dict=True):
        return PriceHistoryWrapper(ticker).get_last_year(as_dict=as_dict)

    def get_price_five_years(self, ticker, as_dict=True):
        return PriceHistoryWrapper(ticker).get_five_years(as_dict=as_dict)

    def get_price_ten_years(self, ticker, as_dict=True):
        return PriceHistoryWrapper(ticker).get_ten_years(as_dict=as_dict)

    def get_price_all_time(self, ticker, as_dict=True):
        return PriceHistoryWrapper(ticker).get_all_time(as_dict=as_dict)

    def get_price_intraday(self, ticker, period='1mo', interval='1h', as_dict=True):
        return PriceHistoryWrapper(ticker).get_intraday(period=period, interval=interval, as_dict=as_dict)

    def call_pricehistory(self, ticker, name: str, *args, **kwargs):
        return PriceHistoryWrapper(ticker).call(name, *args, **kwargs)