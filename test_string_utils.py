from string_utils import get_length

def test_normal_string_with_space():
    assert get_length("Hello world") == 11

def test_empty_string():
    assert get_length("") == 0

def test_normal_string():
    assert get_length("Hi") == 2
