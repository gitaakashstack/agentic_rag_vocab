from typing import Any, Dict, List

from langchain_core.documents import Document

from graph.chain.generator import generator
from graph.state import GraphState


def generate(state: GraphState) -> Dict[str, Any]:
    question = state["question"]
    relevant_docs = state["relevant_docs"]
    str_content = format_docs(relevant_docs)

    generated_result = generator.invoke({
        "question": question,
        "context": str_content,
    })

    return { "generated_answer": generated_result }

def format_docs(docs: List[Document]) -> str:
    return  "\n\n".join([doc.page_content for doc in docs])