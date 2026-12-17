from typing import Any, Dict

from langchain_core.documents import Document
from langchain_tavily import TavilySearch

from graph.state import GraphState


web_search_tool = TavilySearch(max_results=3)

def web_search(state: GraphState) -> Dict[str, Any]:
    print("--- Web Search ---")

    question = state["question"]
    documents = state["relevant_docs"]

    web_search_response = web_search_tool.invoke({ "query": question })
    results = web_search_response["results"]
    joined_tavily_result = "\n".join(
        [result["content"] for result in results]
    )

    result_docs = Document(page_content=joined_tavily_result)

    if documents is None:
        documents = result_docs
    else:
        documents.append(result_docs)

    return {"documents": documents}