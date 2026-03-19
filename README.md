# NL → SQL Data Analyst

Ask questions in plain English and get answers from a SQL database — powered by Gemini and LangChain.

## How it works

```
User (Streamlit UI)
      ↓
FastAPI  /ask
      ↓
LLM SQL Agent (Gemini 2.0 Flash)
      ↓
SQLite — Chinook database
      ↓
Answer
```

The agent classifies whether the question is database-answerable, generates SQL, runs it, and validates the output before returning it.

## Project structure

```
.
├── app/
│   ├── database.py       # SQLAlchemy engine + connection test
│   ├── sql_agent.py      # LangChain SQL agent + guardrails
│   └── main.py           # FastAPI — POST /ask
├── frontend/
│   └── streamlit_app.py  # Chat UI
├── tests/
│   ├── test_guardrails.py
│   ├── test_database.py
│   └── test_api.py
├── data/
│   └── chinook.db        # Sample SQLite database
└── guardrails.py         # SQL injection protection
```

## Setup

```bash
python -m venv venv
source venv/bin/activate
pip install langchain langchain-community langchain-google-genai \
            fastapi uvicorn streamlit requests sqlalchemy pytest
```

Set your Gemini API key:

```bash
export GOOGLE_API_KEY=your_key_here
```

## Running

Start both servers from the project root:

**Terminal 1 — API:**
```bash
uvicorn app.main:app --reload
```

**Terminal 2 — UI:**
```bash
streamlit run frontend/streamlit_app.py
```

Then open the Streamlit URL shown in Terminal 2 and start asking questions.

## Example questions

- Which artist has the most albums?
- Which genre has the most tracks?
- What are the top 5 customers by total spending?

## API

`POST /ask`

```json
{ "query": "Which artist has the most albums?" }
```

```json
{ "result": "Iron Maiden with 21 albums." }
```

## Tests

```bash
pytest tests/ -v
```

Tests cover SQL injection guardrails, database connectivity, and the API endpoint (LLM is mocked).

## Database

Uses the [Chinook](https://github.com/lerocha/chinook-database) sample database — a digital media store with tables for artists, albums, tracks, customers, and invoices.
