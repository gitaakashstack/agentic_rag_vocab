from typing import Dict, Any

from graph.state import GraphState


def grade_documents(state: GraphState) -> Dict[str, Any]:
    """
        Determines whether the retrieved documents are relevant to the question
        If any document is not relevant, we will set a flag to run web search

        Args:
            state (dict): The current graph state

        Returns:
            state (dict): Filtered out irrelevant documents and updated web_search state
    """
    print(f"--- Grade documents ---")

