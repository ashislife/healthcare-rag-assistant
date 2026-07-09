def format_sql_response(question, columns, rows, sql_query=""):
    question = question.lower()
    sql = sql_query.lower()

    if not rows:
        return "No matching records found."

    value = rows[0][0]

    # Count queries
    if "count" in sql:

        if "gender" in sql and "male" in sql:
            if "diabetes" in sql:
                return f"There are {value} male diabetic patients in the database."
            return f"There are {value} male patients in the database."

        if "gender" in sql and "female" in sql:
            if "diabetes" in sql:
                return f"There are {value} female diabetic patients in the database."
            return f"There are {value} female patients in the database."

        if "diabetes" in sql:
            return f"There are {value} diabetic patients in the database."

        return f"There are {value} matching patient(s) in the database."

    # Average
    if "avg" in sql:
        return f"The average value is {round(value,2)}."

    return f"Found {len(rows)} result(s)."


def format_rag_response(answer):
    return answer