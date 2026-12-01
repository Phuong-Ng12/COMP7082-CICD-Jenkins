import pytest

from app import add, app, greet, main

def test_greet_default():
    assert greet() == "Hello, Jenkins!"

@pytest.mark.parametrize(
    "name, expected",
    [
        ("Phuong", "Hello, Phuong!"),
        ("Mai", "Hello, Mai!"),
        ("Carly", "Hello, Carly!"),
        ("  BCIT  ", "Hello, BCIT!"),
        ("", "Hello, Jenkins!"),
        (None, "Hello, Jenkins!"),
    ],
)
def test_greet_names(name, expected):
    assert greet(name) == expected

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c

def test_index(client):
    res = client.get("/")
    assert res.status_code == 200
    assert res.get_json() == {"message": "Hello, Jenkins!"}

def test_health(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}