from langgraph.graph import StateGraph

from graph.consts import RETRIEVAL, WEB_SEARCH, GENERATION, NOT_SUPPORTED
from graph.node.generate import generate
from graph.node.retriever import retrieve
from graph.node.web_search import web_search
from graph.routers import is_retrieved_docs_relevant
from graph.state import GraphState

graph = StateGraph(state_schema=GraphState)

graph.add_node(RETRIEVAL, retrieve)
graph.add_node(WEB_SEARCH, web_search)
graph.add_node(GENERATION, generate)

graph.set_entry_point(RETRIEVAL)
graph.add_edge(WEB_SEARCH, GENERATION)

graph.add_conditional_edges(RETRIEVAL, is_retrieved_docs_relevant, path_map={
    RETRIEVAL: RETRIEVAL,
    WEB_SEARCH: WEB_SEARCH,
    NOT_SUPPORTED: NOT_SUPPORTED
})