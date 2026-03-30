"""
Simple Examples: Using MCP Tools

This file shows basic examples of using the MCP Financial Tools.
"""

import json
from tool.mcp_tools import FinancialDataMCPTools


def example_1_stock_price():
    """Example 1: Get stock price."""
    print("\n" + "="*60)
    print("EXAMPLE 1: Get Stock Price")
    print("="*60)
    
    mcp = FinancialDataMCPTools()
    
    # Call the tool
    result = mcp.call_tool("get_stock_price", {"ticker": "AAPL"})
    data = json.loads(result)
    
    print(f"AAPL Stock Price: ${data:.2f}")


def example_2_market_status():
    """Example 2: Get market status."""
    print("\n" + "="*60)
    print("EXAMPLE 2: Get Market Status")
    print("="*60)
    
    mcp = FinancialDataMCPTools()
    
    # List available markets
    result = mcp.call_tool("get_available_markets", {})
    markets = json.loads(result)
    
    print(f"Available Markets: {', '.join(markets)}")
    
    # Get US market status
    result = mcp.call_tool("get_market_status", {"market": "US"})
    status = json.loads(result)
    
    print(f"US Market Status: {json.dumps(status, indent=2)}")


def example_3_price_history():
    """Example 3: Get price history."""
    print("\n" + "="*60)
    print("EXAMPLE 3: Get Price History")
    print("="*60)
    
    mcp = FinancialDataMCPTools()
    
    # Get last month of data
    result = mcp.call_tool("get_price_last_month", {
        "ticker": "MSFT",
        "as_dict": True
    })
    history = json.loads(result)
    
    if isinstance(history, dict) and "error" not in history:
        dates = list(history.keys())
        print(f"Microsoft (MSFT) - Last Month")
        print(f"Trading days: {len(dates)}")
        
        if dates:
            first_date = dates[0]
            first_price = history[first_date]
            print(f"First date: {first_date}")
            print(f"First Close: {first_price.get('Close', 'N/A')}")
    else:
        print(f"Result: {history}")


def example_4_stock_info():
    """Example 4: Get detailed stock information."""
    print("\n" + "="*60)
    print("EXAMPLE 4: Get Stock Information")
    print("="*60)
    
    mcp = FinancialDataMCPTools()
    
    # Get stock info
    result = mcp.call_tool("get_stock_info", {"ticker": "GOOGL"})
    info = json.loads(result)
    
    if isinstance(info, dict) and "error" not in info:
        print(f"Google Stock Information")
        
        # Show some key fields
        key_fields = [
            'longName', 'sector', 'industry', 'marketCap',
            'dividendYield', 'trailingPE', 'beta'
        ]
        
        for field in key_fields:
            if field in info:
                value = info[field]
                print(f"  {field}: {value}")
    else:
        print(f"Result: {info}")


def example_5_financial_statements():
    """Example 5: Get financial statements."""
    print("\n" + "="*60)
    print("EXAMPLE 5: Get Financial Statements")
    print("="*60)
    
    mcp = FinancialDataMCPTools()
    
    # Get income statement
    result = mcp.call_tool("get_income_stmt", {
        "ticker": "AMZN",
        "as_dict": True
    })
    income_stmt = json.loads(result)
    
    if isinstance(income_stmt, dict) and "error" not in income_stmt:
        print(f"Amazon (AMZN) - Income Statement")
        
        if income_stmt:
            # Show first few entries
            for i, (date, values) in enumerate(list(income_stmt.items())[:2]):
                print(f"\n  {date}:")
                for key, value in list(values.items())[:3]:
                    print(f"    {key}: {value}")
        else:
            print("  No data available")
    else:
        print(f"Result: {income_stmt}")


def example_6_analyst_recommendations():
    """Example 6: Get analyst recommendations."""
    print("\n" + "="*60)
    print("EXAMPLE 6: Get Analyst Recommendations")
    print("="*60)
    
    mcp = FinancialDataMCPTools()
    
    # Get recommendations
    result = mcp.call_tool("get_recommendations", {
        "ticker": "TSLA",
        "as_dict": True
    })
    recommendations = json.loads(result)
    
    if isinstance(recommendations, dict) and "error" not in recommendations:
        print(f"Tesla (TSLA) - Analyst Recommendations")
        
        if recommendations:
            # Show first few recommendations
            for i, (date, values) in enumerate(list(recommendations.items())[:2]):
                print(f"\n  {date}:")
                for key, value in values.items():
                    print(f"    {key}: {value}")
        else:
            print("  No recommendations data available")
    else:
        print(f"Result: {recommendations}")


def example_7_sector_analysis():
    """Example 7: Get sector analysis."""
    print("\n" + "="*60)
    print("EXAMPLE 7: Get Sector Analysis")
    print("="*60)
    
    mcp = FinancialDataMCPTools()
    
    # Get available sectors
    result = mcp.call_tool("get_available_sectors", {})
    sectors = json.loads(result)
    
    print(f"Available Sectors: {', '.join(sectors)}")
    
    # Get sector overview
    result = mcp.call_tool("get_sector_overview", {
        "sector_key": "technology",
        "as_dict": True
    })
    sector_data = json.loads(result)
    
    if isinstance(sector_data, dict) and "error" not in sector_data:
        print(f"\nTechnology Sector Overview:")
        print(f"  Data keys: {list(sector_data.keys())[:5]}")
    else:
        print(f"Result: {sector_data}")


def example_8_etf_holdings():
    """Example 8: Get ETF holdings."""
    print("\n" + "="*60)
    print("EXAMPLE 8: Get ETF Holdings and Allocations")
    print("="*60)
    
    mcp = FinancialDataMCPTools()
    
    # Get asset classes
    result = mcp.call_tool("get_funds_asset_classes", {
        "ticker": "SPY",
        "as_dict": True
    })
    asset_classes = json.loads(result)
    
    if isinstance(asset_classes, dict) and "error" not in asset_classes:
        print(f"S&P 500 ETF (SPY) - Asset Classes")
        
        if asset_classes:
            for asset_class, percentage in asset_classes.items():
                print(f"  {asset_class}: {percentage:.2f}%")
        else:
            print("  No asset class data available")
    else:
        print(f"Result: {asset_classes}")


def example_9_dividends():
    """Example 9: Get dividend history."""
    print("\n" + "="*60)
    print("EXAMPLE 9: Get Dividend History")
    print("="*60)
    
    mcp = FinancialDataMCPTools()
    
    # Get dividends
    result = mcp.call_tool("get_dividends", {
        "ticker": "JNJ",
        "period": None
    })
    dividends = json.loads(result)
    
    if isinstance(dividends, dict) and "error" not in dividends:
        print(f"Johnson & Johnson (JNJ) - Dividend History")
        
        if dividends:
            # Show last 5 dividends
            items = list(dividends.items())
            for date, amount in items[-5:]:
                print(f"  {date}: ${amount:.2f}")
        else:
            print("  No dividend data available")
    else:
        print(f"Result: {dividends}")


def example_10_intraday():
    """Example 10: Get intraday data."""
    print("\n" + "="*60)
    print("EXAMPLE 10: Get Intraday Data")
    print("="*60)
    
    mcp = FinancialDataMCPTools()
    
    # Get intraday data
    result = mcp.call_tool("get_price_intraday", {
        "ticker": "AAPL",
        "period": "5d",
        "interval": "1h",
        "as_dict": True
    })
    intraday = json.loads(result)
    
    if isinstance(intraday, dict) and "error" not in intraday:
        print(f"Apple (AAPL) - Last 5 Days Hourly Data")
        
        if intraday:
            timestamps = list(intraday.keys())
            print(f"  Total hours: {len(timestamps)}")
            
            if timestamps:
                print(f"  First timestamp: {timestamps[0]}")
                first_data = intraday[timestamps[0]]
                print(f"  First hour close: {first_data.get('Close', 'N/A')}")
        else:
            print("  No intraday data available")
    else:
        print(f"Result: {intraday}")


def run_all_examples():
    """Run all examples."""
    print("\n")
    print("╔" + "="*58 + "╗")
    print("║" + " "*15 + "MCP TOOLS - USAGE EXAMPLES" + " "*18 + "║")
    print("╚" + "="*58 + "╝")
    
    examples = [
        ("Stock Price", example_1_stock_price),
        ("Market Status", example_2_market_status),
        ("Price History", example_3_price_history),
        ("Stock Info", example_4_stock_info),
        ("Financial Statements", example_5_financial_statements),
        ("Recommendations", example_6_analyst_recommendations),
        ("Sector Analysis", example_7_sector_analysis),
        ("ETF Holdings", example_8_etf_holdings),
        ("Dividends", example_9_dividends),
        ("Intraday Data", example_10_intraday),
    ]
    
    for title, func in examples:
        try:
            func()
        except Exception as e:
            print(f"\n  ✗ Error in {title}: {e}")
    
    print("\n" + "="*60)
    print("✓ All examples completed!")
    print("="*60 + "\n")


if __name__ == "__main__":
    run_all_examples()
