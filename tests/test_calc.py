import pytest
from demo_test_lib import add, clamp


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_clamp():
    assert clamp(5, 0, 10) == 5
    assert clamp(-3, 0, 10) == 0
    assert clamp(15, 0, 10) == 10


def test_clamp_invalid_range():
    with pytest.raises(ValueError):
        clamp(5, 10, 0)
