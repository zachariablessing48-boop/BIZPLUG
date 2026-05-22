#!/usr/bin/env python3
"""
Beautiful PDF Generator: Top 10 Apps Every Kenyan Needs
Uses ReportLab to create a visually stunning PDF with modern design elements.
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.units import inch, cm
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.pdfbase.pdfmetrics import registerFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.graphics.shapes import Drawing, Circle, Rect, String
from reportlab.graphics import renderPDF
import os

# Define apps data
APPS = [
    {
        "name": "M-Pesa",
        "emoji": "💰",
        "color": "#E74C3C",
        "description": "Mobile money transfer and payment platform. Send money, pay bills, and manage finances on the go."
    },
    {
        "name": "Safaricom MyAccount",
        "emoji": "📱",
        "color": "#F39C12",
        "description": "Manage your Safaricom account, check balance, and purchase airtime and data bundles."
    },
    {
        "name": "Equity Bank",
        "emoji": "🏦",
        "color": "#3498DB",
        "description": "Full-featured mobile banking app for deposits, withdrawals, transfers, and loan management."
    },
    {
        "name": "KCB Mobile",
        "emoji": "💳",
        "color": "#2ECC71",
        "description": "Access KCB banking services including account management, transfers, and payments."
    },
    {
        "name": "Jamii Telehealth",
        "emoji": "🏥",
        "color": "#E91E63",
        "description": "Consult with healthcare professionals and access medical services from home."
    },
    {
        "name": "Uber",
        "emoji": "🚗",
        "color": "#000000",
        "description": "Book rides and get to your destination safely and conveniently."
    },
    {
        "name": "Jumia",
        "emoji": "🛒",
        "color": "#FFD700",
        "description": "Shop for products online with fast delivery and secure payment options."
    },
    {
        "name": "Twiga Foods",
        "emoji": "🥦",
        "color": "#16A085",
        "description": "B2B platform connecting farmers and retailers for fresh produce wholesale."
    },
    {
        "name": "Lipa Later (Zenka)",
        "emoji": "📊",
        "color": "#9B59B6",
        "description": "Buy now, pay later service for flexible shopping and payments."
    },
    {
        "name": "Yoco",
        "emoji": "💳",
        "color": "#1ABC9C",
        "description": "Accept card payments and manage your business transactions securely."
    }
]

def create_beautiful_pdf(filename="Top_10_Apps_Every_Kenyan_Needs.pdf"):
    """
    Create a beautifully designed PDF with modern styling.
    """
    
    # Set up document
    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        rightMargin=0.5*inch,
        leftMargin=0.5*inch,
        topMargin=0.5*inch,
        bottomMargin=0.5*inch
    )
    
    # Container for PDF elements
    elements = []
    
    # Define custom styles
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=42,
        textColor=HexColor("#2C3E50"),
        spaceAfter=6,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Normal'],
        fontSize=16,
        textColor=HexColor("#7F8C8D"),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica'
    )
    
    app_name_style = ParagraphStyle(
        'AppName',
        parent=styles['Heading2'],
        fontSize=18,
        textColor=HexColor("#2C3E50"),
        spaceAfter=8,
        fontName='Helvetica-Bold'
    )
    
    app_desc_style = ParagraphStyle(
        'AppDesc',
        parent=styles['Normal'],
        fontSize=11,
        textColor=HexColor("#34495E"),
        spaceAfter=12,
        fontName='Helvetica'
    )
    
    # Add cover page
    elements.append(Spacer(1, 0.5*inch))
    elements.append(Paragraph("🚀 BIZPLUG", title_style))
    elements.append(Spacer(1, 0.2*inch))
    elements.append(Paragraph("Top 10 Apps Every Kenyan Needs", subtitle_style))
    elements.append(Spacer(1, 0.3*inch))
    
    # Add decorative line
    elements.append(Spacer(1, 0.2*inch))
    
    # Intro text
    intro_style = ParagraphStyle(
        'Intro',
        parent=styles['Normal'],
        fontSize=12,
        textColor=HexColor("#555555"),
        alignment=TA_CENTER,
        spaceAfter=20,
        leading=16
    )
    
    intro_text = """Discover the essential applications that every Kenyan should have on their mobile device. 
    From mobile banking to e-commerce, healthcare to transportation — 
    this guide covers the top 10 apps transforming digital life in Kenya."""
    
    elements.append(Paragraph(intro_text, intro_style))
    elements.append(Spacer(1, 0.5*inch))
    elements.append(PageBreak())
    
    # Add app cards
    for idx, app in enumerate(APPS, 1):
        # App header with emoji and name
        app_header_style = ParagraphStyle(
            'AppHeader',
            parent=styles['Normal'],
            fontSize=14,
            textColor=HexColor(app['color']),
            spaceAfter=6,
            fontName='Helvetica-Bold'
        )
        
        elements.append(Paragraph(f"{app['emoji']} {idx}. {app['name']}", app_header_style))
        elements.append(Paragraph(app['description'], app_desc_style))
        elements.append(Spacer(1, 0.15*inch))
        
        # Add page break every 3 apps for better layout
        if idx % 3 == 0 and idx < len(APPS):
            elements.append(PageBreak())
    
    # Add footer page
    elements.append(PageBreak())
    elements.append(Spacer(1, 1*inch))
    
    footer_title = ParagraphStyle(
        'FooterTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=HexColor("#2C3E50"),
        alignment=TA_CENTER,
        spaceAfter=12
    )
    
    footer_text = ParagraphStyle(
        'FooterText',
        parent=styles['Normal'],
        fontSize=12,
        textColor=HexColor("#555555"),
        alignment=TA_CENTER,
        leading=18,
        spaceAfter=20
    )
    
    elements.append(Paragraph("Stay Connected 🌍", footer_title))
    elements.append(Spacer(1, 0.2*inch))
    
    footer_content = """These 10 apps represent the digital transformation happening across Kenya. 
    Whether for banking, shopping, healthcare, or transportation, these platforms are 
    making life easier and more connected for millions of Kenyans.
    
    Download them today and join the digital revolution!
    
    Last updated: May 2026
    For more information, visit: BIZPLUG.ke"""
    
    elements.append(Paragraph(footer_content, footer_text))
    
    # Build PDF
    doc.build(elements)
    print(f"✅ PDF successfully created: {filename}")

if __name__ == "__main__":
    create_beautiful_pdf()
