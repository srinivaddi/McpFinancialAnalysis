"""
MCP Tools for yFinance Financial Data Analysis

This module provides Model Context Protocol (MCP) tool definitions and handlers
for all financial data retrieval functions from the getdata abstract class.
Supports: Ticker, Market, Calendar, Financials, Analysis, Sector/Industry, Funds, and Price History data.
"""

import json
from typing import Any, Dict, List, Optional
from yFinanceImpl.getyFinanceData import getyFinanceData

class FinancialDataMCPTools:
    """MCP tool class providing access to all financial data retrieval functions."""

    def __init__(self):
        """Initialize the MCP tools with yFinance data provider."""
        self.data_provider = getyFinanceData()
        self.tools = self._define_tools()

    def _define_tools(self) -> List[Dict[str, Any]]:
        """Define all available MCP tools with their schemas."""
        return [
            # ===== TICKER METHODS =====
            {
                "name": "get_stock_price",
                "description": "Get the current stock price for a ticker",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol (e.g., AAPL, GOOGL)"}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_stock_info",
                "description": "Get detailed stock information including company profile, valuation, and metrics",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_ticker_calendar",
                "description": "Get upcoming earnings dates and events for a ticker",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_analyst_price_targets",
                "description": "Get analyst price targets for a ticker",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "history",
                "description": "Get historical price data for a ticker with customizable period and interval",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"},
                        "period": {"type": "string", "description": "Time period (1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max)", "default": "1mo"},
                        "interval": {"type": "string", "description": "Interval (1m, 5m, 15m, 30m, 60m, 1h, 1d, 1wk, 1mo, 3mo)", "default": "1d"},
                        "as_dict": {"type": "boolean", "description": "Return as dictionary", "default": True}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_dividends",
                "description": "Get dividend history for a ticker",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"},
                        "period": {"type": "string", "description": "Time period", "default": None}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_splits",
                "description": "Get stock splits history for a ticker",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"},
                        "period": {"type": "string", "description": "Time period", "default": None}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_actions_wrapper",
                "description": "Get all corporate actions (dividends and splits) for a ticker",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_info_wrapper",
                "description": "Get stock info wrapped and formatted",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_news_wrapper",
                "description": "Get news articles for a stock",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"},
                        "count": {"type": "integer", "description": "Number of articles", "default": 10},
                        "tab": {"type": "string", "description": "News tab type", "default": "news"}
                    },
                    "required": ["ticker"]
                }
            },

            # ===== MARKET METHODS =====
            {
                "name": "get_market_status",
                "description": "Get current market status for a market (open/closed, trading halts)",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "market": {"type": "string", "description": "Market name (US, GB, ASIA, EUROPE, etc.)"}
                    },
                    "required": ["market"]
                }
            },
            {
                "name": "get_market_summary",
                "description": "Get market summary with quotes and indices",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "market": {"type": "string", "description": "Market name"}
                    },
                    "required": ["market"]
                }
            },
            {
                "name": "get_available_markets",
                "description": "Get list of available markets",
                "inputSchema": {"type": "object", "properties": {}}
            },

            # ===== CALENDAR METHODS =====
            {
                "name": "get_earnings_calendar",
                "description": "Get earnings calendar with upcoming earnings dates",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "start": {"type": "string", "description": "Start date (YYYY-MM-DD)"},
                        "end": {"type": "string", "description": "End date (YYYY-MM-DD)"}
                    }
                }
            },
            {
                "name": "get_ipo_calendar",
                "description": "Get IPO calendar",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "start": {"type": "string", "description": "Start date"},
                        "end": {"type": "string", "description": "End date"}
                    }
                }
            },

            # ===== FINANCIALS METHODS =====
            {
                "name": "get_income_stmt",
                "description": "Get annual income statement",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"},
                        "as_dict": {"type": "boolean", "default": True},
                        "pretty": {"type": "boolean", "default": False},
                        "freq": {"type": "string", "description": "Frequency (a=annual, q=quarterly)", "default": "a"}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_balance_sheet",
                "description": "Get balance sheet",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"},
                        "as_dict": {"type": "boolean", "default": True}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_cashflow",
                "description": "Get cashflow statement",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"},
                        "as_dict": {"type": "boolean", "default": True}
                    },
                    "required": ["ticker"]
                }
            },

            # ===== ANALYSIS METHODS =====
            {
                "name": "get_recommendations",
                "description": "Get analyst recommendations (Buy, Hold, Sell, etc.)",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"},
                        "as_dict": {"type": "boolean", "default": True}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_upgrades_downgrades",
                "description": "Get rating upgrades and downgrades history",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"},
                        "as_dict": {"type": "boolean", "default": True}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_earnings_estimate",
                "description": "Get earnings estimates",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"},
                        "as_dict": {"type": "boolean", "default": True}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_revenue_estimate",
                "description": "Get revenue estimates",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"},
                        "as_dict": {"type": "boolean", "default": True}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_insider_purchases",
                "description": "Get insider purchase transactions",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"},
                        "as_dict": {"type": "boolean", "default": True}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_major_holders",
                "description": "Get major shareholders breakdown",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"},
                        "as_dict": {"type": "boolean", "default": True}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_institutional_holders",
                "description": "Get institutional shareholders",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"},
                        "as_dict": {"type": "boolean", "default": True}
                    },
                    "required": ["ticker"]
                }
            },

            # ===== SECTOR METHODS =====
            {
                "name": "get_sector_overview",
                "description": "Get sector overview and information",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "sector_key": {"type": "string", "description": "Sector key (technology, healthcare, etc.)"},
                        "as_dict": {"type": "boolean", "default": True}
                    },
                    "required": ["sector_key"]
                }
            },
            {
                "name": "get_sector_top_companies",
                "description": "Get top companies in a sector",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "sector_key": {"type": "string", "description": "Sector key"},
                        "as_dict": {"type": "boolean", "default": True}
                    },
                    "required": ["sector_key"]
                }
            },
            {
                "name": "get_available_sectors",
                "description": "Get list of available sectors",
                "inputSchema": {"type": "object", "properties": {}}
            },

            # ===== INDUSTRY METHODS =====
            {
                "name": "get_industry_overview",
                "description": "Get industry overview and information",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "industry_key": {"type": "string", "description": "Industry key"},
                        "as_dict": {"type": "boolean", "default": True}
                    },
                    "required": ["industry_key"]
                }
            },
            {
                "name": "get_industry_top_companies",
                "description": "Get top companies in an industry",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "industry_key": {"type": "string", "description": "Industry key"},
                        "as_dict": {"type": "boolean", "default": True}
                    },
                    "required": ["industry_key"]
                }
            },

            # ===== FUNDS METHODS =====
            {
                "name": "get_funds_overview",
                "description": "Get fund/ETF overview",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Fund/ETF ticker symbol"},
                        "as_dict": {"type": "boolean", "default": True}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_funds_top_holdings",
                "description": "Get top holdings of a fund/ETF",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Fund/ETF ticker symbol"},
                        "as_dict": {"type": "boolean", "default": True}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_funds_asset_classes",
                "description": "Get asset class allocation of a fund/ETF",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Fund/ETF ticker symbol"},
                        "as_dict": {"type": "boolean", "default": True}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_funds_sector_weightings",
                "description": "Get sector weightings of a fund/ETF",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Fund/ETF ticker symbol"},
                        "as_dict": {"type": "boolean", "default": True}
                    },
                    "required": ["ticker"]
                }
            },

            # ===== PRICE HISTORY METHODS =====
            {
                "name": "get_price_history",
                "description": "Get historical price data with full customization",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"},
                        "period": {"type": "string", "description": "Period (1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max)"},
                        "interval": {"type": "string", "description": "Interval (1m, 5m, 15m, 30m, 60m, 1h, 1d, 1wk, 1mo)", "default": "1d"},
                        "as_dict": {"type": "boolean", "default": True}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_price_last_month",
                "description": "Get last month of price history",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"},
                        "as_dict": {"type": "boolean", "default": True}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_price_last_year",
                "description": "Get last year of price history",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"},
                        "as_dict": {"type": "boolean", "default": True}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_price_all_time",
                "description": "Get all available price history",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"},
                        "as_dict": {"type": "boolean", "default": True}
                    },
                    "required": ["ticker"]
                }
            },
            {
                "name": "get_price_intraday",
                "description": "Get intraday price data",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "ticker": {"type": "string", "description": "Stock ticker symbol"},
                        "period": {"type": "string", "description": "Period", "default": "1mo"},
                        "interval": {"type": "string", "description": "Interval (1m, 5m, 15m, 30m, 60m, 1h)", "default": "1h"},
                        "as_dict": {"type": "boolean", "default": True}
                    },
                    "required": ["ticker"]
                }
            }
        ]

    def get_tools(self) -> List[Dict[str, Any]]:
        """Get all available tool definitions."""
        return self.tools

    def process_tool_call(self, tool_name: str, tool_input: Dict[str, Any]) -> Any:
        """
        Process a tool call and return the result.
        
        Args:
            tool_name: Name of the tool to call
            tool_input: Input parameters for the tool
        
        Returns:
            Tool execution result
        """
        try:
            # Get the method from data provider
            if not hasattr(self.data_provider, tool_name):
                return {"error": f"Tool '{tool_name}' not found"}
            
            method = getattr(self.data_provider, tool_name)
            
            # Call the method with provided arguments
            result = method(**tool_input)
            
            # Convert result to JSON-serializable format
            return self._serialize_result(result)
        
        except Exception as e:
            return {"error": str(e), "tool": tool_name}

    def _serialize_result(self, obj: Any) -> Any:
        """Convert result to JSON-serializable format."""
        if obj is None:
            return None
        
        if isinstance(obj, dict):
            return {k: self._serialize_result(v) for k, v in obj.items()}
        
        if isinstance(obj, (list, tuple)):
            return [self._serialize_result(item) for item in obj]
        
        if isinstance(obj, (str, int, float, bool)):
            return obj
        
        # For other types, try to convert to string
        return str(obj)

    def call_tool(self, tool_name: str, tool_input: Dict[str, Any]) -> str:
        """
        Call a tool and return JSON-formatted result.
        
        Args:
            tool_name: Name of the tool to call
            tool_input: Input parameters
        
        Returns:
            JSON-formatted result
        """
        result = self.process_tool_call(tool_name, tool_input)
        return json.dumps(result, indent=2, default=str)


# Example usage and tool summary
if __name__ == "__main__":
    mcp = FinancialDataMCPTools()
    
    print("Available Tools:")
    print("=" * 60)
    for tool in mcp.get_tools():
        print(f"\n{tool['name']}")
        print(f"  Description: {tool['description']}")
        if 'inputSchema' in tool and tool['inputSchema'].get('properties'):
            print(f"  Parameters: {list(tool['inputSchema']['properties'].keys())}")
    
    print("\n\nTotal Tools:", len(mcp.get_tools()))
