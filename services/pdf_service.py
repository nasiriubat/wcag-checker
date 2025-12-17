from flask import render_template
from playwright.sync_api import sync_playwright
import io
import logging

logger = logging.getLogger(__name__)

def generate_pdf_report(scan):
    """
    Generates a PDF report for the scan using Playwright.
    This method doesn't require GTK and works on all platforms.
    """
    try:
        html_content = render_template('pdf_report.html', scan=scan)
        
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            
            # Set content and wait for it to load
            page.set_content(html_content, wait_until='networkidle')
            
            # Generate PDF
            pdf_bytes = page.pdf(
                format='A4',
                margin={
                    'top': '2cm',
                    'right': '2cm',
                    'bottom': '2cm',
                    'left': '2cm'
                },
                print_background=True
            )
            
            browser.close()
            
            pdf_file = io.BytesIO(pdf_bytes)
            pdf_file.seek(0)
            return pdf_file
            
    except Exception as e:
        logger.error(f"Error generating PDF: {str(e)}", exc_info=True)
        return None
