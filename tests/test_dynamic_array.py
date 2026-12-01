import pytest
from ds.dynamic_array import DynamicArray


def test_append_and_len():
    a = DynamicArray()
    for i in range(10):
        a.append(i)
    assert len(a) == 10
    assert list(a) == list(range(10))


def test_get_set():
    a = DynamicArray()
    a.append(1)
    a[0] = 5
    assert a[0] == 5


def test_insert():
    a = DynamicArray()
    for x in [1, 3]:
        a.append(x)
    a.insert(1, 2)
    a.insert(0, 0)
    assert list(a) == [0, 1, 2, 3]


def test_remove_at():
    a = DynamicArray()
    for x in [1, 2, 3]:
        a.append(x)
    assert a.remove_at(1) == 2
    assert list(a) == [1, 3]


def test_index_errors():
    a = DynamicArray()
    with pytest.raises(IndexError):
        a[0]
    with pytest.raises(IndexError):
        a.remove_at(0)
    with pytest.raises(IndexError):
        a.insert(5, 1)
