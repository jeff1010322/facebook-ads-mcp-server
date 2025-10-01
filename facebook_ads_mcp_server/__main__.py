import sys
import os
from .server import mcp, _get_fb_access_token

def main():
    """Main entry point for the Facebook Ads MCP server."""
    # Initialize the token (will check env variables and command line args)
    _get_fb_access_token()
    # Run the MCP server
    mcp.run(transport='stdio')

if __name__ == "__main__":
    main()
