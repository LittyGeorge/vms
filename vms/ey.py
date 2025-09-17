import openai
import sqlite3
import json

# Set your API key
api_key = "sk-xxxx"  # 🔴 Replace with your key
openai.api_key = api_key

# === Extract schema from SQLite database ===
def get_table_structure(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    tables = {}
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    table_names = [row[0] for row in cursor.fetchall()]

    for table in table_names:
        cursor.execute(f"PRAGMA table_info({table});")
        columns = cursor.fetchall()
        cols_with_constraints = []
        for col in columns:
            col_name = col[1]
            col_type = col[2]
            # constraints (NOT NULL, PK etc.)
            constraints = []
            if col[3]:
                constraints.append("NOT NULL")
            if col[5]:
                constraints.append("PRIMARY KEY")
            constraint_str = ", ".join(constraints)
            cols_with_constraints.append((col_name, col_type, constraint_str))
        tables[table] = cols_with_constraints

    conn.close()
    return tables


# Load schema from your uploaded db.sqlite3
table_structure = get_table_structure("db.sqlite3")


def remove_sql_markers(text):
    start_marker = "```sql"
    end_marker = "```"
    if text.startswith(start_marker):
        text = text[len(start_marker):]
    text = text.strip()
    if text.endswith(end_marker):
        text = text[:-len(end_marker)]
    return text


# === Function to generate SQL query from OpenAI ===
def get_sql_query(question, table_structure):
    table_structure_info = "I have the following table structures:\n"
    for table, columns in table_structure.items():
        table_structure_info += f"Table {table} has columns: "
        for col_name, col_type, col_constraints in columns:
            column_info = f"{col_name} ({col_type})"
            if col_constraints:
                column_info += f" with constraints: {col_constraints}"
            table_structure_info += column_info + "; "
        table_structure_info = table_structure_info.strip("; ") + ".\n"

    prompt_desc = (
        "please create an SQL query only for the following question "
        "suitable for the table structure given. Dont append any other "
        "text to the SQL Query in the response. sql_mode=only_full_group_by"
    )
    prompt = f"{table_structure_info}\n{question}"

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": prompt_desc},
            {"role": "user", "content": prompt},
        ],
        temperature=0.0,
    )

    return response.choices[0].message["content"].strip()


# === Execute SQL Query ===
def execute_query(query, connection):
    cursor = connection.cursor()
    try:
        cursor.execute(query)
        columns = [desc[0] for desc in cursor.description] if cursor.description else []
        rows = cursor.fetchall()

        result = [dict(zip(columns, row)) for row in rows] if columns else []
        return json.dumps(result, indent=4)
    except Exception as e:
        print(f"Error: {e}")
        return None


def main():
    try:
        connection = sqlite3.connect("db.sqlite3")
        print("Connected to SQLite database")
    except Exception as e:
        print(f"Error: {e}")
        return

    context_question = ""

    while True:
        question = input("Enter your question in English (or 'exit' to quit): ")
        if question.lower() == "exit":
            connection.close()
            print("Exiting the program. Goodbye!")
            break

        full_question = f"{context_question}\nNow, {question}" if context_question else question

        sql_query = remove_sql_markers(get_sql_query(full_question, table_structure))
        context_question += f"{question}. "
        print(f"Generated SQL Query: {sql_query}\n")

        results = execute_query(sql_query, connection)
        if results:
            print(results)


if __name__ == "__main__":
    main()
