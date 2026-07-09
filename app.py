import streamlit as st
import pandas as pd
import sqlite3
import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), "agents"))

from orchestrator import orchestrator


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database", "healthcare.db")
POLICY_DIR = os.path.join(BASE_DIR, "data", "hospital_policies")


def get_database_stats():
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM patients")
        total_patients = cursor.fetchone()[0]

        cursor.execute('SELECT COUNT(DISTINCT "Hospital") FROM patients')
        total_hospitals = cursor.fetchone()[0]

        cursor.execute('SELECT COUNT(DISTINCT "Doctor") FROM patients')
        total_doctors = cursor.fetchone()[0]

        conn.close()

        return total_patients, total_hospitals, total_doctors

    except Exception:
        return 0, 0, 0


def get_policy_count():
    try:
        return len([f for f in os.listdir(POLICY_DIR) if f.endswith(".txt")])
    except Exception:
        return 0


st.set_page_config(
    page_title="Healthcare Query Assistant",
    page_icon="🏥",
    layout="wide"
)

st.markdown(
    """
    <style>
    .main-title {
        font-size: 34px;
        font-weight: 800;
        margin-bottom: 0px;
    }
    .subtitle {
        font-size: 16px;
        color: #666;
        margin-bottom: 25px;
    }
    .agent-badge {
        display: inline-block;
        padding: 6px 12px;
        border-radius: 20px;
        font-weight: 700;
        font-size: 14px;
        margin-bottom: 10px;
    }
    .sql-badge {
        background-color: #e8f5e9;
        color: #1b5e20;
    }
    .rag-badge {
        background-color: #e3f2fd;
        color: #0d47a1;
    }
    .fallback-badge {
        background-color: #ffebee;
        color: #b71c1c;
    }
    .answer-card {
        background-color: #f8f9fa;
        padding: 14px 18px;
        border-radius: 12px;
        border-left: 4px solid #4CAF50;
        margin-bottom: 12px;
    }
    .recent-chat {
        font-size: 14px;
        padding: 6px 0px;
        border-bottom: 1px solid #eee;
    }
    </style>
    """,
    unsafe_allow_html=True
)

if "messages" not in st.session_state:
    st.session_state.messages = []

if "recent_chats" not in st.session_state:
    st.session_state.recent_chats = []


with st.sidebar:
    st.title("🏥 Healthcare AI")

    st.markdown("### 📊 Database Stats")

    total_patients, total_hospitals, total_doctors = get_database_stats()
    total_policies = get_policy_count()

    st.metric("Total Patients", total_patients)
    st.metric("Hospitals", total_hospitals)
    st.metric("Doctors", total_doctors)
    st.metric("Policy Docs", total_policies)

    st.divider()

    st.markdown("### 🕘 Recent Chats")

    if st.session_state.recent_chats:
        for chat in st.session_state.recent_chats[-8:][::-1]:
            short_chat = chat[:45] + "..." if len(chat) > 45 else chat
            st.markdown(
                f"<div class='recent-chat'>• {short_chat}</div>",
                unsafe_allow_html=True
            )
    else:
        st.caption("No recent chats yet.")

    st.divider()

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.session_state.recent_chats = []
        st.rerun()


st.markdown("<div class='main-title'>RAG-Based Healthcare Query Assistant</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='subtitle'>Ask patient database questions or hospital policy questions using natural language.</div>",
    unsafe_allow_html=True
)

user_query = st.chat_input("Ask your healthcare query...")

if user_query:
    st.session_state.messages.append(("user", user_query))
    st.session_state.recent_chats.append(user_query)

    chat_history_text = ""

    for role, msg in st.session_state.messages[-6:]:
        if role == "user":
            chat_history_text += f"User: {msg}\n"
        else:
            chat_history_text += f"Assistant: {msg['answer']}\n"

    with st.spinner("Processing your query..."):
        result = orchestrator(user_query, chat_history_text)

    st.session_state.messages.append(("assistant", result))


for role, message in st.session_state.messages:
    if role == "user":
        with st.chat_message("user"):
            st.write(message)

    else:
        with st.chat_message("assistant"):

            agent = message.get("agent", "Unknown Agent")

            if agent == "SQL Agent":
                badge_class = "sql-badge"
                badge_text = "🟢 SQL Agent"
            elif agent == "RAG Agent":
                badge_class = "rag-badge"
                badge_text = "🔵 RAG Agent"
            else:
                badge_class = "fallback-badge"
                badge_text = "🔴 Fallback Agent"

            st.markdown(
                f"<span class='agent-badge {badge_class}'>{badge_text}</span>",
                unsafe_allow_html=True
            )

            st.info(message["answer"])

            if message.get("standalone_query") and message["standalone_query"] != message.get("original_query"):
                with st.expander("🧠 Conversation Memory"):
                    st.write("Rewritten Query:")
                    st.info(message["standalone_query"])

            if agent == "SQL Agent":
                with st.expander("🧾 Generated SQL"):
                    st.code(message.get("sql_query", ""), language="sql")

                if message.get("data"):
                    df = pd.DataFrame(
                        message["data"],
                        columns=message["columns"]
                    )

                    if len(df) > 1 or len(df.columns) > 1:
                        st.dataframe(
                            df,
                            use_container_width=True
                        )

            elif agent == "RAG Agent":
                with st.expander("📄 Retrieved Policy Context"):
                    st.write(message.get("retrieved_context", "No context found"))