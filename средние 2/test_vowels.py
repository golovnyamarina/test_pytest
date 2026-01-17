import pytest
from calc import count_vowels

def test_vowels():
    assert count_vowels('парапаен') == 4