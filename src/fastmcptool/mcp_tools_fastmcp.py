"""
FastMCP Integration for yFinance Financial Data Tools

This module provides a FastMCP server that exposes all financial data
retrieval functions from the getdata abstract class.

FastMCP is a lightweight framework for building MCP servers with decorators.

Installation:
    pip install fastmcp

Usage:
    python mcp_tools_fastmcp.py
    # Or use with MCP client that connects to stdio
"""

from datetime import datetime, timezone
from socket import close
from typing import Any, Optional
import json
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

# Try to import FastMCP, provide helpful error if not installed
try:
    from mcp.server.fastmcp import FastMCP
except ImportError:
    raise ImportError(
        "FastMCP is not installed. Install it with:\n"
        "  pip install fastmcp\n\n"
        "FastMCP simplifies MCP server development with decorators."
    )

from yFinanceImpl.getyFinanceData import getyFinanceData
from typing import Optional as TypingOptional
import statistics

# Rate limiting utilities
from fastmcptool.rate_limiter import rate_limit, global_rate_limiter


# Create FastMCP server instance
mcp = FastMCP("Financial Data Tools", "1.0.0")

# Initialize data provider
data_provider = getyFinanceData()


# ============================================================================
# TICKER TOOLS
# ============================================================================

@mcp.tool()
@rate_limit(rate=5, capacity=10, key_prefix="global")
def get_stock_price(ticker: str) -> float:
    """Get the current stock price for a ticker symbol.
    
    Args:
        ticker: Stock ticker symbol (e.g., AAPL, GOOGL)
    
    Returns:
        Current stock price as float
    """
    return data_provider.get_stock_price(ticker)


@mcp.tool()
def get_stock_info(ticker: str) -> dict:
    """Get detailed stock information including company profile, valuation, and metrics.
    
    Args:
        ticker: Stock ticker symbol
    
    Returns:
        Dictionary with comprehensive stock information
    """
    return data_provider.get_stock_info(ticker)


@mcp.tool()
def get_ticker_calendar(ticker: str) -> Any:
    """Get upcoming earnings dates and events for a ticker.
    
    Args:
        ticker: Stock ticker symbol
    
    Returns:
        Calendar events data
    """
    return data_provider.get_ticker_calendar(ticker)


@mcp.tool()
def get_analyst_price_targets(ticker: str) -> dict:
    """Get analyst price targets for a ticker.
    
    Args:
        ticker: Stock ticker symbol
    
    Returns:
        Dictionary with analyst price targets
    """
    return data_provider.get_analyst_price_targets(ticker)


@mcp.tool()
@rate_limit(rate=3, capacity=6, key_prefix="history")
def history(ticker: str, period: Optional[str] = None, interval: str = "1d") -> dict:
    """Get historical price data for a ticker.
    
    Args:
        ticker: Stock ticker symbol
        period: Time period (1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max)
        interval: Interval (1m, 5m, 15m, 30m, 60m, 1h, 1d, 1wk, 1mo)
    
    Returns:
        Dictionary with historical OHLCV data
    """
    return data_provider.history(ticker, period=period, interval=interval)


@mcp.tool()
def get_dividends(ticker: str, period: Optional[str] = None) -> dict:
    """Get dividend history for a ticker.
    
    Args:
        ticker: Stock ticker symbol
        period: Time period
    
    Returns:
        Dictionary with dividend history
    """
    return data_provider.get_dividends(ticker, period=period)


@mcp.tool()
def get_splits(ticker: str, period: Optional[str] = None) -> dict:
    """Get stock splits history for a ticker.
    
    Args:
        ticker: Stock ticker symbol
        period: Time period
    
    Returns:
        Dictionary with split history
    """
    return data_provider.get_splits(ticker, period=period)


@mcp.tool()
@rate_limit(rate=1, capacity=3, key_prefix="news")
def get_news_wrapper(ticker: str, count: int = 10) -> Any:
    """Get news articles for a stock.
    
    Args:
        ticker: Stock ticker symbol
        count: Number of articles to retrieve
    
    Returns:
        List of news articles
    """
    return data_provider.get_news_wrapper(ticker, count=count)



# ============================================================================
# MARKET TOOLS
# ============================================================================

@mcp.tool()
def get_available_markets() -> list:
    """Get list of available markets.
    
    Returns:
        List of market names (US, GB, ASIA, EUROPE, etc.)
    """
    return data_provider.get_available_markets()


@mcp.tool()
def get_market_status(market: str) -> dict:
    """Get current market status (open/closed, trading halts).
    
    Args:
        market: Market name (US, GB, ASIA, EUROPE, RATES, COMMODITIES, CURRENCIES, CRYPTOCURRENCIES)
    
    Returns:
        Dictionary with market status
    """
    return data_provider.get_market_status(market)


@mcp.tool()
@rate_limit(rate=2, capacity=4, key_prefix="market")
def get_market_summary(market: str) -> dict:
    """Get market summary with quotes and indices.
    
    Args:
        market: Market name
    
    Returns:
        Dictionary with market summary
    """
    return data_provider.get_market_summary(market)


# ============================================================================
# CALENDAR TOOLS
# ============================================================================

@mcp.tool()
def get_earnings_calendar(start: Optional[str] = None, end: Optional[str] = None) -> dict:
    """Get earnings calendar with upcoming earnings dates.
    
    Args:
        start: Start date (YYYY-MM-DD)
        end: End date (YYYY-MM-DD)
    
    Returns:
        Dictionary with earnings calendar data
    """
    return data_provider.get_earnings_calendar(start=start, end=end)


@mcp.tool()
def get_ipo_calendar(start: Optional[str] = None, end: Optional[str] = None) -> dict:
    """Get IPO calendar.
    
    Args:
        start: Start date
        end: End date
    
    Returns:
        Dictionary with IPO calendar data
    """
    return data_provider.get_ipo_calendar(start=start, end=end)


# ============================================================================
# FINANCIAL STATEMENT TOOLS
# ============================================================================

@mcp.tool()
@rate_limit(rate=1, capacity=2, key_prefix="financials")
def get_income_stmt(ticker: str, as_dict: bool = True) -> dict:
    """Get annual income statement.
    
    Args:
        ticker: Stock ticker symbol
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with income statement data
    """
    return data_provider.get_income_stmt(ticker, as_dict=as_dict)


@mcp.tool()
@rate_limit(rate=1, capacity=2, key_prefix="financials")
def get_balance_sheet(ticker: str, as_dict: bool = True) -> dict:
    """Get balance sheet.
    
    Args:
        ticker: Stock ticker symbol
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with balance sheet data
    """
    return data_provider.get_balance_sheet(ticker, as_dict=as_dict)


@mcp.tool()
@rate_limit(rate=1, capacity=2, key_prefix="financials")
def get_cashflow(ticker: str, as_dict: bool = True) -> dict:
    """Get cashflow statement.
    
    Args:
        ticker: Stock ticker symbol
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with cashflow data
    """
    return data_provider.get_cashflow(ticker, as_dict=as_dict)


# ============================================================================
# ANALYSIS TOOLS
# ============================================================================

@mcp.tool()
def get_recommendations(ticker: str, as_dict: bool = True) -> dict:
    """Get analyst recommendations (Buy, Hold, Sell, etc.).
    
    Args:
        ticker: Stock ticker symbol
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with recommendations
    """
    return data_provider.get_recommendations(ticker, as_dict=as_dict)


@mcp.tool()
def get_upgrades_downgrades(ticker: str, as_dict: bool = True) -> dict:
    """Get rating upgrades and downgrades history.
    
    Args:
        ticker: Stock ticker symbol
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with upgrade/downgrade history
    """
    return data_provider.get_upgrades_downgrades(ticker, as_dict=as_dict)


@mcp.tool()
def get_earnings_estimate(ticker: str, as_dict: bool = True) -> dict:
    """Get earnings estimates.
    
    Args:
        ticker: Stock ticker symbol
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with earnings estimates
    """
    return data_provider.get_earnings_estimate(ticker, as_dict=as_dict)


@mcp.tool()
def get_revenue_estimate(ticker: str, as_dict: bool = True) -> dict:
    """Get revenue estimates.
    
    Args:
        ticker: Stock ticker symbol
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with revenue estimates
    """
    return data_provider.get_revenue_estimate(ticker, as_dict=as_dict)


@mcp.tool()
def get_insider_purchases(ticker: str, as_dict: bool = True) -> dict:
    """Get insider purchase transactions.
    
    Args:
        ticker: Stock ticker symbol
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with insider purchase data
    """
    return data_provider.get_insider_purchases(ticker, as_dict=as_dict)


@mcp.tool()
def get_major_holders(ticker: str, as_dict: bool = True) -> dict:
    """Get major shareholders breakdown.
    
    Args:
        ticker: Stock ticker symbol
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with major holder data
    """
    return data_provider.get_major_holders(ticker, as_dict=as_dict)


@mcp.tool()
def get_institutional_holders(ticker: str, as_dict: bool = True) -> dict:
    """Get institutional shareholders.
    
    Args:
        ticker: Stock ticker symbol
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with institutional holder data
    """
    return data_provider.get_institutional_holders(ticker, as_dict=as_dict)


# ============================================================================
# SECTOR TOOLS
# ============================================================================

@mcp.tool()
def get_available_sectors() -> list:
    """Get list of available sectors.
    
    Returns:
        List of sector keys
    """
    return data_provider.get_available_sectors()


@mcp.tool()
def get_sector_overview(sector_key: str, as_dict: bool = True) -> dict:
    """Get sector overview and information.
    
    Args:
        sector_key: Sector key (technology, healthcare, etc.)
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with sector overview
    """
    return data_provider.get_sector_overview(sector_key, as_dict=as_dict)


@mcp.tool()
def get_sector_top_companies(sector_key: str, as_dict: bool = True) -> dict:
    """Get top companies in a sector.
    
    Args:
        sector_key: Sector key
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with top companies
    """
    return data_provider.get_sector_top_companies(sector_key, as_dict=as_dict)


# ============================================================================
# INDUSTRY TOOLS
# ============================================================================

@mcp.tool()
def get_industry_overview(industry_key: str, as_dict: bool = True) -> dict:
    """Get industry overview and information.
    
    Args:
        industry_key: Industry key
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with industry overview
    """
    return data_provider.get_industry_overview(industry_key, as_dict=as_dict)


@mcp.tool()
def get_industry_top_companies(industry_key: str, as_dict: bool = True) -> dict:
    """Get top companies in an industry.
    
    Args:
        industry_key: Industry key
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with top companies
    """
    return data_provider.get_industry_top_companies(industry_key, as_dict=as_dict)


# ============================================================================
# FUNDS TOOLS
# ============================================================================

@mcp.tool()
@rate_limit(rate=1, capacity=2, key_prefix="funds")
def get_funds_overview(ticker: str, as_dict: bool = True) -> dict:
    """Get fund/ETF overview.
    
    Args:
        ticker: Fund/ETF ticker symbol
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with fund overview
    """
    return data_provider.get_funds_overview(ticker, as_dict=as_dict)


@mcp.tool()
@rate_limit(rate=1, capacity=2, key_prefix="funds")
def get_funds_top_holdings(ticker: str, as_dict: bool = True) -> dict:
    """Get top holdings of a fund/ETF.
    
    Args:
        ticker: Fund/ETF ticker symbol
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with top holdings
    """
    return data_provider.get_funds_top_holdings(ticker, as_dict=as_dict)


@mcp.tool()
@rate_limit(rate=1, capacity=2, key_prefix="funds")
def get_funds_asset_classes(ticker: str, as_dict: bool = True) -> dict:
    """Get asset class allocation of a fund/ETF.
    
    Args:
        ticker: Fund/ETF ticker symbol
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with asset class allocations
    """
    return data_provider.get_funds_asset_classes(ticker, as_dict=as_dict)


@mcp.tool()
@rate_limit(rate=1, capacity=2, key_prefix="funds")
def get_funds_sector_weightings(ticker: str, as_dict: bool = True) -> dict:
    """Get sector weightings of a fund/ETF.
    
    Args:
        ticker: Fund/ETF ticker symbol
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with sector weightings
    """
    return data_provider.get_funds_sector_weightings(ticker, as_dict=as_dict)


# ============================================================================
# PRICE HISTORY TOOLS
# ============================================================================

@mcp.tool()
@rate_limit(rate=1, capacity=2, key_prefix="price_history")
def get_price_history(
    ticker: str,
    period: Optional[str] = None,
    interval: str = "1d",
    as_dict: bool = True
) -> dict:
    """Get historical price data with full customization.
    
    Args:
        ticker: Stock ticker symbol
        period: Period (1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max)
        interval: Interval (1m, 5m, 15m, 30m, 60m, 1h, 1d, 1wk, 1mo)
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with historical price data
    """
    return data_provider.get_price_history(
        ticker, period=period, interval=interval, as_dict=as_dict
    )


@mcp.tool()
def get_price_last_month(ticker: str, as_dict: bool = True) -> dict:
    """Get last month of price history.
    
    Args:
        ticker: Stock ticker symbol
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with last month's price data
    """
    return data_provider.get_price_last_month(ticker, as_dict=as_dict)


@mcp.tool()
def get_price_last_year(ticker: str, as_dict: bool = True) -> dict:
    """Get last year of price history.
    
    Args:
        ticker: Stock ticker symbol
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with last year's price data
    """
    return data_provider.get_price_last_year(ticker, as_dict=as_dict)


@mcp.tool()
def get_price_all_time(ticker: str, as_dict: bool = True) -> dict:
    """Get all available price history.
    
    Args:
        ticker: Stock ticker symbol
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with all price data
    """
    return data_provider.get_price_all_time(ticker, as_dict=as_dict)


@mcp.tool()
@rate_limit(rate=1, capacity=2, key_prefix="intraday")
def get_price_intraday(
    ticker: str,
    period: str = "1mo",
    interval: str = "1h",
    as_dict: bool = True
) -> dict:
    """Get intraday price data.
    
    Args:
        ticker: Stock ticker symbol
        period: Period (default: 1mo)
        interval: Interval (1m, 5m, 15m, 30m, 60m, 1h)
        as_dict: Return as dictionary
    
    Returns:
        Dictionary with intraday price data
    """
    return data_provider.get_price_intraday(
        ticker, period=period, interval=interval, as_dict=as_dict
    )


# ============================================================================
# ENHANCED DIFFERENTIATION TOOLS (UNIQUE FEATURES)
# ============================================================================

@mcp.tool()
@rate_limit(rate=2, capacity=4, key_prefix="technical")
def get_technical_indicators(ticker: str, period: str = "3mo") -> dict:
    """Calculate advanced technical indicators (RSI, SMA, Momentum).
    
    DIFFERENTIATOR: Provides trading signals with technical analysis
    
    Args:
        ticker: Stock ticker symbol
        period: Historical period (1mo, 3mo, 1y, etc.)
    
    Returns:
        Dictionary with RSI, SMAs, volatility, trend, and buy/sell signals
    """
    try:
        history_data = history(ticker, period=period, interval="1d")
        
        # if not history_data or len(history_data) < 20:
        if history_data is None or len(history_data) < 20:
            return {"error": "Insufficient data"}
        
        prices = [price for date, price in sorted(history_data.items())]
        
        # Simple Moving Averages
        sma_20 = statistics.mean(prices[-20:]) if len(prices) >= 20 else None
        sma_50 = statistics.mean(prices[-50:]) if len(prices) >= 50 else None
        
        # RSI (Relative Strength Index)
        # gains = [prices[i] - prices[i-1] for i in range(1, len(prices)) if prices[i] > prices[i-1]]
        # losses = [prices[i-1] - prices[i] for i in range(1, len(prices)) if prices[i] < prices[i-1]]
        prices_float = history_data["Close"].dropna().astype(float).tolist()
        deltas = [prices_float[i] - prices_float[i - 1] for i in range(1, len(prices_float))]
        gains = [d for d in deltas if d > 0]
        losses = [-d for d in deltas if d < 0]

        avg_gain = statistics.mean(gains) if gains else 0
        avg_loss = statistics.mean(losses) if losses else 0
        rs = avg_gain / avg_loss if avg_loss != 0 else 0
        rsi = 100 - (100 / (1 + rs))

        # Volatility
        # volatility = statistics.stdev(prices) if len(prices) > 1 else 0
        volatility = statistics.stdev(prices_float) if len(prices_float) > 1 else 0
        
        # Price momentum
        # current_price = prices[-1]
        current_price = float(prices_float[-1])
        # price_change = ((current_price - prices[0]) / prices[0]) * 100
        price_change = ((current_price - prices_float[0]) / prices_float[0]) * 100
        
        return {
            "ticker": ticker,
            "current_price": current_price,
            "sma_20": round(sma_20, 2) if sma_20 else None,
            "sma_50": round(sma_50, 2) if sma_50 else None,
            "rsi": round(rsi, 2),
            "volatility": round(volatility, 4),
            "momentum_percent": round(price_change, 2),
            "trend": "bullish" if price_change > 0 else "bearish",
            "signal": "buy" if rsi < 30 else ("sell" if rsi > 70 else "hold")
        }
    except Exception as e:
        return {"error": str(e)}


@mcp.tool()
@rate_limit(rate=1, capacity=2, key_prefix="risk")
def calculate_risk_metrics(ticker: str, period: str = "1") -> dict:
    """Calculate advanced risk metrics (Volatility, Sharpe Ratio, Max Drawdown).
    
    DIFFERENTIATOR: Risk-adjusted return analysis not in basic servers
    
    Args:
        ticker: Stock ticker symbol
    
    Returns:
        Dictionary with volatility, Sharpe ratio, max drawdown, and risk level
    """
    try:
        price_data = history(ticker, period=period, interval="1d")
        
        # if not price_data or len(price_data) < 30:
        if price_data is None or len(price_data) < 30:
            return {"error": "Insufficient data for risk calculation"}
        
        # prices = [p for d, p in sorted(price_data.items())]
        prices = price_data["Close"].dropna().astype(float).tolist()
        
        # Daily returns
        daily_returns = [
            ((prices[i] - prices[i - 1]) / prices[i - 1]) * 100
            for i in range(1, len(prices))
        ]
        
        # Volatility (annualized)
        daily_volatility = statistics.stdev(daily_returns) if len(daily_returns) > 1 else 0.0
        annual_volatility = daily_volatility * (252 ** 0.5)
        
        # Max drawdown
        peak = prices[0]
        max_drawdown = 0
        for price in prices:
            if price > peak:
                peak = price
            drawdown = ((peak - price) / peak) * 100
            if drawdown > max_drawdown:
                max_drawdown = drawdown
        
        # Sharpe ratio (assuming 2% annual risk-free rate)
        avg_return = statistics.mean(daily_returns)
        risk_free_rate = 2.0
        excess_return = (avg_return * 252) - risk_free_rate
        sharpe_ratio = excess_return / annual_volatility if annual_volatility > 0 else 0
        
        return {
            "ticker": ticker,
            "annual_volatility": round(annual_volatility, 2),
            "daily_volatility": round(daily_volatility, 2),
            "max_drawdown": round(max_drawdown, 2),
            "sharpe_ratio": round(sharpe_ratio, 2),
            "average_daily_return": round(statistics.mean(daily_returns), 2),
            "risk_level": (
                "high" if annual_volatility > 30 
                else "medium" if annual_volatility > 15 
                else "low"
            ),
            # "analysis_date": str(Optional(str))
            "analysis_date": datetime.now(timezone.utc).isoformat()
        }
    except Exception as e:
        return {"error": str(e)}


@mcp.tool()
@rate_limit(rate=2, capacity=5, key_prefix="compare")
def compare_stocks(tickers: str) -> dict:
    """Compare multiple stocks side-by-side.
    
    DIFFERENTIATOR: Comparative analysis for informed decision-making
    
    Args:
        tickers: Comma-separated ticker symbols (e.g., "AAPL,MSFT,GOOGL")
    
    Returns:
        Dictionary with side-by-side comparison of stocks
    """
    ticker_list = [t.strip().upper() for t in tickers.split(",")]
    results = {}
    
    for ticker in ticker_list:
        try:
            results[ticker] = {
                "price": get_stock_price(ticker),
                "market_cap": get_stock_info(ticker).get("market_cap", "N/A")
            }
        except:
            results[ticker] = {"error": f"Could not retrieve data for {ticker}"}
    
    return {
        "comparison": "price_and_market_cap",
        "tickers": ticker_list,
        "data": results
    }


@mcp.tool()
@rate_limit(rate=1, capacity=3, key_prefix="portfolio")
def analyze_portfolio(holdings: str) -> dict:
    """Analyze investment portfolio allocation and performance.
    
    DIFFERENTIATOR: Portfolio-level intelligence for investors
    
    Args:
        holdings: JSON format {"AAPL": 100, "MSFT": 50} or CSV "AAPL:100,MSFT:50"
    
    Returns:
        Dictionary with portfolio allocation, values, and insights
    """
    try:
        # Parse holdings
        portfolio = {}
        if "{" in holdings:
            import json
            portfolio = json.loads(holdings)
        else:
            for item in holdings.split(","):
                ticker, shares = item.split(":")
                portfolio[ticker.strip()] = float(shares)
        
        portfolio_value = 0
        portfolio_data = {}
        
        for ticker, shares in portfolio.items():
            try:
                price = get_stock_price(ticker)
                position_value = price * shares
                portfolio_value += position_value
                
                portfolio_data[ticker] = {
                    "shares": shares,
                    "price": round(price, 2),
                    "position_value": round(position_value, 2)
                }
            except:
                portfolio_data[ticker] = {"error": "Could not fetch price"}
        
        # Calculate allocations
        for ticker in portfolio_data:
            if "position_value" in portfolio_data[ticker] and portfolio_value > 0:
                portfolio_data[ticker]["allocation_percent"] = round(
                    (portfolio_data[ticker]["position_value"] / portfolio_value) * 100, 2
                )
        
        return {
            "total_portfolio_value": round(portfolio_value, 2),
            "holdings": portfolio_data,
            "num_positions": len(portfolio_data)
        }
    except Exception as e:
        return {"error": str(e)}


@mcp.tool()
@rate_limit(rate=1, capacity=3, key_prefix="insights")
def get_smart_stock_insights(ticker: str) -> dict:
    """Get AI-powered consolidated insights combining technical, fundamental, and risk analysis.
    
    DIFFERENTIATOR: Unified intelligence report with actionable recommendations
    
    Args:
        ticker: Stock ticker symbol
    
    Returns:
        Dictionary with technical analysis, risk metrics, and buy/sell/hold recommendation
    """
    try:
        insights = {
            "ticker": ticker,
            "intelligence": {}
        }
        
        # Price & Technical
        price = get_stock_price(ticker)
        tech = get_technical_indicators(ticker, period="3mo")
        
        if "error" not in tech:
            insights["intelligence"]["technical"] = {
                "current_price": price,
                "signal": tech.get("signal"),
                "trend": tech.get("trend"),
                "momentum_percent": tech.get("momentum_percent"),
                "rsi": tech.get("rsi")
            }
        
        # Risk analysis
        risk = calculate_risk_metrics(ticker)
        if "error" not in risk:
            insights["intelligence"]["risk"] = {
                "volatility_annual": risk.get("annual_volatility"),
                "max_drawdown": risk.get("max_drawdown"),
                "risk_level": risk.get("risk_level"),
                "sharpe_ratio": risk.get("sharpe_ratio")
            }
        
        # Generate recommendation
        recommendation = "HOLD"
        confidence = 50
        
        if insights["intelligence"].get("technical", {}).get("signal") == "buy" and \
           insights["intelligence"].get("risk", {}).get("risk_level") in ["low", "medium"]:
            recommendation = "BUY"
            confidence = 75
        elif insights["intelligence"].get("technical", {}).get("signal") == "sell" or \
             insights["intelligence"].get("risk", {}).get("risk_level") == "high":
            recommendation = "SELL"
            confidence = 65
        
        insights["recommendation"] = recommendation
        insights["confidence_percent"] = confidence
        
        return insights
    except Exception as e:
        return {"error": str(e), "ticker": ticker}


# ============================================================================
# SERVER ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    """
    Start the FastMCP server.
    
    The server will listen on stdout/stdin for MCP protocol messages.
    This can be used with MCP clients like Claude Desktop.
    """
    mcp.run()
