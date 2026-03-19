from fastapi import FastAPI
from pydantic import BaseModel
from app.sql_agent import run_query

app = FastAPI()

class Question(BaseModel):
    query: str

@app.post("/ask")
def ask_db(q: Question):
    result = run_query(q.query)
    return {"result": result}