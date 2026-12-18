from graph.chain.hallucination_grader import GradeHallucination, hallucination_grader
from graph.chain.retrieval_grader import retrieval_grader, GradeDocuments
from graph.consts import GENERATION, WEB_SEARCH, NOT_SUPPORTED, ENDED
from graph.state import GraphState


def is_retrieved_docs_relevant(state: GraphState) -> str:

    print(f"--- Grading retrieved docs ---")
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


def is_answer_grounded(state: GraphState) -> str:

    print(f"--- Grading Hallucination ---")
    relevant_docs = state["relevant_docs"]
    answer = state["generated_answer"]

    score: GradeHallucination = hallucination_grader.invoke({
        "generation": answer,
        "documents": relevant_docs,
    })

    if score.binary_score == "yes":
        return WEB_SEARCH
    elif score.binary_score == "no":
        return ENDED
    else:
        return NOT_SUPPORTED