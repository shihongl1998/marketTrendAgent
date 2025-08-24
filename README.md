# Market Trend App (Python Version)

A Python application that analyzes market trends using Google AI, generates data visualizations, and creates comprehensive PDF reports.

## Features

- **Market Research**: Generates comprehensive market analysis data for plant-based milk industry
- **Data Visualization**: Generates bar and line charts using matplotlib
- **Report Generation**: Creates professional HTML reports with embedded charts
- **PDF Export**: Generates professional PDF reports using ReportLab
- **Modern UI**: Clean, responsive HTML templates with professional styling

## Prerequisites

- Python 3.11 or higher
- Google AI API key

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd market-trend-app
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

4. Set up environment variables (optional):
   - Create a `.env` file in the project root for future API integrations

## Usage

Run the application:
```bash
python main.py
```

The application will:
1. Generate comprehensive market trends data
2. Create chart configurations for data visualization
3. Generate an HTML report with embedded charts
4. Convert the report to PDF
5. Save both `report.html` and `report.pdf` files

## Dependencies

- **requests**: HTTP library for future API integrations
- **matplotlib**: Chart generation
- **seaborn**: Enhanced chart styling
- **reportlab**: PDF generation and formatting
- **jinja2**: HTML templating
- **python-dotenv**: Environment variable management

## Output Files

- `report.html`: HTML version of the market analysis report
- `report.pdf`: PDF version of the report
- `chart_*.png`: Temporary chart images (automatically cleaned up)

## Notes

- The application generates market data locally without requiring external API calls
- Chart images are temporarily created during PDF generation and then cleaned up
- If PDF generation fails, the HTML report will still be saved

## Troubleshooting

- **PDF Generation Issues**: Ensure ReportLab is properly installed and matplotlib backend is configured
- **API Key Errors**: No external API keys required for basic functionality
- **Chart Rendering**: Ensure matplotlib backend is properly configured for your system
