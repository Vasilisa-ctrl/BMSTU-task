'''
import pytest
from Testing import add
def test_add_positive():
    assert add(1,2)==3
def test_add_negative():
    assert add(-1,-2)==-3
def test_add_mixed():
    assert add(5,-2)==3
def test_add_string():
    assert add("a","7")=="a7" 
def test_add_string_and_number():
    with pytest.raises(TypeError):
        add("a",7)
'''
#----------------------------------------------
'''
import pytest
@pytest.fixture
def alice():
    return {"id":1, "name":"Alice","email":"alice@example.com"}
def test_user_has_email(alice):
    assert "@" in alice["email"]
def test_user_id_is_int(alice):
    assert isinstance(alice["id"], int)
'''
#----------------------------------------------
'''
import pytest
@pytest.fixture
def db_connection():
    ...
'''
#---------------------------------------------------
'''
import pytest

def get_discount(age, is_member):
    if age>=65:
        return 0.15
    if is_member:
        return 0.10
    if age<18:
        return 0.05
    return 0.0
@pytest.mark.parametrize(
    "age, is_member, expected",
    [
    (70, False, 0.15),
    (30, True, 0.10),
    (16, False, 0.05),
    (25, False, 0.0),
    (65, True, 0.15)
    ]
    )
def test_get_discount(age, is_member, expected):
    assert get_discount(age, is_member)==expected
'''

import unittest
from Testing import add

class TestAddFunction(unittest.TestCase):
    def test_add_positive(self):
        self.assertEqual(add(3,5), 8)
    def test_add_negative(self):
        self.assertEqual(add(-1,-2),-3)
if __name__=="__main__":
    unittest.main()



