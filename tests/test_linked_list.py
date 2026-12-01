import pytest
from ds.linked_list import LinkedList


def test_push_front_back():
    l = LinkedList()
    l.push_back(2)
    l.push_back(3)
    l.push_front(1)
    assert list(l) == [1, 2, 3]
    assert len(l) == 3


def test_pop_front():
    l = LinkedList()
    l.push_back(1)
    l.push_back(2)
    assert l.pop_front() == 1
    assert list(l) == [2]


def test_pop_empty():
    with pytest.raises(IndexError):
        LinkedList().pop_front()


def test_find():
    l = LinkedList()
    l.push_back(7)
    assert l.find(7)
    assert not l.find(8)


def test_remove():
    l = LinkedList()
    for x in [1, 2, 3]:
        l.push_back(x)
    assert l.remove(2)
    assert l.remove(1)
    assert not l.remove(99)
    assert list(l) == [3]
    assert len(l) == 1
