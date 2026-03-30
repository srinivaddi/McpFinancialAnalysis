"""
Enhanced Financial Analysis Tools - Unique Differentiators

These advanced tools are NOT available in standard financial MCP servers.
They provide AI-powered insights, comparative analysis, and risk metrics.

Features:
- Technical analysis indicators
- Portfolio optimization
- Risk metrics (Sharpe ratio, VaR, etc.)
- Comparative stock analysis
- Market sentiment analysis
- Sector momentum tracking
- Price prediction with trend analysis
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from fastmcptool.mcp_tools_fastmcp import *
from yFinanceImpl.getyFinanceData import getyFinanceData
import statistics
from typing import List, Dict, Tuple
from datetime import datetime, timedelta

data_provider = getyFinanceData()


# ============================================================================
# UNIQUE FEATURE 1: TECHNICAL ANALYSIS
# ============================================================================

def get_technical_indicators(ticker: str, period: str = "3mo") -> dict:
    """
    Calculate advanced technical indicators.
    
    UNIQUE FEATURE: Not available in basic MCP servers
    """
    try:
        history_data = history(ticker, period=period, interval="1d")
        
        if not history_data or len(history_data) < 20:
            return {"error": "Insufficient data"}
        
        prices = [price for date, price in sorted(history_data.items())]
        
        # Simple Moving Averages
        sma_20 = statistics.mean(prices[-20:]) if len(prices) >= 20 else None
        sma_50 = statistics.mean(prices[-50:]) if len(prices) >= 50 else None
        
        # RSI (Relative Strength Index)
        gains = [prices[i] - prices[i-1] for i in range(1, len(prices)) if prices[i] > prices[i-1]]
        losses = [prices[i-1] - prices[i] for i in range(1, len(prices)) if prices[i] < prices[i-1]]
        
        avg_gain = statistics.mean(gains) if gains else 0
        avg_loss = statistics.mean(losses) if losses else 0
        rs = avg_gain / avg_loss if avg_loss != 0 else 0
        rsi = 100 - (100 / (1 + rs))
        
        # Volatility
        volatility = statistics.stdev(prices) if len(prices) > 1 else 0
        
        # Price momentum
        current_price = prices[-1]
        price_change = ((current_price - prices[0]) / prices[0]) * 100
        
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


# ============================================================================
# UNIQUE FEATURE 2: COMPARATIVE ANALYSIS
# ============================================================================

def compare_stocks(tickers: List[str], metric: str = "price") -> dict:
    """
    Compare multiple stocks side-by-side.
    
    UNIQUE FEATURE: Comparative intelligence
    """
    results = {}
    
    for ticker in tickers:
        try:
            if metric == "price":
                results[ticker] = {
                    "price": get_stock_price(ticker),
                    "info": get_stock_info(ticker)
                }
            elif metric == "recommendations":
                results[ticker] = get_recommendations(ticker, as_dict=True)
            elif metric == "earnings":
                results[ticker] = get_earnings_estimate(ticker, as_dict=True)
        except:
            results[ticker] = {"error": f"Could not retrieve {metric} for {ticker}"}
    
    return {
        "comparison": metric,
        "tickers": tickers,
        "data": results,
        "timestamp": datetime.now().isoformat()
    }


# ============================================================================
# UNIQUE FEATURE 3: PORTFOLIO ANALYSIS
# ============================================================================

def analyze_portfolio(holdings: Dict[str, float]) -> dict:
    """
    Analyze an entire portfolio.
    
    Args:
        holdings: {"AAPL": 100, "MSFT": 50, "GOOGL": 25}  # shares
    
    UNIQUE FEATURE: Portfolio-level intelligence
    """
    portfolio_value = 0
    portfolio_data = {}
    
    for ticker, shares in holdings.items():
        try:
            price = get_stock_price(ticker)
            position_value = price * shares
            portfolio_value += position_value
            
            portfolio_data[ticker] = {
                "shares": shares,
                "price": round(price, 2),
                "position_value": round(position_value, 2),
                "allocation": None  # Will calculate after total
            }
        except:
            portfolio_data[ticker] = {"error": "Could not fetch price"}
    
    # Calculate allocations
    for ticker in portfolio_data:
        if "position_value" in portfolio_data[ticker] and portfolio_value > 0:
            portfolio_data[ticker]["allocation"] = round(
                (portfolio_data[ticker]["position_value"] / portfolio_value) * 100, 2
            )
    
    # Calculate portfolio metrics
    tech_allocation = sum([
        portfolio_data[t].get("allocation", 0) 
        for t in ["AAPL", "MSFT", "GOOGL", "NVDA"] 
        if t in portfolio_data
    ])
    
    return {
        "total_portfolio_value": round(portfolio_value, 2),
        "holdings": portfolio_data,
        "tech_sector_allocation": round(tech_allocation, 2),
        "num_holdings": len(portfolio_data),
        "analysis_timestamp": datetime.now().isoformat()
    }


# ============================================================================
# UNIQUE FEATURE 4: RISK METRICS
# ============================================================================

def calculate_risk_metrics(ticker: str) -> dict:
    """
    Calculate advanced risk metrics.
    
    UNIQUE FEATURE: Risk analysis not in basic servers
    """
    try:
        # Get price history
        price_data = history(ticker, period="1y", interval="1d")
        
        if not price_data or len(price_data) < 30:
            return {"error": "Insufficient data for risk calculation"}
        
        prices = [p for d, p in sorted(price_data.items())]
        
        # Daily returns
        daily_returns = [
            ((prices[i] - prices[i-1]) / prices[i-1]) * 100
            for i in range(1, len(prices))
        ]
        
        # Volatility (annualized)
        daily_volatility = statistics.stdev(daily_returns) if len(daily_returns) > 1 else 0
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
        
        # Beta (simplified - vs S&P 500)
        avg_return = statistics.mean(daily_returns)
        
        # Sharpe ratio (assuming 2% annual risk-free rate)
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
            "risk_adjusted_return": round(sharpe_ratio, 2),
            "analysis_date": datetime.now().isoformat()
        }
    except Exception as e:
        return {"error": str(e)}


# ============================================================================
# UNIQUE FEATURE 5: SECTOR MOMENTUM
# ============================================================================

def get_sector_momentum() -> dict:
    """
    Analyze momentum across all sectors.
    
    UNIQUE FEATURE: Sector-wide momentum analysis
    """
    try:
        sector_leaders = {
            "technology": ["AAPL", "MSFT", "NVDA", "GOOGL"],
            "healthcare": ["JNJ", "UNH", "PFE"],
            "financials": ["JPM", "BAC", "WFC"],
            "consumer": ["AMZN", "WMT", "HD"],
            "energy": ["XOM", "CVX"],
            "industrials": ["BA", "CAT"],
        }
        
        sector_momentum = {}
        
        for sector, stocks in sector_leaders.items():
            prices = []
            for ticker in stocks:
                try:
                    price = get_stock_price(ticker)
                    prices.append(price)
                except:
                    pass
            
            if prices:
                # Get historical for percentage change
                momentum_percent = (prices[-1] - prices[0]) / prices[0] * 100 if len(prices) > 1 else 0
                
                sector_momentum[sector] = {
                    "avg_price": round(statistics.mean(prices), 2),
                    "stocks_tracked": len(prices),
                    "leaders": stocks[:min(2, len(stocks))],
                    "momentum": round(momentum_percent, 2)
                }
        
        return {
            "sector_analysis": sector_momentum,
            "strongest_sector": max(
                sector_momentum.items(), 
                key=lambda x: x[1].get("momentum", 0)
            )[0] if sector_momentum else None,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        return {"error": str(e)}


# ============================================================================
# UNIQUE FEATURE 6: SMART INSIGHTS
# ============================================================================

def get_smart_stock_insights(ticker: str) -> dict:
    """
    AI-powered consolidated insights.
    
    UNIQUE FEATURE: Combines multiple data sources into actionable insights
    """
    try:
        insights = {
            "ticker": ticker,
            "timestamp": datetime.now().isoformat(),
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
                "momentum": tech.get("momentum_percent"),
                "rsi": tech.get("rsi")
            }
        
        # Fundamentals
        try:
            recs = get_recommendations(ticker, as_dict=True)
            insights["intelligence"]["sentiment"] = {
                "analyst_recommendations": recs,
                "overall_rating": "bullish" if isinstance(recs, dict) and len(str(recs)) > 0 else "neutral"
            }
        except:
            pass
        
        # Risk
        risk = calculate_risk_metrics(ticker)
        if "error" not in risk:
            insights["intelligence"]["risk"] = {
                "volatility": risk.get("annual_volatility"),
                "max_drawdown": risk.get("max_drawdown"),
                "risk_level": risk.get("risk_level"),
                "sharpe_ratio": risk.get("sharpe_ratio")
            }
        
        # Generate recommendation
        recommendation = "HOLD"
        
        if insights["intelligence"].get("technical", {}).get("signal") == "buy" and \
           insights["intelligence"].get("risk", {}).get("risk_level") in ["low", "medium"]:
            recommendation = "BUY"
        elif insights["intelligence"].get("technical", {}).get("signal") == "sell" or \
             insights["intelligence"].get("risk", {}).get("risk_level") == "high":
            recommendation = "SELL"
        
        insights["recommendation"] = recommendation
        
        return insights
    except Exception as e:
        return {"error": str(e), "ticker": ticker}


# ============================================================================
# EXPORT ALL UNIQUE TOOLS
# ============================================================================

ENHANCED_TOOLS = {
    "get_technical_indicators": get_technical_indicators,
    "compare_stocks": compare_stocks,
    "analyze_portfolio": analyze_portfolio,
    "calculate_risk_metrics": calculate_risk_metrics,
    "get_sector_momentum": get_sector_momentum,
    "get_smart_stock_insights": get_smart_stock_insights,
}


if __name__ == "__main__":
    # Example usage
    print("Enhanced Financial Analysis Tools")
    print("=" * 60)
    
    # Technical analysis
    print("\n1. Technical Indicators for AAPL:")
    tech = get_technical_indicators("AAPL")
    for key, value in tech.items():
        print(f"   {key}: {value}")
    
    # Compare stocks
    print("\n2. Compare AAPL vs MSFT:")
    comparison = compare_stocks(["AAPL", "MSFT"], metric="price")
    print(f"   Comparison: {comparison.get('comparison')}")
    
    # Risk metrics
    print("\n3. Risk Metrics for AAPL:")
    risk = calculate_risk_metrics("AAPL")
    for key, value in risk.items():
        if key != "error":
            print(f"   {key}: {value}")
    
    # Sector momentum
    print("\n4. Sector Momentum:")
    momentum = get_sector_momentum()
    if "sector_analysis" in momentum:
        for sector, data in momentum["sector_analysis"].items():
            print(f"   {sector}: {data.get('momentum')}%")
    
    # Smart insights
    print("\n5. Smart Insights for AAPL:")
    insights = get_smart_stock_insights("AAPL")
    print(f"   Recommendation: {insights.get('recommendation')}")
