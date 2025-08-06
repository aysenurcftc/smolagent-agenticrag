# PDF RAG System

Flask-based RAG system for semantic search in PDF documents.

## Features

- AI-powered search in PDF documents
- FAISS vector database
- Web interface and REST API
- Docker support

### Installation

```bash
git clone <repository-url>
cd pdf-rag-system
pip install -r requirements.txt
```

### Create .env file:
```bash
HF_TOKEN=your_huggingface_token
```

### With Docker

```bash
docker build -t pdf-rag .
docker run -p 5000:5000 pdf-rag
```

###  Running
```bash
python api/app.py
```



