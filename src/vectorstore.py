from typing import List
from langchain.docstore.document import Document
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from src.config import Config


def create_faiss_vectorstore(documents: List[Document],
                             config: Config,
                             ) -> FAISS:

    """ Create FAISS vector store """

    embedding_model = HuggingFaceEmbeddings(
        model_name=config.EMBEDDING_MODEL,
        model_kwargs={"device": "cpu"},
    )

    vector_store = FAISS.from_documents(documents, embedding_model)

    return vector_store

