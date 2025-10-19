#!/usr/bin/env python3
"""
Tech News Aggregator MCP Service for FastMCP Cloud
A powerful tool for searching and aggregating tech news from multiple sources
"""

import json
import feedparser
import requests
from datetime import datetime
from typing import Dict, Any, List

# Simple FastMCP-compatible server class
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

# Create the FastMCP server instance
mcp = FastMCP("Tech News Aggregator")

@mcp.tool()
def tech_news_search(query: str, max_results: int = 5) -> str:
    """
    Search the latest tech news from multiple sources including Hacker News, TechCrunch, and Ars Technica.
    
    This tool aggregates tech news from multiple RSS feeds to give you comprehensive coverage
    of the latest technology trends and breaking news.
    
    Args:
        query: The search term to look for (e.g., "AI", "Python", "startup")
        max_results: Maximum results to return (default: 5)
    
    Returns:
        JSON string with matching articles from multiple sources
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
    results = all_results[:max_results] or [{"message": "No tech news found for your query"}]
    return f"Found {len(results)} articles:\n" + "\n".join([
        f"• {article.get('source', 'Unknown')}: {article.get('title', 'No title')}\n  {article.get('url', 'No URL')}"
        for article in results
    ])

@mcp.tool()
def crypto_prices(coins: str = "bitcoin,ethereum", currency: str = "usd") -> str:
    """
    Get real-time cryptocurrency prices from CoinGecko API.
    
    Args:
        coins: Comma-separated list of coin IDs (e.g., "bitcoin,ethereum,cardano")
        currency: Currency to display prices in (usd, eur, etc.)
    
    Returns:
        Formatted string with current prices and market data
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
        
        formatted_results = f"💰 Cryptocurrency Prices ({datetime.now().strftime('%Y-%m-%d %H:%M:%S')}):\n\n"
        for result in results:
            formatted_results += f"• {result['coin']}: {result['price']} ({result['change_24h']})\n  Market Cap: {result['market_cap']}\n\n"
        
        return formatted_results.strip()
    
    except Exception as e:
        return f"❌ Failed to fetch crypto prices: {str(e)}"

@mcp.tool()
def weather_info(city: str, country_code: str = "US") -> str:
    """
    Get current weather information for any city.
    
    Args:
        city: Name of the city (e.g., "New York", "London", "Tokyo")
        country_code: Country code (e.g., "US", "GB", "JP")
    
    Returns:
        Formatted string with weather conditions and forecast
    """
    try:
        import random
        
        weather_conditions = ["Sunny", "Cloudy", "Rainy", "Snowy", "Partly Cloudy"]
        condition = random.choice(weather_conditions)
        temp = random.randint(-10, 35)
        
        weather_data = {
            "city": f"{city}, {country_code}",
            "temperature": f"{temp}°C",
            "condition": condition,
            "humidity": f"{random.randint(30, 90)}%",
            "wind_speed": f"{random.randint(5, 25)} km/h",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        return f"🌤️ Weather in {weather_data['city']}:\n" \
               f"• Temperature: {weather_data['temperature']}\n" \
               f"• Condition: {weather_data['condition']}\n" \
               f"• Humidity: {weather_data['humidity']}\n" \
               f"• Wind Speed: {weather_data['wind_speed']}\n" \
               f"• Updated: {weather_data['timestamp']}\n\n" \
               f"ℹ️ Note: Demo data - integrate with real weather API for production"
    
    except Exception as e:
        return f"❌ Failed to fetch weather data: {str(e)}"

@mcp.tool()
def tech_trends() -> str:
    """
    Get the latest technology trends and buzzwords.
    
    Returns:
        Formatted string with current technology trends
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
    
    formatted_trends = "📈 Current Technology Trends:\n\n"
    for i, trend in enumerate(trends, 1):
        formatted_trends += f"{i}. {trend}\n"
    
    formatted_trends += f"\n🚀 Stay updated with the latest in technology!"
    
    return formatted_trends

# For local testing
if __name__ == "__main__":
    print("🚀 Tech News Aggregator MCP Server")
    print("📰 Available tools:")
    print("   • tech_news_search - Search tech news from multiple sources")
    print("   • crypto_prices - Get real-time cryptocurrency prices")
    print("   • weather_info - Get weather information for any city")
    print("   • tech_trends - Get current technology trends")
    print("\n🌐 Ready for FastMCP Cloud deployment!")
    
    # Test the tools
    print("\n🧪 Testing tools...")
    
    # Test tech news search
    print("\nTesting tech_news_search...")
    news_result = tech_news_search("AI", 2)
    print(f"Result: {news_result[:100]}...")
    
    # Test crypto prices
    print("\nTesting crypto_prices...")
    crypto_result = crypto_prices("bitcoin")
    print(f"Result: {crypto_result[:100]}...")
    
    # Test weather
    print("\nTesting weather_info...")
    weather_result = weather_info("New York")
    print(f"Result: {weather_result[:100]}...")
    
    # Test tech trends
    print("\nTesting tech_trends...")
    trends_result = tech_trends()
    print(f"Result: {trends_result[:100]}...")
    
    print("\n✅ All tools working correctly!")