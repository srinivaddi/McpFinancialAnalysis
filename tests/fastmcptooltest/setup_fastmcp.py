"""
FastMCP Installation and Setup Guide for Financial Data Tools

This script handles installation and setup of FastMCP dependencies.
"""

import subprocess
import sys


def install_fastmcp():
    """Install FastMCP package."""
    print("Installing FastMCP...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "fastmcp"])
    print("✓ FastMCP installed successfully")


def verify_installation():
    """Verify FastMCP is properly installed."""
    try:
        import mcp
        print(f"✓ MCP library installed: {mcp.__version__}")
    except ImportError:
        print("✗ MCP library not found")
        return False
    
    try:
        from mcp.server.fastmcp import FastMCP
        print("✓ FastMCP server available")
    except ImportError:
        try:
            from fastmcp import FastMCP
            print("✓ FastMCP (standalone) available")
        except ImportError:
            print("✗ FastMCP not available")
            return False
    
    return True


def test_fastmcp_import():
    """Test importing the FastMCP module."""
    try:
        print("\nTesting FastMCP MCP server import...")
        import fastmcptool.mcp_tools_fastmcp
        print("✓ Successfully imported mcp_tools_fastmcp")
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        print("\nPlease install FastMCP:")
        print("  pip install fastmcp")
        return False


if __name__ == "__main__":
    print("=" * 60)
    print("FastMCP Setup for Financial Data Tools")
    print("=" * 60)
    
    # Install FastMCP
    try:
        install_fastmcp()
    except subprocess.CalledProcessError:
        print("Please install manually: pip install fastmcp")
    
    # Verify installation
    print("\nVerifying installation...")
    if verify_installation():
        print("\n✓ All dependencies verified!")
        
        # Test import
        if test_fastmcp_import():
            print("\n" + "=" * 60)
            print("FastMCP MCP Server Ready!")
            print("=" * 60)
            print("\nTo start the server, run:")
            print("  python mcp_tools_fastmcp.py")
            print("\nOr configure in your MCP client (e.g., Claude Desktop)")
        else:
            print("\nFix the import error and try again.")
    else:
        print("\n✗ Some dependencies are missing.")
