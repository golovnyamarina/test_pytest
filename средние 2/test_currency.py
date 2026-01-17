import pytest
from calc import convert_rub_to_usd

def test_currency():
    assert convert_rub_to_usd(1) == 0.011