import pytest

from app import app, greet, main

def test_greet_default():
    assert greet() == "Hello, Jenkins!"