# convert_html_to_pdf

A simple Python tool to convert HTML resume to PDF while preserving all styling, colors, and formatting.

## Features

- Converts HTML files to PDF format
- Preserves all CSS styles, colors, and formatting
- Uses Playwright with Chromium for accurate rendering
- Professional quality PDF output

## Files

- `jayasankar_resume.html` - HTML resume with complete styling
- `convert_to_pdf.py` - Python script for HTML to PDF conversion
- `jayasankar_resume.pdf` - Generated PDF resume

## Requirements

- Python 3.x
- Playwright

## Installation

```bash
pip install -r requirements.txt
playwright install chromium
```

## Usage

```bash
python convert_to_pdf.py
```

The script will convert `jayasankar_resume.html` to `jayasankar_resume.pdf` in the same directory.

## Resume Features

- Clean, professional layout
- Two-page format
- Contact information with LinkedIn and GitHub links
- Comprehensive skills section in 2-column layout
- Projects and experience showcase
- Optimized for ATS (Applicant Tracking Systems)
