
# OCR Extractor

This Python script extracts text from images or image-based PDFs using Tesseract OCR. It supports Polish and other languages if the appropriate Tesseract language data is installed.


## Requirements

- Python 3.6 or newer
- Tesseract OCR (with language data for your needs, e.g. Polish)
- Poppler (for PDF support)
- Python dependencies from `requirements.txt`


## System Tools Installation

### macOS
```
brew install tesseract tesseract-lang poppler
```

### Ubuntu/Debian
```
sudo apt-get update
sudo apt-get install python3-venv tesseract-ocr poppler-utils tesseract-ocr-pol
```

### Windows
- Download and install Tesseract: [Tesseract for Windows](https://github.com/UB-Mannheim/tesseract/wiki)
- Download and install Poppler: [Poppler for Windows](https://blog.alivate.com.au/poppler-windows/)
- Download Polish language data from [tessdata](https://github.com/tesseract-ocr/tessdata) and place `pol.traineddata` in your Tesseract `tessdata` folder.

## Python Virtual Environment Setup

1. Create a virtual environment:
   ```
   python3 -m venv .venv
   ```
2. Activate the virtual environment:
   - On macOS/Linux:
     ```
     source .venv/bin/activate
     ```
   - On Windows:
     ```
     .venv\Scripts\activate
     ```


## Python Dependencies Installation

With the virtual environment activated, install dependencies:
```
pip install -r requirements.txt
```


## Usage

**Always activate the virtual environment before running the script!**

### 1. Activate the virtual environment
On macOS/Linux:
```
source .venv/bin/activate
```
On Windows:
```
.venv\Scripts\activate
```

### 2. Run the script
```
python ocr_extractor.py <input_file> <output_file> [--lang <language>]
```

- `<input_file>`: Path to the image (png, jpg, jpeg, bmp, tiff, tif) or PDF file
- `<output_file>`: Path to the output .txt file
- `--lang <language>`: OCR language code (default: eng). Use 'pol' for Polish, 'pol+eng' for Polish and English.


### Examples

Extract text from an image:
```
python ocr_extractor.py sample.png output.txt
```

Extract text from a PDF:
```
python ocr_extractor.py document.pdf output.txt
```

Extract text from a Polish document:
```
python ocr_extractor.py polish_doc.pdf output.txt --lang pol
```


## Notes

- For PDFs, each page is processed separately and marked with page numbers.
- Ensure Tesseract and Poppler are properly installed and accessible in your PATH.
- The script assumes the PDF is image-based; it may not work well with text-based PDFs.
- If you get errors about missing Poppler or Tesseract, check your installation and PATH.