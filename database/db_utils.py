import os
from langchain_community.utilities import SQLDatabase

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DB_PATH = os.path.join(BASE_DIR, "database", "healthcare.db")

DATABASE_URI = f"sqlite:///{DB_PATH}"

db = SQLDatabase.from_uri(DATABASE_URI)

def get_database():
    return db