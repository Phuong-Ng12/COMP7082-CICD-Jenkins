import pytest

from app import add, app, greet, main

def test_greet_default():
    assert greet() == "Hello, Jenkins!"

@pytest.mark.parametrize(
    "name, expected",
    [
        ("Phuong", "Hello, Phuong!"),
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