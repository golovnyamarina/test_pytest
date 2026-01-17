import pytest
from calc import add

def test_sum():
    result = add(3, 3)
    assert result == 6