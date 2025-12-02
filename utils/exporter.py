# utils/exporter.py

import os
from fpdf import FPDF

EXPORT_DIR = "static/exports"

def save_as_markdown(content: str, topic: str) -> str:
    """Save the content as a Markdown file."""
    os.makedirs(EXPORT_DIR, exist_ok=True)
    filename = f"{topic.replace(' ', '_').lower()}.md"
    filepath = os.path.join(EXPORT_DIR, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    return filename

def sanitize_text_for_pdf(text: str) -> str:
    """
    Replace common incompatible Unicode characters with ASCII equivalents 
    to prevent FPDF from printing '?' or crashing.
    """
    replacements = {
        "\u2018": "'", "\u2019": "'",  # Smart single quotes
        "\u201c": '"', "\u201d": '"',  # Smart double quotes
        "\u2013": "-", "\u2014": "-",  # En-dash and Em-dash
        "\u2022": "-", "\u25cf": "-",  # Bullet points
        "…": "..."                     # Ellipsis
    }
    for char, replacement in replacements.items():
        text = text.replace(char, replacement)
    return text

def save_as_pdf(content: str, topic: str) -> str:
    """Save the content as a PDF file with basic sanitization."""
    os.makedirs(EXPORT_DIR, exist_ok=True)
    
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    # 1. Sanitize specific smart characters first (Smart quotes -> Regular quotes)
    # This prevents them from turning into '?' in the next step
    sanitized_content = sanitize_text_for_pdf(content)

    # 2. Safe Encode/Decode for any remaining unsupported characters
    # FPDF (standard) only supports Latin-1. This replaces unknown chars with '?'
    final_content = sanitized_content.encode("latin-1", "replace").decode("latin-1")

    # Write line by line
    for line in final_content.split("\n"):
        pdf.multi_cell(0, 10, line)

    filename = f"{topic.replace(' ', '_').lower()}.pdf"
    filepath = os.path.join(EXPORT_DIR, filename)
    
    try:
        pdf.output(filepath)
    except Exception as e:
        print(f"Error saving PDF: {e}")
        # Fallback if PDF fails? For now just let the error bubble or log it.
        
    return filename