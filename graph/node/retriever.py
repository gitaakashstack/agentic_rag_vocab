import os
from typing import Dict, Any

from langchain_openai import OpenAIEmbeddings
from langchain_pinecone import PineconeVectorStore

from graph.state import GraphState

embeddings = OpenAIEmbeddings(
    model=os.getenv("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small"),
    dimensions=512
)

vector_db_retriever = PineconeVectorStore(
    index_name=os.getenv("PINECONE_INDEX_NAME"),
    embedding=embeddings,
).as_retriever()

def retrieve(state: GraphState) -> Dict[str, Any]:
    """
    Retrieves documents from vector store

    Args:
        state (GraphState): GraphState object
    Returns:
        Dict[str, Any]: Dictionary of retrieved documents
    """
    print("--- Retrieving Node ---")

    question = state["question"]
    docs = vector_db_retriever.invoke(question)

    return {"docs": docs}
