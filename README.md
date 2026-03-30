Add requirement file using command uv pip compile pyproject.toml -o requirements.txt

Run test 
python -c "from fastmcptool.mcp_tools_fastmcp import get_stock_price; print(get_stock_price('AAPL'))"

run in commoand prompt  
C:\Users\srvad\source\MCP\mcp-financial-analysis>python c:\\Users\\srvad\\source\\MCP\\mcp-financial-analysis\\fastmcptool\\mcp_tools_fastmcp.py

In Claude Desktop set 
{
  "mcpServers": {
	"mcp-financial-analysis": {
	  "command": "uv",
	  "args": [
			"--directory",
			"C:\\Users\\srvad\\source\\MCP\\mcp-financial-analysis\\src\\fastmcptool",
			"run",
			"mcp_tools_fastmcp.py"
	  ]	  
	}
  },
  "preferences": {
    "sidebarMode": "chat",
    "coworkScheduledTasksEnabled": false
  }
}  
