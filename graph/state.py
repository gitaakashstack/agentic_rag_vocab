from typing import TypedDict, List
from langchain_core.documents import Document


class GraphState(TypedDict):
    question: str
    rag_answer: str
    relevant_docs: List[Document]
    generated_answer: str
#   word: str