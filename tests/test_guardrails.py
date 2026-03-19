import pytest
from guardrails import validate_sql


def test_allows_select():
    assert validate_sql("SELECT * FROM Artist") is True


def test_blocks_drop():
    with pytest.raises(ValueError, match="Unsafe SQL"):
        validate_sql("DROP TABLE Artist")


def test_blocks_delete():
    with pytest.raises(ValueError, match="Unsafe SQL"):
        validate_sql("DELETE FROM Artist WHERE 1=1")


def test_blocks_insert():
    with pytest.raises(ValueError, match="Unsafe SQL"):
        validate_sql("INSERT INTO Artist VALUES (1, 'x')")


def test_blocks_update():
    with pytest.raises(ValueError, match="Unsafe SQL"):
        validate_sql("UPDATE Artist SET Name='x'")


def test_case_insensitive():
    with pytest.raises(ValueError):
        validate_sql("drop table Artist")
