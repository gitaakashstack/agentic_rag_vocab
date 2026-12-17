from graph.chain.retrieval_grader import retrieval_grader, GradeDocuments
from graph.consts import GENERATION, WEB_SEARCH, NOT_SUPPORTED
from graph.state import GraphState


def is_retrieved_docs_relevant(state: GraphState) -> str:
    relevant_docs = state["relevant_docs"]
    question = state["question"]

    score:GradeDocuments = retrieval_grader.invoke({
        "question": question,
        "document": relevant_docs,
    })

    if score.binary_score == "yes":
        return GENERATION
    elif score.binary_score == "no":
        return WEB_SEARCH
    else:
        return NOT_SUPPORTED