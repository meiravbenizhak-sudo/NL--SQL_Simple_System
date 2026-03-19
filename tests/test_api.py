import pytest
from unittest.mock import patch
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


@patch("app.main.run_query", return_value="Iron Maiden")
def test_ask_endpoint_returns_result(mock_run):
    r = client.post("/ask", json={"query": "Which artist has the most albums?"})
    assert r.status_code == 200
    assert r.json() == {"result": "Iron Maiden"}


@patch("app.main.run_query", return_value="Rock")
def test_ask_endpoint_calls_run_query(mock_run):
    client.post("/ask", json={"query": "Most popular genre?"})
    mock_run.assert_called_once_with("Most popular genre?")


def test_ask_endpoint_missing_body():
    r = client.post("/ask", json={})
    assert r.status_code == 422
