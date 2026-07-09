import os
import sys
from dotenv import load_dotenv
from langchain_groq import ChatGroq

from sql_agent import sql_agent
from rag_agent import rag_agent

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.logger import log_query

load_dotenv()

classifier_llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)


def classify_query(user_query, chat_history=""):
    prompt = f"""
You are a healthcare assistant router.

Use the conversation history to understand follow-up questions.

Classify the user query into exactly one category:

SQL:
Questions about patient records, counts, averages, billing amounts, doctors, hospitals, age, gender, medical conditions, admissions, discharge dates, test results.

RAG:
Questions about hospital policies, rules, procedures, insurance approval, discharge policy, billing policy, emergency policy, admission policy.

OUT_OF_SCOPE:
Questions unrelated to healthcare patient records or hospital policy documents.

Conversation History:
{chat_history}

Current User Query:
{user_query}

Return only one word:
SQL or RAG or OUT_OF_SCOPE
"""

    response = classifier_llm.invoke(prompt).content.strip().upper()

    if response == "SQL":
        return "sql"

    if response == "RAG":
        return "rag"

    return "out_of_scope"


def rewrite_followup_question(user_query, chat_history=""):
    if not chat_history:
        return user_query

    prompt = f"""
Rewrite the current user query into a complete standalone question using the conversation history.

Conversation History:
{chat_history}

Current User Query:
{user_query}

Rules:
- If the current question is already complete, return it unchanged.
- Resolve words like them, those, it, this, that using conversation history.
- Return only the rewritten question.
"""

    response = classifier_llm.invoke(prompt).content.strip()
    return response


def orchestrator(user_query, chat_history=""):
    standalone_query = rewrite_followup_question(user_query, chat_history)
    agent = classify_query(standalone_query, chat_history)

    if agent == "sql":
        result = sql_agent(standalone_query)

    elif agent == "rag":
        result = rag_agent(standalone_query)

    else:
        result = {
            "agent": "Fallback Agent",
            "answer": "This assistant only supports healthcare patient database queries and hospital policy questions.",
            "sql_query": "",
            "columns": [],
            "data": []
        }

    result["original_query"] = user_query
    result["standalone_query"] = standalone_query

    log_query(user_query, result["agent"])

    return result