from mcp.server.mcpserver import MCPServer
from agent import get_invoices
from search import search_policy

mcp = MCPServer("opspilot")

@mcp.tool()
def search_refund_policy(query: str) -> list[dict]:
    """Search the refund policy"""
    return search_policy(query)

@mcp.tool()
def list_invoices(email: str) -> list[dict]:
    """List a customer's invoices (read only)"""
    return get_invoices(email)

if __name__ == "__main__":
    mcp.run()