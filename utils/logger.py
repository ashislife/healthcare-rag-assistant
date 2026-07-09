import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_PATH = os.path.join(BASE_DIR, "logs", "agent_logs.txt")


def log_query(user_query, selected_agent):
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)

    with open(LOG_PATH, "a", encoding="utf-8") as file:
        file.write(
            f"{datetime.now()} | Agent: {selected_agent} | Query: {user_query}\n"
        )