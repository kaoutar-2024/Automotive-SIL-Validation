import pytest
from model import classify

@pytest.mark.parametrize("value,expected", [
    (-20,"normal"),(-19,"normal"),(0,"normal"),(29.99,"normal"),
    (30,"warm"),(30.01,"warm"),(60,"warm"),(-21,"invalid"),
    (61,"invalid"),(None,"invalid"),("30","invalid"),(True,"invalid"),
    (float("nan"),"invalid"),(float("inf"),"invalid")
])
def test_display_requirement(value, expected):
    assert classify(value) == expected
