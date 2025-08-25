# Market Trend Agent (Python Version)

A Python application that analyzes market trends for **any topic** using real Google APIs (Google Trends and Google Custom Search), generates data visualizations, and creates comprehensive PDF reports.

## Features

- **Interactive Topic Input**: Users can specify any topic to analyze (e.g., "electric vehicles", "artificial intelligence", "renewable energy")
- **Market Research**: Generates comprehensive market analysis data for any industry or topic
- **Data Visualization**: Generates bar and line charts using matplotlib
- **Report Generation**: Creates professional HTML reports with embedded charts
- **PDF Export**: Generates professional PDF reports using ReportLab
- **Modern UI**: Clean, responsive HTML templates with professional styling
- **Dynamic Reports**: All reports are customized based on the user's chosen topic

## Prerequisites

- Python 3.11 or higher
- Google Custom Search API key (optional but recommended for enhanced data)
- Google Trends API access (free, no API key required)

## Installation

### Quick Setup (Recommended)
```bash
git clone <repository-url>
cd marketTrendAgent
python setup.py
```

### Manual Setup
1. Clone the repository:
```bash
git clone <repository-url>
cd marketTrendAgent
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
   - Copy `env.example` to `.env`
   - Configure your Google API credentials (see API Setup section below)

## API Setup

### Google Custom Search API (Recommended)
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable the Custom Search API
4. Create credentials (API Key)
5. Go to [Google Programmable Search Engine](https://programmablesearchengine.google.com/)
6. Create a new search engine
7. Get your Search Engine ID
8. Add these to your `.env` file:
   ```
   GOOGLE_CUSTOM_SEARCH_API_KEY=your_api_key_here
   GOOGLE_CUSTOM_SEARCH_ENGINE_ID=your_search_engine_id_here
   ```

### Google Trends API
- No API key required
- Automatically handles rate limiting
- Provides real-time search interest data

## Usage

Run the application:
```bash
python main.py
```

The application will:
1. **Prompt you to enter a topic** (e.g., "electric vehicles", "artificial intelligence", "plant-based foods")
2. Fetch real market trends data from Google APIs for your chosen topic
3. Generate chart configurations based on actual data
4. Create an HTML report with embedded charts
5. Convert the report to PDF
6. Save both `report_[topic].html` and `report_[topic].pdf` files

### Example Topics You Can Analyze:
- **Technology**: "artificial intelligence", "blockchain", "cloud computing"
- **Transportation**: "electric vehicles", "autonomous driving", "sustainable mobility"
- **Food & Beverage**: "plant-based foods", "organic products", "functional beverages"
- **Energy**: "renewable energy", "solar power", "battery storage"
- **Healthcare**: "telemedicine", "digital health", "precision medicine"
- **Finance**: "fintech", "cryptocurrency", "sustainable investing"

## Dependencies

- **google-api-python-client**: Google API client library
- **google-auth**: Google authentication library
- **pytrends**: Google Trends API wrapper
- **requests**: HTTP library for API requests
- **matplotlib**: Chart generation
- **seaborn**: Enhanced chart styling
- **reportlab**: PDF generation and formatting
- **jinja2**: HTML templating
- **python-dotenv**: Environment variable management

## Output Files

- `report_[topic].html`: HTML version of the market analysis report for your chosen topic
- `report_[topic].pdf`: PDF version of the report for your chosen topic
- `chart_*.png`: Temporary chart images (automatically cleaned up)

## Notes

- The application fetches real-time market data from Google APIs for **any topic you specify**
- Google Trends provides search interest data and related topics for your chosen industry
- Google Custom Search provides market research and industry reports specific to your topic
- Chart images are temporarily created during PDF generation and then cleaned up
- If PDF generation fails, the HTML report will still be saved
- Graceful fallback to basic data if APIs are unavailable
- All reports are dynamically generated based on your input topic

## Troubleshooting

- **PDF Generation Issues**: Ensure ReportLab is properly installed and matplotlib backend is configured
- **Google API Errors**: Check your API keys and ensure APIs are enabled in Google Cloud Console
- **Rate Limiting**: The application automatically handles rate limiting, but you can adjust `GOOGLE_TRENDS_DELAY` in your `.env` file
- **Chart Rendering**: Ensure matplotlib backend is properly configured for your system
- **API Unavailable**: The application will gracefully fall back to basic data if APIs are unavailable

## Example Usage Session

```
🚀 Starting Market Trend Analysis using Google APIs...

============================================================
🔍 MARKET TREND ANALYSIS TOOL
============================================================
Enter a topic to analyze market trends:
Examples: 'electric vehicles', 'artificial intelligence', 'renewable energy', 'plant-based foods'
------------------------------------------------------------
📝 Topic: artificial intelligence
✅ Analyzing market trends for: artificial intelligence
============================================================
📊 Fetching market trends from Google APIs for 'artificial intelligence'...
📈 Fetching chart data from Google APIs for 'artificial intelligence'...
✅ Chart configurations prepared.
🌐 Generating HTML report...
✅ HTML report saved: report_artificial_intelligence.html
📄 Converting to PDF...
✅ PDF report generated successfully: report_artificial_intelligence.pdf
🧹 Cleaning up temporary files...
============================================================
🎉 Market Trend Analysis completed for 'artificial intelligence'!
📁 Check your project directory for the generated reports:
   - report_artificial_intelligence.html
   - report_artificial_intelligence.pdf
```
