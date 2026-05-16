def add(a, b):
    return a + b

def test_add():
    assert add(1, 2) == 3
    assert add(-1, 1) == 0
    assert add(0, 0) == 0

def test_add_failed():
    # This test is designed to fail to show what failure looks like
    assert add(1, 1) == 3

# Run with: pytest test_sample.py
