from pypdf import PdfReader
from io import BytesIO


def extract_text_from_pdf(pdf_file):

    reader = PdfReader(BytesIO(pdf_file))
    pages = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text()

        if text and text.strip():
            pages.append({
                "text": text,
                "page": page_number
            })

    return pages
