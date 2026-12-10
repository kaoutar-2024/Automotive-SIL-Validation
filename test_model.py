from model import classify
def test_boundaries():
    assert classify(-20) == "normal"
    assert classify(29) == "normal"
    assert classify(30) == "warm"
    assert classify(60) == "warm"
def test_invalid():
    assert classify(61) == "invalid"
    assert classify(None) == "invalid"
