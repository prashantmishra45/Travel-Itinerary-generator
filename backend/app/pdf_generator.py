"""
PDF generation utility using ReportLab
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
import io
from typing import Dict, Any

class PDFGenerator:
    """
    Generate PDF reports for travel itineraries
    """

    def __init__(self):
        self.styles = getSampleStyleSheet()

        # Custom styles
        self.title_style = ParagraphStyle(
            'CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            spaceAfter=30,
            alignment=TA_CENTER,
            textColor=colors.darkblue
        )

        self.heading_style = ParagraphStyle(
            'CustomHeading',
            parent=self.styles['Heading2'],
            fontSize=16,
            spaceAfter=12,
            textColor=colors.darkblue
        )

        self.day_heading_style = ParagraphStyle(
            'DayHeading',
            parent=self.styles['Heading3'],
            fontSize=14,
            spaceAfter=8,
            textColor=colors.darkgreen,
            leftIndent=0.2*inch
        )

    def generate_itinerary_pdf(self, destination: str, duration: int, budget: float, option_data: Dict[Any, Any]) -> bytes:
        """
        Generate PDF for a specific itinerary option
        """
        # Create buffer for PDF
        buffer = io.BytesIO()

        # Create PDF document
        doc = SimpleDocTemplate(
            buffer,
            pagesize=A4,
            rightMargin=72,
            leftMargin=72,
            topMargin=72,
            bottomMargin=18
        )

        # Build content
        story = []

        # Title
        title = f"Travel Itinerary - {option_data['title']}"
        story.append(Paragraph(title, self.title_style))
        story.append(Spacer(1, 12))

        # Basic info
        info_data = [
            ['Destination:', destination],
            ['Duration:', f"{duration} days"],
            ['Budget:', f"₹{budget:,.0f}"],
            ['Total Cost:', f"₹{option_data['total_budget']:,.0f}"],
        ]

        info_table = Table(info_data, colWidths=[2*inch, 3*inch])
        info_table.setStyle(TableStyle([
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 11),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('TEXTCOLOR', (0, 0), (0, -1), colors.darkblue),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
        ]))

        story.append(info_table)
        story.append(Spacer(1, 20))

        # Description
        story.append(Paragraph("Description:", self.heading_style))
        story.append(Paragraph(option_data['description'], self.styles['Normal']))
        story.append(Spacer(1, 15))

        # Day-by-day itinerary
        story.append(Paragraph("Day-by-Day Itinerary:", self.heading_style))

        for day_data in option_data['days']:
            # Day heading
            day_title = f"Day {day_data['day']} - Budget: ₹{day_data['total_cost']:,.0f}"
            story.append(Paragraph(day_title, self.day_heading_style))

            # Activities table
            activities_data = [['Time', 'Activity', 'Cost', 'Tip']]

            for activity in day_data['activities']:
                activities_data.append([
                    activity['time'],
                    activity['activity'],
                    f"₹{activity['cost']:,.0f}",
                    activity['tip'][:50] + "..." if len(activity['tip']) > 50 else activity['tip']
                ])

            activities_table = Table(
                activities_data, 
                colWidths=[1.5*inch, 2.5*inch, 0.8*inch, 2.2*inch]
            )

            activities_table.setStyle(TableStyle([
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 9),
                ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey]),
            ]))

            story.append(activities_table)
            story.append(Spacer(1, 15))

        # Highlights section
        if option_data.get('highlights'):
            story.append(Paragraph("Highlights:", self.heading_style))
            highlights_text = "<br/>".join([f"• {highlight}" for highlight in option_data['highlights']])
            story.append(Paragraph(highlights_text, self.styles['Normal']))
            story.append(Spacer(1, 15))

        # Tips section
        if option_data.get('tips'):
            story.append(Paragraph("Travel Tips:", self.heading_style))
            tips_text = "<br/>".join([f"• {tip}" for tip in option_data['tips']])
            story.append(Paragraph(tips_text, self.styles['Normal']))
            story.append(Spacer(1, 15))

        # Footer
        story.append(Spacer(1, 30))
        footer_text = "Generated by AI Travel Itinerary Generator - Have a wonderful trip!"
        footer_style = ParagraphStyle(
            'Footer',
            parent=self.styles['Normal'],
            fontSize=10,
            alignment=TA_CENTER,
            textColor=colors.grey
        )
        story.append(Paragraph(footer_text, footer_style))

        # Build PDF
        doc.build(story)

        # Get PDF bytes
        pdf_data = buffer.getvalue()
        buffer.close()

        return pdf_data
