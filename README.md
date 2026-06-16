# RAG Document QA

A FastAPI-based Retrieval-Augmented Generation (RAG) backend for uploading documents, indexing their text in ChromaDB, and asking grounded questions over the uploaded content.

The app supports TXT, PDF, and DOCX uploads. Uploaded files are stored in Azure Blob Storage, while extracted document chunks and embeddings are stored locally in a persistent ChromaDB database.

## Features

- Upload TXT, PDF, and DOCX documents
- Store original files in Azure Blob Storage
- Extract and chunk document text
- Create embeddings with Azure OpenAI
- Store vectors in local ChromaDB
- Ask questions against the indexed documents
- Generate grounded answers using retrieved document chunks

## Tech Stack

- FastAPI
- Azure OpenAI
- Azure Blob Storage
- ChromaDB
- LangChain text splitters
- PyMuPDF for PDF parsing
- python-docx for DOCX parsing

## Project Structure

```text
.
├── main.py
├── routers/
│   ├── ask.py
│   └── upload.py
├── services/
│   ├── answerer.py
│   ├── blob_service.py
│   ├── chunker.py
│   ├── embedder.py
│   └── vector_store.py
├── utils/
│   └── text_extractor.py
├── chroma_db/
├── requirements.txt
└── README.md
```

## Prerequisites

- Python 3.11 or newer
- Azure Storage account with a Blob container
- Azure OpenAI resource with:
  - one chat model deployment
  - one embedding model deployment

## Setup

1. Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Create a `.env` file in the project root:

```env
AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
AZURE_OPENAI_API_KEY=your_azure_openai_api_key
AZURE_OPENAI_DEPLOYMENT=your_chat_deployment_name
AZURE_OPENAI_EMBED_DEPLOYMENT=your_embedding_deployment_name

AZURE_STORAGE_CONNECTION_STRING=your_azure_storage_connection_string
AZURE_CONTAINER_NAME=your_blob_container_name
```

## Run the API

```powershell
uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API docs are available at:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

### Health Check

```http
GET /
```

Example response:

```json
{
  "message": "RAG QA System is running "
}
```

### Upload a Document

```http
POST /upload
```

Form data:

- `file`: TXT, PDF, or DOCX file

Example with curl:

```bash
curl -X POST "http://127.0.0.1:8000/upload" \
  -F "file=@sample.pdf"
```

Example response:

```json
{
  "filename": "sample.pdf",
  "blob_url": "https://...",
  "chunks_created": 12,
  "status": "indexed"
}
```

### Ask a Question

```http
POST /ask
```

JSON body:

```json
{
  "question": "What is this document about?",
  "top_k": 3
}
```

Example with curl:

```bash
curl -X POST "http://127.0.0.1:8000/ask" \
  -H "Content-Type: application/json" \
  -d "{\"question\":\"What is this document about?\",\"top_k\":3}"
```

Example response:

```json
{
  "question": "What is this document about?",
  "answer": "The document is about ...",
  "retrieved_chunks": [
    "Relevant document chunk..."
  ],
  "num_chunks_used": 1
}
```

## How It Works

1. A document is uploaded through `/upload`.
2. The original file is saved to Azure Blob Storage.
3. Text is extracted from the uploaded file.
4. Text is split into overlapping chunks.
5. Each chunk is embedded using Azure OpenAI.
6. Chunks, embeddings, and metadata are stored in ChromaDB.
7. A question sent to `/ask` is embedded.
8. ChromaDB retrieves the most similar chunks.
9. Azure OpenAI generates an answer using only the retrieved context.

## Local Data

ChromaDB stores its persistent vector database in:

```text
chroma_db/
```

Delete this folder if you want to reset the local vector store.

## Notes

- The answer generator is instructed to use only retrieved document context.
- `top_k` controls how many chunks are retrieved for answering.
- The default embedding deployment name is `text-embedding-3-small` if `AZURE_OPENAI_EMBED_DEPLOYMENT` is not set.
- The default chat deployment name is `gpt-4o` if `AZURE_OPENAI_DEPLOYMENT` is not set.
