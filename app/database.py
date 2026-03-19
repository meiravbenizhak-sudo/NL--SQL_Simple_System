from sqlalchemy import create_engine, text
from pathlib import Path

DB_PATH = f"sqlite:///{Path(__file__).parent.parent / 'data' / 'chinook.db'}"

engine = create_engine(DB_PATH)

with engine.connect() as conn:
    result = conn.execute(text("SELECT Name FROM Artist LIMIT 5"))

    for row in result:
        print(row)