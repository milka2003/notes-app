import pytest
from app import app, init_db

@pytest.fixture
def client():
    app.config["TESTING"] = True
    init_db()
    with app.test_client() as client:
        yield client

def test_homepage_loads(client):
    response = client.get("/")
    assert response.status_code == 200

def test_homepage_shows_title(client):
    response = client.get("/")
    assert b"My Notes" in response.data