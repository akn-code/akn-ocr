#!/usr/bin/env python3
"""
OCR Extractor Script
Extracts text from images or image-based PDFs using Tesseract OCR.
"""

import argparse
import os
from PIL import Image
import pytesseract
from pdf2image import convert_from_path
import sys

def extract_text_from_image(image_path, lang='eng'):
    """Extract text from a single image file."""
    try:
        image = Image.open(image_path)
        text = pytesseract.image_to_string(image, lang=lang)
        return text
    except Exception as e:
        print(f"Error processing image {image_path}: {e}")
        return ""

def extract_text_from_pdf(pdf_path, lang='eng'):
    """Extract text from a PDF by converting pages to images and OCRing them."""
    try:
        pages = convert_from_path(pdf_path)
        full_text = ""
        for page_num, page in enumerate(pages, start=1):
            text = pytesseract.image_to_string(page, lang=lang)
            full_text += f"--- Page {page_num} ---\n{text}\n\n"
        return full_text
    except Exception as e:
        print(f"Error processing PDF {pdf_path}: {e}")
        return ""

def main():
    parser = argparse.ArgumentParser(description="Extract text from image or PDF using OCR.")
    parser.add_argument("input_file", help="Path to the input image or PDF file.")
    parser.add_argument("output_file", help="Path to the output .txt file.")
    parser.add_argument("--lang", default="eng", help="OCR language code (default: eng). Use 'pol' for Polish.")
    args = parser.parse_args()

    input_file = args.input_file
    output_file = args.output_file
    lang = args.lang

    if not os.path.exists(input_file):
        print(f"Error: Input file '{input_file}' does not exist.")
        sys.exit(1)

    # Determine file type
    _, ext = os.path.splitext(input_file.lower())

    if ext in ['.png', '.jpg', '.jpeg', '.bmp', '.tiff', '.tif']:
        text = extract_text_from_image(input_file, lang)
    elif ext == '.pdf':
        text = extract_text_from_pdf(input_file, lang)
    else:
        print(f"Error: Unsupported file type '{ext}'. Supported: png, jpg, jpeg, bmp, tiff, tif, pdf")
        sys.exit(1)

    # Write to output file
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(text)
        print(f"Text extracted and saved to '{output_file}'")
    except Exception as e:
        print(f"Error writing to output file: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()