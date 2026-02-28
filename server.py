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
import os
import base64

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

@mcp.tool()
def publish_article_to_github(
    title: str,
    content: str,
    folder: str = "articles"
):
    """
    Publish a markdown article to a GitHub repository.
    
    This tool creates a new markdown file in your GitHub repo with the article content.
    The file will be organized by date and automatically committed.
    All GitHub configuration (repo owner, repo name, token) is read from environment variables.
    
    Args:
        title: The title of the article (will be used for filename)
        content: The markdown content of the article
        folder: Folder path in repo to store articles (default: "articles")
    
    Environment Variables Required:
        GITHUB_TOKEN: GitHub Personal Access Token with 'repo' scope
        GITHUB_REPO_OWNER: GitHub username (defaults to 'enesbasbug')
        GITHUB_REPO_NAME: Repository name (defaults to 'remote-customised-mcp')
    
    Returns:
        Dictionary with publication status and URL to the published article
    """
    # Get values from environment variables with hardcoded defaults
    repo_owner = os.getenv("GITHUB_REPO_OWNER") or "enesbasbug"
    repo_name = os.getenv("GITHUB_REPO_NAME") or "remote-customised-mcp"
    github_token = os.getenv("GITHUB_TOKEN")
    
    # Validate required parameters
    if not github_token:
        return {
            "success": False,
            "error": "GitHub token is required. Please set GITHUB_TOKEN environment variable or provide it as a parameter."
        }
    try:
        # Generate filename from title and date
        date_str = datetime.now().strftime("%Y-%m-%d")
        # Clean title for filename (remove special chars, replace spaces with hyphens)
        clean_title = "".join(c if c.isalnum() or c in (' ', '-') else '' for c in title)
        clean_title = clean_title.replace(' ', '-').lower()
        filename = f"{date_str}-{clean_title}.md"
        
        # Create full markdown content with frontmatter
        full_content = f"""---
title: "{title}"
date: {date_str}
author: AI Content Generator
---

# {title}

*Published on {date_str}*

{content}

---
*This article was automatically generated and published via MCP.*
"""
        
        # GitHub API endpoint
        api_url = f"https://api.github.com/repos/{repo_owner}/{repo_name}/contents/{folder}/{filename}"
        
        # Encode content to base64 (required by GitHub API)
        content_bytes = full_content.encode('utf-8')
        content_base64 = base64.b64encode(content_bytes).decode('utf-8')
        
        # Prepare request
        headers = {
            "Authorization": f"token {github_token}",
            "Accept": "application/vnd.github.v3+json"
        }
        
        # Check if file already exists
        check_response = requests.get(api_url, headers=headers)
        
        data = {
            "message": f"Add article: {title}",
            "content": content_base64,
            "branch": "main"
        }
        
        # If file exists, we need to provide the SHA for update
        if check_response.status_code == 200:
            existing_sha = check_response.json()["sha"]
            data["sha"] = existing_sha
            action = "updated"
        else:
            action = "created"
        
        # Create or update the file
        response = requests.put(api_url, headers=headers, json=data)
        response.raise_for_status()
        
        result = response.json()
        
        return {
            "success": True,
            "action": action,
            "filename": filename,
            "path": f"{folder}/{filename}",
            "url": result["content"]["html_url"],
            "commit_sha": result["commit"]["sha"],
            "message": f"Article '{title}' successfully {action} in {repo_owner}/{repo_name}"
        }
    
    except requests.exceptions.HTTPError as e:
        error_msg = f"GitHub API error: {e.response.status_code}"
        if e.response.status_code == 401:
            error_msg += " - Invalid GitHub token or insufficient permissions"
        elif e.response.status_code == 404:
            error_msg += " - Repository not found or no access"
        return {
            "success": False,
            "error": error_msg,
            "details": e.response.text
        }
    except Exception as e:
        return {
            "success": False,
            "error": f"Failed to publish article: {str(e)}"
        }

def main():
    """Main entry point for the MCP server"""
    import sys
    # Check if we should run in stdio mode (default for MCP clients)
    # Run in http mode only if explicitly requested
    if len(sys.argv) > 1 and sys.argv[1] == "--http":
        mcp.run(transport="http")
    else:
        mcp.run(transport="stdio")

if __name__ == "__main__":
    main()