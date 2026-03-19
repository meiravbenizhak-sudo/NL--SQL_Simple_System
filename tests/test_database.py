import pytest
from pathlib import Path
from sqlalchemy import create_engine, text


DB_PATH = Path(__file__).parent.parent / "data" / "chinook.db"


@pytest.fixture
def engine():
    return create_engine(f"sqlite:///{DB_PATH}")


def test_db_file_exists():
    assert DB_PATH.exists(), "chinook.db not found"


def test_can_connect(engine):
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        assert result.fetchone()[0] == 1


def test_expected_tables_exist(engine):
    expected = {"Artist", "Album", "Track", "Genre", "Customer", "Invoice"}
    with engine.connect() as conn:
        result = conn.execute(text("SELECT name FROM sqlite_master WHERE type='table'"))
        tables = {row[0] for row in result}
    assert expected.issubset(tables)


def test_artist_table_has_rows(engine):
    with engine.connect() as conn:
        count = conn.execute(text("SELECT COUNT(*) FROM Artist")).scalar()
    assert count > 0
