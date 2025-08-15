
from typing import Any
import httpx
import sys
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("weather")

# Code

# Constants

OPENMETEO_API_BASE = "https://api.open-meteo.com/v1"
USER_AGENT = "weather-app/1.0"


async def make_openmeteo_request(url: str) -> dict[str, Any] | None:
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}

    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(url, headers=headers, timeout=30.0)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error in make_openmeteo_request: {e}", file=sys.stderr)
            return None

@mcp.tool()
async def get_current_weather(latitude: float, longitude: float) -> str:
    """
    Get the current weather for a given latitude and longitude.
    """
    url = f"{OPENMETEO_API_BASE}/forecast?latitude={latitude}&longitude={longitude}&current_weather=true"
    data = await make_openmeteo_request(url)
    
    if not data: 
        return "Unable to fetch current weather data."
    
    return str(data)

# End code

if __name__ == "__main__":
    try:
        mcp.run(transport="stdio")
    except Exception as e:
        print(f"Error in MCP server: {e}", file=sys.stderr)
        raise
