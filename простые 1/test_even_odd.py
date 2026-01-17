import pytest
from calc import is_even

def test_even():
    result = is_even(4)
    assert result == True