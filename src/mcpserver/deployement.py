from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Crypto")

@mcp.tool()
def get_crypto_price(crypto: str) -> str:
    """
    Gets the price of cryptocurrency
    Args:
        crypto: symbol of cryptocurrency (eg: 'bitcoin', 'ethereum')
    """
    import requests
    try:
        url = "https://api.coingecko.com/api/v3/simple/price"
        params = {"ids": crypto.lower(), "vs_currencies": "inr"}
        response = requests.get(url=url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        price = data.get(crypto.lower(), {}).get("inr")
        if price is not None:
            return f"The price of {crypto} is ₹{price} INR"
        else:
            return f"Price for {crypto} not found"
    except Exception as e:
        return f"Failed to find the price: {str(e)}"

