import os
import sys
import sqlite3
from response_formatter import format_sql_response

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.db_utils import get_database

load_dotenv()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "database", "healthcare.db")

db = get_database()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)


def execute_sql_raw(sql):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(sql)

    rows = cursor.fetchall()
    columns = [description[0] for description in cursor.description]

    conn.close()

    return columns, rows


def sql_agent(question):
    schema = db.get_table_info()

    prompt = PromptTemplate(
        input_variables=["schema", "question"],
        template="""
You are an expert SQLite developer.

Below is the database schema.

{schema}

Rules:
1. Use ONLY the given table and columns.
2. Always wrap column names containing spaces in double quotes.
3. Never invent column names.
4. Generate ONLY ONE SQLite SELECT query.
5. Return ONLY SQL.
6. No explanation.
7. SQLite syntax only.
8.If using COUNT, always include the COUNT result in SELECT output.

Question:
{question}

SQL:
"""
    )

    chain = prompt | llm

    sql = chain.invoke({
        "schema": schema,
        "question": question
    }).content

    sql = sql.replace("```sql", "").replace("```", "").strip()

    if not sql.upper().startswith("SELECT"):
        return {
            "agent": "SQL Agent",
            "answer": "Unsafe SQL generated.",
            "sql_query": sql,
            "columns": [],
            "data": []
        }

    try:
        columns, rows = execute_sql_raw(sql)
        formatted_answer = format_sql_response(
            question,
            columns,
            rows,
            sql
        )
        return {
            "agent": "SQL Agent",
            "answer": formatted_answer,
            "sql_query": sql,
            "columns": columns,
            "data": rows
        }

    except Exception as e:
        return {
            "agent": "SQL Agent",
            "answer": str(e),
            "sql_query": sql,
            "columns": [],
            "data": []
        }