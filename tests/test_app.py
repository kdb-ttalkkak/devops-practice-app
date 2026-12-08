import pytest

from app import MESSAGES, app


@pytest.fixture
def client():
    app.config.update(TESTING=True)
    return app.test_client()


def test_index(client, monkeypatch):
    monkeypatch.setenv("APP_VERSION", "test-version")
    response = client.get("/")
    html = response.get_data(as_text=True)
    assert response.status_code == 200
    assert "오늘의 영업 한마디" in html
    assert any(message in html for message in MESSAGES)
    assert "test-version" in html


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_version(client, monkeypatch):
    monkeypatch.delenv("APP_VERSION", raising=False)
    assert client.get("/version").get_json() == {"version": "v1"}
    monkeypatch.setenv("APP_VERSION", "v2")
    response = client.get("/version")
    assert response.status_code == 200
    assert response.get_json() == {"version": "v2"}
