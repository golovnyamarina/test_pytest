import pytest
from calc import greet

def test_greet():
    name = 'MarAl'
    result = greet(name)
    assert result == f"Привет, {name}!"