# 🏥 RAG-Based Healthcare Query Assistant

![Python](https://img.shields.io/badge/Python-3.10-blue)
![LangChain](https://img.shields.io/badge/LangChain-Framework-green)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-red)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue)
![FAISS](https://img.shields.io/badge/VectorDB-FAISS-orange)
![Groq](https://img.shields.io/badge/LLM-Groq-purple)
![Gemini](https://img.shields.io/badge/RAG-Gemini-blueviolet)

---

# 📌 Project Overview

Healthcare organizations maintain two different types of information:

- Structured patient records stored inside relational databases.
- Unstructured hospital policy documents stored as text documents.

Traditional chatbots cannot efficiently answer both types of questions.

This project solves this problem using a **Multi-Agent AI Architecture** where an intelligent **Orchestrator Agent** automatically decides whether a user query should be answered using:

- SQL Database
- Retrieval-Augmented Generation (RAG)

The assistant supports conversational follow-up questions using conversation memory and also handles unrelated queries using a fallback agent.

---

# 🎯 Problem Statement

Healthcare staff often need answers from multiple data sources.

Example:

Database Questions

- How many diabetic patients are there?
- Average age of diabetic patients?
- Which hospital has the highest number of patients?

Policy Questions

- What is the hospital discharge policy?
- Is insurance approval required before surgery?
- What documents are required during admission?

Instead of manually searching databases and documents separately, this assistant automatically routes every query to the appropriate AI agent.

---

# 🚀 Features

✅ Multi-Agent Architecture

✅ Intelligent Query Routing

✅ Natural Language to SQL

✅ Retrieval-Augmented Generation (RAG)

✅ Conversation Memory

✅ Semantic Search using FAISS

✅ SQLite Database Integration

✅ Hospital Policy Knowledge Base

✅ Fallback Agent

✅ Data Validation

✅ Agent Routing Logs

✅ Evaluation Pipeline

✅ Streamlit Chat Interface

---

# 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| Language | Python |
| Frontend | Streamlit |
| Framework | LangChain |
| SQL LLM | Groq (Llama-3.3-70B-Versatile) |
| Orchestrator LLM | Groq (Llama-3.1-8B-Instant) |
| RAG LLM | Google Gemini 2.0 Flash |
| Embedding Model | jina-embeddings-v3 |
| Vector Database | FAISS |
| Database | SQLite |
| Data Processing | Pandas |
| Environment | dotenv |

---

# 🏗️ System Architecture

```
                     User
                       │
                       ▼
              Streamlit Interface
                       │
                       ▼
            Conversation Memory
                       │
                       ▼
             Orchestrator Agent
                       │
          ┌────────────┴────────────┐
          │                         │
          ▼                         ▼
     SQL Agent                 RAG Agent
          │                         │
          ▼                         ▼
   SQLite Database         FAISS Vector Store
          │                         │
          └────────────┬────────────┘
                       ▼
              Response Formatter
                       │
                       ▼
                Final Response
```

---

# 📂 Project Structure

```
healthcare-rag-assistant/

│
├── agents/
│   ├── orchestrator.py
│   ├── sql_agent.py
│   ├── rag_agent.py
│   └── response_formatter.py
│
├── database/
│   ├── healthcare.db
│   ├── create_db.py
│   ├── db_utils.py
│   └── validate_data.py
│
├── data/
│   ├── healthcare_dataset.csv
│   └── hospital_policies/
│
├── logs/
│
├── screenshots/
│
├── utils/
│   ├── embeddings.py
│   ├── create_vectorstore.py
│   └── logger.py
│
├── vectorstore/
│
├── app.py
├── evaluation.py
├── test_queries.md
├── requirements.txt
├── .gitignore
└── README.md
```

---

# 🤖 Agent Descriptions

## 1. Orchestrator Agent

The Orchestrator Agent is responsible for understanding the user's intent.

Responsibilities

- Reads conversation history
- Understands follow-up questions
- Classifies user query
- Routes query to SQL Agent or RAG Agent
- Routes unrelated questions to Fallback Agent

---

## 2. SQL Agent

The SQL Agent converts natural language into SQL queries using Groq Llama.

Example

Input

```
How many diabetic patients are there?
```

Generated SQL

```sql
SELECT COUNT(*)
FROM patients
WHERE "Medical Condition"='Diabetes';
```

The generated SQL is executed on SQLite and the result is formatted before displaying.

---

## 3. RAG Agent

The RAG Agent answers hospital policy related questions.

Pipeline

```
User Question
      ↓
Embedding Generation
      ↓
FAISS Similarity Search
      ↓
Relevant Policy Chunks
      ↓
Gemini LLM
      ↓
Final Answer
```

---

## 4. Response Formatter

Formats SQL outputs into human-readable responses.

Example

Instead of

```
5230
```

It returns

```
There are 5230 male patients in the database.
```

---

## 5. Fallback Agent

If the question is unrelated to healthcare,

Example

```
Who is the Prime Minister of India?
```

Response

```
This assistant only supports healthcare patient database and hospital policy queries.
```

---

# 💬 Conversation Memory

The assistant supports follow-up questions.

Example

User

```
How many diabetic patients are there?
```

Assistant

```
690
```

User

```
How many of them are male?
```

Conversation memory rewrites the follow-up question into

```
How many diabetic male patients are there?
```

before sending it to the SQL Agent.

---

# 🗄️ Database

SQLite is used as the backend relational database.

Contains synthetic healthcare records including:

- Patient Details
- Hospital
- Doctor
- Age
- Gender
- Medical Condition
- Billing Amount
- Test Results
- Insurance Provider
- Admission Details

Indexes are created to improve SQL query performance.


---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone https://github.com/your-username/healthcare-rag-assistant.git

cd healthcare-rag-assistant
```

---

## 2. Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a `.env` file.

```env
GROQ_API_KEY=your_groq_api_key

GOOGLE_API_KEY=your_gemini_api_key
```

---

## 5. Create SQLite Database

```bash
python database/create_db.py
```

---

## 6. Create FAISS Vector Store

```bash
python utils/create_vectorstore.py
```

---

## 7. Launch Streamlit Application

```bash
streamlit run app.py
```

---

# ▶️ Application Workflow

```
User Question
       │
       ▼
Conversation Memory
       │
       ▼
Orchestrator Agent
       │
 ┌─────┴──────────┐
 │                │
 ▼                ▼
SQL Agent      RAG Agent
 │                │
 ▼                ▼
SQLite         FAISS
 │                │
 └───────┬────────┘
         ▼
 Response Formatter
         ▼
 Final Answer
```

---

# 📊 Data Validation

Before creating the assistant, the healthcare dataset was validated.

Validation checks include

- Missing Values
- Duplicate Records
- Data Types
- Unique Categories
- Age Statistics
- Billing Statistics

Validation Script

```bash
python database/validate_data.py
```

---

# 📈 Evaluation

The assistant was evaluated using different categories of healthcare questions.

### SQL Queries

- How many male patients are there?
- Average age of diabetic patients.
- Which hospital has the highest number of patients?

### RAG Queries

- What is the hospital discharge policy?
- Is insurance approval required before surgery?

### Memory Queries

- How many diabetic patients are there?
- How many of them are male?

### Fallback Queries

- Who is the Prime Minister of India?

Evaluation Script

```bash
python evaluation.py
```

Sample Output

```
Overall Accuracy : 100%
```

---

# 💻 Example Queries

## SQL Agent

```
How many male patients are there?
```

```
Average age of diabetic patients.
```

```
Which hospital has the highest number of patients?
```

```
Show average billing amount by insurance provider.
```

```
How many patients have abnormal test results?
```

---

## RAG Agent

```
What is the hospital discharge policy?
```

```
Is insurance approval required before surgery?
```

```
What documents are required during admission?
```

```
What payment methods are accepted?
```

```
Explain emergency admission policy.
```

---

## Conversation Memory

```
How many diabetic patients are there?
```

↓

```
How many of them are male?
```

---

## Fallback

```
Tell me a joke.
```

```
Who is the Prime Minister of India?
```

---

# 📷 Screenshots

## SQL Agent

![SQL Agent](screenshots/sql_agent.png)

---

## RAG Agent

![RAG Agent](screenshots/rag_agent.png)

---

## Conversation Memory

![Conversation Memory](screenshots/memory.png)

---

## Fallback Agent

![Fallback](screenshots/fallback.png)

---

## Evaluation

![Evaluation](screenshots/evaluation.png)

---

# 📌 Key Highlights

- Multi-Agent Architecture
- Intelligent Query Routing
- Natural Language to SQL
- Retrieval-Augmented Generation
- Conversation Memory
- Semantic Search
- FAISS Vector Database
- SQLite Integration
- Query Logging
- Error Handling
- Professional Streamlit Interface

---

# 🔮 Future Improvements

- PostgreSQL Support
- ChromaDB Support
- PDF Document Loader
- OCR Support
- Medical Report Upload
- Authentication System
- Docker Deployment
- Cloud Deployment (AWS/Azure/GCP)
- Multi-Hospital Database
- Voice Assistant Integration

---

# 👨‍💻 Author

**Ashish Kumar**

B.Tech – Artificial Intelligence & Machine Learning

Maharishi Markandeshwar (Deemed to be University)

---

# ⭐ If you found this project useful, consider giving it a star.