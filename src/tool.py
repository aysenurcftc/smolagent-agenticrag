from smolagents import Tool
from langchain_community.vectorstores import FAISS
from typing import Any

class SemanticRetrieverTool(Tool):
    name = "semantic_retriever"
    description = """Performs semantic search in PDF documents to retrieve relevant sections. """
    inputs = {
        "query": {
            "type": "string",
            "description": "Search query. Should be clear and specific."
        }
    }
    output_type = "string"

    def __init__(self, vector_store: FAISS, top_k: int = 5, **kwargs):
        super().__init__(**kwargs)
        self.vector_store = vector_store
        self.top_k = top_k

    def forward(self, query: str) -> str:
        """ Perform semantic search """
        if not isinstance(query, str) or not query.strip():
            return "Error: Please provide a valid query."


        try:
            #similarity search with scores
            docs_with_scores = self.vector_store.similarity_search_with_score(
                query, k=self.top_k,
            )

            if not docs_with_scores:
                return "No relevant documents found."

            result = f"\n Found {len(docs_with_scores)} results for {query}\n"
            result += "=" * 50 + "\n"

            for i, (doc, score) in enumerate(docs_with_scores, 1):
                result += f"\n📄 Document {i} (Similarity: {1 - score:.3f})\n"
                result += f"📁 Source: {doc.metadata.get('filename', 'Unknown')}\n"
                result += f"📝 Content:\n{doc.page_content}\n"
                result += "-" * 30 + "\n"

            return result

        except Exception as e:
            return f"Search error: {str(e)}"



class FinalAnswerTool(Tool):
    name = "final_answer"
    description = "Provides a final answer to the given problem"
    inputs = {'answer': {'type' : 'any', 'description': 'The final answer to the problem'}}
    output_type = "any"

    def forward(self, answer: Any) -> Any:
        return answer

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.is_initialized = False
































