# DocuMind – Retrieval-Augmented Generation Assistant

## Overview

DocuMind is a Python-based Retrieval-Augmented Generation (RAG) application that allows users to upload documents and ask questions based on their content.

Instead of relying entirely on an LLM's pretrained knowledge, DocuMind retrieves relevant passages from uploaded documents and uses them as context to generate answers.

If the requested information is unavailable in the documents, the system provides an appropriate response.

## Features

- PDF and TXT document support.
- Automatic text extraction.
- Text chunking with overlapping sections.
- Text embeddings using Sentence Transformers.
- Vector storage using ChromaDB.
- Semantic search and document retrieval.
- AI-generated answers using Google Gemini.
- Source references with filename and chunk number.
- Retrieved passages displayed alongside answers.
- Missing-information handling.
- Streamlit web interface.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| PyPDF | PDF text extraction |
| LangChain Text Splitters | Text chunking |
| Sentence Transformers | Embedding generation |
| ChromaDB | Vector database |
| Google Gemini API | Answer generation |
| NumPy | Vector similarity calculations |

## Architecture

1. User uploads PDF or TXT documents.
2. Text is extracted from uploaded documents.
3. Extracted text is divided into smaller chunks.
4. Sentence Transformers generates embeddings.
5. ChromaDB stores document chunks and embeddings.
6. User submits a question.
7. The question is converted into an embedding.
8. Semantic search retrieves relevant passages.
9. Gemini generates an answer using retrieved context.
10. The application displays the answer and source references.

## Project Structure

```text
rag-document-assistant/
│
├── app.py
├── document_loader.py
├── chunking.py
├── embeddings.py
├── vector_store.py
├── rag_pipeline.py
├── documents/
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/HATSGY/rag-document-assistant.git
cd rag-document-assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Gemini API

Create a `.env` file in the project directory.

```env
GEMINI_API_KEY=your_api_key_here
```

Get an API key from Google AI Studio:

https://aistudio.google.com/apikey

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Testing

The application was tested using multiple text documents.

Test scenarios:

1. Questions whose answers exist in the uploaded documents.
2. Questions requiring retrieval from different documents.
3. Questions involving specific information from documents.
4. Questions whose answers are not available in the uploaded documents.

## Limitations

- Answer quality depends on the content and quality of uploaded documents.
- Scanned PDFs may require OCR processing.
- Retrieval accuracy depends on embedding similarity and threshold configuration.
- Gemini API access requires an API key and is subject to service availability and usage limits.

## Future Improvements

- Support for DOCX documents.
- OCR for scanned PDFs.
- Multiple document management.
- Improved retrieval and reranking.
- Conversation history.
- More advanced source citations.

## Author

Arya Mhatre

## Project Type

Artificial Intelligence | Generative AI | Retrieval-Augmented Generation
