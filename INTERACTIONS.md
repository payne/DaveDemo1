# Interactions Log

## Session 1 - 2026-04-21

### Interaction 1
**User Request:** Track all the interactions in INTERACTIONS.md

**Action Taken:** Created this file to log all interactions in the session.

### Interaction 2
**User Request:** Take dave.pdf and break it into pages. Each page has a QR code on it. Scan the QR code and use the information in it to name the file.

**Action Taken:**
1. Created a Python virtual environment and installed dependencies (pypdf, pyzbar, pillow, pdf2image)
2. Installed system dependencies (zbar, poppler) via Homebrew
3. Created `split_pdf.py` script to:
   - Convert each PDF page to an image
   - Scan for QR codes using pyzbar
   - Extract page and save as individual PDF named by QR code content
4. Executed the script successfully

**Results:**
- Created `pages/` directory with 12 PDF files
- Page 1 (cover): `page_001.pdf` (no QR code detected)
- Pages 2-12: Named by QR code content (format: YYYYMMXXX)
  - `202601001.pdf` through `202601020_202601021.pdf`
- Pages with two QR codes have combined filenames (e.g., `202601004_202601005.pdf`)
