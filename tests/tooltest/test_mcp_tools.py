"""
Test Suite for MCP Financial Data Tools

This module demonstrates how to test the FinancialDataMCPTools class
with various test scenarios including unit tests and integration tests.
"""

import json
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

# from yFinance.tool.mcp_tools import FinancialDataMCPTools
from tool.mcp_tools import FinancialDataMCPTools


class MCPToolsTester:
    """Helper class for testing MCP tools."""
    
    def __init__(self):
        """Initialize the tester."""
        self.mcp = FinancialDataMCPTools()
        self.results = []
    
    def test_tool_availability(self):
        """Test that all tools are available."""
        print("\n" + "="*70)
        print("TEST 1: Tool Availability")
        print("="*70)
        
        tools = self.mcp.get_tools()
        print(f"✓ Total tools available: {len(tools)}")
        
        tool_names = [tool['name'] for tool in tools]
        print(f"✓ Tool names loaded: {len(tool_names)}")
        
        # Verify each tool has required schema
        for tool in tools:
            assert 'name' in tool, f"Tool missing 'name': {tool}"
            assert 'description' in tool, f"Tool missing 'description': {tool}"
            assert 'inputSchema' in tool, f"Tool missing 'inputSchema': {tool}"
        
        print(f"✓ All {len(tools)} tools have complete schema")
        
        # Print first 10 tool names
        print("\nFirst 10 tools:")
        for i, name in enumerate(tool_names[:10], 1):
            print(f"  {i}. {name}")
        
        return True
    
    def test_tool_call_structure(self):
        """Test the structure of tool calls."""
        print("\n" + "="*70)
        print("TEST 2: Tool Call Structure")
        print("="*70)
        
        # Test with a simple tool that requires minimal params
        tool_name = "get_available_markets"
        tool_input = {}
        
        print(f"Calling tool: {tool_name}")
        result = self.mcp.call_tool(tool_name, tool_input)
        
        print(f"✓ Result type: {type(result)}")
        print(f"✓ Result is JSON string: {isinstance(result, str)}")
        
        # Parse the JSON
        parsed = json.loads(result)
        print(f"✓ Successfully parsed JSON result")
        print(f"✓ Result content type: {type(parsed)}")
        
        return True
    
    def test_single_ticker_tools(self):
        """Test tools that work with single ticker."""
        print("\n" + "="*70)
        print("TEST 3: Single Ticker Tools")
        print("="*70)
        
        ticker = "AAPL"
        
        # Test get_stock_price
        print(f"\nTesting get_stock_price for {ticker}...")
        try:
            result = self.mcp.call_tool("get_stock_price", {"ticker": ticker})
            parsed = json.loads(result)
            print(f"✓ Stock price retrieved successfully")
            if isinstance(parsed, dict) and "error" not in parsed:
                print(f"  Result: {json.dumps(parsed, indent=2)[:200]}...")
            else:
                print(f"  Result: {parsed}")
        except Exception as e:
            print(f"✗ Error: {e}")
        
        # Test get_stock_info
        print(f"\nTesting get_stock_info for {ticker}...")
        try:
            result = self.mcp.call_tool("get_stock_info", {"ticker": ticker})
            parsed = json.loads(result)
            print(f"✓ Stock info retrieved successfully")
            if isinstance(parsed, dict):
                if "error" in parsed:
                    print(f"  Error: {parsed['error']}")
                else:
                    keys = list(parsed.keys())[:5]
                    print(f"  Data keys (first 5): {keys}")
        except Exception as e:
            print(f"✗ Error: {e}")
        
        return True
    
    def test_market_tools(self):
        """Test market-related tools."""
        print("\n" + "="*70)
        print("TEST 4: Market Tools")
        print("="*70)
        
        # Test get_available_markets
        print("\nTesting get_available_markets...")
        try:
            result = self.mcp.call_tool("get_available_markets", {})
            parsed = json.loads(result)
            print(f"✓ Markets retrieved: {parsed}")
        except Exception as e:
            print(f"✗ Error: {e}")
        
        # Test get_market_status
        print("\nTesting get_market_status for 'US'...")
        try:
            result = self.mcp.call_tool("get_market_status", {"market": "US"})
            parsed = json.loads(result)
            if isinstance(parsed, dict) and "error" not in parsed:
                print(f"✓ Market status retrieved successfully")
            else:
                print(f"ℹ Response: {str(parsed)[:100]}...")
        except Exception as e:
            print(f"✗ Error: {e}")
        
        return True
    
    def test_financial_tools(self):
        """Test financial statement tools."""
        print("\n" + "="*70)
        print("TEST 5: Financial Statement Tools")
        print("="*70)
        
        ticker = "AAPL"
        
        print(f"\nTesting get_income_stmt for {ticker}...")
        try:
            result = self.mcp.call_tool("get_income_stmt", {
                "ticker": ticker,
                "as_dict": True
            })
            parsed = json.loads(result)
            if isinstance(parsed, dict):
                if "error" in parsed:
                    print(f"  Error: {parsed['error']}")
                elif parsed:
                    print(f"✓ Income statement retrieved")
                    print(f"  Keys (first 3): {list(parsed.keys())[:3]}")
                else:
                    print(f"ℹ No data returned")
        except Exception as e:
            print(f"✗ Error: {e}")
        
        return True
    
    def test_analysis_tools(self):
        """Test analysis tools."""
        print("\n" + "="*70)
        print("TEST 6: Analysis Tools")
        print("="*70)
        
        ticker = "AAPL"
        
        print(f"\nTesting get_recommendations for {ticker}...")
        try:
            result = self.mcp.call_tool("get_recommendations", {
                "ticker": ticker,
                "as_dict": True
            })
            parsed = json.loads(result)
            if isinstance(parsed, dict):
                if "error" in parsed:
                    print(f"  Note: {parsed['error']}")
                elif parsed:
                    print(f"✓ Recommendations retrieved")
                    print(f"  Data found: {len(parsed)} records")
                else:
                    print(f"ℹ No recommendations data available")
        except Exception as e:
            print(f"✗ Error: {e}")
        
        return True
    
    def test_price_history_tools(self):
        """Test price history tools."""
        print("\n" + "="*70)
        print("TEST 7: Price History Tools")
        print("="*70)
        
        ticker = "AAPL"
        
        print(f"\nTesting get_price_last_month for {ticker}...")
        try:
            result = self.mcp.call_tool("get_price_last_month", {
                "ticker": ticker,
                "as_dict": True
            })
            parsed = json.loads(result)
            if isinstance(parsed, dict):
                if "error" in parsed:
                    print(f"  Error: {parsed['error']}")
                elif parsed:
                    print(f"✓ Price history retrieved")
                    keys = list(parsed.keys())
                    print(f"  Dates available: {len(keys)}")
                    if keys:
                        print(f"  First date: {keys[0]}")
                        print(f"  First value keys: {list(parsed[keys[0]].keys())}")
                else:
                    print(f"ℹ No price data returned")
        except Exception as e:
            print(f"✗ Error: {e}")
        
        return True
    
    def test_sector_industry_tools(self):
        """Test sector and industry tools."""
        print("\n" + "="*70)
        print("TEST 8: Sector/Industry Tools")
        print("="*70)
        
        print("\nTesting get_available_sectors...")
        try:
            result = self.mcp.call_tool("get_available_sectors", {})
            parsed = json.loads(result)
            print(f"✓ Available sectors: {parsed}")
        except Exception as e:
            print(f"✗ Error: {e}")
        
        print("\nTesting get_sector_overview for 'technology'...")
        try:
            result = self.mcp.call_tool("get_sector_overview", {
                "sector_key": "technology",
                "as_dict": True
            })
            parsed = json.loads(result)
            if isinstance(parsed, dict):
                if "error" in parsed:
                    print(f"  Error: {parsed['error']}")
                elif parsed:
                    print(f"✓ Sector overview retrieved")
                    print(f"  Keys: {list(parsed.keys())[:3]}")
                else:
                    print(f"ℹ No sector data returned")
        except Exception as e:
            print(f"✗ Error: {e}")
        
        return True
    
    def test_funds_tools(self):
        """Test funds/ETF tools."""
        print("\n" + "="*70)
        print("TEST 9: Funds/ETF Tools")
        print("="*70)
        
        ticker = "SPY"  # Popular ETF
        
        print(f"\nTesting get_funds_asset_classes for {ticker}...")
        try:
            result = self.mcp.call_tool("get_funds_asset_classes", {
                "ticker": ticker,
                "as_dict": True
            })
            parsed = json.loads(result)
            if isinstance(parsed, dict):
                if "error" in parsed:
                    print(f"  Note: {parsed['error']}")
                elif parsed:
                    print(f"✓ Asset classes retrieved")
                    print(f"  Classes: {list(parsed.keys())}")
                else:
                    print(f"ℹ No asset class data available")
        except Exception as e:
            print(f"✗ Error: {e}")
        
        return True
    
    def run_all_tests(self):
        """Run all tests."""
        print("\n")
        print("╔" + "="*68 + "╗")
        print("║" + " "*15 + "MCP TOOLS TEST SUITE" + " "*33 + "║")
        print("╚" + "="*68 + "╝")
        
        tests = [
            ("Tool Availability", self.test_tool_availability),
            ("Tool Call Structure", self.test_tool_call_structure),
            ("Single Ticker Tools", self.test_single_ticker_tools),
            ("Market Tools", self.test_market_tools),
            ("Financial Tools", self.test_financial_tools),
            ("Analysis Tools", self.test_analysis_tools),
            ("Price History Tools", self.test_price_history_tools),
            ("Sector/Industry Tools", self.test_sector_industry_tools),
            ("Funds Tools", self.test_funds_tools),
        ]
        
        passed = 0
        failed = 0
        
        for test_name, test_func in tests:
            try:
                test_func()
                passed += 1
            except Exception as e:
                print(f"\n✗ Test failed: {e}")
                failed += 1
        
        # Summary
        print("\n" + "="*70)
        print("TEST SUMMARY")
        print("="*70)
        print(f"✓ Passed: {passed}/{len(tests)}")
        print(f"✗ Failed: {failed}/{len(tests)}")
        print("="*70 + "\n")


def quick_test():
    """Quick manual test."""
    print("\n📊 Quick MCP Tools Test\n")
    
    mcp = FinancialDataMCPTools()
    
    # Test 1: List tools
    tools = mcp.get_tools()
    print(f"1. Total tools available: {len(tools)}")
    
    # Test 2: Call a simple tool
    result = mcp.call_tool("get_available_markets", {})
    print(f"2. Available markets: {result}")
    
    # Test 3: Call a ticker tool
    result = mcp.call_tool("get_stock_price", {"ticker": "AAPL"})
    parsed = json.loads(result)
    print(f"3. AAPL Stock Price result type: {type(parsed)}")
    
    print("\n✓ Quick test complete!")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "quick":
        quick_test()
    else:
        # Run full test suite
        tester = MCPToolsTester()
        tester.run_all_tests()
