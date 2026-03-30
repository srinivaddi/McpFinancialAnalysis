from yFinanceImpl.getyFinanceData import getyFinanceData
from fastmcptool.mcp_tools_fastmcp import calculate_risk_metrics, get_technical_indicators

def main():
    print("Hello from mcp-financial-analysis!")

    yfin = getyFinanceData()
    
    # Sample calls 1
    # val = ticker.get_actions("MSFT")
    # val = market.get_Market_locations("EUROPE")
    # val = yfin.get_stock_price("MSFT")
    # val = yfin.get_stock_info("MSFT")
    # val = yfin.get_market_locations("EUROPE")
    # val = yfin.get_ticker_calendar("MSFT")
    # val = yfin.get_analyst_price_targets("MSFT")
    # print(val)

    # Sample calls 2
    # val1 = yfin.get_quarterly_income_stmt("MSFT")
    # print(val1)
    # val1 = get_technical_indicators("TSLA","5y")
    # print(val1)
    
    # Sample calls 3
    # val1 = calculate_risk_metrics("FSLEX")
    # print(val1)

if __name__ == "__main__":
    main()
