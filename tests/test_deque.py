import pytest
from ds.deque import Deque


def test_push_pop_both_ends():
    d = Deque()
    d.push_back(2)
    d.push_back(3)
    d.push_front(1)
    assert len(d) == 3
    assert d.pop_front() == 1
    assert d.pop_back() == 3
    assert d.pop_back() == 2
    assert d.is_empty()


def test_peek():
    d = Deque()
    d.push_back(1)
    d.push_back(2)
    assert d.peek_front() == 1
    assert d.peek_back() == 2
    assert len(d) == 2


def test_empty_errors():
    d = Deque()
    for f in (d.pop_front, d.pop_back, d.peek_front, d.peek_back):
        with pytest.raises(IndexError):
            f()


def test_single_element():
    d = Deque()
    d.push_front(5)
    assert d.pop_back() == 5
    d.push_back(6)
    assert d.pop_front() == 6
