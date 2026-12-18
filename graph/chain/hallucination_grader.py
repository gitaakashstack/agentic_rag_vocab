import os

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field

load_dotenv()

llm = ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-6-luna"))


class GradeHallucination(BaseModel):
    """Binary score for hallucination present in generation answer."""

    binary_score: str = Field(
        description="Answer is grounded in the facts, 'yes' or 'no'"
    )
llm_with_struct_output = llm.with_structured_output(GradeHallucination)

# Prompt taken from rlm/rag-hallucinations
system_message = """
    You are a grader assessing whether an LLM generation is grounded in / supported by a set of retrieved facts. 
    Give a binary score 1 or 0, where 1 means that the answer is grounded in / supported by the set of facts.
    """
human_message = "Facts: \n\n {documents} \n\n LLM generation: {generation}"

prompt = ChatPromptTemplate(
    [
        ("system", system_message),
        ("human", human_message),
    ]
)

hallucination_grader = prompt | llm_with_struct_output