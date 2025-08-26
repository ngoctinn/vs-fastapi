from app.services.greeting import get_greeting


def test_get_greeting():
    assert get_greeting("Alice") == "Hello, Alice!"
