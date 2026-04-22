#!/usr/bin/env python3
"""Split PDF pages and name them based on QR code content."""

import os
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from pdf2image import convert_from_path
from pyzbar.pyzbar import decode

def extract_qr_codes(image):
    """Extract QR code data from an image."""
    decoded = decode(image)
    qr_data = []
    for obj in decoded:
        if obj.type == 'QRCODE':
            qr_data.append(obj.data.decode('utf-8'))
    return qr_data

def sanitize_filename(name):
    """Make a string safe for use as a filename."""
    # Replace characters that are problematic in filenames
    for char in ['/', '\\', ':', '*', '?', '"', '<', '>', '|']:
        name = name.replace(char, '-')
    return name.strip()

def main():
    pdf_path = Path('/Users/mpayne/git/DaveDemo1/dave.pdf')
    output_dir = Path('/Users/mpayne/git/DaveDemo1/pages')
    output_dir.mkdir(exist_ok=True)

    print(f"Reading PDF: {pdf_path}")
    reader = PdfReader(pdf_path)
    num_pages = len(reader.pages)
    print(f"Total pages: {num_pages}")

    # Convert PDF pages to images for QR code detection
    print("Converting pages to images for QR code scanning...")
    images = convert_from_path(pdf_path, dpi=200)

    results = []

    for i, (page, image) in enumerate(zip(reader.pages, images)):
        page_num = i + 1
        print(f"\nProcessing page {page_num}...")

        # Extract QR codes from the image
        qr_codes = extract_qr_codes(image)
        print(f"  Found {len(qr_codes)} QR code(s): {qr_codes}")

        # Determine filename from QR code
        if qr_codes:
            # Use the first QR code as the filename
            # If multiple QR codes, join them
            if len(qr_codes) == 1:
                filename = sanitize_filename(qr_codes[0])
            else:
                # Sort QR codes to get consistent ordering
                sorted_codes = sorted(qr_codes)
                filename = sanitize_filename('_'.join(sorted_codes))
        else:
            # Fallback to page number if no QR code found
            filename = f"page_{page_num:03d}"

        # Write single page PDF
        writer = PdfWriter()
        writer.add_page(page)

        output_path = output_dir / f"{filename}.pdf"

        # Handle duplicate filenames
        counter = 1
        original_filename = filename
        while output_path.exists():
            filename = f"{original_filename}_{counter}"
            output_path = output_dir / f"{filename}.pdf"
            counter += 1

        with open(output_path, 'wb') as f:
            writer.write(f)

        print(f"  Saved: {output_path.name}")
        results.append({
            'page': page_num,
            'qr_codes': qr_codes,
            'filename': output_path.name
        })

    print("\n" + "="*50)
    print("Summary:")
    print("="*50)
    for r in results:
        print(f"Page {r['page']:2d}: {r['filename']} (QR: {r['qr_codes']})")

    return results

if __name__ == '__main__':
    main()
