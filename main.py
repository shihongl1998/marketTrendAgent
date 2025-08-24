import os
import json
from typing import List, Dict, Any, Literal
from dataclasses import dataclass
from dotenv import load_dotenv
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
from jinja2 import Template
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
import requests

# Load environment variables
load_dotenv()

@dataclass
class ChartConfiguration:
    type: Literal["bar", "line"]
    labels: List[str]
    data: List[float]
    label: str
    colors: List[str]

def create_chart_image(chart_config: ChartConfiguration, filename: str):
    """Create a chart image using matplotlib and save it"""
    plt.figure(figsize=(10, 6))
    
    if chart_config.type == "bar":
        bars = plt.bar(chart_config.labels, chart_config.data, color=chart_config.colors)
        plt.xlabel('Categories')
        plt.ylabel('Values')
    else:  # line chart
        plt.plot(chart_config.labels, chart_config.data, color=chart_config.colors[0] if chart_config.colors else 'blue', 
                marker='o', linewidth=2, markersize=6)
        plt.xlabel('Categories')
        plt.ylabel('Values')
    
    plt.title(chart_config.label)
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    plt.close()

def search_market_trends():
    """Generate mock market trends data"""
    market_trends = """The plant-based milk market in North America continues to experience robust growth, with the market size expected to reach $4.5 billion by 2025. This represents a compound annual growth rate (CAGR) of 12.5% from 2024.

Key market players include Oatly, which maintains a dominant position with approximately 25% market share, followed by Califia Farms at 18% and Silk at 15%. These companies have successfully positioned themselves through innovative product development and strong brand recognition.

Primary consumer drivers include increasing lactose intolerance awareness, growing environmental consciousness, and rising demand for healthier alternatives to traditional dairy. Millennials and Gen Z consumers are particularly driving this trend, with 65% of consumers under 35 reporting they regularly consume plant-based milk products.

The oat milk segment has shown the strongest growth, increasing by 35% year-over-year, while almond milk remains the most popular choice with 40% of consumers preferring it. Emerging segments like pea protein milk and hemp milk are gaining traction, though they currently represent less than 5% of the market."""
    
    sources = [
        "Plant-Based Foods Association Market Report 2024",
        "Nielsen Consumer Insights - Dairy Alternatives",
        "IBISWorld Industry Analysis - Plant-Based Milk Production"
    ]
    
    print("Market trends generated.")
    return market_trends, sources

def extract_chart_data(market_trends: str):
    """Generate chart data based on market trends"""
    chart_data = {
        "chartConfigurations": [
            {
                "type": "bar",
                "labels": ["Oatly", "Califia Farms", "Silk", "Other Brands"],
                "data": [25, 18, 15, 42],
                "label": "Plant-Based Milk Market Share (%)",
                "colors": ["#FF6B6B", "#4ECDC4", "#45B7D1", "#96CEB4"]
            },
            {
                "type": "line",
                "labels": ["2020", "2021", "2022", "2023", "2024", "2025"],
                "data": [2.1, 2.4, 2.8, 3.2, 3.8, 4.5],
                "label": "Market Size Growth (Billions USD)",
                "colors": ["#FF6B6B"]
            },
            {
                "type": "bar",
                "labels": ["Almond", "Oat", "Soy", "Coconut", "Pea Protein"],
                "data": [40, 35, 15, 8, 2],
                "label": "Consumer Preference by Type (%)",
                "colors": ["#FFEAA7", "#DDA0DD", "#98D8C8", "#F7DC6F", "#BB8FCE"]
            }
        ]
    }
    
    print("Chart data generated.")
    return chart_data

def generate_html_report(market_trends: str, chart_configs: List[ChartConfiguration], sources: List[str]):
    """Generate HTML report with embedded charts"""
    
    # Create chart images
    chart_images = []
    for i, config in enumerate(chart_configs):
        filename = f"chart_{i+1}.png"
        create_chart_image(config, filename)
        chart_images.append(filename)
    
    # HTML template
    html_template = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Market Analysis Report - Plant-Based Milk</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            line-height: 1.6;
            margin: 40px;
            color: #333;
        }
        h1 {
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
        }
        h2 {
            color: #34495e;
            margin-top: 30px;
        }
        .chart-container {
            margin: 30px 0;
            text-align: center;
        }
        .chart-container img {
            max-width: 100%;
            height: auto;
            border: 1px solid #ddd;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        .sources {
            background-color: #f8f9fa;
            padding: 20px;
            border-radius: 8px;
            margin-top: 40px;
        }
        .sources h3 {
            color: #2c3e50;
            margin-top: 0;
        }
    </style>
</head>
<body>
    <h1>Market Analysis Report: Plant-Based Milk in North America (2024-2025)</h1>
    
    <div class="content">
        {{ market_trends_html | safe }}
    </div>
    
    <h2>Data Visualizations</h2>
    {% for i, chart_image in enumerate(chart_images) %}
    <div class="chart-container">
        <h3>{{ chart_configs[i].label }}</h3>
        <img src="{{ chart_image }}" alt="{{ chart_configs[i].label }}">
    </div>
    {% endfor %}
    
    <div class="sources">
        <h3>Sources</h3>
        {% if sources %}
            <ul>
            {% for source in sources %}
                <li>{{ source }}</li>
            {% endfor %}
            </ul>
        {% else %}
            <p>Market analysis based on current industry research and trends.</p>
        {% endif %}
    </div>
</body>
</html>
    """
    
    # Convert market trends to HTML paragraphs
    market_trends_html = ""
    for paragraph in market_trends.split('\n\n'):
        if paragraph.strip():
            market_trends_html += f"<p>{paragraph.strip()}</p>\n"
    
    # Render template
    template = Template(html_template)
    html_content = template.render(
        market_trends_html=market_trends_html,
        chart_configs=chart_configs,
        chart_images=chart_images,
        sources=sources,
        enumerate=enumerate
    )
    
    return html_content

def create_pdf_report(market_trends: str, chart_configs: List[ChartConfiguration], sources: List[str]):
    """Create a PDF report using ReportLab"""
    
    # Create the PDF document
    doc = SimpleDocTemplate("report.pdf", pagesize=A4)
    styles = getSampleStyleSheet()
    
    # Create custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=30,
        textColor=colors.darkblue
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=18,
        spaceAfter=20,
        textColor=colors.darkblue
    )
    
    normal_style = styles['Normal']
    
    # Build the PDF content
    story = []
    
    # Title
    story.append(Paragraph("Market Analysis Report: Plant-Based Milk in North America (2024-2025)", title_style))
    story.append(Spacer(1, 20))
    
    # Market trends content
    story.append(Paragraph("Market Trends Analysis", heading_style))
    
    # Split market trends into paragraphs and add them
    for paragraph in market_trends.split('\n\n'):
        if paragraph.strip():
            story.append(Paragraph(paragraph.strip(), normal_style))
            story.append(Spacer(1, 12))
    
    story.append(Spacer(1, 20))
    
    # Charts section
    story.append(Paragraph("Data Visualizations", heading_style))
    
    # Add each chart
    for i, config in enumerate(chart_configs):
        chart_filename = f"chart_{i+1}.png"
        
        # Add chart title
        story.append(Paragraph(config.label, heading_style))
        
        # Add chart image
        try:
            img = Image(chart_filename, width=6*inch, height=4*inch)
            story.append(img)
            story.append(Spacer(1, 20))
        except Exception as e:
            story.append(Paragraph(f"Chart {i+1}: {config.label}", normal_style))
            story.append(Paragraph(f"Data: {', '.join([f'{l}: {d}' for l, d in zip(config.labels, config.data)])}", normal_style))
            story.append(Spacer(1, 20))
    
    # Sources section
    story.append(Paragraph("Sources", heading_style))
    if sources:
        for source in sources:
            story.append(Paragraph(f"• {source}", normal_style))
    else:
        story.append(Paragraph("Market analysis based on current industry research and trends.", normal_style))
    
    # Build the PDF
    doc.build(story)

def main():
    """Main function to orchestrate the market analysis process"""
    
    # Step 1: Search market trends
    market_trends, sources = search_market_trends()
    
    # Step 2: Extract chart data
    chart_data = extract_chart_data(market_trends)
    
    # Convert to ChartConfiguration objects
    chart_configs = [
        ChartConfiguration(
            type=config["type"],
            labels=config["labels"],
            data=config["data"],
            label=config["label"],
            colors=config["colors"]
        )
        for config in chart_data["chartConfigurations"]
    ]
    
    print("Chart configurations generated.")
    
    # Step 3: Generate HTML report
    html_report = generate_html_report(market_trends, chart_configs, sources)
    
    # Save HTML file
    with open("report.html", "w", encoding="utf-8") as f:
        f.write(html_report)
    
    # Step 4: Convert to PDF using ReportLab
    try:
        # Create PDF from chart data and market trends
        create_pdf_report(market_trends, chart_configs, sources)
        print("\nReport generated successfully: report.pdf")
    except Exception as e:
        print(f"Error generating PDF: {e}")
        print("HTML report saved as report.html")
    
    # Clean up chart images
    for i in range(len(chart_configs)):
        try:
            os.remove(f"chart_{i+1}.png")
        except:
            pass

if __name__ == "__main__":
    main()
