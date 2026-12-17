from dataclasses import Field

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import BaseModel

load_dotenv()

class GradeDocuments(BaseModel):
    """Binary score for relevance check on retrieved documents"""

    binary_score: str = Field(description="Documents are relevant to the question, 'yes' or 'no'")

llm = ChatOpenAI(model="gpt-6-luna")
llm_with_struct_output = llm.with_structured_output()

system_message = """You are a grader assessing relevance of a retrieved document to a user question. 
    It does not need to be a stringent test. The goal is to filter out erroneous retrievals. 
    If the document contains keyword(s) or semantic meaning related to the user question, grade it as relevant. \n\n
    Give a binary score 'yes' or 'no' score to indicate whether the document is relevant to the question."""

human_message = "Retrieved document: \n\n {document} \n\n User question: {question}"

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_message),
        ("human", human_message),
    ]
)

retrieval_grader = prompt | llm_with_struct_output