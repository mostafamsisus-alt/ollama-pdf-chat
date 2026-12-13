# Ask a PDF with Ollama

A local command-line prototype that separates finding evidence from generating an answer. Inspect matching text and page numbers before running a model. Includes a two-page example PDF.

## Try retrieval first

Use Python 3.11 or 3.12 in a virtual environment.

    python -m pip install -r requirements.txt
    python chat.py example.pdf "deadline" --search-only
    python -m unittest

Expected excerpt

    [p. 2] The project deadline is Friday at noon.

## Generate an answer

Install Ollama, open the desktop app and download a small model once.

    ollama pull llama3.2:1b
    python chat.py example.pdf "When is the project deadline?"

Use --model to choose another installed model. Only the question and up to three matching passages go to the local Ollama endpoint. Each question starts a new session.

## Scanned pages

Install Tesseract separately, add it to PATH and install the appropriate language data. For English and Arabic scans run

    python chat.py notes.pdf "المحاضرة" --ocr eng+ara --search-only

OCR runs on pages with no extracted text. Mixed pages may need manual review.

## How it works

PyMuPDF extracts text by page. Overlapping 220-word windows preserve some context across boundaries. TF-IDF ranks passages by lexical similarity. If no terms overlap, generation is skipped. Common words can produce weak matches, and paraphrases can be missed. Check generated claims against the PDF. Model citations are not independently validated.

Tests cover page selection, Arabic retrieval, missing matches and a mocked Ollama request. Live inference requires a running local model. Use trusted PDFs and keep private files outside the repository.
