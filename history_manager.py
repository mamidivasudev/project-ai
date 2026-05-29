import sqlite3

DB_FILE = "chat_history.db"


def init_db():

    conn = sqlite3.connect(DB_FILE)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT,
            answer TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_chat(question, answer):

    conn = sqlite3.connect(DB_FILE)

    conn.execute(
        """
        INSERT INTO chat_history
        (
            question,
            answer
        )
        VALUES (?, ?)
        """,
        (question, answer)
    )

    conn.commit()
    conn.close()


def load_chat():

    conn = sqlite3.connect(DB_FILE)

    cursor = conn.execute(
        """
        SELECT
            question,
            answer
        FROM chat_history
        ORDER BY id DESC
        """
    )

    history = []

    for row in cursor.fetchall():

        history.append(
            {
                "question": row[0],
                "answer": row[1]
            }
        )

    conn.close()

    return history