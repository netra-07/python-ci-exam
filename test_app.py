from app import *

def test_add():
    assert add(20, 10) == 30

def test_subtract():
    assert subtract(20, 10) == 10

def test_multiply():
    assert multiply(20, 10) == 200

def test_divide():
    assert divide(20, 10) == 2

def test_divide_by_zero():
    assert divide(20, 0) == "Cannot divide by Zero"

print("File Loaded Successfully...")