""" def add(a, b):
    return a + b

def test_add():
    assert add(2, 3) == 5 """

from calc import add

def test_add():
    assert add(2, 3) == 5