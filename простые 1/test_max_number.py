import pytest
from calc import find_max

def test_find_max():
    assert find_max([3, 5, 0]) == 5