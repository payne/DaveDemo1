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

### Interaction 3
**User Request:** Create a markdown file describing the model that was used for this session.

**Action Taken:** Created `MODEL.md` with details about Claude Opus 4.5 (claude-opus-4-5-20251101), including model ID, provider, knowledge cutoff, and capabilities demonstrated in this session.

### Interaction 4
**User Request:** Create a requirements.txt for the python

**Action Taken:** Created `requirements.txt` with pinned versions of all Python dependencies:
- pdf2image==1.17.0
- pillow==12.2.0
- pypdf==6.10.2
- pyzbar==0.1.9
