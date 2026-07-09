import os
import sys
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.vectorstores import FAISS

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.embeddings import get_embedding_model

load_dotenv()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VECTOR_DB_PATH = os.path.join(BASE_DIR, "vectorstore", "faiss_index")

embedding_model = get_embedding_model()

vector_db = FAISS.load_local(
    VECTOR_DB_PATH,
    embedding_model,
    allow_dangerous_deserialization=True
)

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.2
)


def rag_agent(user_query):
    docs = vector_db.similarity_search(user_query, k=3)

    context = "\n\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are a hospital policy assistant.
Answer the user question only using the given context.

Context:
{context}

Question:
{user_query}

Answer:
"""

    response = llm.invoke(prompt)

    return {
        "agent": "RAG Agent",
        "answer": response.content,
        "retrieved_context": context
    }


if __name__ == "__main__":
    query = "What is the hospital discharge policy?"
    result = rag_agent(query)

    print("Agent:", result["agent"])
    print("Answer:", result["answer"])