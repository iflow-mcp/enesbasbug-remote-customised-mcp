# Tech News Aggregator MCP Server

A powerful MCP (Model Context Protocol) server that aggregates tech news from multiple sources and provides real-time information about technology trends, cryptocurrency prices, and weather data.

## 🚀 Features

- **📰 Multi-Source Tech News Search**: Search across Hacker News, TechCrunch, Ars Technica, and The Verge
- **💰 Real-Time Crypto Prices**: Get live cryptocurrency prices from CoinGecko API
- **🌤️ Weather Information**: Get weather data for any city worldwide
- **📈 Tech Trends**: Access current technology trends and buzzwords

## 🛠️ Tools Available

### 1. `tech_news_search(query, max_results=5)`
Search the latest tech news from multiple sources.
- **Parameters**: 
  - `query` (str): Search term (e.g., "AI", "Python", "startup")
  - `max_results` (int): Maximum results to return (default: 5)
- **Returns**: Formatted list of articles with source, title, and URL

### 2. `crypto_prices(coins="bitcoin,ethereum", currency="usd")`
Get real-time cryptocurrency prices.
- **Parameters**:
  - `coins` (str): Comma-separated list of coin IDs
  - `currency` (str): Currency to display prices in
- **Returns**: Formatted price data with 24h change and market cap

### 3. `weather_info(city, country_code="US")`
Get weather information for any city.
- **Parameters**:
  - `city` (str): Name of the city
  - `country_code` (str): Country code (default: "US")
- **Returns**: Formatted weather data with temperature, conditions, and more

### 4. `tech_trends()`
Get current technology trends and buzzwords.
- **Returns**: List of current technology trends with emojis

## 🚀 Deployment

This server is designed to work with FastMCP Cloud for easy deployment and integration with AI assistants.

### Local Testing
```bash
pip install -r requirements_deploy.txt
python3 server.py
```

### FastMCP Cloud Deployment
1. Push this repository to GitHub
2. Visit [fastmcp.cloud](https://fastmcp.cloud)
3. Connect your GitHub repository
4. Configure the entrypoint as `server.py:mcp`
5. Deploy!

## 📦 Dependencies

- `feedparser`: For parsing RSS feeds
- `requests`: For API calls to CoinGecko

## 🔧 Configuration

The server automatically detects dependencies from `requirements_deploy.txt` and installs them during deployment.

## 🌐 Usage with AI Assistants

Once deployed to FastMCP Cloud, this server can be used with:
- Claude Desktop
- Cursor
- Other MCP-compatible AI clients

The server provides a unique URL that can be connected to your AI assistant for enhanced capabilities.

## 📝 Example Usage

```python
# Search for AI-related news
news = tech_news_search("artificial intelligence", 3)

# Get Bitcoin and Ethereum prices
crypto = crypto_prices("bitcoin,ethereum")

# Check weather in Tokyo
weather = weather_info("Tokyo", "JP")

# Get current tech trends
trends = tech_trends()
```

## 🎯 Perfect for Presentations

This MCP server is ideal for demonstrating:
- Real-time data aggregation
- API integration
- MCP protocol implementation
- Cloud deployment
- AI assistant integration

## 📄 License

MIT License - feel free to use and modify as needed!
