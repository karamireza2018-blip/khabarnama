import os
import psycopg2
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Khabarnama API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://karamireza2018-blip.github.io"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def connect_db():
    return psycopg2.connect(os.environ["DATABASE_URL"])

@app.get("/")
def home():
    return {"message": "Khabarnama API is running"}

@app.get("/news")
def get_news():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, title, category, content, location, created_at "
        "FROM news WHERE status = 'approved' ORDER BY created_at DESC"
    )
    rows = cur.fetchall()
    cur.close()
    conn.close()

    return [
        {
            "id": r[0],
            "title": r[1],
            "category": r[2],
            "content": r[3],
            "location": r[4],
            "created_at": r[5].isoformat() if r[5] else None
        }
        for r in rows
    ]
