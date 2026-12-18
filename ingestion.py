import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_pinecone import PineconeVectorStore

from vocab_loader import load_vocab_folder

load_dotenv()

docs = load_vocab_folder("docs")

print(f"Loaded {len(docs)} docs")

# Text splitter not needed as there is One document per word-meaning pair which is a better choice here instead of chunking with text splitters

#  the default length of the embedding vector is 1536 for text-embedding-3-small
embeddings = OpenAIEmbeddings(
    model='text-embedding-3-small',
    dimensions=512,
)

print("Ingesting...")

PineconeVectorStore.from_documents(
    embedding=embeddings,
    documents=docs,
    index_name=os.getenv("PINECONE_INDEX_NAME"),
)

print("Ingestion Finished")