# AI Document Q&A & Intelligent File Organizer

An AI-powered document question-answering application that allows users to upload documents and ask questions using Retrieval-Augmented Generation (RAG).

## Features

- Upload multiple PDF, DOCX, and TXT files
- Extract text from documents
- Split documents into smaller chunks
- Generate semantic embeddings using Sentence Transformers
- Semantic search using FAISS
- Ask questions in natural language
- Generate grounded answers using Google Gemini
- Display retrieved source documents
- Detect duplicate files

## RAG Pipeline

```text
User Upload
    ↓
Text Extraction
    ↓
Text Chunking
    ↓
Embeddings
    ↓
FAISS Vector Search
    ↓
Relevant Chunks
    ↓
Google Gemini
    ↓
Final Answer
```

## Technologies

- Python
- Streamlit
- Sentence Transformers
- FAISS
- LangChain
- Google Gemini
- PyPDF
- python-docx
- NumPy
- Pandas

## Project Structure

```text
AI-Document-QA-File-Organizer/
│
├── app/
│   ├── chunker.py
│   ├── classifier.py
│   ├── document_search.py
│   ├── duplicate_detector.py
│   ├── extractor.py
│   ├── main.py
│   ├── scanner.py
│   ├── vector_store.py
│   └── web.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

```bash
pip install -r requirements.txt
```

## How It Works

1. Upload PDF, DOCX, or TXT documents through the Streamlit interface.
2. The application extracts text from the uploaded documents.
3. The extracted text is divided into smaller chunks.
4. Sentence Transformers converts the chunks into embeddings.
5. FAISS stores the embeddings for semantic search.
6. The user enters a natural-language question.
7. FAISS retrieves the most relevant document chunks.
8. The retrieved chunks are provided to Google Gemini as context.
9. Gemini generates an answer based on the retrieved information.
10. The application displays the answer and source document names.

## Run the Application

```bash
streamlit run app/web.py
```

## Duplicate Detection

The application uses SHA-256 hashing to identify duplicate files without automatically deleting them.

## Supported Documents

- PDF
- DOCX
- TXT
