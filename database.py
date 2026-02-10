import sqlite3
import os

os.makedirs("data", exist_ok=True)

conn = sqlite3.connect("data/ia.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS conhecimento (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pergunta TEXT,
    resposta TEXT
)
""")
conn.commit()


def salvar(pergunta, resposta):
    cursor.execute(
        "INSERT INTO conhecimento (pergunta, resposta) VALUES (?, ?)",
        (pergunta, resposta)
    )
    conn.commit()


def carregar():
    cursor.execute("SELECT pergunta, resposta FROM conhecimento")
    return cursor.fetchall()
