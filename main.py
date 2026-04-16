import yfinance as yf
from yfinance import ticker

from yFinanceImpl.getyFinanceData import getyFinanceData
from fastmcptool.mcp_tools_fastmcp import calculate_risk_metrics, get_available_markets, get_technical_indicators, get_upgrades_downgrades
import inspect

def main():
    print("Hello from mcp-financial-analysis!")

    yfin = getyFinanceData()
    
    ticker = "NVDA"
    period = "2y"
    interval= "1d"
    
    val = yfin.get_stock_price(ticker)
    print(f"Current stock price of {ticker}: {val}")
    
    val = yfin.get_stock_info(ticker)
    print(f"Current stock info of {ticker}: {val}")
    
    val = yfin.get_ticker_calendar(ticker)
    print(f"Current stock calendar of {ticker}: {val}")

    val = yfin.get_analyst_price_targets(ticker)
    print(f"Current stock analyst price targets of {ticker}: {val}")

    val = yfin.get_quarterly_income_stmt(ticker)
    print(f"Current stock quarterly income statement of {ticker}: {val}")

    val = yfin.get_dividends(ticker)
    print(f"Current stock dividends of {ticker}: {val}")

    val = yfin.history(ticker, period, interval)
    print(f"Current stock history of {ticker}: {val}")

    val = yfin.get_splits(ticker)
    print(f"Current stock splits of {ticker} for period {period} and interval {interval}: {val}")

    val = yfin.get_actions_wrapper(ticker)
    print(f"Current stock actions of {ticker}: {val}")    

    val = yfin.get_info_wrapper(ticker)
    print(f"Current stock info of {ticker}: {val}")    

    val = yfin.get_fast_info_wrapper(ticker)
    print(f"Current stock fast info of {ticker}: {val}")    

    val = yfin.get_news_wrapper(ticker)
    print(f"Current stock news of {ticker}: {val}")    

    val = yfin.get_isin_wrapper(ticker)
    print(f"Current stock isin of {ticker}: {val}")    

    val = yfin.call_ticker(ticker, 'balancesheet')
    print(f"Current call ticker of {ticker}: {val}")    

    markets = yfin.get_available_markets()
    print(f"Available markets: {markets}")
    market = next((x for x in markets if x == "US"), None)
    print(f"US markets: {market}")
    
    val = yfin.get_market_status(market)
    print(f"Current market status of {market}: {val}")    

    val = yfin.get_market_summary(market)
    print(f"Current market summary of {market}: {val}")    

    val = yfin.get_market_info(market)
    print(f"Current market info of {market}: {val}")    

    val = yfin.get_market_quotes(market)
    print(f"Current market quotes of {market}: {val}")    

    val = yfin.get_market_indices(market)
    print(f"Current market indices of {market}: {val}")    

    val = yfin.call_market(market, 'status')
    print(f"Current call market of {market} for 'status': {val}")    

    val = yfin.is_valid_market(market)
    print(f"Current is valid market of {market}: {val}")    

    start = "2023-01-01"
    end = "2023-12-31"
    
    kwargs = {
    'market_cap': 100_000_000,
    'filter_most_active': True,
    'limit': 5
    }   

    val = yfin.get_earnings_calendar(start, end, **kwargs)
    print(f"Earnings calendar from start {start} to end {end}: {val}")    

    kwargs = {
    'start': start,
    'end': end,
    'limit': 12,
    'offset': 0,
    'force': False
    }   
   
    val = yfin.get_ipo_calendar(**kwargs)
    print(f"IPO calendar from start {start} to end {end}: {val}")    

    val = yfin.get_splits_calendar(**kwargs)
    print(f"Splits calendar from start {start} to end {end}: {val}")    

    val = yfin.get_economic_events_calendar(**kwargs)
    print(f"Economic events calendar from start {start} to end {end}: {val}")    

    val = yfin.get_all_calendars(start, end)
    print(f"All calendars from start {start} to end {end}: {val}")    

    val = yfin.get_earnings(start, end)
    print(f"All earnings from start {start} to end {end}: {val}")    

    val = yfin.get_ipo(start, end)
    print(f"All IPOs from start {start} to end {end}: {val}")    

    val = yfin.get_economic_events(start, end)
    print(f"All economic events from start {start} to end {end}: {val}")    

    # Possible name are earnings_calendar/economic_events_calendar/ipo_info_calendar/splits_calendar
    val = yfin.call_calendar("earnings_calendar", **kwargs)
    print(f"Earnings events calendar from start {start} to end {end}: {val}")    

    # Frequency possible values 'yearly', 'quarterly', 'trailing'
    val = yfin.get_income_stmt(ticker)
    print(f"Income statement for {ticker} for frequency yearly: {val}")    

    val = yfin.get_quarterly_balance_sheet(ticker)
    print(f"Quarterly balance sheet for {ticker}: {val}")    

    # Frequency possible values 'yearly', 'quarterly', 'trailing'
    val = yfin.get_balance_sheet(ticker)
    print(f"Balance sheet for {ticker}: {val}")    

    # Frequency possible values 'yearly', 'quarterly', 'trailing'
    val = yfin.get_cashflow(ticker)
    print(f"Cash flow for {ticker}: {val}")    

    val = yfin.get_quarterly_cashflow(ticker)
    print(f"Quarterly Cash flow for {ticker}: {val}")    

    val = yfin.get_ttm_cashflow(ticker)
    print(f"TTM Cash flow for {ticker}: {val}")    

    val = yfin.get_ttm_income_stmt(ticker)
    print(f"TTM Income statement for {ticker}: {val}")    

    # Frequency possible values 'yearly', 'quarterly', 'trailing'
    val = yfin.get_earnings_financial_data(ticker)
    print(f"Earnings Financial Data for {ticker}: {val}")    

    val = yfin.get_quarterly_earnings(ticker)
    print(f"Quarterly Earnings for {ticker}: {val}")    

    val = yfin.get_earnings_dates(ticker, limit=5, offset=0)
    print(f"Earnings Dates for {ticker}: {val}")    

    val = yfin.get_sec_filings(ticker)
    print(f"SEC Filings for {ticker}: {val}")    

    val = yfin.get_all_financials(ticker)
    print(f"All Financials for {ticker}: {val}")    

    # Possible name are income_stmt/quarterly_income_stmt/ttm_income_stmt/balance_sheet/quarterly_balance_sheet/cashflow/quarterly_cashflow/earnings/quarterly_earnings/earnings_dates/sec_filings
    val = yfin.call_financials(ticker, "quarterly_income_stmt")
    print(f"All Financials for {ticker}: {val}")    

    val = yfin.get_recommendations(ticker)
    print(f"Recommendations for {ticker}: {val}")    

    val = yfin.get_recommendations_summary(ticker)
    print(f"Recommendations Summary for {ticker}: {val}")    

    val = yfin.get_upgrades_downgrades(ticker)
    print(f"Upgrades/Downgrades for {ticker}: {val}")    

    val = yfin.get_sustainability(ticker)
    print(f"Sustainability for {ticker}: {val}")    

    val = yfin.get_analyst_price_targets_analysis(ticker)
    print(f"Analyst Price Targets Analysis for {ticker}: {val}")    

    val = yfin.get_earnings_estimate(ticker)
    print(f"Earnings Estimate for {ticker}: {val}")    

    val = yfin.get_revenue_estimate(ticker)
    print(f"Revenue Estimate for {ticker}: {val}")    
    
    val = yfin.get_earnings_history(ticker)
    print(f"Earnings History for {ticker}: {val}")    

    val = yfin.get_eps_trend(ticker)
    print(f"EPS Trend for {ticker}: {val}")    

    val = yfin.get_eps_revisions(ticker)
    print(f"EPS Revisions for {ticker}: {val}")    

    val = yfin.get_growth_estimates(ticker)
    print(f"Growth Estimates for {ticker}: {val}")    

    val = yfin.get_insider_purchases(ticker)
    print(f"Insider Purchases for {ticker}: {val}")    

    val = yfin.get_insider_roster_holders(ticker)
    print(f"Insider Roster Holders for {ticker}: {val}")    

    val = yfin.get_major_holders(ticker)
    print(f"Major Holders for {ticker}: {val}")    

    val = yfin.get_institutional_holders(ticker)
    print(f"Institutional Holders for {ticker}: {val}")    

    val = yfin.get_mutualfund_holders(ticker)
    print(f"Mutual Fund Holders for {ticker}: {val}")    

    sectors = yfin.get_available_sectors()
    print(f"Sectors : {sectors}")  
    sector = sectors[0]  # Get the first sector
    print(f"Sector : {sector}")  

    val = yfin.get_funds_data(ticker)
    print(f"Funds Data for {ticker}: {val}")    

    # Possible values info/fast_info/history/history_metadata/news
    val = yfin.call_analysis(ticker, "info")
    print(f"Call Analysis for {ticker}: {val}")    

    val = yfin.get_sector_key(sector)
    print(f"Sector Key for {sector}: {val}")    

    val = yfin.get_sector_name(sector)
    print(f"Sector Name for {sector}: {val}")    

    val = yfin.get_sector_symbol(sector)
    print(f"Sector Symbol for {sector}: {val}")    

    val = yfin.get_sector_ticker(sector)
    print(f"Sector Ticker for {sector}: {val}")    

    val = yfin.get_sector_overview(sector)
    print(f"Sector Overview for {sector}: {val}")    

    val = yfin.get_sector_top_companies(sector)
    print(f"Sector Top Companies for {sector}: {val}")    

    val = yfin.get_sector_research_reports(sector)
    print(f"Sector Research Reports for {sector}: {val}")    

    val = yfin.get_sector_top_etfs(sector)
    print(f"Sector Top ETFs for {sector}: {val}")    

    val = yfin.get_sector_top_mutual_funds(sector)
    print(f"Sector Top Mutual Funds for {sector}: {val}") 

    val = yfin.get_sector_industries(sector)
    print(f"Sector Industries for {sector}: {val}") 

    # Possible values key/name/marketWeight
    val = yfin.call_sector(sector, "key")
    print(f"Sector Industries for {sector}: {val}") 

    val = yfin.is_valid_sector(sector)
    print(f"Sector Validity for {sector}: {val}") 

    # Possible value of industry_key for sector Technology semiconductors/software-infrastructure/software-application/consumer-electronics/information-technology-services/communication-equipment
    industry_key = "semiconductors"
    
    val = yfin.get_industry_key(industry_key)
    print(f"Industry Key for {industry_key}: {val}") 

    val = yfin.get_industry_name(industry_key)
    print(f"Industry Name for {industry_key}: {val}") 

    val = yfin.get_industry_symbol(industry_key)
    print(f"Industry Symbol for {industry_key}: {val}") 

    val = yfin.get_industry_ticker(industry_key)
    print(f"Industry Ticker for {industry_key}: {val}") 

    val = yfin.get_industry_overview(industry_key)
    print(f"Industry Overview for {industry_key}: {val}") 

    val = yfin.get_industry_top_companies(industry_key)
    print(f"Industry Top Companies for {industry_key}: {val}") 

    val = yfin.get_industry_research_reports(industry_key)
    print(f"Industry Research Reports for {industry_key}: {val}") 

    val = yfin.get_industry_sector_key(industry_key)
    print(f"Industry Sector Key for {industry_key}: {val}") 

    val = yfin.get_industry_sector_name(industry_key)
    print(f"Industry Sector Name for {industry_key}: {val}") 

    val = yfin.get_industry_top_performing_companies(industry_key)
    print(f"Industry Top Performing Companies for {industry_key}: {val}") 

    val = yfin.get_industry_top_growth_companies(industry_key)
    print(f"Industry Top Growth Companies for {industry_key}: {val}") 

    # Possible values are key/name/symbol
    val = yfin.call_industry(industry_key, "symbol")
    print(f"Call Industry for {industry_key}: {val}") 

    fund = "SPY"
    val = yfin.get_funds_quote_type(fund)
    print(f"Fund Quote Type for {fund}: {val}") 

    val = yfin.get_funds_description(fund)
    print(f"Fund Description for {fund}: {val}") 

    val = yfin.get_funds_overview(fund)
    print(f"Fund Overview for {fund}: {val}") 

    val = yfin.get_funds_operations(fund)
    print(f"Fund Operations for {fund}: {val}") 

    val = yfin.get_funds_asset_classes(fund)
    print(f"Fund Asset Classes for {fund}: {val}") 

    val = yfin.get_funds_sector_weightings(fund)
    print(f"Fund Sector Weightings for {fund}: {val}") 

    val = yfin.get_funds_top_holdings(fund)
    print(f"Fund Top Holdings for {fund}: {val}") 

    val = yfin.get_funds_equity_holdings(fund)
    print(f"Fund Equity Holdings for {fund}: {val}") 

    val = yfin.get_funds_bond_holdings(fund)
    print(f"Fund Bond Holdings for {fund}: {val}") 

    val = yfin.get_funds_bond_ratings(fund)
    print(f"Fund Bond Ratings for {fund}: {val}") 

    # Possible values are quote_type/description/fund_overview
    val = yfin.call_funddata(fund, "quote_type")
    print(f"Fund Data for {fund}: {val}") 

    val = yfin.get_price_history(ticker, "1y", "1d")
    print(f"Price History for {fund}: {val}") 

    # Fix series issue
    # val = yfin.get_price_history_dividends(ticker, "max")
    # print(f"Price History Dividends for {fund}: {val}") 

    # Fix series issue
    # val = yfin.get_price_history_splits(ticker, "max", "1d")
    # print(f"Price History Splits for {fund}: {val}") 

    # Fix series issue
    # val = yfin.get_price_history_actions(ticker, "max", "1d")
    # print(f"Price History Actions for {fund}: {val}") 

    # Fix series issue
    # val = yfin.get_price_history_capital_gains(ticker, "max", "1d")
    # print(f"Price History Capital Gains for {fund}: {val}") 

    val = yfin.get_price_history_metadata(ticker)
    print(f"Price History Metadata for {fund}: {val}") 

    val = yfin.get_price_last_trading_day(ticker)
    print(f"Price Last Trading Day for {fund}: {val}") 
    
    val = yfin.get_price_last_week(ticker)
    print(f"Price Last Week for {fund}: {val}") 

    val = yfin.get_price_last_month(ticker)
    print(f"Price Last Month for {fund}: {val}") 

    val = yfin.get_price_last_quarter(ticker)
    print(f"Price Last Quarter for {fund}: {val}") 

    val = yfin.get_price_last_year(ticker)
    print(f"Price Last Year for {fund}: {val}") 

    val = yfin.get_price_five_years(ticker)
    print(f"Price Five Years for {fund}: {val}") 

    val = yfin.get_price_ten_years(ticker)
    print(f"Price Ten Years for {fund}: {val}") 

    val = yfin.get_price_all_time(ticker)
    print(f"Price All Time for {fund}: {val}") 

    val = yfin.get_price_intraday(ticker, '1mo', '1h')
    print(f"Price Intraday for {fund}: {val}") 

    val = yfin.get_price_intraday(ticker, '1mo', '1h')
    print(f"Price Intraday for {fund}: {val}") 
    
if __name__ == "__main__":
    main()
