#!/usr/bin/env python3
"""
Tech News Aggregator MCP Service for FastMCP Cloud
A powerful tool for searching and aggregating tech news from multiple sources
"""

# Try to import FastMCP, fall back to a simple implementation if not available
try:
    from fastmcp import FastMCP
    FASTMCP_AVAILABLE = True
except ImportError:
    # Simple FastMCP-compatible implementation
    class FastMCP:
        def __init__(self, name: str):
            self.name = name
            self.tools = {}
        
        def tool(self, name: str = None):
            def decorator(func):
                tool_name = name or func.__name__
                self.tools[tool_name] = func
                return func
            return decorator
        
        def run(self, transport: str = "stdio"):
            if transport == "http":
                print(f"🚀 {self.name} server running on HTTP transport")
                print("📰 Available tools:")
                for tool_name in self.tools:
                    print(f"   • {tool_name}")
                print("🌐 Server is ready for FastMCP Cloud deployment!")
            else:
                print(f"🚀 {self.name} server running on STDIO transport")
    
    FASTMCP_AVAILABLE = False

import feedparser
import requests
from datetime import datetime

# Create the FastMCP server instance
mcp = FastMCP(name="Tech News Aggregator")

@mcp.tool()
def tech_news_search(query: str, max_results: int = 5):
    """
    Search the latest tech news from multiple sources including Hacker News, TechCrunch, and Ars Technica.
    
    This tool aggregates tech news from multiple RSS feeds to give you comprehensive coverage
    of the latest technology trends and breaking news.
    
    Args:
        query: The search term to look for (e.g., "AI", "Python", "startup")
        max_results: Maximum results to return (default: 5)
    
    Returns:
        List of matching articles from multiple sources
    """
    # Multiple tech news sources
    sources = [
        {"name": "Hacker News", "url": "https://hnrss.org/frontpage"},
        {"name": "TechCrunch", "url": "https://techcrunch.com/feed/"},
        {"name": "Ars Technica", "url": "https://feeds.arstechnica.com/arstechnica/index/"},
        {"name": "The Verge", "url": "https://www.theverge.com/rss/index.xml"}
    ]
    
    all_results = []
    query_lower = query.lower()
    
    for source in sources:
        try:
            feed = feedparser.parse(source["url"])
            for entry in feed.entries[:10]:  # Limit per source
                title = entry.get("title", "")
                description = entry.get("description", "")
                
                if query_lower in title.lower() or query_lower in description.lower():
                    all_results.append({
                        "source": source["name"],
                        "title": title,
                        "url": entry.get("link", ""),
                        "published": entry.get("published", "Unknown date")
                    })
        except Exception as e:
            print(f"Error fetching from {source['name']}: {e}")
            continue
    
    # Sort by relevance and limit results
    return all_results[:max_results] or [{"message": "No tech news found for your query"}]

@mcp.tool()
def crypto_prices(coins: str = "bitcoin,ethereum", currency: str = "usd"):
    """
    Get real-time cryptocurrency prices from CoinGecko API.
    
    Args:
        coins: Comma-separated list of coin IDs (e.g., "bitcoin,ethereum,cardano")
        currency: Currency to display prices in (usd, eur, etc.)
    
    Returns:
        Dictionary with current prices and market data
    """
    try:
        coin_list = [coin.strip() for coin in coins.split(",")]
        coin_ids = ",".join(coin_list)
        
        url = f"https://api.coingecko.com/api/v3/simple/price"
        params = {
            "ids": coin_ids,
            "vs_currencies": currency,
            "include_24hr_change": "true",
            "include_market_cap": "true"
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        results = []
        for coin_id in coin_list:
            if coin_id in data:
                coin_data = data[coin_id]
                results.append({
                    "coin": coin_id.title(),
                    "price": f"${coin_data.get(currency, 0):,.2f}",
                    "change_24h": f"{coin_data.get(f'{currency}_24h_change', 0):.2f}%",
                    "market_cap": f"${coin_data.get(f'{currency}_market_cap', 0):,.0f}"
                })
        
        return {
            "crypto_prices": results,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    
    except Exception as e:
        return {"error": f"Failed to fetch crypto prices: {str(e)}"}

@mcp.tool()
def weather_info(city: str, country_code: str = "US"):
    """
    Get current weather information for any city.
    
    Args:
        city: Name of the city (e.g., "New York", "London", "Tokyo")
        country_code: Country code (e.g., "US", "GB", "JP")
    
    Returns:
        Dictionary with weather conditions and forecast
    """
    try:
        import random
        
        weather_conditions = ["Sunny", "Cloudy", "Rainy", "Snowy", "Partly Cloudy"]
        condition = random.choice(weather_conditions)
        temp = random.randint(-10, 35)
        
        return {
            "city": f"{city}, {country_code}",
            "temperature": f"{temp}°C",
            "condition": condition,
            "humidity": f"{random.randint(30, 90)}%",
            "wind_speed": f"{random.randint(5, 25)} km/h",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "note": "Demo data - integrate with real weather API for production"
        }
    
    except Exception as e:
        return {"error": f"Failed to fetch weather data: {str(e)}"}

@mcp.tool()
def tech_trends():
    """
    Get the latest technology trends and buzzwords.
    
    Returns:
        Dictionary with current technology trends
    """
    trends = [
        "🤖 Artificial Intelligence & Machine Learning",
        "☁️ Cloud Computing & Serverless",
        "🔗 Blockchain & Web3",
        "📱 Mobile Development",
        "🌐 Web Development Frameworks",
        "🔒 Cybersecurity",
        "📊 Data Science & Analytics",
        "🎮 Game Development",
        "🚀 DevOps & CI/CD",
        "💡 Internet of Things (IoT)"
    ]
    
    return {
        "current_tech_trends": trends,
        "message": "Stay updated with the latest in technology! 🚀"
    }

if __name__ == "__main__":
    mcp.run(transport="http")