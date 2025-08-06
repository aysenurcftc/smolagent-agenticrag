import os
from typing import List
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain.docstore.document import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter
from src.config import Config

def load_and_process_pdf(pdf_loader: str, config: Config) -> List[Document]:
    """ Load and process PDF documents """

    pdf_files = list(Path(pdf_loader).glob("*.pdf"))

    if not pdf_files:
        raise ValueError(f"No PDF files found in: {pdf_loader}")

    print(f"Found {len(pdf_files)} PDF files.")

    source_docs = []
    for pdf_file in pdf_files:
        try:
            loader = PyPDFLoader(str(pdf_file))
            pdf_docs = loader.load()

            for doc in pdf_docs:
                doc.metadata.update({
                    "filename": pdf_file.name,
                    "file_path": str(pdf_file),
                })
                source_docs.append(doc)

            print(f"✓ Loaded {pdf_file.name} ({len(pdf_docs)} pages)")

        except Exception as e:
            print(f"✗ Failed to load {pdf_file.name}: {e}")

    if not source_docs:
        raise ValueError("No PDFs could be loaded!")

    # Split text into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=config.CHUNK_SIZE,
        chunk_overlap=config.CHUNK_OVERLAP,
        add_start_index=True,
        strip_whitespace=True,
        separators=["\n\n", "\n", ".", " ", ""],
    )

    docs_processed = text_splitter.split_documents(source_docs)
    print(f"Created {len(docs_processed)} chunks.")

    return docs_processed
