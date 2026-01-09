#!/usr/bin/env python3
"""
HTML to PDF Converter for Resume
Converts jayasankar_resume.html to PDF while maintaining all styling, colors, and alignment.
"""

from playwright.sync_api import sync_playwright
import os

def convert_html_to_pdf(html_file, pdf_file):
    """
    Convert HTML file to PDF maintaining all styles and formatting.
    
    Args:
        html_file: Path to the HTML file
        pdf_file: Path where PDF will be saved
    """
    try:
        # Get absolute paths
        html_path = os.path.abspath(html_file)
        pdf_path = os.path.abspath(pdf_file)
        
        print(f"Converting {html_file} to PDF...")
        print(f"Input: {html_path}")
        print(f"Output: {pdf_path}")
        
        # Convert HTML to PDF using Playwright
        with sync_playwright() as p:
            # Launch browser
            browser = p.chromium.launch()
            page = browser.new_page()
            
            # Load HTML file
            page.goto(f"file:///{html_path.replace(chr(92), '/')}")
            
            # Wait for page to fully load
            page.wait_for_load_state('networkidle')
            
            # Generate PDF with high quality settings
            page.pdf(
                path=pdf_path,
                format='A4',
                print_background=True,
                margin={
                    'top': '0.5in',
                    'right': '0.5in',
                    'bottom': '0.5in',
                    'left': '0.5in'
                }
            )
            
            browser.close()
        
        print(f"\n✓ Successfully created PDF: {pdf_file}")
        print(f"  File size: {os.path.getsize(pdf_path) / 1024:.2f} KB")
        
    except Exception as e:
        print(f"\n✗ Error converting HTML to PDF: {e}")
        raise

if __name__ == "__main__":
    # Input and output files
    html_file = "jayasankar_resume.html"
    pdf_file = "jayasankar_resume.pdf"
    
    # Check if HTML file exists
    if not os.path.exists(html_file):
        print(f"Error: {html_file} not found!")
        exit(1)
    
    # Convert to PDF
    convert_html_to_pdf(html_file, pdf_file)
