from app import greet


def test_greet():
    assert greet("DevOps") == "Hello, DevOps!"


def test_greet_another_name():
    assert greet("GitHub") == "Hello, GitHub!"
