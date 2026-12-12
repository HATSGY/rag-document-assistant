
from pypdf import PdfReader
import os


def load_document(file_path):

    text = ""

    if file_path.endswith(".pdf"):

        reader = PdfReader(file_path)

        for page_number, page in enumerate(reader.pages):
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    elif file_path.endswith(".txt"):

        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()

    else:
        raise ValueError("Unsupported file format")

    return text
