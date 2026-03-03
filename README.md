# RAG Document Intelligence

A Retrieval-Augmented Generation (RAG) system for intelligent document processing and querying.

## Project Structure

```
rag-document-intelligence/
├── app/
│   ├── main.py
│   └── rag/
│       ├── ingest.py
│       ├── query.py
│       └── store.py
├── requirements.txt
├── Dockerfile
├── .env.example
└── README.md
```

## Getting Started

1. Clone the repository
2. Copy `.env.example` to `.env` and configure your settings
3. Install dependencies: `pip install -r requirements.txt`
4. Run the application: `python app/main.py`

## Development

### Using Docker

```bash
docker build -t rag-document-intelligence .
docker run -it rag-document-intelligence
```

## Components

- **ingest.py**: Document ingestion and preprocessing
- **query.py**: Query handling and document retrieval
- **store.py**: Storage and vector embedding management
