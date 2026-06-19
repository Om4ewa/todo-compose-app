import os
import time
import psycopg2
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "db"),
    "dbname": os.getenv("DB_NAME", "todo_db"),
    "user": os.getenv("DB_USER", "todo_user"),
    "password": os.getenv("DB_PASSWORD", "todo_password"),
    "port": os.getenv("DB_PORT", "5432"),
}


def get_connection():
    return psycopg2.connect(**DB_CONFIG)


def init_db():
    """Crée la table tasks si elle n'existe pas encore."""
    retries = 10
    for i in range(retries):
        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute("""
                CREATE TABLE IF NOT EXISTS tasks (
                    id SERIAL PRIMARY KEY,
                    title TEXT NOT NULL
                );
            """)
            conn.commit()
            cur.close()
            conn.close()
            print("Base de données initialisée.")
            return
        except Exception as e:
            print(f"Tentative {i+1}/{retries} — DB pas prête : {e}")
            time.sleep(2)
    raise RuntimeError("Impossible de se connecter à la base de données.")


@app.on_event("startup")
def startup_event():
    init_db()


class TaskIn(BaseModel):
    title: str


@app.get("/tasks")
def get_tasks():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, title FROM tasks ORDER BY id;")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return [{"id": row[0], "title": row[1]} for row in rows]


@app.post("/tasks", status_code=201)
def create_task(task: TaskIn):
    if not task.title.strip():
        raise HTTPException(status_code=400, detail="Le titre ne peut pas être vide.")
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO tasks (title) VALUES (%s) RETURNING id;", (task.title,))
    new_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return {"id": new_id, "title": task.title}
